# Validation – V10 / v0.10.0-alpha

Status: **experimental**. Digital checks performed on 2026-12-05; no physical validation.

| Check | Result |
| --- | --- |
| Build | OpenSCAD 2021.01, CGAL, Simple: yes |
| STL | `JA112R_UP-Montageadapter_V10.stl` |
| SHA-256 | `9cf55d3887b5d19c9ea9846616e4427bc0fe4b21a324e40103afd4c2bb496983` |
| Bounds | (-45, 0, 0) to (45, 193, 7) mm |
| Dimensions | 90 × 193 × 7 mm |
| Watertight | Yes |
| Winding consistent | Yes |
| Connected components | 1 |
| Volume | 47705.1819 mm³ |
| Surface area | 27490.0350 mm² |
| Triangles | 10692 |
| Raw / welded vertices | 32076 / 5336 |
| Faces ≤ 1e-8 mm² | 0 |
| Faces < 1e-4 mm² | 108 |
| Euler characteristic | -10 |
| Local wall thickness | Not checked |
| Theoretical solid PLA mass | 59.15 g |
| Theoretical solid PETG mass | 60.59 g |

The table above was produced by the design handover with Trimesh 4.11.1, vertices welded to 8 decimal digits. The STL was exported as binary from the CGAL mesh of OpenSCAD 2021.01. The front and rear views in `images/` were rendered from this STL with VTK at 1600 × 1200 px. Mass values are not slicer consumption.

## Repository checks

Run on 2026-12-05 against the committed STL, which is byte-identical to the handover file (SHA-256 above), with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d 3.5.5 and OpenSCAD 2026.11-RC0 with the Manifold backend.

`scripts/validate_models.py`: passed. Watertight, consistent winding, 1 connected body, extents 90.0000 × 193.0000 × 7.0000 mm (tolerance 0.05 mm), manifold3d NoError, no face at or below 1e-8 mm² excluded, 108 faces below 1e-4 mm² kept inside the solid. Local wall thickness was not checked.

`scripts/build_models.py --check`: passed. The rebuilt mesh (26582 facets, genus 6) was compared with the committed STL; file hashes were not used. The committed STL was not replaced.

| Comparison | Measured | Tolerance |
| --- | ---: | ---: |
| Bounding box | 0 mm | 0.05 mm |
| Volume | 0.016 mm³ | 95.41 mm³ (0.2%) |
| Surface area | 6.7e-7 relative | 0.5% relative |
| Centre of mass | below 0.001 mm | 0.20 mm |
| Sampled surface deviation | 0.0018 mm max | 0.15 mm |

`scripts/generate_previews.py`: the preview `images/JA112R_UP-Montageadapter_V10_preview.png` is the canonical OpenSCAD render of the CAD source (1600 × 1200, fixed camera and colour scheme). It replaces the VTK preview supplied with the handover; the geometry is unchanged.

## Pending physical verification

- [ ] Verify actual box opening, screw pitch, wall clearance and screw head fit.
- [ ] Resolve 80/82 mm housing pitch discrepancy; verify both original mounting slots and latch clearance.
- [ ] Verify printed guide fit and flat bearing surface.
- [ ] Verify upper wall anchor and shared lower housing/upper box screw, including screw diameter, thread, head and retention.
- [ ] For horizontal-only boxes, design and verify independent lower housing fixing before use.
- [ ] Check cable bend radius, routing and strain relief.
- [ ] Confirm service access, removal tamper and housing tamper with competent installer.
- [ ] Confirm radio/BUS function and material durability; assess applicable manufacturer requirements.

Do not promote to physically tested or stable or claim operational suitability without documented evidence and owner approval.
