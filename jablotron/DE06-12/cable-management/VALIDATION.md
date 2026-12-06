# Validation – V1 / v0.1.0-alpha

Status: experimental, unpowered mechanical fit prototype only. The handover reports local OpenSCAD exports; each STL was checked for watertightness, positive volume, consistent winding, a single component and zero faces below 1e-10 mm². The pinned repository checks are listed below. Nothing in this record is a physical test, an electrical assessment or a manufacturer approval.

## Handover statements (not independently verified by the maintainer)

- Local exports completed (CGAL backend according to the build logs; OpenSCAD version not stated).
- No physical fit, cable retention, bend radius, ventilation/thermal, flammability, electrical safety or powered use has been verified. No new assembly collision test is claimed.
- Original mounting slot positions and cable saddle selection remain unverified.
- The AEGIS Protect logo is recessed into the outer front face of the cover.

## Repository checks

Run on 2026-12-06 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d and OpenSCAD 2026.11-RC0 with the Manifold backend. Vertices welded to 8 decimal digits.

| Check | Base | Lid |
| --- | --- | --- |
| STL | `DE06-12_Cable_Management_V1_base.stl` | `DE06-12_Cable_Management_V1_lid.stl` |
| SHA-256 | `dd0c8e5aecb504affb9ba112f74ee5844a55774b1cba4310335064c40f1b0b7e` | `3178688c0d2879364e0d57a6aadb091bc0e2b039f90536d13218747780c1d323` |
| File size | 301380 bytes (ASCII STL) | 1511498 bytes (ASCII STL) |
| Bounds | (-33, -42, 0) to (33, 42, 25) mm | (-33, -42, 0) to (33, 42, 35) mm |
| Dimensions | 66 × 84 × 25 mm | 66 × 84 × 35 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 27106.1252 mm³ | 27616.0859 mm³ |
| Surface area | 19056.2603 mm² | 28475.9282 mm² |
| Triangles | 1852 | 8840 |
| Raw / welded vertices | 5556 / 924 | 26520 / 4378 |
| Faces ≤ 1e-8 mm² | 0 | 0 |
| Faces < 1e-4 mm² (kept) | 1 | 128 |
| Euler characteristic | -2 | -42 |
| Local wall thickness | Not checked | Not checked |
| Theoretical solid PLA mass | 33.61 g | 34.24 g |
| Theoretical solid PETG mass | 34.42 g | 35.07 g |

| Comparison | Base | Lid | Tolerance |
| --- | ---: | ---: | ---: |
| Bounding box | 0.0e+00 mm | 0.0e+00 mm | 0.05 mm |
| Volume | 0.004 mm³ | 0.007 mm³ | 50 mm³ / 0.2% |
| Surface area | 1.0e-07 relative | 4.3e-07 relative | 0.5% relative |
| Centre of mass | 1.1e-06 mm | 5.0e-06 mm | 0.20 mm |
| Sampled surface deviation (max) | 0.0001 mm | 0.0006 mm | 0.15 mm |

Mass values assume 100% infill and are not slicer consumption.

`scripts/build_models.py --check`: passed for both parts. The CAD source was rebuilt and compared with the committed STL; file hashes were not used and the committed STL files were not replaced. The comparison confirms that the committed STL contains the recessed AEGIS Protect logo: removing the logo import from the cover changes the rebuilt volume by 25.65 mm³, while the committed lid matches the rebuild with the logo to 0.007 mm³.

The handover STL files are ASCII STL; the repository rebuild is binary STL from OpenSCAD 2026.11-RC0 (Manifold), so file bytes differ while the geometry matches within the tolerances above. The CAD previews `*_base_preview.png` and `*_lid_preview.png` were rendered by `scripts/generate_previews.py`; `*_assembled.png` is the handover render of the STL files.

`scripts/slice_models.py --write`: PrusaSlicer 2.8.1 with the repository reference profile and PETG; both parts sliced separately in the documented orientation (sliced height versus STL height: base: 25 mm; lid: 35 mm). Results are in the print information of the [README](README.md) and in `model.json`. These are estimates, not measured values.

## Printability notes (not verified by printing)

No supports are specified (provisionally off); bridges, screw bores and the recessed logo are the features to inspect in the slicer. No silent design change was made; if they need support or a change, that requires a documented new revision.

## Outstanding physical verification

Print quality, dimensional fit over the original product and cable, mounting slot positions, fastener lengths and nut retention, cable routing and bend radius, ventilation and temperature, flammability and electrical suitability (a qualified professional is required for any powered evaluation). No measured print data. No certification or manufacturer approval.

## Status

Superseded by the [Wall-Mount Enclosure with Cable Storage V1](../wall-mount-enclosure-cable-storage/README.md). This is a lifecycle marker, not a validation result. The records above are unchanged and no physical validation was recorded.
