#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Rebuild OpenSCAD models and compare them with the committed STL files."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    append_summary,
    compare_meshes,
    design_path,
    discover_designs,
    find_openscad,
    load_mesh,
    parts_of,
    repo_root_from,
    run_openscad,
    write_log,
)


def build_part(design, part: dict, binary: str, output: Path, log_path: Path) -> dict:
    cad = design_path(design, part["cad"])
    missing = [relative for relative in part.get("dependencies", []) if not design_path(design, relative).is_file()]
    if not cad.is_file():
        missing.insert(0, part["cad"])
    if missing:
        return {"id": part["id"], "passed": False, "errors": [f"Missing {name}" for name in missing], "warnings": []}
    output.parent.mkdir(parents=True, exist_ok=True)
    run = run_openscad(binary, cad, output, design.directory)
    write_log(log_path, run)
    if not run.ok or not output.is_file() or output.stat().st_size < 84:
        return {"id": part["id"], "passed": False, "errors": run.errors or ["OpenSCAD did not write an STL"], "warnings": run.warnings}
    return {"id": part["id"], "passed": True, "errors": [], "warnings": run.warnings, "stl": str(output)}


def compare_part(committed: Path, rebuilt: Path) -> dict:
    reference, _ = load_mesh(committed)
    candidate, _ = load_mesh(rebuilt)
    return compare_meshes(reference, candidate)


def markdown_summary(results: list[dict]) -> str:
    lines = ["# OpenSCAD build", "", "Committed STL files were not modified. Comparison uses bounding box, volume, area, centre of mass and sampled surface distance, not file hashes.", ""]
    for item in results:
        state = "passed" if item["passed"] else "failed"
        lines.append(f"## {item['design']} / {item['part']}: {state}")
        lines.append("")
        for warning in item.get("warnings", []):
            lines.append(f"- warning: {warning}")
        for error in item.get("errors", []):
            lines.append(f"- error: {error}")
        comparison = item.get("comparison")
        if comparison:
            lines.append("")
            lines.append("| Check | Status | Value |")
            lines.append("| --- | --- | --- |")
            for name, check in comparison["checks"].items():
                value = check.get("delta_mm", check.get("delta_mm3", check.get("max_mm", check.get("relative_delta"))))
                lines.append(f"| {name} | {check['status']} | {value} |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build OpenSCAD models from model.json.")
    parser.add_argument("--root")
    parser.add_argument("--openscad", help="OpenSCAD executable. Defaults to OPENSCAD_BIN or PATH.")
    parser.add_argument("--check", action="store_true", help="Rebuild into reports/ and compare with the committed STL.")
    parser.add_argument("--export", help="Directory that receives rebuilt STL files, preserving design-relative paths.")
    parser.add_argument("--summary")
    args = parser.parse_args()
    if args.check == bool(args.export):
        parser.error("Choose exactly one of --check or --export")
    root = repo_root_from(args.root)
    binary = find_openscad(args.openscad)
    if not binary:
        print("OpenSCAD is not installed or not executable. STL files were not rebuilt and were not presented as fresh exports.", file=sys.stderr)
        return 2

    designs = discover_designs(root)
    results = []
    report_dir = root / "reports"
    for design in designs:
        for part in parts_of(design):
            if args.check:
                output = report_dir / "rebuild" / design.id / Path(part["stl"]).name
            else:
                output = Path(args.export) / design.directory.relative_to(root) / part["stl"]
            log_path = report_dir / "openscad" / f"{design.id}-{part['id']}.log"
            built = build_part(design, part, binary, output, log_path)
            item = {"design": design.id, "part": part["id"], "warnings": built["warnings"], "errors": list(built["errors"]), "passed": built["passed"]}
            if built["passed"] and args.check:
                committed = design_path(design, part["stl"])
                if not committed.is_file():
                    item["passed"] = False
                    item["errors"].append(f"Committed STL is missing: {part['stl']}")
                else:
                    try:
                        item["comparison"] = compare_part(committed, output)
                        item["passed"] = item["comparison"]["passed"]
                    except Exception as exc:
                        item["passed"] = False
                        item["errors"].append(f"Geometry comparison could not be completed: {exc}")
            results.append(item)

    report_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "geometry-comparison.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    summary = markdown_summary(results)
    append_summary(args.summary, summary)
    if not results or not all(item["passed"] for item in results):
        print(summary, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
