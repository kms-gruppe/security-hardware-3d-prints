#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Estimate filament use, print time and material cost with the pinned PrusaSlicer.

The committed STL files are sliced as they are, one part per job, with the
reference profile in slicer/ plus the per-model settings in model.json.
--write stores the estimates in model.json. --check recomputes them and fails
when the stored values differ. Neither mode changes an STL.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    MATERIAL_DENSITY_G_PER_CM3,
    PRUSASLICER_VERSION,
    append_summary,
    design_path,
    discover_designs,
    estimate_inputs_sha256,
    file_sha256,
    format_duration,
    material_cost_eur,
    material_profile_path,
    parts_of,
    print_totals,
    profile_header,
    profile_sha256,
    reference_profile_path,
    repo_root_from,
    load_mesh,
    slicer_overrides,
)

COMPARED_FIELDS = ("filament_g", "filament_m", "filament_cm3", "print_time_s", "sliced_height_mm", "stl_height_mm", "inputs_sha256")
TIME_RE = re.compile(r"(?:(\d+)d\s*)?(?:(\d+)h\s*)?(?:(\d+)m\s*)?(?:(\d+)s)?")


def find_slicer(explicit: str | None) -> str | None:
    candidate = explicit or os.environ.get("PRUSASLICER_BIN")
    if candidate:
        return candidate if Path(candidate).is_file() and os.access(candidate, os.X_OK) else None
    return shutil.which("prusa-slicer")


def slicer_version(binary: str) -> str:
    completed = subprocess.run([binary, "--help"], check=False, capture_output=True, text=True)
    first = (completed.stdout or completed.stderr).strip().splitlines()[:1]
    match = re.search(r"PrusaSlicer-(\d+\.\d+\.\d+)", first[0] if first else "")
    if not match:
        raise SystemExit(f"Could not read the PrusaSlicer version from {binary} --help")
    return match.group(1)


def parse_duration(text: str) -> int:
    match = TIME_RE.fullmatch(text.strip())
    if not match or not any(match.groups()):
        raise ValueError(f"Unrecognised print time {text!r}")
    days, hours, minutes, seconds = (int(value or 0) for value in match.groups())
    return ((days * 24 + hours) * 60 + minutes) * 60 + seconds


