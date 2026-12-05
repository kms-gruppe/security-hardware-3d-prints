#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Build a model-specific release archive. This does not publish the release."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from build_models import build_part, compare_part
from common import (
    STATUS_LABELS,
    design_path,
    discover_designs,
    find_openscad,
    is_prerelease,
    parts_of,
    repo_root_from,
    version_tag,
)
from generate_previews import install_colorscheme, render_part
from validate_models import validate_stl


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def changelog_excerpt(design) -> str:
    text = (design.directory / "CHANGELOG.md").read_text(encoding="utf-8")
    version = design.data["version"]
    lines = text.splitlines()
    start = next((index for index, line in enumerate(lines) if version in line and line.startswith("#")), None)
    if start is None:
        raise SystemExit(f"{design.id} changelog has no section containing {version}")
    level = len(lines[start]) - len(lines[start].lstrip("#"))
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("#"):
            heading = len(lines[index]) - len(lines[index].lstrip("#"))
            if heading <= level:
                end = index
                break
    return "\n".join(lines[start:end]).strip() + "\n"


def release_notes(design, excerpt: str, stl_hashes: dict[str, str]) -> str:
    data = design.data
    stl_lines = "".join(f"- `{name}`: `{digest}`\n" for name, digest in sorted(stl_hashes.items()))
    status = STATUS_LABELS[data["status"]]
    return f"""# {data['manufacturer']} {data['device']} — {data['name']} v{data['version']}

**Recorded status: {status}.** Creating this release does not change that status. A successful CAD build and digital geometry check are not physical validation, manufacturer approval or certification. This workflow never promotes a design to Physically tested or Stable.

The workflow creates a draft. The project owner publishes it manually. Versions containing alpha, beta or rc are also marked as pre-releases. A stable metadata status still does not make the part a certified security product.

## Design

- Design id: `{data['id']}`
- Revision: V{data['revision']}
- Version: `{data['version']}`
- Licence: CERN-OHL-S-2.0
- Units: millimetres

## Printable STL (SHA-256)

{stl_lines}
The AEGIS Protect name and logo are trademarks. CERN-OHL-S-2.0 does not grant trademark rights.

## Changelog

{excerpt}
## Package

The ZIP contains the CAD source and its dependencies, the STL exactly as committed to the repository (byte for byte, checksum above), the preview rendered for this release, the design README, changelog, validation record, licence and notices, and a SHA256SUMS.txt of those packaged files. The same printable STL is also attached to the GitHub Release as a separate file. For this release the CAD source was rebuilt with the pinned OpenSCAD and compared with the committed STL within the documented tolerances; the rebuilt file is a verification artefact and is not shipped.

Theoretical solid mass in the validation record is not sliced filament use.
"""


def copy_design_tree(design, root: Path, destination: Path) -> None:
    for name in ("README.md", "CHANGELOG.md", "VALIDATION.md", "model.json"):
        shutil.copy2(design.directory / name, destination / name)
    cad_dir = design.directory / "cad"
    if cad_dir.is_dir():
        shutil.copytree(cad_dir, destination / "cad")
    shutil.copy2(root / "LICENSE", destination / "LICENSE")
    shutil.copy2(root / "NOTICE.md", destination / "NOTICE.md")


def write_zip(source_dir: Path, zip_path: Path) -> None:
    files = sorted(path for path in source_dir.rglob("*") if path.is_file())
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        prefix = source_dir.name
        for path in files:
            info = zipfile.ZipInfo(f"{prefix}/{path.relative_to(source_dir).as_posix()}")
            info.date_time = (2020, 1, 1, 0, 0, 0)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())


