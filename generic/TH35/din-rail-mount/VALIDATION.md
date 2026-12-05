# Validation – V1 / v0.1.0-alpha

Status: experimental. Local digital checks are not a physical validation or repository CI result.

- [x] Editable OpenSCAD entry points compiled locally with CGAL (see build logs).
- [x] Both binary STL meshes watertight, consistently wound, one connected component each; no triangles with area below 1e-10 mm² in local trimesh checks.
- [x] Static nominal fixture intersections: locked and retracted positions, rail-to-parts and jaw-to-base have zero volume. Planar contact surfaces are expected. This does not test continuous insertion motion or fasteners.
- [x] Actual STL renderings generated, rail fixture explicitly schematic.
- [x] Repository-pinned CAD rebuild and comparison, see Repository checks below.
- [ ] Actual TH35/7.5 fit, varying rail manufacturers/tolerances, insertion and removal.
- [ ] M3 nut track fit, screw engagement, screw head/washer and panel clearances.
- [ ] Equipment-side access with intended housing and adjacent modules.
- [ ] Retention, rocking, pull-off, shear/slide, end stop use, repeated cycles, creep, vibration, temperature.
- [ ] Slicer verification and physical side-printed sample.
- [ ] Material/installation suitability and electrical clearance as applicable.

## Repository checks

Run on 2026-12-05 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d 3.5.5 and OpenSCAD 2026.11-RC0 with the Manifold backend. Vertices welded to 8 decimal digits.

| Check | Base | Jaw |
| --- | --- | --- |
| STL | `TH35_DIN_Rail_Mount_V1_base.stl` | `TH35_DIN_Rail_Mount_V1_jaw.stl` |
| SHA-256 | `22ca483d452025048bb340b2bae43d04296164bb7b92b229eaff22ff7be9ea1e` | `0a25029533b4b0cc55aa2ec0ab096c7fd9beea6f1dffaf2837f3005d71eac791` |
| File size | 459884 bytes (binary STL) | 409884 bytes (binary STL) |
| Bounds | (0, 0, 0) to (11, 62, 30) mm | (0, 0, 0) to (5, 24.8, 30) mm |
| Dimensions | 11 × 62 × 30 mm | 5 × 24.8 × 30 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 11780.5160 mm³ | 2911.1626 mm³ |
| Surface area | 5575.7279 mm² | 2259.0323 mm² |
| Triangles | 9196 | 8196 |
| Raw / welded vertices | 27588 / 4592 | 24588 / 4096 |
| Faces ≤ 1e-8 mm² | 0 | 0 |
| Faces < 1e-4 mm² (kept) | 220 | 409 |
| Euler characteristic | -6 | -2 |
| Local wall thickness | Not checked | Not checked |
| Theoretical solid PLA mass | 14.61 g | 3.61 g |
| Theoretical solid PETG mass | 14.96 g | 3.70 g |

Mass values assume 100% infill and are not slicer consumption.

`scripts/build_models.py --check`: passed for both parts. The CAD source was rebuilt and compared with the committed STL; file hashes were not used and the committed STL files were not replaced.

| Comparison | Base | Jaw | Tolerance |
| --- | ---: | ---: | ---: |
| Bounding box | 0 mm | 3.8e-6 mm | 0.05 mm |
| Volume | 0.0034 mm³ | 0.0025 mm³ | 50 mm³ / 0.2% |
| Surface area | 8.1e-7 relative | 8.2e-7 relative | 0.5% relative |
| Centre of mass | 6.3e-6 mm | 3.8e-6 mm | 0.20 mm |
| Sampled surface deviation (max) | 9.0e-4 mm | 6.1e-4 mm | 0.15 mm |

The handover STL files were exported by OpenSCAD 2021.01 (CGAL); the repository rebuild uses OpenSCAD 2026.11-RC0 (Manifold), so file bytes may differ while the geometry matches within the tolerances above. The CAD previews `*_base_preview.png` and `*_jaw_preview.png` were rendered by `scripts/generate_previews.py` in print orientation; the other images in `images/` are handover renders of the STL files.

Nominal static fixture check, repeated with OpenSCAD 2026.11-RC0 (`cad/check_interference.scad`, checks `locked_rail`, `open_rail`, `locked_parts`, `open_parts`): all four intersections have zero volume (planar contact surfaces only). This is a static nominal fixture test with a simplified rail model. It is not an insertion-path, screw, nut, load or tolerance simulation and not physical validation.

No certified load rating, electrical isolation, flame resistance or tamper rating claimed. See mesh-report.json for exact digital results. All physical validation flags stay false.
