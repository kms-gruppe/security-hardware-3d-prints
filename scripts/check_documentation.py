#!/usr/bin/env python3

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

"""Check design documentation, or refresh only the generated model index."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    BOM_BEGIN,
    BOM_END,
    check_bom,
    render_bom,
    INDEX_BEGIN,
    INDEX_END,
    MATERIAL_DENSITY_G_PER_CM3,
    NOT_MEASURED,
    PRINT_BEGIN,
    PRINT_END,
    PRUSASLICER_VERSION,
    estimate_inputs_sha256,
    file_sha256,
    format_duration,
    load_mesh,
    material_cost_eur,
    material_profile_path,
    print_totals,
    profile_header,
    profile_sha256,
    slicer_overrides,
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


def extract_block(text: str, begin: str, end: str) -> str | None:
    pattern = re.compile(re.escape(begin) + r"\n(.*?)" + re.escape(end), re.DOTALL)
    match = pattern.search(text)
    return match.group(1) if match else None


def replace_block(text: str, body: str, begin: str, end: str, where: str) -> str:
    pattern = re.compile(re.escape(begin) + r"\n.*?" + re.escape(end), re.DOTALL)
    replacement = f"{begin}\n{body.rstrip()}\n{end}"
    updated, count = pattern.subn(lambda _match: replacement, text, count=1)
    if count != 1:
        raise SystemExit(f"{where} is missing the markers {begin} / {end}.")
    return updated


def extract_index(text: str) -> str | None:
    return extract_block(text, INDEX_BEGIN, INDEX_END)


def replace_index(text: str, body: str) -> str:
    return replace_block(text, body, INDEX_BEGIN, INDEX_END, "README.md")


def measured_text(value, unit: str) -> str:
    if value is None:
        return NOT_MEASURED
    return format_duration(value) if unit == "s" else f"{value:.2f} {unit}"


def render_print_info(design, root: Path) -> str:
    """Generated print section of a design README. The values come only from model.json."""
    info = design.data["print"]
    parts = info["parts"]
    multi = len(parts) > 1
    material = info["recommended_material"]
    up = os.path.relpath(root, design.directory).replace(os.sep, "/")
    lines = [
        "## Print information",
        "",
        "Print information is mandatory for every design. The settings below are the reference values for the estimate; they are not validated by a physical print.",
        "",
        "| Setting | Value |",
        "| --- | --- |",
        f"| Recommended material | {material}{(' – ' + info['material_note']) if info.get('material_note') else ''} |",
        f"| Filament diameter | {number_text(info['filament_diameter_mm'])} mm |",
        f"| Nozzle diameter | {number_text(info['nozzle_diameter_mm'])} mm |",
        f"| Layer height | {number_text(info['layer_height_mm'])} mm |",
        f"| Wall count | {info['wall_count']} |",
        f"| Infill | {number_text(info['infill_percent'])}% |",
        "",
    ]
    if info.get("settings_note"):
        lines += [info["settings_note"], ""]
    lines += ["| Part | Print orientation | Slicer rotation | Supports | Brim |", "| --- | --- | --- | --- | --- |"]
    for part in parts:
        supports = part["supports"] + (f". {part['supports_note']}" if part.get("supports_note") else "")
        rotation = part["slicer_rotation_deg"]
        rotation_text = "none (STL as committed)" if not any(rotation.values()) else ", ".join(f"{axis.upper()} {number_text(value)}°" for axis, value in rotation.items() if value)
        brim = part["brim"]
        brim_text = f"{number_text(brim['width_mm'])} mm" if brim["enabled"] else "none"
        if part.get("brim_note"):
            brim_text += f". {part['brim_note']}"
        lines.append(f"| {part['id']} | {part['orientation']} | {rotation_text} | {supports} | {brim_text} |")
    lines += [
        "",
        "| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for part in parts:
        est = part["slicer_estimate"]
        lines.append(
            f"| {part['id']} | {part['theoretical_solid_mass']['grams']:.2f} g | {est['filament_g']:.2f} g / {est['filament_m']:.2f} m "
            f"| {est['print_time']} | EUR {est['material_cost_eur']:.2f} | {measured_text(part['measured']['filament_g'], 'g')} "
            f"| {measured_text(part['measured']['print_time_s'], 's')} |"
        )
    if multi:
        total = info["totals"]
        est = total["slicer_estimate"]
        lines.append(
            f"| **Total** | {total['theoretical_solid_mass_g']:.2f} g | {est['filament_g']:.2f} g / {est['filament_m']:.2f} m "
            f"| {est['print_time']} | EUR {est['material_cost_eur']:.2f} | {measured_text(total['measured']['filament_g'], 'g')} "
            f"| {measured_text(total['measured']['print_time_s'], 's')} |"
        )
        lines += ["", f"The **Total** row is the sum of {len(parts)} separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together."]
    first = parts[0]["slicer_estimate"]
    heights = "; ".join("{}: {:g} mm".format(part["id"], part["slicer_estimate"]["sliced_height_mm"]) for part in parts)
    lines += [
        "",
        f"- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation ({heights}). The STL files are never rotated or modified.",
        f"- **Slicer estimate:** PrusaSlicer {first['slicer_version']}, profile \"{first['profile_name']}\" v{first['profile_version']} "
        f"([`slicer/reference-profile.ini`]({up}/slicer/reference-profile.ini) with [`slicer/materials/{material}.ini`]({up}/slicer/materials/{material}.ini)) "
        "and the settings above. "
        + ("Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. " if multi else "The job includes one skirt loop. ")
        + "Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.",
        f"- **Estimated material cost:** slicer filament mass × EUR {number_text(info['cost_reference_eur_per_kg'])}/kg reference price. Not a quote.",
        f"- **Theoretical solid mass:** mesh volume × {material} density ({number_text(MATERIAL_DENSITY_G_PER_CM3[material])} g/cm³). It is neither a slicer estimate nor a measured weight.",
        f"- **Measured values:** \"{NOT_MEASURED}\" until a printed part has been weighed and timed and the result has been recorded in `model.json`.",
    ]
    return "\n".join(lines) + "\n"


def check_print_info(design, root: Path, problems: list[str]) -> None:
    info = design.data.get("print")
    if not info:
        add(problems, f"{design.id} has no print information in model.json")
        return
    expected_ids = [part["id"] for part in parts_of(design)]
    actual_ids = [part["id"] for part in info["parts"]]
    if actual_ids != expected_ids:
        add(problems, f"{design.id} print.parts ids {actual_ids} do not match the model parts {expected_ids}")
        return
    material = info["recommended_material"]
    if material not in MATERIAL_DENSITY_G_PER_CM3:
        add(problems, f"{design.id} recommended material {material} has no density in the validation standard")
        return
    if not material_profile_path(root, material).is_file():
        add(problems, f"{design.id} recommended material {material} has no slicer/materials/{material}.ini")
        return
    header = profile_header(root)
    digest = profile_sha256(root, material)
    stale = "Run python3 scripts/slice_models.py --write with the pinned PrusaSlicer."
    for model_part, part in zip(parts_of(design), info["parts"]):
        label = f"{design.id} / {part['id']}"
        est = part["slicer_estimate"]
        brim = part["brim"]
        if brim["enabled"] and brim["width_mm"] <= 0:
            add(problems, f"{label}: brim is enabled but its width is not above 0")
        if not brim["enabled"] and brim["width_mm"] != 0:
            add(problems, f"{label}: brim is disabled but its width is not 0")
        if sum(1 for value in part["slicer_rotation_deg"].values() if value) > 1:
            add(problems, f"{label}: slicer_rotation_deg may rotate about one axis only")
        if abs(est["sliced_height_mm"] - est["stl_height_mm"]) > info["layer_height_mm"]:
            add(problems, f"{label}: sliced height {est['sliced_height_mm']} mm does not match the STL height {est['stl_height_mm']} mm in the documented orientation")
        stl = design_path(design, model_part["stl"])
        if not stl.is_file():
            continue
        stl_digest = file_sha256(stl)
        if est["stl_sha256"] != stl_digest:
            add(problems, f"{label}: print estimate is stale, the STL SHA-256 changed. {stale}")
        if est["profile_version"] != header["profile_version"] or est["profile_name"] != header["profile_name"]:
            add(problems, f"{label}: print estimate uses profile {est['profile_name']} v{est['profile_version']}, current is v{header['profile_version']}. {stale}")
        if est["profile_sha256"] != digest:
            add(problems, f"{label}: print estimate is stale, the slicer profile files changed. {stale}")
        if est["slicer_version"] != PRUSASLICER_VERSION:
            add(problems, f"{label}: print estimate uses PrusaSlicer {est['slicer_version']}, the pin is {PRUSASLICER_VERSION}. {stale}")
        if est["material_profile"] != material:
            add(problems, f"{label}: print estimate uses material {est['material_profile']}, model.json recommends {material}. {stale}")
        expected_inputs = estimate_inputs_sha256(stl_digest, digest, PRUSASLICER_VERSION, slicer_overrides(info, part))
        if est["inputs_sha256"] != expected_inputs:
            add(problems, f"{label}: print estimate is stale, the STL, profile, slicer pin or print settings changed. {stale}")
        if est["material_cost_eur"] != material_cost_eur(est["filament_g"]):
            add(problems, f"{label}: material cost is not slicer grams × EUR 20/kg")
        if est["print_time"] != format_duration(est["print_time_s"]):
            add(problems, f"{label}: print_time text does not match print_time_s")
        mass = part["theoretical_solid_mass"]
        if mass["material"] != material or mass["density_g_per_cm3"] != MATERIAL_DENSITY_G_PER_CM3[material]:
            add(problems, f"{label}: theoretical solid mass does not use {material} at {MATERIAL_DENSITY_G_PER_CM3[material]} g/cm³")
        else:
            try:
                _, stats = load_mesh(stl)
                volume = stats["volume_mm3"]
                if volume is None or mass["grams"] != round(volume / 1000.0 * mass["density_g_per_cm3"], 2):
                    add(problems, f"{label}: theoretical solid mass does not match the STL volume")
            except Exception as exc:
                add(problems, f"{label}: theoretical solid mass could not be checked: {exc}")
    if info["totals"] != print_totals(info["parts"]):
        add(problems, f"{design.id}: print totals are not the sum of the parts")
    install = root / "scripts" / "install_prusaslicer.sh"
    if not install.is_file() or f'VERSION="{PRUSASLICER_VERSION}"' not in install.read_text(encoding="utf-8"):
        add(problems, f"scripts/install_prusaslicer.sh does not pin PrusaSlicer {PRUSASLICER_VERSION}")
    readme = design.directory / "README.md"
    if readme.is_file():
        block = extract_block(readme.read_text(encoding="utf-8"), PRINT_BEGIN, PRINT_END)
        relative = readme.relative_to(root)
        if block is None:
            add(problems, f"{relative} is missing the generated print information markers")
        elif block.strip() != render_print_info(design, root).strip():
            add(problems, f"{relative} print information does not match model.json. Run scripts/check_documentation.py --update")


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


def check_bom_section(design, designs, root: Path, problems: list[str]) -> None:
    problems.extend(check_bom(design, designs))
    if "bom" not in design.data:
        return
    readme = design.directory / "README.md"
    if not readme.is_file():
        return
    relative = readme.relative_to(root)
    actual = extract_block(readme.read_text(encoding="utf-8"), BOM_BEGIN, BOM_END)
    if actual is None:
        add(problems, f"{relative} is missing the generated bill of materials markers {BOM_BEGIN} / {BOM_END}")
    elif actual.strip() != render_bom(design, designs, root).strip():
        add(problems, f"{relative} bill of materials does not match model.json. Run scripts/check_documentation.py --update")


def check_design(design, root: Path, problems: list[str], designs=None) -> None:
    data = design.data
    check_bom_section(design, designs if designs is not None else discover_designs(root), root, problems)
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
        for part in parts_of(design):
            flags = part.get("validation", {})
            if not flags.get("physical_fitment_verified"):
                label = f"{design.id} part {part['id']}" if "parts" in data else design.id
                add(problems, f"{label} is {data['status']} but physical_fitment_verified is not true")
    check_print_info(design, root, problems)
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
    parser.add_argument("--update", action="store_true", help="Replace the generated model index, print sections and bill of materials sections, then check.")
    parser.add_argument("--summary")
    args = parser.parse_args()
    root = repo_root_from(args.root)
    if args.update:
        readme = root / "README.md"
        designs = discover_designs(root)
        readme.write_text(replace_index(readme.read_text(encoding="utf-8"), render_model_index(designs, root)), encoding="utf-8")
        for design in designs:
            design_readme = design.directory / "README.md"
            if design_readme.is_file() and "print" in design.data:
                text = design_readme.read_text(encoding="utf-8")
                design_readme.write_text(
                    replace_block(text, render_print_info(design, root), PRINT_BEGIN, PRINT_END, str(design_readme.relative_to(root))),
                    encoding="utf-8",
                )
            if design_readme.is_file() and "bom" in design.data:
                text = design_readme.read_text(encoding="utf-8")
                design_readme.write_text(
                    replace_block(text, render_bom(design, designs, root), BOM_BEGIN, BOM_END, str(design_readme.relative_to(root))),
                    encoding="utf-8",
                )
    problems: list[str] = []
    designs = discover_designs(root)
    for design in designs:
        check_design(design, root, problems, designs)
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
