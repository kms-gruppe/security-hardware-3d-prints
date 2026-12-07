# Validation – V2 / v0.2.0-alpha

Status: **physically-tested** for unpowered mechanical fit and wall mounting only. Thermal and electrical suitability, exact fastener specifications and long-term durability remain unverified. This is not approval for mains or energized use, and not a manufacturer approval or certification.

The digital record below is unchanged from the 2026-12-06 repository checks. The physical test of 2026-12-07 is recorded in its own section. The handover reports local OpenSCAD exports; each STL was checked for watertightness, positive volume, consistent winding, a single component and zero faces below 1e-10 mm². The pinned repository checks are listed below. The digital checks are not an electrical assessment or a manufacturer approval.

## Handover statements (not independently verified by the maintainer)

- Local exports completed (CGAL backend according to the build logs; OpenSCAD version not stated).
- No physical fit, cable retention, bend radius, ventilation/thermal, flammability, electrical safety or powered use has been verified. No new assembly collision test is claimed.
- Original mounting slot positions and cable saddle selection remain unverified.
- The AEGIS Protect logo is recessed into the outer front face of the cover.

## Repository checks

Run on 2026-12-06 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d and OpenSCAD 2026.11-RC0 with the Manifold backend. Vertices welded to 8 decimal digits.

| Check | Base | Lid |
| --- | --- | --- |
| STL | `DE06-12_Wall_Mount_Enclosure_V2_base.stl` | `DE06-12_Wall_Mount_Enclosure_V2_lid.stl` |
| SHA-256 | `aa7efcf34936407653d4b7b93d62572ad0829e2604e6654af0dafceed482e66d` | `3ce545fc7f0bb0bb13e7042e7799f1a1663eb42609a9aae8c06ca5c26d49990a` |
| File size | 462671 bytes (ASCII STL) | 1515744 bytes (ASCII STL) |
| Bounds | (-33, -45, 0) to (33, 45, 12.95) mm | (-33, -45, 0) to (33, 45, 35) mm |
| Dimensions | 66 × 90 × 12.95 mm | 66 × 90 × 35 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 21032.9089 mm³ | 30086.4859 mm³ |
| Surface area | 16079.3346 mm² | 30504.7282 mm² |
| Triangles | 2868 | 8872 |
| Raw / welded vertices | 8604 / 1424 | 26616 / 4394 |
| Faces ≤ 1e-8 mm² | 0 | 0 |
| Faces < 1e-4 mm² (kept) | 1 | 128 |
| Euler characteristic | -10 | -42 |
| Local wall thickness | Not checked | Not checked |
| Theoretical solid PLA mass | 26.08 g | 37.31 g |
| Theoretical solid PETG mass | 26.71 g | 38.21 g |

| Comparison | Base | Lid | Tolerance |
| --- | ---: | ---: | ---: |
| Bounding box | 1.9e-07 mm | 0.0e+00 mm | 0.05 mm |
| Volume | 0.000 mm³ | 0.007 mm³ | 50 mm³ / 0.2% |
| Surface area | 2.7e-08 relative | 4.0e-07 relative | 0.5% relative |
| Centre of mass | 1.7e-07 mm | 4.6e-06 mm | 0.20 mm |
| Sampled surface deviation (max) | 0.0001 mm | 0.0016 mm | 0.15 mm |

Mass values assume 100% infill and are not slicer consumption.

`scripts/build_models.py --check`: passed for both parts. The CAD source was rebuilt and compared with the committed STL; file hashes were not used and the committed STL files were not replaced. The comparison confirms that the committed STL contains the recessed AEGIS Protect logo: removing the logo import from the cover changes the rebuilt volume by 25.65 mm³, while the committed lid matches the rebuild with the logo to 0.007 mm³.

The handover STL files are ASCII STL; the repository rebuild is binary STL from OpenSCAD 2026.11-RC0 (Manifold), so file bytes differ while the geometry matches within the tolerances above. The CAD previews `*_base_preview.png` and `*_lid_preview.png` were rendered by `scripts/generate_previews.py`; `*_assembled.png` is the handover render of the STL files.

`scripts/slice_models.py --write`: PrusaSlicer 2.8.1 with the repository reference profile and PETG; both parts sliced separately in the documented orientation (sliced height versus STL height: base: 13.0 mm sliced against 12.95 mm STL (layer-height rounding); lid: 35 mm). Results are in the print information of the [README](README.md) and in `model.json`. These are estimates, not measured values.

## Printability notes

A physical print was recorded on 2026-12-07 (see below). No supports are specified (provisionally off); bridges, screw bores and the recessed logo remain features to inspect in the slicer. No silent design change was made; if they need support or a change, that requires a documented new revision. No measured filament mass, print time or other print-quality measurements were supplied.

## Physical test (2026-12-07)

Tester: repository owner.

- Successfully printed.
- Physical fitment on original hardware confirmed.
- Wall mounting successfully completed.
- `physical_fitment_verified` set to true for both parts (base and lid). Status promoted to physically-tested with the owner's authorization.
- Thermal and electrical suitability, exact fastener specifications and long-term durability remain unverified.
- No measured print data (filament mass, print time or dimensions) were supplied. No photographs were attached to this record. No certification, manufacturer approval or approval for mains or energized use is claimed.

## Outstanding physical verification

Thermal and electrical suitability (a qualified professional is required for any powered evaluation), exact fastener specifications, long-term durability, ventilation and temperature, cable routing and bend radius, optional M3 slot positions and nut retention, and the separate saddle mounting interface. No measured print data. No certification, manufacturer approval or approval for mains operation.
