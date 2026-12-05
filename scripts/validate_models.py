#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Validate every design STL described by model.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np

from common import (
    DEFAULT_DIMENSION_TOLERANCE_MM,
    append_summary,
    design_path,
    discover_designs,
    load_mesh,
    parts_of,
    repo_root_from,
    theoretical_mass,
)


def _check(checks: dict, name: str, status: str, detail: str) -> None:
    checks[name] = {"status": status, "detail": detail}


def _manifold_status(mesh) -> tuple[str, str]:
    try:
        import manifold3d as m3d
    except ImportError:
        return "not_checked", "manifold3d is not installed, so self-intersections were not checked."
    vertices = np.ascontiguousarray(mesh.vertices, dtype=np.float64)
    faces = np.ascontiguousarray(mesh.faces, dtype=np.uint32)
    try:
        manifold = m3d.Manifold(m3d.Mesh64(vert_properties=vertices, tri_verts=faces))
        status = str(manifold.status())
    except Exception as exc:  # library rejected the arrays outright
        return "fail", f"manifold3d could not construct a mesh: {exc}"
    if status.endswith("NoError"):
        return (
            "pass",
            "manifold3d accepted the welded mesh (NoError). That construction rejects self-intersections and non-manifold edges the library recognises. No separate exact triangle-intersection sweep was run.",
        )
    return "fail", f"manifold3d status {status}. The mesh was not accepted as a manifold."


def validate_stl(stl: Path, part: dict) -> dict:
    checks: dict = {}
    try:
        mesh, stats = load_mesh(stl)
    except Exception as exc:
        _check(checks, "readable", "fail", str(exc))
        return {"stl": stl.as_posix(), "passed": False, "checks": checks, "metrics": {}}

    _check(checks, "readable", "pass", f"{stats['raw_faces']} triangles in the file, {stats['faces']} in the solid after welding.")
    _check(
        checks,
        "finite_coordinates",
        "pass" if stats["finite_coordinates"] else "fail",
        "All vertex coordinates are finite." if stats["finite_coordinates"] else "The mesh contains a non-finite coordinate.",
    )
    _check(
        checks,
        "degenerate_triangles",
        "pass",
        f"{stats['dust_faces']} faces in {stats['dust_components']} bodies at or below 1e-4 mm² were excluded as numerical dust. {stats['sliver_faces']} faces inside the solid are below 1e-4 mm² and were kept.",
    )

    watertight = bool(stats["watertight"])
    winding = bool(stats["winding_consistent"])
    component_count = int(stats["component_count"])
    extents = np.asarray(mesh.extents, dtype=np.float64)
    expected = part["expected_dimensions_mm"]
    tolerance = float(part.get("dimension_tolerance_mm", DEFAULT_DIMENSION_TOLERANCE_MM))
    expected_array = np.array([expected["x"], expected["y"], expected["z"]], dtype=np.float64)
    dimension_delta = np.max(np.abs(extents - expected_array))
    rules = part["validation"]

    _check(checks, "watertight", "pass" if watertight else "fail", "Watertight after vertex welding." if watertight else "Not watertight after vertex welding and degenerate-face removal.")
    if rules.get("require_watertight") and not watertight:
        checks["watertight"]["status"] = "fail"
    _check(checks, "winding_consistent", "pass" if winding else "fail", "Winding is consistent." if winding else "Winding is inconsistent.")
    expected_components = int(rules["expected_components"])
    _check(
        checks,
        "components",
        "pass" if component_count == expected_components else "fail",
        f"{component_count} connected {'body' if component_count == 1 else 'bodies'} after welding; expected {expected_components}.",
    )
    _check(
        checks,
        "dimensions",
        "pass" if dimension_delta <= tolerance else "fail",
        f"Extents {extents[0]:.4f} × {extents[1]:.4f} × {extents[2]:.4f} mm; expected {expected['x']} × {expected['y']} × {expected['z']} mm; tolerance {tolerance} mm.",
    )

    manifold_state, manifold_detail = _manifold_status(mesh)
    _check(checks, "self_intersections", manifold_state, manifold_detail)
    _check(
        checks,
        "thin_features",
        "not_checked",
        "No reliable local wall-thickness measurement is implemented. Bounding-box dimensions are not wall thickness.",
    )

    volume = stats["volume_mm3"]
    metrics = {
        "bounding_box_mm": {"min": mesh.bounds[0].tolist(), "max": mesh.bounds[1].tolist(), "extents": extents.tolist()},
        "volume_mm3": volume,
        "surface_area_mm2": float(mesh.area),
        "vertices_raw": stats["raw_vertices"],
        "vertices_welded": stats["vertices"],
        "faces_raw": stats["raw_faces"],
        "faces": stats["faces"],
        "components": component_count,
        "watertight": watertight,
        "winding_consistent": winding,
        "degenerate_faces": stats["degenerate_faces"],
        "sliver_faces": stats["sliver_faces"],
        "euler_characteristic": int(mesh.euler_number) if watertight else None,
        "theoretical_mass": theoretical_mass(volume) if volume is not None else {
            "note": "Not calculated because the mesh is not watertight.",
            "grams": None,
        },
    }
    passed = not any(item["status"] == "fail" for item in checks.values())
    return {"stl": stl.name, "passed": passed, "checks": checks, "metrics": metrics}


