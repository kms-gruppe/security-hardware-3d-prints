#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Render previews from the CAD source with OpenSCAD."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    PREVIEW_HEIGHT,
    PREVIEW_WIDTH,
    append_summary,
    design_path,
    discover_designs,
    find_openscad,
    parts_of,
    repo_root_from,
    run_openscad,
    write_log,
)

COLORSCHEME_NAME = "sh3d-neutral.json"


def install_colorscheme(root: Path) -> None:
    source = root / "scripts" / "color-schemes" / COLORSCHEME_NAME
    if not source.is_file():
        raise SystemExit(f"Missing colourscheme {source}")
    homes = []
    if sys.platform == "darwin":
        homes.append(Path.home() / "Library" / "Application Support" / "OpenSCAD" / "color-schemes" / "render")
    else:
        homes.append(Path.home() / ".config" / "OpenSCAD" / "color-schemes" / "render")
        homes.append(Path.home() / ".local" / "share" / "OpenSCAD" / "color-schemes" / "render")
    for destination in homes:
        destination.mkdir(parents=True, exist_ok=True)
        (destination / COLORSCHEME_NAME).write_text(source.read_text(encoding="utf-8"), encoding="utf-8")


def image_is_usable(path: Path) -> tuple[bool, str]:
    try:
        with Image.open(path) as image:
            image.load()
            if image.size != (PREVIEW_WIDTH, PREVIEW_HEIGHT):
                return False, f"{path.name} is {image.size[0]}×{image.size[1]}, expected {PREVIEW_WIDTH}×{PREVIEW_HEIGHT}"
            values = np.asarray(image.convert("L"), dtype=np.float64)
    except Exception as exc:
        return False, f"{path.name} is not a readable PNG: {exc}"
    if float(values.std()) < 2.0:
        return False, f"{path.name} is blank, so it was not accepted as a preview"
    return True, f"{PREVIEW_WIDTH}×{PREVIEW_HEIGHT} PNG"


def render_part(design, part: dict, binary: str, output: Path, log_path: Path) -> tuple[bool, str]:
    cad = design_path(design, part["cad"])
    if not cad.is_file():
        return False, f"Missing CAD source {part['cad']}"
    wrapper = cad.with_name(f".preview-{os.getpid()}-{part['id']}.scad")
    wrapper.write_text(
        "module _preview_model() {\n"
        f"  include <{cad.name}>\n"
        "}\n"
        "rotate([90, 0, 0]) _preview_model();\n",
        encoding="utf-8",
    )
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        run = run_openscad(binary, wrapper, output, cad.parent)
        write_log(log_path, run)
        if not run.ok:
            if output.exists():
                output.unlink()
            return False, "; ".join(run.errors) or "OpenSCAD preview failed"
        usable, detail = image_is_usable(output)
        if not usable and output.exists():
            output.unlink()
        return usable, detail
    finally:
        if wrapper.exists():
            wrapper.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description="Render CAD previews. A failed render does not replace an existing PNG.")
    parser.add_argument("--root")
    parser.add_argument("--openscad")
    parser.add_argument("--write", action="store_true", help="Replace the preview path in model.json after a successful render.")
    parser.add_argument("--check", action="store_true", help="Render to reports/previews and require the committed PNG to be the expected size.")
    parser.add_argument("--summary")
    args = parser.parse_args()
    if args.write == args.check:
        parser.error("Choose exactly one of --write or --check")
    root = repo_root_from(args.root)
    binary = find_openscad(args.openscad)
    if not binary:
        print(
            "OpenSCAD is not installed or not executable. No preview was generated, and existing PNG files were left untouched.",
            file=sys.stderr,
        )
        return 2
    install_colorscheme(root)
    lines = ["# Preview render", ""]
    failed = False
    for design in discover_designs(root):
        for part in parts_of(design):
            committed = design_path(design, part["preview"])
            if args.write:
                output = committed
                temporary = output.with_name(f".{output.name}.partial.png")
                ok, detail = render_part(design, part, binary, temporary, root / "reports" / "openscad" / f"{design.id}-{part['id']}-preview.log")
                if ok:
                    temporary.replace(output)
                elif temporary.exists():
                    temporary.unlink()
            else:
                output = root / "reports" / "previews" / design.id / Path(part["preview"]).name
                ok, detail = render_part(design, part, binary, output, root / "reports" / "openscad" / f"{design.id}-{part['id']}-preview.log")
                if ok:
                    committed_ok, committed_detail = image_is_usable(committed) if committed.is_file() else (False, f"Missing {part['preview']}")
                    if not committed_ok:
                        ok = False
                        detail = f"Fresh render succeeded, but the committed preview is not current: {committed_detail}"
            lines.append(f"- {design.id} / {part['id']}: {'passed' if ok else 'failed'} — {detail}")
            failed = failed or not ok
    lines.append("")
    lines.append("Previews are OpenSCAD renders of the CAD source. A failed render does not keep a stale image as the new result.")
    append_summary(args.summary, "\n".join(lines))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
