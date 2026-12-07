# Design standard

This repository publishes editable CAD, printable meshes and the documents needed to understand them. Dimensions are millimetres unless a file says otherwise.

These rules apply to every contributor and every automated agent. They do not depend on a particular development tool or workstation.

## Source of truth

The OpenSCAD file is the source of truth. Change geometry there, then rebuild the STL and the preview. Do not edit an STL on its own.

Each design has one `model.json` next to its README. Workflows discover designs from those files, including future manufacturers. A design may be one printable part or a `parts` array of separate printable parts. Paths inside `model.json` are relative to the design directory.

The schema is [`schema/model.schema.json`](../schema/model.schema.json).

## One current revision

Only the current revision of a design stays in the tree. A new revision uses new file names that contain that revision, for example `V8`, and the previous CAD, STL and preview are removed. The README, changelog and validation record point only at the files that remain.

## Files

| File | Role |
| --- | --- |
| `model.json` | Identity, revision, version, status, paths, expected dimensions, bill of materials and print information |
| `cad/` | OpenSCAD source and files it imports |
| `stl/` | Mesh exported from that source |
| `images/` | Preview rendered from that source |
| `README.md` | Dimensions, print notes, the generated bill of materials, the generated print information and limits |
| `CHANGELOG.md` | What changed in the current revision |
| `VALIDATION.md` | Measured checks and physical tests still open |

The root [`README.md`](../README.md) model index is generated between `<!-- BEGIN GENERATED MODEL INDEX -->` and `<!-- END GENERATED MODEL INDEX -->`. Update it with `python3 scripts/check_documentation.py --update`. Text outside those markers is left as written.

## Print information

**Print information is mandatory for every design, existing and future.** It lives in the `print` block of `model.json`. The schema requires it, the documentation check fails without it, and a pull request that adds or changes a design is incomplete without it.

| Field | Meaning |
| --- | --- |
| `recommended_material` | Material for the estimate, `PLA` or `PETG`. Needs `slicer/materials/<material>.ini` and a density in [`VALIDATION_STANDARD.md`](VALIDATION_STANDARD.md) |
| `filament_diameter_mm`, `nozzle_diameter_mm` | Default 1.75 mm and 0.4 mm unless the design documentation says otherwise |
| `layer_height_mm`, `wall_count`, `infill_percent` | Recommended starting settings from the design documentation |
| `settings_note` | Where the settings come from. When the documentation gives a range, name the range and the value the estimate uses |
| `cost_reference_eur_per_kg` | Reference filament price, fixed at EUR 20/kg |
| `parts[].orientation` | Print orientation from the design documentation, or `unknown` |
| `parts[].slicer_rotation_deg` | Slicer-side rotation (x, y, z in degrees, at most one axis non-zero) that brings the STL into the documented orientation for the estimate. All zero when the STL is already in that orientation. It never modifies the STL |
| `parts[].supports` | `none`, `required` or `unknown`, with `supports_note` quoting the documentation |
| `parts[].brim` | `enabled` and `width_mm` used for the estimate. Enabled only where the design documentation requires or recommends a brim; a documented recommendation without a width needs a project reference width |
| `parts[].theoretical_solid_mass` | Mesh volume × material density at 100% infill |
| `parts[].slicer_estimate` | Filament (g, m, cm³), print time and estimated material cost, with slicer version, profile name, profile version and the hashes they were computed from |
| `parts[].measured` | Filament mass and print time of a real print. `null` until someone measures them |
| `totals` | Sums over all parts, with `basis`. For a multi-part design the totals are the sum of separately sliced parts (one slicer job per part), not a combined print plate, and every document that shows them says so. A single-part design has one entry in `parts`, with the design id as its part id |

Three kinds of values are kept apart, and are never presented as each other:

1. **Theoretical solid mass** is a geometric figure. It is not the filament a slicer uses at partial infill.
2. **Slicer estimates** are computed by `scripts/slice_models.py` with the pinned PrusaSlicer and the versioned reference profile in [`slicer/reference-profile.ini`](../slicer/reference-profile.ini). They are estimates, not measurements. The material cost is the slicer filament mass × EUR 20/kg, labelled as an estimate.
3. **Measured values** come from a real print, with the printer named. They stay `null` (shown as "not measured") until someone weighs and times a printed part. Automation never fills them in.

Supports, brim and orientation come from the design documentation. Check that the STL is oriented as documented (the build-plate face is flat at Z=0, or the documented cross-section lies in the layer plane); `slice_models.py` additionally fails when the sliced height does not match the STL height in that orientation. If the documentation does not state them, use `unknown`, or derive them only from an orientation that is already documented. Do not invent print times or filament use: if the pinned slicer cannot run, leave the design without estimates and report it, and the documentation check fails.

Print estimates must be recomputed whenever an STL, the reference profile, a material file, the slicer pin or a print setting in `model.json` changes. Each estimate stores the STL SHA-256, the profile version and an input hash; the documentation check fails when any of them no longer match. The generated "Print information" section of each design README and the columns in the root model index are rendered from `model.json` by `python3 scripts/check_documentation.py --update`.

## Bill of materials

**A bill of materials (BOM) is mandatory for every current design, existing and future.** It lives in the `bom` block of `model.json`. The schema requires it for every design whose status is not `superseded`, the documentation check fails without it, and a pull request that adds or revises a design is incomplete without it. Superseded designs are exempt; they keep their files as they were and may carry a historical BOM, but do not have to.

| Field | Meaning |
| --- | --- |
| `printed_parts` | Every printable part of the design (`part` = part id, or the design id for a single-part design) with its quantity. The documentation check requires exactly the parts of the model |
| `required` | Components needed for the documented assembly |
| `optional` | Components needed only for an optional or site-dependent configuration, with `condition` saying when |
| `operating_accessories` | Operating accessories listed separately from the mechanical assembly: power supplies, connection cables, memory cards and similar. Empty when the design documentation names none. They are not required to print or assemble the parts. Unspecified values are marked `unconfirmed` |
| `model_dependencies` | Other designs in this repository that the assembly needs (`required`) or can use (`optional`), by design `model_id`, with the number of complete sets. `excluded_items` names items of the referenced design's BOM that this BOM replaces, so nothing is counted twice. The documentation check fails when the referenced design does not exist, is superseded, or lacks an excluded item |
| `notes` | Short notes that apply to the whole BOM |

Each item in `required`, `optional` and `operating_accessories` has a stable `id` (unique within the design, across all three lists), a `name`, a `type`, a `quantity` and a `specification`, and may have `purpose`, `condition` and `source` (the README section or CAD file the item comes from). The mechanical lists (`required` and `optional`) must not use type `accessory`; that type is only for `operating_accessories`.

| `type` | Use |
| --- | --- |
| `fastener` | Screws, nuts, washers |
| `hardware` | Other purchased mechanical parts, for example spacers, feet or a cable saddle |
| `installation-material` | Rails, anchors, adhesive, an existing box at the installation site |
| `host-device` | The original equipment the design houses or mounts, kept apart from mounting hardware |
| `accessory` | Operating accessories only, and only in `operating_accessories` (power supplies, connection cables, memory cards and similar). Do not put these in `required` or `optional` |

Rules:

- Take every value from the design documentation and the CAD source. Do not invent part numbers, prices, screw lengths or dimensions. A pilot diameter is not a screw thread diameter.
- When a specification, length, diameter, head, quantity, dimension, position or compatibility is not established, list it in `unconfirmed` and explain it in `unconfirmed_note`. The schema requires the note. The README shows these items as **Unconfirmed**.
- `quantity` is a positive integer, or `as-required` when it depends on the site. `as-required` must be flagged as an unconfirmed quantity.
- A BOM is a list of nominal selections. Stated sizes and fastener choices, including later design recommendations, are not physically validated unless a person has recorded that result in `VALIDATION.md`. The generated README says so. A BOM is never evidence that parts fit, hold or are safe, and it does not change the status.
- Keep mechanical components and operating accessories apart. Do not list a power supply, data cable or storage device in `required` or `optional`.
- Do not count hardware of a referenced design twice: list it only in that design's BOM, and name any items this BOM replaces in `excluded_items`. The documentation check fails when this design also lists an item id that already belongs to the referenced design and is not excluded.