def main() -> int:
    parser = argparse.ArgumentParser(description="Package one model release. Does not create a GitHub release.")
    parser.add_argument("--tag", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--root")
    parser.add_argument("--openscad")
    parser.add_argument("--dry-run", action="store_true", help="Match the tag and list files without building.")
    args = parser.parse_args()
    root = repo_root_from(args.root)
    matches = [design for design in discover_designs(root) if version_tag(design) == args.tag]
    if len(matches) != 1:
        found = ", ".join(version_tag(design) for design in discover_designs(root)) or "none"
        print(f"Tag {args.tag} must match exactly one design. Known tags: {found}", file=sys.stderr)
        return 1
    design = matches[0]
    if args.dry_run:
        print(f"Tag matches {design.id} {design.data['version']} ({STATUS_LABELS[design.data['status']]}).")
        print(f"Pre-release: {is_prerelease(design.data['version'])}")
        for part in parts_of(design):
            print(f"Part {part['id']}: {part['cad']}, {part['stl']}, {part['preview']}")
        print("Dry run only. No archive was created and no release was published.")
        return 0

    binary = find_openscad(args.openscad)
    if not binary:
        print("OpenSCAD is not installed or not executable. No release archive was created.", file=sys.stderr)
        return 2
    output = Path(args.output).resolve()
    if output == root:
        print("Refusing to use the repository root as the package output.", file=sys.stderr)
        return 1
    output.mkdir(parents=True, exist_ok=True)
    install_colorscheme(root)
    folder_name = args.tag
    zip_path = output / f"{folder_name}.zip"
    if zip_path.exists():
        print(f"{zip_path.name} already exists and will not be overwritten.", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory(prefix="sh3d-release-") as temporary:
        staging = Path(temporary) / folder_name
        staging.mkdir()
        copy_design_tree(design, root, staging)
        stl_hashes: dict[str, str] = {}
        rebuild_dir = Path(temporary) / "rebuild"
        rebuild_dir.mkdir()
        for part in parts_of(design):
            stl_output = staging / part["stl"]
            rebuilt_stl = rebuild_dir / f"{part['id']}.stl"
            preview_output = staging / part["preview"]
            log_dir = root / "reports" / "openscad"
            committed = design_path(design, part["stl"])
            # Verification only: the rebuilt STL is never shipped.
            built = build_part(design, part, binary, rebuilt_stl, log_dir / f"{design.id}-{part['id']}-release.log")
            if not built["passed"]:
                print("CAD build failed: " + "; ".join(built["errors"]), file=sys.stderr)
                return 1
            comparison = compare_part(committed, rebuilt_stl)
            if not comparison["passed"]:
                print(f"Rebuilt STL does not match the committed geometry for {part['id']}.", file=sys.stderr)
                return 1
            validation = validate_stl(committed, part)
            if not validation["passed"]:
                failed = [name for name, item in validation["checks"].items() if item["status"] == "fail"]
                print(f"Committed STL failed validation for {part['id']}: {', '.join(failed)}", file=sys.stderr)
                return 1
            stl_output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(committed, stl_output)
            committed_hash = file_sha256(committed)
            if file_sha256(stl_output) != committed_hash:
                print(f"Packaged STL differs from the committed file for {part['id']}.", file=sys.stderr)
                return 1
            stl_hashes[part["stl"]] = committed_hash
            preview_ok, preview_detail = render_part(
                design, part, binary, preview_output, log_dir / f"{design.id}-{part['id']}-release-preview.log"
            )
            if not preview_ok:
                print(f"Preview failed for {part['id']}: {preview_detail}", file=sys.stderr)
                return 1
        packaged = sorted(path for path in staging.rglob("*") if path.is_file())
        sums = "".join(f"{file_sha256(path)}  {path.relative_to(staging).as_posix()}\n" for path in packaged)
        (staging / "SHA256SUMS.txt").write_text(sums, encoding="utf-8")
        write_zip(staging, zip_path)

    notes = release_notes(design, changelog_excerpt(design), stl_hashes)
    notes_path = output / "RELEASE_NOTES.md"
    notes_path.write_text(notes, encoding="utf-8")
    asset_names = [zip_path.name]
    for relative, digest in stl_hashes.items():
        name = Path(relative).name
        dest = output / name
        if dest.exists():
            print(f"{dest.name} already exists and will not be overwritten.", file=sys.stderr)
            return 1
        if name in asset_names:
            print(f"Release asset name {name} is not unique.", file=sys.stderr)
            return 1
        shutil.copyfile(design_path(design, relative), dest)
        if file_sha256(dest) != digest:
            print(f"Release STL asset {name} differs from the committed file.", file=sys.stderr)
            return 1
        asset_names.append(name)
    meta = {
        "tag": args.tag,
        "id": design.id,
        "version": design.data["version"],
        "status": design.data["status"],
        "prerelease": is_prerelease(design.data["version"]),
        "zip": zip_path.name,
        "notes": notes_path.name,
        "assets": asset_names,
    }
    (output / "release-meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {zip_path}")
    print("No GitHub release was created.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
