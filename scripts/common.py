#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Shared discovery, mesh loading and OpenSCAD execution."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema
import numpy as np
import trimesh

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schema" / "model.schema.json"
SOURCE_URL = "https://github.com/kms-gruppe/security-hardware-3d-prints"
# String values below are compared to other files; they are not this file's licence.
# REUSE-IgnoreStart
SPDX_LINE = "SPDX-License-Identifier: CERN-OHL-S-2.0"
MIT_SPDX_LINE = "SPDX-License-Identifier: MIT"
# REUSE-IgnoreEnd

# Binary STL repeats vertices. Weld positions that match to 1e-8 mm
# (8 decimal digits), which is the Trimesh default merge tolerance.
WELD_DIGITS = 8
DEGENERATE_AREA_MM2 = 1e-8
SLIVER_AREA_MM2 = 1e-4

BBOX_TOLERANCE_MM = 0.05
VOLUME_RELATIVE_TOLERANCE = 0.002
VOLUME_ABSOLUTE_TOLERANCE_MM3 = 50.0
AREA_RELATIVE_TOLERANCE = 0.005
CENTER_OF_MASS_TOLERANCE_MM = 0.20
HAUSDORFF_TOLERANCE_MM = 0.15
HAUSDORFF_SAMPLES = 4000
DEFAULT_DIMENSION_TOLERANCE_MM = 0.05

# Solid densities used only for a theoretical 100% infill mass.
MATERIAL_DENSITY_G_PER_CM3 = {"PLA": 1.24, "PETG": 1.27}

PREVIEW_WIDTH = 1600
PREVIEW_HEIGHT = 1200
PREVIEW_CAMERA = "0,0,0,55,0,35,0"
PREVIEW_COLORSCHEME = "sh3d-neutral"

STATUS_LABELS = {
    "experimental": "Experimental",
    "digitally-validated": "Digitally validated",
    "physically-tested": "Physically tested",
    "stable": "Stable",
    "superseded": "Superseded",
}

# Print information. The slicer pin must match scripts/install_prusaslicer.sh.
PRUSASLICER_VERSION = "2.8.1"
SLICER_DIR_NAME = "slicer"
REFERENCE_PROFILE_NAME = "reference-profile.ini"
COST_REFERENCE_EUR_PER_KG = 20.0
PRINT_BEGIN = "<!-- BEGIN GENERATED PRINT INFO -->"
PRINT_END = "<!-- END GENERATED PRINT INFO -->"
NOT_MEASURED = "not measured"

BOM_BEGIN = "<!-- BEGIN GENERATED BOM -->"
BOM_END = "<!-- END GENERATED BOM -->"
BOM_TYPE_LABELS = {
    "fastener": "Fastener",
    "hardware": "Hardware",
    "installation-material": "Installation material",
    "host-device": "Host device",
    "accessory": "Operational accessory",
}

INDEX_BEGIN = "<!-- BEGIN GENERATED MODEL INDEX -->"
INDEX_END = "<!-- END GENERATED MODEL INDEX -->"


@dataclass
class Design:
    path: Path
    directory: Path
    data: dict

    @property
    def id(self) -> str:
        return self.data["id"]


@dataclass
class OpenSCADRun:
    command: list[str]
    returncode: int
    stdout: str
    stderr: str
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.returncode == 0 and not self.errors


def repo_root_from(explicit: str | None) -> Path:
    return Path(explicit).resolve() if explicit else REPO_ROOT


def load_schema(root: Path = REPO_ROOT) -> dict:
    return json.loads((root / "schema" / "model.schema.json").read_text(encoding="utf-8"))


def discover_designs(root: Path | None = None, validate: bool = True) -> list[Design]:
    root = root or REPO_ROOT
    schema = load_schema(root)
    designs: list[Design] = []
    skipped = {".git", ".venv", "reports", "dist", "schema"}
    for path in sorted(root.rglob("model.json")):
        if any(part in skipped for part in path.parts):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if not validate:
            designs.append(Design(path=path, directory=path.parent, data=data))
            continue
        try:
            jsonschema.validate(data, schema)
        except jsonschema.ValidationError as exc:
            where = ".".join(str(item) for item in exc.absolute_path) or "(root)"
            raise SystemExit(f"{path.relative_to(root)} is not valid model metadata at {where}: {exc.message}") from exc
        designs.append(Design(path=path, directory=path.parent, data=data))
    return designs


