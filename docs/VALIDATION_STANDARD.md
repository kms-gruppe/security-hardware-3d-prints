# Validation standard

Digital checks and physical checks are different. A workflow may record the first. It must not award the second.

These rules apply to every contributor and every automated agent. They do not depend on a particular development tool or workstation.

## Status

| Status | Meaning |
| --- | --- |
| Experimental | A design exists. Practical testing is still open. |
| Digitally validated | The CAD source builds and the mesh passes the checks in this document. Physical use is still unproven. |
| Physically tested | A printed prototype was checked for fit and mounting, and that result is written down. |
| Stable | Every validation criterion required for the stated use has been met and recorded. |
| Superseded | The design has been replaced by another design and is no longer part of the current portfolio. Its files, Git history and published releases are kept. This is a lifecycle marker, not a validation result. |

Continuous integration must not change `status` to `physically-tested` or `stable`. A person does that in `model.json` only after the evidence is in `VALIDATION.md`. A stable design is not a certified product and is not approved by the device manufacturer.

`physical_fitment_verified` and `tamper_protection_verified` stay false until a person has recorded those results. They are not inferred from a mesh.

## Digital checks

`scripts/validate_models.py` loads the STL without repairing it, then:

1. Welds vertices that match to 8 decimal digits (1e-8 mm). Binary and ASCII STL files do not share vertices, so a connectivity check on the raw vertex list is not meaningful.
2. Excludes faces whose area is at or below 1e-8 mm² and reports how many were excluded. Faces below 1e-4 mm² that remain are counted as slivers and do not, by themselves, fail the model.
3. Checks finite coordinates, watertightness, winding, connected bodies, bounding extents against `expected_dimensions_mm`, surface area, volume, and vertex and face counts.
4. Asks manifold3d to construct the welded mesh. `NoError` means that library accepted it as a manifold, which rejects self-intersections it can recognise. This is not a second, exact triangle-by-triangle intersection proof.
5. Reports the Euler characteristic when the mesh is watertight. Through-holes lower it. The value is informational.

Local wall thickness is **not checked**. The bounding box is not a wall thickness. The report says so explicitly.

The default dimension tolerance is 0.05 mm when `model.json` does not set `dimension_tolerance_mm`.

## Geometry comparison

`scripts/build_models.py --check` rebuilds each STL and compares it with the committed file. Equal file hashes are not required. The same solid can be stored as different triangles and different bytes.

| Property | Tolerance |
| --- | --- |
| Bounding box, each corner | 0.05 mm |
| Volume | 50 mm³ or 0.2% of the larger volume, whichever is greater |
| Surface area | 0.5% relative |
| Centre of mass | 0.20 mm |
| Sampled surface deviation | 0.15 mm maximum, 4000 samples each way, seed 0 |

The surface figure is the larger of the two sampled point-to-surface maxima. It is not an exact Hausdorff distance. If that measurement cannot be computed, the comparison fails rather than passing as unchecked.

## Theoretical mass

When the mesh is watertight, the report multiplies its volume by these solid densities:

| Material | Density |
| --- | --- |
| PLA | 1.24 g/cm³ |
| PETG | 1.27 g/cm³ |

The result is the theoretical mass of a completely solid part. It is not the filament length or mass a slicer will use at partial infill, and it is not a measured weight.

## Print estimates

`scripts/slice_models.py` slices each committed STL as it is (no repair, no re-orientation, one part per job) with PrusaSlicer 2.8.1, the reference profile `slicer/reference-profile.ini` and the material file for the recommended material, plus the design's layer height, wall count, infill, supports, nozzle and filament diameter. It reads filament length, volume, mass and the normal-mode print time from the G-code summary. The job includes one skirt loop. A brim is included only where `model.json` enables it for that part (width in `brim.width_mm`). An optional slicer-side rotation (`slicer_rotation_deg`) brings the STL into the documented orientation; the STL itself is never changed, and the script fails when the sliced height does not match the STL height in that orientation (within one layer). Each part is a separate slicer job, so the totals of a multi-part design are the sum of separately sliced parts, not a combined plate. Material cost is the slicer mass × EUR 20/kg.

These figures are estimates for a generic printer described by the profile. Real printers, firmware, filament and slicer settings give different results. They are not measured values and do not count as physical evidence.

`--check` recomputes the estimates and requires an exact match with `model.json`, and with the pinned build the slicer output is deterministic. The documentation check also compares the stored STL SHA-256, profile name, profile version, profile file digest, slicer version and input hash (which covers the STL, profile, slicer pin, print settings, brim and rotation) with the current files, without running the slicer.

Measured print values (`measured` in `model.json`) are recorded by a person after a real print, with the printer named. They are never computed.

## Bill of materials

The documentation check (`scripts/check_documentation.py`, the required `Documentation` check) verifies, for every design that is not superseded:

1. `model.json` has a `bom` block that matches the schema, including `operating_accessories` (the list may be empty).
2. `printed_parts` names exactly the printable parts of the design.
3. Item ids are unique across required, optional and operating accessories, and every unconfirmed item carries a note.
4. Type `accessory` appears only in `operating_accessories`, and every operating accessory has that type.
5. Every `model_dependencies` entry references an existing, current design in this repository, not the design itself; every `excluded_items` entry exists in the referenced design's BOM; and this design does not also list a non-excluded item of the referenced design (no double counting).
6. The generated "Bill of materials (BOM)" section of the README matches `model.json`, including the separate operating-accessories subsection.

These are consistency checks of the documentation. They do not show that a listed screw fits, holds or is the right length. A BOM item stays nominal until a person has assembled the design with that part and recorded the result in `VALIDATION.md`. Physical assembly of the BOM is part of the physical test, never of the digital checks.

## What a passing check does not show

A passing digital check does not show strength, screw fit, tamper behaviour, radio performance, fire performance or compliance with an installation standard. For intrusion-alarm accessories, the open questions include mechanical retention, removal tamper, housing tamper, service access, cable routing, material suitability, radio or bus impact, and the manufacturer's own requirements.

Record physical results in the design's `VALIDATION.md`. Leave the status at Experimental until those results exist.