The "Bill of materials (BOM)" section of each design README is generated between `<!-- BEGIN GENERATED BOM -->` and `<!-- END GENERATED BOM -->` by `python3 scripts/check_documentation.py --update`. Edit `model.json`, not the generated section. A referenced design's README lists the designs that use it.

## Design handover

A final design handed over for integration (CAD and approved STL) is complete only when it contains, in addition to the files listed above:

1. The approved STL with its SHA-256, and the OpenSCAD source that reproduces it.
2. The print information described above.
3. The bill of materials described above: printed parts, required and optional mechanical components, operating accessories (or an explicit empty list), dependencies on other designs in this repository, and every unknown screw length or unconfirmed dimension flagged as unconfirmed.

The maintainer checks every BOM item against the CAD source and the design README before integration. Items that conflict with the source or cannot be verified are recorded as unconfirmed, not asserted.

## Coordinates

Document the origin and the axis directions in the CAD file. For the JA-112R adapter, the origin is the centre of the bottom edge of the wall cover, Y points up the wall, and Z points out of the wall.

## Licence notices

Hardware design files use CERN-OHL-S-2.0. Each original OpenSCAD file carries:

<!-- REUSE-IgnoreStart -->
```scad
// SPDX-License-Identifier: CERN-OHL-S-2.0
// Source Location: https://github.com/kms-gruppe/security-hardware-3d-prints
```
<!-- REUSE-IgnoreEnd -->

The hardware licence text in [`LICENSE`](../LICENSE) stays complete and is also kept at [`LICENSES/CERN-OHL-S-2.0.txt`](../LICENSES/CERN-OHL-S-2.0.txt). Notices live in [`NOTICE.md`](../NOTICE.md).

Python scripts, shell scripts and GitHub workflows use the MIT Licence and carry:

<!-- REUSE-IgnoreStart -->
```
# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
# SPDX-License-Identifier: MIT
```
<!-- REUSE-IgnoreEnd -->

JSON schemas and other comment-less tooling JSON files are annotated in [`REUSE.toml`](../REUSE.toml). The MIT text is in [`LICENSES/MIT.txt`](../LICENSES/MIT.txt).

## Branding

Published CAD and STL files include the AEGIS Protect logo. This project does not offer a logo-free build, a logo-free release artefact, or a parameter whose only purpose is to turn the logo off.

The logo must not affect fit, strength or printability. It must not be used as a fastener, guide or structural wall.

Neither CERN-OHL-S-2.0 nor the MIT Licence grants rights in the AEGIS Protect name, logo or other marks, and they do not grant rights in third-party marks. Manufacturer names identify compatibility only. The hardware licence's right to study, modify and share the hardware design remains unchanged.

## Status

Validation states are defined in [`VALIDATION_STANDARD.md`](VALIDATION_STANDARD.md). Automation may not mark a design physically tested or stable.

## Intrusion-alarm hardware

An accessory for an intrusion system is not acceptable for operational use until the relevant items below have been checked on the real device and recorded. A passing mesh check does not answer them.

- Mechanical retention, using the original fasteners where the design says so
- Removal tamper and housing tamper
- Service access
- Cable routing, bend radius and strain relief
- Material behaviour for the chosen polymer
- Effect on radio or bus operation
- The manufacturer's installation requirements

Meeting those checks still does not make the part a certified or manufacturer-approved product.

## Confidential information

Do not commit credentials, serial numbers, site addresses, customer data, alarm layouts or identifiable installation photographs. Remove image metadata before adding a photograph.