def validate_designs(root: Path) -> dict:
    import trimesh

    library_versions = {"trimesh": trimesh.__version__, "numpy": np.__version__}
    try:
        import manifold3d as m3d

        library_versions["manifold3d"] = getattr(m3d, "__version__", "installed")
    except ImportError:
        library_versions["manifold3d"] = "not installed"

    models = []
    for design in discover_designs(root):
        part_reports = []
        for part in parts_of(design):
            stl = design_path(design, part["stl"])
            if not stl.is_file():
                part_reports.append({
                    "id": part["id"],
                    "passed": False,
                    "checks": {"readable": {"status": "fail", "detail": f"Missing {part['stl']}"}},
                    "metrics": {},
                })
                continue
            report = validate_stl(stl, part)
            report["id"] = part["id"]
            part_reports.append(report)
        models.append({
            "id": design.id,
            "status": design.data["status"],
            "passed": all(item["passed"] for item in part_reports),
            "parts": part_reports,
        })
    return {
        "tool": "scripts/validate_models.py",
        "libraries": library_versions,
        "weld_digits": 8,
        "degenerate_area_mm2": 1e-8,
        "passed": all(item["passed"] for item in models) if models else False,
        "models": models,
    }


def summary_markdown(report: dict) -> str:
    lines = ["# STL validation", ""]
    for model in report["models"]:
        lines.append(f"## {model['id']}")
        lines.append("")
        lines.append(f"Recorded status: `{model['status']}`. This job does not change it.")
        lines.append("")
        for part in model["parts"]:
            lines.append(f"### {part['id']}: {'passed' if part['passed'] else 'failed'}")
            lines.append("")
            metrics = part.get("metrics") or {}
            if metrics.get("volume_mm3") is not None:
                mass = metrics["theoretical_mass"]["grams"]
                lines.append(
                    f"Volume {metrics['volume_mm3']:.4f} mm³. "
                    f"Theoretical solid mass: PLA {mass['PLA']:.2f} g, PETG {mass['PETG']:.2f} g. "
                    "This is 100% infill, not sliced filament use."
                )
                lines.append("")
            lines.append("| Check | Status | Detail |")
            lines.append("| --- | --- | --- |")
            for name, item in part.get("checks", {}).items():
                detail = item["detail"].replace("|", "\\|")
                lines.append(f"| {name} | {item['status']} | {detail} |")
            lines.append("")
    if not report["models"]:
        lines.append("No model.json files were found.")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate STL files declared in model.json.")
    parser.add_argument("--root", help="Repository root. Defaults to the parent of scripts/.")
    parser.add_argument("--report", help="JSON report path. Defaults to reports/validation-report.json.")
    parser.add_argument("--summary", help="Markdown summary path. Printed when omitted.")
    args = parser.parse_args()
    root = repo_root_from(args.root)
    report = validate_designs(root)
    destination = Path(args.report) if args.report else root / "reports" / "validation-report.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    append_summary(args.summary, summary_markdown(report))
    print(f"Validation report: {destination}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
