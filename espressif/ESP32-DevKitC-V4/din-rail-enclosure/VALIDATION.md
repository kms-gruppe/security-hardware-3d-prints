# Validation – V1 / v0.1.0-alpha

Status: experimental. Local OpenSCAD 2021.01 CGAL export completed. Each STL is one watertight, consistently wound body; no zero-area triangles detected. These local results come from the handover; the pinned repository checks are listed below.

## Nominal geometry checks

- Lid/base CAD intersection has zero volume: contact faces only (OpenSCAD reports a non-manifold zero-volume intersection at the seating plane, not a defect in either exported part).
- Simplified PCB fixture (nominal manufacturer XY dimensions and assumed Z/pin block envelope) and enclosure: empty intersection with PCB lifted 0.001 mm to exclude support contact. This is not a full component model.
- Two Ø10 mm tool corridors at X=±9, Y=−30.5: empty intersection with housing. USB cable not included; unplug cable for access if necessary.
- Original TH35 adapter source inspected from main (blob 82dc348c8fc71edf54a6330640963614e941c0d9); source in prior handover ZIP matches geometry. The actual previously supplied adapter STL meshes were transformed from side-print coordinates into assembly coordinates for rendering. Their maximum outward Z is 0; enclosure minimum Z is 0, so no positive-volume housing/adapter interference. Mounting centres X=0 Y=±12 coincide. Screw heads, nuts, fastener tolerances and dynamic assembly are not verified; adapter itself remains experimental.
- Nominal PCB antenna area is represented, not an RF simulation. Rail model is a simplified fixture only.

## Repository checks

Run on 2026-12-06 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d 3.5.5 and OpenSCAD 2026.11-RC0 with the Manifold backend. Vertices welded to 8 decimal digits.

| Check | Base | Lid |
| --- | --- | --- |
| STL | `ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.stl` | `ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.stl` |
| SHA-256 | `bd66e82d799bb5c5cdf6089a75f57c33943f7b7147664c1e295391d1a4936dc4` | `7f6c09547dd47356f3a372446015c8afe1be04bc472ff273c36b78a0228e66d6` |
| File size | 459922 bytes (ASCII STL) | 1858419 bytes (ASCII STL) |
| Bounds | (-22, -22, 0) to (22, 50, 31.6) mm | (-22, -22, 0) to (22, 50, 21) mm |
| Dimensions | 44 × 72 × 31.6 mm | 44 × 72 × 21 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 26552.0835 mm³ | 7415.7474 mm³ |
| Surface area | 22692.0576 mm² | 8023.2595 mm² |
| Triangles | 2832 | 11456 |
| Raw / welded vertices | 8496 / 1412 | 34368 / 5702 |
| Faces ≤ 1e-8 mm² | 0 | 0 |
| Faces < 1e-4 mm² (kept) | 2 | 137 |
| Euler characteristic | -4 | -26 |
| Local wall thickness | Not checked | Not checked |
| Theoretical solid PLA mass | 32.92 g | 9.20 g |
| Theoretical solid PETG mass | 33.72 g | 9.42 g |

Mass values assume 100% infill and are not slicer consumption.

`scripts/build_models.py --check`: passed for both parts. The CAD source was rebuilt and compared with the committed STL; file hashes were not used and the committed STL files were not replaced. The rebuild includes the engraved AEGIS Protect logo on the lid.

| Comparison | Base | Lid | Tolerance |
| --- | ---: | ---: | ---: |
| Bounding box | 3.8e-7 mm | 0 mm | 0.05 mm |
| Volume | 0.015 mm³ | 0.006 mm³ | 50 mm³ / 0.2% |
| Surface area | 6.1e-7 relative | 1.0e-6 relative | 0.5% relative |
| Centre of mass | 4.2e-6 mm | 1.6e-6 mm | 0.20 mm |
| Sampled surface deviation (max) | 6.1e-5 mm | 0.0009 mm | 0.15 mm |

The handover STL files were exported as ASCII by OpenSCAD 2021.01 (CGAL); the repository rebuild uses binary STL from OpenSCAD 2026.11-RC0 (Manifold), so file bytes differ while the geometry matches within the tolerances above. The CAD previews `*_base_preview.png` and `*_lid_preview.png` were rendered by `scripts/generate_previews.py`; the other images in `images/` are handover renders of the STL files (`*_base.png` and `*_lid.png` are the handover per-part renders).

`scripts/slice_models.py --write`: PrusaSlicer 2.8.1 with the repository reference profile and PETG; both parts sliced separately in the documented orientation (sliced height equals STL height). Results are in the print information of the [README](README.md) and in `model.json`. These are estimates, not measured values.

The validation snapshot of the TH35 V1 adapter source supplied with the handover is identical to the current `generic/TH35/din-rail-mount/cad/mount.scad` on `main` (git blob `82dc348c8fc71edf54a6330640963614e941c0d9`). The adapter was not changed.

## Printability notes (not verified by printing)

The 15 mm USB opening bridge, the boss pilots and the slender lid retention posts are the features most likely to need attention in the slicer. No supports are specified. No silent design change was made; if they need support or a change, that requires a documented new revision.

## Outstanding physical verification

Print quality without supports, dimensional fit, all headers and components (including underside pins), retention pad contact points, USB engagement and cable exit, EN/BOOT positions, screw length and nut retention, adapter access with real tools, rail mounting/removal path, load/creep, temperature and RF. No measured print data. No certification or manufacturer approval.
