#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Check design documentation, or refresh only the generated model index."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    INDEX_BEGIN,
    INDEX_END,
    SOURCE_URL,
    MIT_SPDX_LINE,
    SPDX_LINE,
    STATUS_LABELS,
    append_summary,
    design_path,
    discover_designs,
    parts_of,
    render_model_index,
    repo_root_from,
)

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
MARKDOWN_FILES = ("README.md", "CHANGELOG.md", "VALIDATION.md")


def add(problems: list[str], message: str) -> None:
    problems.append(message)


def number_text(value: float) -> str:
    if float(value).is_integer():
        return str(int(value))
    return f"{value:g}"


def extract_index(text: str) -> str | None:
    pattern = re.compile(re.escape(INDEX_BEGIN) + r"\n(.*?)" + re.escape(INDEX_END), re.DOTALL)
    match = pattern.search(text)
    return match.group(1) if match else None


def replace_index(text: str, body: str) -> str:
    pattern = re.compile(re.escape(INDEX_BEGIN) + r"\n.*?" + re.escape(INDEX_END), re.DOTALL)
    replacement = f"{INDEX_BEGIN}\n{body.rstrip()}\n{INDEX_END}"
    updated, count = pattern.subn(replacement, text, count=1)
    if count != 1:
        raise SystemExit("README.md is missing the generated model index markers.")
    return updated


