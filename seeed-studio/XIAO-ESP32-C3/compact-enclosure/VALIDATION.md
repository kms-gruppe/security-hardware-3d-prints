# Validation – V1 / v0.1.0-alpha

Status: experimental. Local digital validation does not establish hardware fit or electrical safety.

## Completed locally

- OpenSCAD 2021.01 CGAL compilation: both parts successful; Simple: yes.
- Trimesh: both meshes watertight, consistently wound, one connected component each; no zero-area faces. Exact dimensions, volumes, triangle counts and SHA-256 hashes in mesh-report.json.
- Nominal assembly interference: empty CGAL intersection of base and lid transformed by rotate X 180° and translate Z 22 mm. This excludes electronics, wires and fasteners.
- Actual STL renderings inspected.

## Repository checks

Run on 2026-12-05 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d 3.5.5 and OpenSCAD 2026.11-RC0 with the Manifold backend. Vertices welded to 8 decimal digits.

| Check | Base | Lid |
| --- | --- | --- |
| STL | `XIAO_ESP32C3_Compact_Enclosure_V1_base.stl` | `XIAO_ESP32C3_Compact_Enclosure_V1_lid.stl` |
| SHA-256 | `d3f0296344f1edb79c4a458e9cedabd5946bb9a8c405d462cc86a5900d12c001` | `01209bad0650c629ceefa557bb0f8dec343155473944d96288b5987b34328197` |
| File size | 322051 bytes (ASCII STL) | 1630432 bytes (ASCII STL) |
| Bounds | (-36, -17, 0) to (36, 17, 19.8) mm | (-36, -17, 0) to (36, 17, 14.9) mm |
| Dimensions | 72 × 34 × 19.8 mm | 72 × 34 × 14.9 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 14042.7003 mm³ | 5630.8470 mm³ |
| Surface area | 13541.9150 mm² | 6490.3562 mm² |
| Triangles | 1992 | 9892 |
| Raw / welded vertices | 5976 / 996 | 29676 / 4934 |
| Faces ≤ 1e-8 mm² | 0 | 0 |
| Faces < 1e-4 mm² (kept) | 0 | 135 |
| Euler characteristic | 0 | -12 |
| Local wall thickness | Not checked | Not checked |
| Theoretical solid PLA mass | 17.41 g | 6.98 g |
| Theoretical solid PETG mass | 17.83 g | 7.15 g |

Mass values assume 100% infill and are not slicer consumption.

`scripts/build_models.py --check`: passed for both parts. The CAD source was rebuilt and compared with the committed STL; file hashes were not used and the committed STL files were not replaced.

| Comparison | Base | Lid | Tolerance |
| --- | ---: | ---: | ---: |
| Bounding box | 7.6e-7 mm | 3.8e-7 mm | 0.05 mm |
| Volume | 0.012 mm³ | 0.007 mm³ | 50 mm³ / 0.2% |
| Surface area | 6.3e-8 relative | 1.2e-6 relative | 0.5% relative |
| Centre of mass | 2.7e-6 mm | 4.0e-6 mm | 0.20 mm |
| Sampled surface deviation (max) | 6.1e-5 mm | 0.0011 mm | 0.15 mm |

The handover STL files were exported as ASCII by OpenSCAD 2021.01 (CGAL); the repository rebuild uses binary STL from OpenSCAD 2026.11-RC0 (Manifold), so file bytes differ while the geometry matches within the tolerances above. The CAD previews `*_base_preview.png` and `*_lid_preview.png` were rendered by `scripts/generate_previews.py`; the other images in `images/` are handover renders of the STL files.

## Not completed

- Slice, print, bridge quality, dimensional tolerances and long-term PETG retention.
- Bare board fit, PCB thickness, component/solder clearance, retention post contact, USB plug travel and actual connector position.
- Antenna attachment, coax routing and RF performance, thermal behavior under load.
- Screw pilot suitability and repeated opening; cable strain relief and closure without pinching.
- Fit with pin headers, alternate XIAO variants or batteries (not claimed).
- Any security, fire, ingress or electrical certification. No tamper function is claimed; metadata flags remain false.

Physical validation is pending. Do not promote beyond experimental until the repository checks and physical validation appropriate to this enclosure are completed.
