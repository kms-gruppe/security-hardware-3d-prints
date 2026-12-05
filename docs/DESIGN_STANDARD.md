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
| `model.json` | Identity, revision, version, status, paths and expected dimensions |
| `cad/` | OpenSCAD source and files it imports |
| `stl/` | Mesh exported from that source |
| `images/` | Preview rendered from that source |
| `README.md` | Dimensions, print notes and limits |
| `CHANGELOG.md` | What changed in the current revision |
| `VALIDATION.md` | Measured checks and physical tests still open |

The root [`README.md`](../README.md) model index is generated between `<!-- BEGIN GENERATED MODEL INDEX -->` and `<!-- END GENERATED MODEL INDEX -->`. Update it with `python3 scripts/check_documentation.py --update`. Text outside those markers is left as written.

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