def parts_of(design: Design) -> list[dict]:
    data = design.data
    if "parts" in data:
        return data["parts"]
    return [
        {
            "id": data["id"],
            "cad": data["cad"],
            "stl": data["stl"],
            "preview": data["preview"],
            "dependencies": data.get("dependencies", []),
            "dimension_tolerance_mm": data.get("dimension_tolerance_mm", DEFAULT_DIMENSION_TOLERANCE_MM),
            "expected_dimensions_mm": data["expected_dimensions_mm"],
            "validation": data["validation"],
        }
    ]


def design_path(design: Design, relative: str) -> Path:
    return design.directory / relative


def version_tag(design: Design) -> str:
    return f"{design.id}-v{design.data['version']}"


def is_prerelease(version: str) -> bool:
    return re.search(r"(?i)(?:^|[^a-z0-9])(alpha|beta|rc)(?:[^a-z0-9]|$)", version) is not None


def append_summary(path: str | None, text: str) -> None:
    if not text.endswith("\n"):
        text += "\n"
    if path:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(text)
    else:
        print(text, end="")


def find_openscad(explicit: str | None = None) -> str | None:
    candidate = explicit or os.environ.get("OPENSCAD_BIN")
    if candidate:
        return candidate if Path(candidate).is_file() and os.access(candidate, os.X_OK) else None
    return shutil.which("openscad")


def _help_text(binary: str) -> str:
    completed = subprocess.run([binary, "--help"], check=False, capture_output=True, text=True)
    return f"{completed.stdout}\n{completed.stderr}"


def openscad_command(binary: str, source: Path, output: Path, defines: list[str] | None = None) -> list[str]:
    command = [binary]
    if "--backend" in _help_text(binary):
        command.append("--backend=Manifold")
    suffix = output.suffix.lower()
    if suffix == ".stl":
        command.append("--export-format=binstl")
    elif suffix == ".png":
        command.extend(
            [
                f"--imgsize={PREVIEW_WIDTH},{PREVIEW_HEIGHT}",
                "--projection=perspective",
                "--autocenter",
                "--viewall",
                f"--colorscheme={PREVIEW_COLORSCHEME}",
                f"--camera={PREVIEW_CAMERA}",
                "--render=true",
            ]
        )
    for value in defines or []:
        command.extend(["-D", value])
    command.extend(["-o", str(output), str(source)])
    return command