def parse_gcode(path: Path) -> dict:
    values: dict[str, str] = {}
    heights: list[float] = []
    z_re = re.compile(r"^;Z:([0-9.]+)$")
    patterns = {
        "mm": re.compile(r"^; filament used \[mm\] = ([0-9.]+)$"),
        "cm3": re.compile(r"^; filament used \[cm3\] = ([0-9.]+)$"),
        "g": re.compile(r"^; filament used \[g\] = ([0-9.]+)$"),
        "time": re.compile(r"^; estimated printing time \(normal mode\) = (.+)$"),
    }
    with path.open(encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.rstrip("\n")
            z_match = z_re.match(line)
            if z_match:
                heights.append(float(z_match.group(1)))
            for key, pattern in patterns.items():
                match = pattern.match(line)
                if match:
                    values[key] = match.group(1)
    missing = [key for key in patterns if key not in values]
    if not heights:
        missing.append("layer heights (;Z:)")
    if missing:
        raise RuntimeError(f"G-code summary is missing {', '.join(missing)}")
    return {
        "sliced_height_mm": round(max(heights), 2),
        "filament_g": round(float(values["g"]), 2),
        "filament_m": round(float(values["mm"]) / 1000.0, 2),
        "filament_cm3": round(float(values["cm3"]), 2),
        "print_time_s": parse_duration(values["time"]),
    }


def rotation_args(rotate_deg: list[float]) -> list[str]:
    """Slicer-side rotation options. The STL file is never modified."""
    active = [(axis, value) for axis, value in zip("xyz", rotate_deg) if value]
    if len(active) > 1:
        raise SystemExit("slicer_rotation_deg may rotate about one axis only")
    option = {"x": "--rotate-x", "y": "--rotate-y", "z": "--rotate"}
    return [arg for axis, value in active for arg in (option[axis], f"{value:g}")]


def rotated_height(stl: Path, rotate_deg: list[float]) -> float:
    """Height (Z extent) of the STL after the slicer-side rotation, computed from the mesh."""
    import numpy as np
    import trimesh

    mesh, _ = load_mesh(stl)
    for axis, value in zip("xyz", rotate_deg):
        if value:
            direction = {"x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}[axis]
            mesh.apply_transform(trimesh.transformations.rotation_matrix(np.radians(value), direction))
    return float(mesh.extents[2])


def slice_part(binary: str, root: Path, stl: Path, material: str, overrides: dict, workdir: Path) -> dict:
    override_file = workdir / "overrides.ini"
    override_file.write_text("".join(f"{key} = {value}\n" for key, value in overrides["config"].items()), encoding="utf-8")
    gcode = workdir / "part.gcode"
    if gcode.exists():
        gcode.unlink()
    command = [
        binary,
        "--datadir", str(workdir / "datadir"),
        # One thread keeps the estimate reproducible: with several threads the tool paths of
        # some parts differ from run to run, which changes the estimated print time.
        "--threads", "1",
        "--load", str(reference_profile_path(root)),
        "--load", str(material_profile_path(root, material)),
        "--load", str(override_file),
        *rotation_args(overrides["rotate_deg"]),
        "--export-gcode",
        "--output", str(gcode),
        str(stl),
    ]
    completed = subprocess.run(command, check=False, capture_output=True, text=True, cwd=workdir)
    if completed.returncode != 0 or not gcode.is_file():
        tail = "\n".join((completed.stdout + completed.stderr).strip().splitlines()[-5:])
        raise RuntimeError(f"PrusaSlicer failed for {stl.name}: {tail}")
    return parse_gcode(gcode)


def estimate_design(design, root: Path, binary: str, version: str) -> list[dict]:
    info = design.data["print"]
    material = info["recommended_material"]
    if not material_profile_path(root, material).is_file():
        raise SystemExit(f"{design.id}: no material profile slicer/materials/{material}.ini")
    header = profile_header(root)
    profile_digest = profile_sha256(root, material)
    by_id = {item["id"]: item for item in info["parts"]}
    results = []
    with tempfile.TemporaryDirectory(prefix="sh3d-slice-") as temporary:
        workdir = Path(temporary)
        for part in parts_of(design):
            part_print = by_id.get(part["id"])
            if part_print is None:
                raise SystemExit(f"{design.id}: print.parts has no entry for part {part['id']}")
            stl = design_path(design, part["stl"])
            stl_digest = file_sha256(stl)
            overrides = slicer_overrides(info, part_print)
            measured = slice_part(binary, root, stl, material, overrides, workdir)
            # Orientation check: the sliced object must be as tall as the STL is in the documented orientation.
            expected_height = round(rotated_height(stl, overrides["rotate_deg"]), 2)
            layer = info["layer_height_mm"]
            if abs(measured["sliced_height_mm"] - expected_height) > layer:
                raise SystemExit(
                    f"{design.id} / {part['id']}: sliced height {measured['sliced_height_mm']} mm does not match the STL height "
                    f"{expected_height} mm in the documented orientation (tolerance one layer, {layer} mm)"
                )
            measured["stl_height_mm"] = expected_height
            _, stats = load_mesh(stl)
            volume = stats["volume_mm3"]
            density = MATERIAL_DENSITY_G_PER_CM3[material]
            estimate = {
                "slicer": "PrusaSlicer",
                "slicer_version": version,
                "profile_name": header["profile_name"],
                "profile_version": header["profile_version"],
                "material_profile": material,
                "profile_sha256": profile_digest,
                "stl_sha256": stl_digest,
                "inputs_sha256": estimate_inputs_sha256(stl_digest, profile_digest, version, overrides),
                **measured,
                "print_time": format_duration(measured["print_time_s"]),
                "material_cost_eur": material_cost_eur(measured["filament_g"]),
            }
            theoretical = {
                "material": material,
                "density_g_per_cm3": density,
                "grams": round(volume / 1000.0 * density, 2) if volume is not None else None,
            }
            results.append({"id": part["id"], "slicer_estimate": estimate, "theoretical_solid_mass": theoretical})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Slice every committed STL with the pinned PrusaSlicer and the reference profile.")
    parser.add_argument("--root")
    parser.add_argument("--slicer")
    parser.add_argument("--write", action="store_true", help="Store the estimates in model.json.")
    parser.add_argument("--check", action="store_true", help="Recompute and fail if model.json differs.")
    parser.add_argument("--summary")
    args = parser.parse_args()
    if args.write == args.check:
        parser.error("Choose exactly one of --write or --check")
    root = repo_root_from(args.root)
    binary = find_slicer(args.slicer)
    if not binary:
        print("PrusaSlicer is not installed or not executable. No print estimate was computed or changed.", file=sys.stderr)
        return 2
    version = slicer_version(binary)
    if version != PRUSASLICER_VERSION:
        print(f"PrusaSlicer {version} found, but the repository pins {PRUSASLICER_VERSION}. No estimate was computed.", file=sys.stderr)
        return 2

    lines = ["# Print estimates", "", f"PrusaSlicer {version}, profile `{profile_header(root)['profile_name']}` v{profile_header(root)['profile_version']}. Estimates, not measured values.", ""]
    lines += ["| Design | Part | Material | Filament g | Filament m | Print time | Cost EUR | Result |", "| --- | --- | --- | ---: | ---: | ---: | ---: | --- |"]
    failed = False
    report = []
    # --write may start from model.json files whose estimates are still missing;
    # they are validated against the schema after writing.
    for design in discover_designs(root, validate=not args.write):
        if "print" not in design.data:
            lines.append(f"| {design.id} | | | | | | | failed: model.json has no print block |")
            failed = True
            continue
        results = estimate_design(design, root, binary, version)
        stored = {item["id"]: item for item in design.data["print"]["parts"]}
        for result in results:
            estimate = result["slicer_estimate"]
            outcome = "written" if args.write else "matches"
            if args.check:
                previous = stored[result["id"]].get("slicer_estimate") or {}
                diffs = [field for field in COMPARED_FIELDS if previous.get(field) != estimate[field]]
                if diffs:
                    failed = True
                    outcome = "stale: " + ", ".join(f"{field} stored {previous.get(field)!r}, computed {estimate[field]!r}" for field in diffs)
            lines.append(
                f"| {design.id} | {result['id']} | {estimate['material_profile']} | {estimate['filament_g']:.2f} | {estimate['filament_m']:.2f} "
                f"| {estimate['print_time']} | {estimate['material_cost_eur']:.2f} | {outcome} |"
            )
            report.append({"design": design.id, **result})
        if args.write:
            for result in results:
                stored[result["id"]]["theoretical_solid_mass"] = result["theoretical_solid_mass"]
                stored[result["id"]]["slicer_estimate"] = result["slicer_estimate"]
            design.data["print"]["totals"] = print_totals(design.data["print"]["parts"])
            design.path.write_text(json.dumps(design.data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if args.write:
        discover_designs(root)  # schema validation of the written files
    report_dir = root / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "print-estimates.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    lines.append("")
    if args.check and failed:
        lines.append("Stored print information is stale. Run `python3 scripts/slice_models.py --write` with the pinned PrusaSlicer and commit model.json.")
    append_summary(args.summary, "\n".join(lines))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