def check_links(path: Path, root: Path, problems: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for target in LINK_RE.findall(text):
        target = target.strip()
        if target.startswith("<") and ">" in target:
            target = target[1:].split(">", 1)[0]
        else:
            target = target.split()[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        file_part = target.split("#", 1)[0]
        if not file_part:
            continue
        resolved = (path.parent / file_part).resolve()
        try:
            resolved.relative_to(root.resolve())
        except ValueError:
            add(problems, f"{path.relative_to(root)} links outside the repository: {target}")
            continue
        if not resolved.is_file():
            add(problems, f"{path.relative_to(root)} has a broken link: {target}")


def check_tooling_licences(root: Path, problems: list[str]) -> None:
    mit_path = root / "LICENSES" / "MIT.txt"
    if not mit_path.is_file():
        add(problems, "LICENSES/MIT.txt is missing")
    else:
        mit_text = mit_path.read_text(encoding="utf-8")
        if "Permission is hereby granted, free of charge" not in mit_text:
            add(problems, "LICENSES/MIT.txt does not contain the MIT permission grant")
    cern_copy = root / "LICENSES" / "CERN-OHL-S-2.0.txt"
    license_path = root / "LICENSE"
    if not cern_copy.is_file():
        add(problems, "LICENSES/CERN-OHL-S-2.0.txt is missing")
    elif license_path.is_file() and cern_copy.read_text(encoding="utf-8") != license_path.read_text(encoding="utf-8"):
        add(problems, "LICENSES/CERN-OHL-S-2.0.txt does not match LICENSE")

    tooling_files = sorted(
        list(root.glob("scripts/*.py"))
        + list(root.glob("scripts/*.sh"))
        + list((root / ".github" / "workflows").glob("*.yml"))
    )
    for path in tooling_files:
        file_text = path.read_text(encoding="utf-8")
        relative = path.relative_to(root)
        if MIT_SPDX_LINE not in file_text:
            add(problems, f"{relative} is missing {MIT_SPDX_LINE}")
        if "SPDX-FileCopyrightText:" not in file_text:
            add(problems, f"{relative} is missing SPDX-FileCopyrightText")

    reuse_path = root / "REUSE.toml"
    schema_files = sorted((root / "schema").glob("*.json"))
    if schema_files:
        if not reuse_path.is_file():
            add(problems, "REUSE.toml is missing; JSON schemas cannot carry comment headers")
        else:
            reuse_text = reuse_path.read_text(encoding="utf-8")
            if "SPDX-License-Identifier" not in reuse_text or "MIT" not in reuse_text:
                add(problems, "REUSE.toml does not declare the MIT licence")
            for schema in schema_files:
                relative = schema.relative_to(root).as_posix()
                if relative not in reuse_text:
                    add(problems, f"REUSE.toml does not annotate {relative}")


def check_cad_text(path: Path, root: Path, problems: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    relative = path.relative_to(root)
    if SPDX_LINE not in text:
        add(problems, f"{relative} is missing {SPDX_LINE}")
    if SOURCE_URL not in text:
        add(problems, f"{relative} is missing the source location {SOURCE_URL}")
    if re.search(r"\bshow_logo\b", text):
        add(problems, f"{relative} defines show_logo. Published models include the AEGIS logo and do not offer a logo-free build.")


def check_design(design, root: Path, problems: list[str]) -> None:
    data = design.data
    relative_dir = design.directory.relative_to(root)
    for name in ("README.md", "CHANGELOG.md", "VALIDATION.md", "model.json"):
        if not (design.directory / name).is_file():
            add(problems, f"{relative_dir} is missing {name}")
    revision_token = f"V{data['revision']}"
    version_token = f"v{data['version']}"
    readme = design.directory / "README.md"
    changelog = design.directory / "CHANGELOG.md"
    validation = design.directory / "VALIDATION.md"
    if readme.is_file() and changelog.is_file() and validation.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        if version_token not in readme_text or revision_token not in readme_text:
            add(problems, f"{relative_dir}/README.md does not state {revision_token} and {version_token}")
        if STATUS_LABELS[data["status"]] not in readme_text:
            add(problems, f"{relative_dir}/README.md does not state the status {STATUS_LABELS[data['status']]}")
        if "CERN-OHL-S-2.0" not in readme_text:
            add(problems, f"{relative_dir}/README.md does not name the hardware licence")
        dims = data.get("expected_dimensions_mm")
        if dims:
            pattern = rf"{number_text(dims['x'])}\s*[×x]\s*{number_text(dims['y'])}\s*[×x]\s*{number_text(dims['z'])}"
            if not re.search(pattern, readme_text):
                add(problems, f"{relative_dir}/README.md does not document the expected overall dimensions")
        if version_token not in changelog.read_text(encoding="utf-8") or revision_token not in changelog.read_text(encoding="utf-8"):
            add(problems, f"{relative_dir}/CHANGELOG.md does not state {revision_token} and {version_token}")
        if revision_token not in validation.read_text(encoding="utf-8"):
            add(problems, f"{relative_dir}/VALIDATION.md does not state {revision_token}")
        for markdown in MARKDOWN_FILES:
            check_links(design.directory / markdown, root, problems)
    if data["status"] in {"physically-tested", "stable"}:
        flags = data.get("validation", {})
        if not flags.get("physical_fitment_verified"):
            add(problems, f"{design.id} is {data['status']} but physical_fitment_verified is not true")
    for part in parts_of(design):
        for key in ("cad", "stl", "preview"):
            path = design_path(design, part[key])
            if not path.is_file():
                add(problems, f"{design.id} {key} is missing: {part[key]}")
            elif revision_token not in path.name:
                add(problems, f"{design.id} {key} filename does not contain {revision_token}: {path.name}")
        for dependency in part.get("dependencies", []):
            if not design_path(design, dependency).is_file():
                add(problems, f"{design.id} dependency is missing: {dependency}")
        cad = design_path(design, part["cad"])
        if cad.is_file():
            check_cad_text(cad, root, problems)


def check_repository(root: Path, problems: list[str]) -> None:
    license_path = root / "LICENSE"
    if not license_path.is_file():
        add(problems, "LICENSE is missing")
    else:
        license_text = license_path.read_text(encoding="utf-8")
        if not license_text.startswith("CERN Open Hardware Licence Version 2 - Strongly Reciprocal"):
            add(problems, "LICENSE does not start with the CERN-OHL-S-2.0 title")
        if len(license_text) < 12000:
            add(problems, "LICENSE is shorter than the full CERN-OHL-S-2.0 text")
    check_tooling_licences(root, problems)
    notice_path = root / "NOTICE.md"
    if not notice_path.is_file():
        add(problems, "NOTICE.md is missing")
    else:
        notice = notice_path.read_text(encoding="utf-8")
        for required in (SPDX_LINE, MIT_SPDX_LINE, "CERN-OHL-S-2.0", SOURCE_URL, "not licensed under"):
            if required not in notice:
                add(problems, f"NOTICE.md is missing {required}")
        check_links(notice_path, root, problems)
    security_path = root / "SECURITY.md"
    if not security_path.is_file():
        add(problems, "SECURITY.md is missing")
    else:
        security = security_path.read_text(encoding="utf-8")
        for required in ("security/advisories/new", "alarm credentials", "not physical validation"):
            if required not in security:
                add(problems, f"SECURITY.md is missing {required}")
        check_links(security_path, root, problems)
    for name in ("CONTRIBUTING.md", "docs/AUTOMATION.md", "docs/DESIGN_STANDARD.md", "docs/VALIDATION_STANDARD.md"):
        path = root / name
        if path.is_file():
            check_links(path, root, problems)
        else:
            add(problems, f"Missing {name}")
    readme = root / "README.md"
    if not readme.is_file():
        add(problems, "README.md is missing")
        return
    check_links(readme, root, problems)
    designs = discover_designs(root)
    expected = render_model_index(designs, root)
    actual = extract_index(readme.read_text(encoding="utf-8"))
    if actual is None:
        add(problems, "README.md is missing the generated model index markers")
    elif actual.strip() != expected.strip():
        add(problems, "README.md model index does not match model.json. Run scripts/check_documentation.py --update")
    for design in designs:
        link = (design.directory / "README.md").relative_to(root).as_posix()
        if actual is not None and link not in actual:
            add(problems, f"Root model index does not link to {link}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check documentation, or update only the generated model index.")
    parser.add_argument("--root")
    parser.add_argument("--update", action="store_true", help="Replace the generated model index and then check.")
    parser.add_argument("--summary")
    args = parser.parse_args()
    root = repo_root_from(args.root)
    if args.update:
        readme = root / "README.md"
        designs = discover_designs(root)
        readme.write_text(replace_index(readme.read_text(encoding="utf-8"), render_model_index(designs, root)), encoding="utf-8")
    problems: list[str] = []
    for design in discover_designs(root):
        check_design(design, root, problems)
    check_repository(root, problems)
    lines = ["# Documentation check", ""]
    if problems:
        lines.extend(f"- {problem}" for problem in problems)
    else:
        lines.append("All checked documentation matches the current model metadata.")
    lines.append("")
    append_summary(args.summary, "\n".join(lines))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