def classify_openscad_log(stdout: str, stderr: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for line in f"{stdout}\n{stderr}".splitlines():
        lowered = line.lower()
        if "error:" in lowered or "current top level object is empty" in lowered or "top level object is empty" in lowered:
            errors.append(line.strip())
        elif "not a valid 2-manifold" in lowered:
            errors.append(line.strip())
        elif "status:" in lowered and "noerror" not in lowered:
            errors.append(line.strip())
        elif "warning:" in lowered:
            warnings.append(line.strip())
    return errors, warnings


def run_openscad(binary: str, source: Path, output: Path, cwd: Path, defines: list[str] | None = None) -> OpenSCADRun:
    command = openscad_command(binary, source, output, defines=defines)
    if output.suffix.lower() == ".png" and sys.platform.startswith("linux") and not os.environ.get("DISPLAY"):
        xvfb = shutil.which("xvfb-run")
        if xvfb:
            command = [xvfb, "-a", *command]
    completed = subprocess.run(command, cwd=cwd, check=False, capture_output=True, text=True)
    errors, warnings = classify_openscad_log(completed.stdout, completed.stderr)
    if completed.returncode != 0 and not errors:
        errors.append(f"OpenSCAD exited {completed.returncode}")
    return OpenSCADRun(
        command=command,
        returncode=completed.returncode,
        stdout=completed.stdout,
        stderr=completed.stderr,
        errors=errors,
        warnings=warnings,
    )


def write_log(path: Path, run: OpenSCADRun) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = [
        "command: " + " ".join(run.command),
        f"exit: {run.returncode}",
        "",
        "--- stdout ---",
        run.stdout,
        "--- stderr ---",
        run.stderr,
    ]
    path.write_text("\n".join(body), encoding="utf-8")


def load_mesh(path: Path) -> tuple[trimesh.Trimesh, dict]:
    loaded = trimesh.load(path, force="mesh", process=False)
    if not isinstance(loaded, trimesh.Trimesh) or len(loaded.faces) == 0:
        raise ValueError(f"{path} is not a readable triangle mesh")
    stats = {
        "raw_vertices": int(len(loaded.vertices)),
        "raw_faces": int(len(loaded.faces)),
        "finite_coordinates": bool(np.isfinite(loaded.vertices).all()) and bool(np.isfinite(loaded.faces).all()),
    }
    loaded.merge_vertices(digits_vertex=WELD_DIGITS)
    areas = np.asarray(loaded.area_faces, dtype=np.float64)
    stats["degenerate_faces"] = int(np.count_nonzero((~np.isfinite(areas)) | (areas <= DEGENERATE_AREA_MM2)))
    components = [item for item in loaded.split(only_watertight=False) if len(item.faces)]
    # OpenSCAD can emit zero-area sheets that share edges with the solid.
    # Drop those bodies. Do not delete their faces out of the solid; that opens it.
    dust = [item for item in components if float(item.area) <= SLIVER_AREA_MM2]
    solid = [item for item in components if float(item.area) > SLIVER_AREA_MM2]
    stats["dust_components"] = len(dust)
    stats["dust_faces"] = int(sum(len(item.faces) for item in dust))
    if not solid:
        raise ValueError(f"{path} has no solid body after removing zero-area fragments")
    mesh = solid[0] if len(solid) == 1 else trimesh.util.concatenate(solid)
    solid_areas = np.asarray(mesh.area_faces, dtype=np.float64)
    stats["sliver_faces"] = int(np.count_nonzero(np.isfinite(solid_areas) & (solid_areas < SLIVER_AREA_MM2)))
    stats["vertices"] = int(len(mesh.vertices))
    stats["faces"] = int(len(mesh.faces))
    stats["component_count"] = len(solid)
    stats["watertight"] = all(bool(item.is_watertight) for item in solid)
    stats["winding_consistent"] = all(bool(item.is_winding_consistent) for item in solid)
    stats["volume_mm3"] = float(sum(float(item.volume) for item in solid)) if stats["watertight"] else None
    return mesh, stats


def sampled_deviation(source: trimesh.Trimesh, target: trimesh.Trimesh, count: int = HAUSDORFF_SAMPLES) -> tuple[float, float]:
    points, _ = trimesh.sample.sample_surface(source, count, seed=0)
    _, distance, _ = trimesh.proximity.ProximityQuery(target).on_surface(points)
    distance = np.asarray(distance, dtype=np.float64)
    if distance.size == 0 or not np.isfinite(distance).all():
        raise RuntimeError("surface deviation was not finite")
    return float(np.max(distance)), float(np.mean(distance))


def compare_meshes(reference: trimesh.Trimesh, candidate: trimesh.Trimesh) -> dict:
    """Compare geometry. File hashes are not used; STL byte layout is not stable."""
    ref_ext = np.asarray(reference.extents, dtype=np.float64)
    cand_ext = np.asarray(candidate.extents, dtype=np.float64)
    ref_bounds = np.asarray(reference.bounds, dtype=np.float64)
    cand_bounds = np.asarray(candidate.bounds, dtype=np.float64)
    bbox_delta = np.max(np.abs(ref_bounds - cand_bounds))
    ref_volume = float(reference.volume)
    cand_volume = float(candidate.volume)
    volume_delta = abs(ref_volume - cand_volume)
    volume_limit = max(VOLUME_ABSOLUTE_TOLERANCE_MM3, VOLUME_RELATIVE_TOLERANCE * max(abs(ref_volume), abs(cand_volume), 1.0))
    ref_area = float(reference.area)
    cand_area = float(candidate.area)
    area_delta = abs(ref_area - cand_area) / max(ref_area, 1.0)
    com_delta = float(np.linalg.norm(np.asarray(reference.center_mass) - np.asarray(candidate.center_mass)))
    forward_max, forward_mean = sampled_deviation(reference, candidate)
    backward_max, backward_mean = sampled_deviation(candidate, reference)
    hausdorff = max(forward_max, backward_max)
    checks = {
        "bounding_box": {
            "status": "pass" if bbox_delta <= BBOX_TOLERANCE_MM else "fail",
            "delta_mm": bbox_delta,
            "tolerance_mm": BBOX_TOLERANCE_MM,
        },
        "volume": {
            "status": "pass" if volume_delta <= volume_limit else "fail",
            "delta_mm3": volume_delta,
            "tolerance_mm3": volume_limit,
            "reference_mm3": ref_volume,
            "candidate_mm3": cand_volume,
        },
        "surface_area": {
            "status": "pass" if area_delta <= AREA_RELATIVE_TOLERANCE else "fail",
            "relative_delta": area_delta,
            "tolerance": AREA_RELATIVE_TOLERANCE,
        },
        "center_of_mass": {
            "status": "pass" if com_delta <= CENTER_OF_MASS_TOLERANCE_MM else "fail",
            "delta_mm": com_delta,
            "tolerance_mm": CENTER_OF_MASS_TOLERANCE_MM,
        },
        "sampled_surface_deviation": {
            "status": "pass" if hausdorff <= HAUSDORFF_TOLERANCE_MM else "fail",
            "max_mm": hausdorff,
            "mean_mm": max(forward_mean, backward_mean),
            "samples_per_direction": HAUSDORFF_SAMPLES,
            "tolerance_mm": HAUSDORFF_TOLERANCE_MM,
            "detail": "Symmetric maximum of sampled point-to-surface distances. This is not a file hash and not an exact Hausdorff proof.",
        },
    }
    passed = all(item["status"] == "pass" for item in checks.values())
    return {"passed": passed, "extents_mm": cand_ext.tolist(), "reference_extents_mm": ref_ext.tolist(), "checks": checks}


def theoretical_mass(volume_mm3: float) -> dict:
    volume_cm3 = volume_mm3 / 1000.0
    return {
        "note": "Theoretical mass of the solid mesh at 100% infill. This is not sliced filament use.",
        "volume_cm3": volume_cm3,
        "density_g_per_cm3": dict(MATERIAL_DENSITY_G_PER_CM3),
        "grams": {name: volume_cm3 * density for name, density in MATERIAL_DENSITY_G_PER_CM3.items()},
    }


def file_sha256(path: Path) -> str:
    import hashlib

    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def reference_profile_path(root: Path) -> Path:
    return root / SLICER_DIR_NAME / REFERENCE_PROFILE_NAME


def material_profile_path(root: Path, material: str) -> Path:
    return root / SLICER_DIR_NAME / "materials" / f"{material}.ini"


def profile_header(root: Path) -> dict:
    """Read profile_name and profile_version from the comment header of the reference profile."""
    values: dict[str, str] = {}
    for line in reference_profile_path(root).read_text(encoding="utf-8").splitlines():
        match = re.match(r"^#\s*(profile_name|profile_version)\s*=\s*(.+?)\s*$", line)
        if match:
            values[match.group(1)] = match.group(2)
    if "profile_name" not in values or "profile_version" not in values:
        raise SystemExit(f"{reference_profile_path(root)} must declare profile_name and profile_version in its header")
    return values


def profile_sha256(root: Path, material: str) -> str:
    """One digest over the reference profile and the material overlay, in load order."""
    import hashlib

    digest = hashlib.sha256()
    for path in (reference_profile_path(root), material_profile_path(root, material)):
        digest.update(path.name.encode("utf-8") + b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def slicer_overrides(print_info: dict, part_print: dict) -> dict:
    """Per-part slicer input on top of the reference profile.

    "config" holds PrusaSlicer options for the override file. "rotate_deg" is a
    slicer-side rotation (never applied to the STL). Both go into the input hash.
    """
    brim = part_print["brim"]
    rotation = part_print["slicer_rotation_deg"]
    return {
        "config": {
            "nozzle_diameter": print_info["nozzle_diameter_mm"],
            "filament_diameter": print_info["filament_diameter_mm"],
            "layer_height": print_info["layer_height_mm"],
            "perimeters": print_info["wall_count"],
            "fill_density": f"{number_token(print_info['infill_percent'])}%",
            "support_material": 1 if part_print["supports"] == "required" else 0,
            "brim_width": number_token(brim["width_mm"]) if brim["enabled"] else 0,
        },
        "rotate_deg": [rotation["x"], rotation["y"], rotation["z"]],
    }


def number_token(value: float) -> str:
    return str(int(value)) if float(value).is_integer() else f"{value:g}"


def estimate_inputs_sha256(stl_sha256: str, profile_digest: str, slicer_version: str, overrides: dict) -> str:
    import hashlib

    canonical = json.dumps(
        {"stl_sha256": stl_sha256, "profile_sha256": profile_digest, "slicer_version": slicer_version, "overrides": overrides},
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def format_duration(seconds: int) -> str:
    days, rest = divmod(int(seconds), 86400)
    hours, rest = divmod(rest, 3600)
    minutes, secs = divmod(rest, 60)
    parts = []
    if days:
        parts.append(f"{days}d")
    if days or hours:
        parts.append(f"{hours}h")
    if days or hours or minutes:
        parts.append(f"{minutes}m")
    parts.append(f"{secs}s")
    return " ".join(parts)


def material_cost_eur(grams: float) -> float:
    return round(grams * COST_REFERENCE_EUR_PER_KG / 1000.0, 2)


def print_part_ids(design: Design) -> list[str]:
    return [part["id"] for part in parts_of(design)]


def print_totals(parts: list[dict]) -> dict:
    """Sum per-part slicer estimates and theoretical masses. Measured totals are only set when every part was measured."""
    grams = round(sum(item["slicer_estimate"]["filament_g"] for item in parts), 2)
    metres = round(sum(item["slicer_estimate"]["filament_m"] for item in parts), 2)
    seconds = int(sum(item["slicer_estimate"]["print_time_s"] for item in parts))
    theoretical = round(sum(item["theoretical_solid_mass"]["grams"] for item in parts), 2)
    measured_g = [item["measured"]["filament_g"] for item in parts]
    measured_s = [item["measured"]["print_time_s"] for item in parts]
    return {
        "basis": "single_part" if len(parts) == 1 else "sum_of_separately_sliced_parts",
        "parts_count": len(parts),
        "theoretical_solid_mass_g": theoretical,
        "slicer_estimate": {
            "filament_g": grams,
            "filament_m": metres,
            "print_time_s": seconds,
            "print_time": format_duration(seconds),
            "material_cost_eur": material_cost_eur(grams),
        },
        "measured": {
            "filament_g": round(sum(measured_g), 2) if all(value is not None for value in measured_g) else None,
            "print_time_s": int(sum(measured_s)) if all(value is not None for value in measured_s) else None,
        },
    }


def render_model_index(designs: list[Design], root: Path) -> str:
    # Superseded designs stay in the repository, but are not part of the current portfolio table.
    ordered = sorted(
        (item for item in designs if item.data["status"] != "superseded"),
        key=lambda item: (item.data["manufacturer"].lower(), item.data["device"].lower(), item.id),
    )
    superseded = sorted(
        (item for item in designs if item.data["status"] == "superseded"),
        key=lambda item: (item.data["manufacturer"].lower(), item.data["device"].lower(), item.id),
    )
    rows = [
        "| Manufacturer | Device | Design | Revision | Status | Material | Filament (est.) | Print time (est.) | Material cost (est.) |",
        "| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |",
    ]
    images: list[str] = []
    for design in ordered:
        data = design.data
        readme = (design.directory / "README.md").relative_to(root).as_posix()
        revision = f"V{data['revision']} / `v{data['version']}`"
        status = STATUS_LABELS[data["status"]]
        info = data.get("print") or {}
        totals = (info.get("totals") or {}).get("slicer_estimate")
        if totals:
            material = info.get("recommended_material", "")
            summed = info["totals"]["basis"] == "sum_of_separately_sliced_parts"
            suffix = f" (sum of {info['totals']['parts_count']} separately sliced parts)" if summed else ""
            filament = f"{totals['filament_g']:.2f} g / {totals['filament_m']:.2f} m{suffix}"
            duration = f"{totals['print_time']}{suffix}"
            cost = f"EUR {totals['material_cost_eur']:.2f}{suffix}"
        else:
            material = filament = duration = cost = "missing"
        rows.append(
            f"| {data['manufacturer']} | {data['device']} | [{data['name']}]({readme}) | {revision} | {status} "
            f"| {material} | {filament} | {duration} | {cost} |"
        )
        preview_rel = data.get("preview") or (parts_of(design)[0]["preview"] if parts_of(design) else None)
        if preview_rel:
            preview = (design.directory / preview_rel).relative_to(root).as_posix()
            images.append(f"[![{data['name']}]({preview})]({readme})")
    note = (
        "Print information is mandatory for every design. Filament, print time and cost are PrusaSlicer estimates with the repository "
        "reference profile (cost at EUR 20/kg). They are not measured values. For multi-part designs the figures are the sum of the "
        "separately sliced parts, not a combined print plate. See each design's README."
    )
    lines = [*rows, "", note, "", *images]
    if superseded:
        lines += [
            "",
            "**Superseded designs.** These designs are no longer part of the current portfolio. Their files, Git history and published releases are kept for reference. See each README for the replacement.",
            "",
        ]
        for design in superseded:
            data = design.data
            readme = (design.directory / "README.md").relative_to(root).as_posix()
            lines.append(f"- {data['manufacturer']} {data['device']}: [{data['name']}]({readme}), V{data['revision']} / `v{data['version']}`")
    return "\n".join(lines).rstrip() + "\n"


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def _bom_quantity(value) -> str:
    return "as required" if value == "as-required" else str(value)


def _bom_confirmation(item: dict) -> str:
    unconfirmed = item.get("unconfirmed")
    if not unconfirmed:
        return "Nominal design recommendation; not physically verified"
    return f"**Unconfirmed ({', '.join(unconfirmed)}):** {item['unconfirmed_note']}"


def _bom_item_rows(items: list[dict]) -> list[str]:
    if not items:
        return ["None."]
    rows = [
        "| ID | Item | Type | Qty | Specification | When needed | Confirmation |",
        "| --- | --- | --- | ---: | --- | --- | --- |",
    ]
    for item in items:
        spec = item["specification"] + (f" Purpose: {item['purpose']}" if item.get("purpose") else "")
        rows.append(
            f"| `{item['id']}` | {_cell(item['name'])} | {BOM_TYPE_LABELS[item['type']]} | {_bom_quantity(item['quantity'])} "
            f"| {_cell(spec)} | {_cell(item.get('condition', 'always'))} | {_cell(_bom_confirmation(item))} |"
        )
    return rows


def bom_items(data: dict, *, mechanical_only: bool = False) -> list[dict]:
    bom = data.get("bom") or {}
    items = [*bom.get("required", []), *bom.get("optional", [])]
    if not mechanical_only:
        items.extend(bom.get("operating_accessories", []))
    return items


def render_bom(design: Design, designs: list[Design], root: Path) -> str:
    """Generated "Bill of materials" section of a design README. The values come only from model.json."""
    bom = design.data["bom"]
    by_id = {item.id: item for item in designs}
    unconfirmed = sum(1 for item in bom_items(design.data) if item.get("unconfirmed"))
    lines = [
        "## Bill of materials (BOM)",
        "",
        "The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. "
        "Mechanical components and operating accessories are listed separately. "
        "**No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.",
        "",
    ]
    if unconfirmed:
        lines += [
            f"**{unconfirmed} item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.",
            "",
        ]
    lines += ["### Printed parts", "", "| Part | Qty | Note |", "| --- | ---: | --- |"]
    for part in bom["printed_parts"]:
        lines.append(f"| {part['part']} | {part['quantity']} | {_cell(part.get('note', ''))} |")
    lines += ["", "### Required components", "", *_bom_item_rows(bom["required"]), "", "### Optional components", "", *_bom_item_rows(bom["optional"]), ""]
    lines += [
        "### Operating accessories",
        "",
        "Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.",
        "",
        *_bom_item_rows(bom.get("operating_accessories") or []),
        "",
    ]
    lines += ["### Dependencies on other designs in this repository", ""]
    dependencies = bom["model_dependencies"]
    if not dependencies:
        lines.append("None.")
    else:
        lines += ["| Design | Requirement | Sets | Purpose | When needed | Not counted again |", "| --- | --- | ---: | --- | --- | --- |"]
        for dep in dependencies:
            target = by_id.get(dep["model_id"])
            if target is not None:
                link = os.path.relpath(target.directory / "README.md", design.directory).replace(os.sep, "/")
                title = f"[{target.data['name']} V{target.data['revision']}]({link}) (`{dep['model_id']}`)"
            else:
                title = f"`{dep['model_id']}` (missing)"
            excluded = ", ".join(f"`{item}`" for item in dep.get("excluded_items", [])) or "none"
            purpose = dep["purpose"] + (f" {dep['note']}" if dep.get("note") else "")
            lines.append(
                f"| {title} | {dep['requirement']} | {dep['quantity']} | {_cell(purpose)} | {_cell(dep.get('condition', 'always'))} | {excluded} |"
            )
        lines += [
            "",
            "Hardware of a referenced design comes from that design's own BOM. Items listed under \"Not counted again\" are replaced by items of this BOM and are not bought twice.",
        ]
    users = [
        item for item in designs
        if item.id != design.id and any(dep["model_id"] == design.id for dep in (item.data.get("bom") or {}).get("model_dependencies", []))
    ]
    if users:
        lines += ["", "Used by:"]
        for item in sorted(users, key=lambda entry: entry.id):
            link = os.path.relpath(item.directory / "README.md", design.directory).replace(os.sep, "/")
            dep = next(entry for entry in item.data["bom"]["model_dependencies"] if entry["model_id"] == design.id)
            excluded = ", ".join(f"`{entry}`" for entry in dep.get("excluded_items", []))
            replaced = f" It replaces {excluded} of this BOM with its own hardware." if excluded else ""
            lines.append(f"- [{item.data['name']} V{item.data['revision']}]({link}) (`{item.id}`), {dep['requirement']}.{replaced}")
    if bom.get("notes"):
        lines += ["", *[f"- {note}" for note in bom["notes"]]]
    return "\n".join(lines) + "\n"


def check_bom(design: Design, designs: list[Design]) -> list[str]:
    """Consistency checks that JSON Schema cannot express. Returns problem messages."""
    problems: list[str] = []
    data = design.data
    bom = data.get("bom")
    if bom is None:
        if data["status"] != "superseded":
            problems.append(f"{design.id} has no bill of materials (bom) in model.json")
        return problems
    expected = [part["id"] for part in parts_of(design)]
    printed = [part["part"] for part in bom["printed_parts"]]
    if sorted(printed) != sorted(expected) or len(set(printed)) != len(printed):
        problems.append(f"{design.id} bom.printed_parts {printed} do not match the model parts {expected}")
    ids = [item["id"] for item in bom_items(data)]
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    if duplicates:
        problems.append(f"{design.id} bom item ids are not unique: {duplicates}")
    by_id = {item.id: item for item in designs}
    seen: set[str] = set()
    for dep in bom["model_dependencies"]:
        target_id = dep["model_id"]
        if target_id in seen:
            problems.append(f"{design.id} bom lists the dependency {target_id} twice")
        seen.add(target_id)
        if target_id == design.id:
            problems.append(f"{design.id} bom depends on itself")
            continue
        target = by_id.get(target_id)
        if target is None:
            problems.append(f"{design.id} bom depends on {target_id}, which is not a design in this repository")
            continue
        if target.data["status"] == "superseded":
            problems.append(f"{design.id} bom depends on the superseded design {target_id}")
        target_items = {item["id"] for item in bom_items(target.data)}
        excluded = set(dep.get("excluded_items", []))
        for item_id in excluded:
            if item_id not in target_items:
                problems.append(f"{design.id} bom excludes {item_id}, which is not an item of {target_id}")
        overlap = sorted(({item["id"] for item in bom_items(data)} & target_items) - excluded)
        if overlap:
            problems.append(
                f"{design.id} bom also lists {overlap}, which already belong to {target_id} and are not in excluded_items; that would count them twice"
            )
    for item in [*bom.get("required", []), *bom.get("optional", [])]:
        if item.get("type") == "accessory":
            problems.append(
                f"{design.id} bom item {item['id']} has type accessory; operating accessories belong in operating_accessories, not in the mechanical lists"
            )
    for item in bom.get("operating_accessories") or []:
        if item.get("type") != "accessory":
            problems.append(f"{design.id} operating accessory {item['id']} must have type accessory")
    return problems
