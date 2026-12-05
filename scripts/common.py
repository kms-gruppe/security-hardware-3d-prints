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


def discover_designs(root: Path | None = None) -> list[Design]:
    root = root or REPO_ROOT
    schema = load_schema(root)
    designs: list[Design] = []
    skipped = {".git", ".venv", "reports", "dist", "schema"}
    for path in sorted(root.rglob("model.json")):
        if any(part in skipped for part in path.parts):
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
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


def render_model_index(designs: list[Design], root: Path) -> str:
    ordered = sorted(designs, key=lambda item: (item.data["manufacturer"].lower(), item.data["device"].lower(), item.id))
    rows = [
        "| Manufacturer | Device | Design | Revision | Status |",
        "| --- | --- | --- | --- | --- |",
    ]
    images: list[str] = []
    for design in ordered:
        data = design.data
        readme = (design.directory / "README.md").relative_to(root).as_posix()
        revision = f"V{data['revision']} / `v{data['version']}`"
        status = STATUS_LABELS[data["status"]]
        rows.append(f"| {data['manufacturer']} | {data['device']} | [{data['name']}]({readme}) | {revision} | {status} |")
        preview_rel = data.get("preview") or (parts_of(design)[0]["preview"] if parts_of(design) else None)
        if preview_rel:
            preview = (design.directory / preview_rel).relative_to(root).as_posix()
            images.append(f"[![{data['name']}]({preview})]({readme})")
    return "\n".join([*rows, "", *images]).rstrip() + "\n"
