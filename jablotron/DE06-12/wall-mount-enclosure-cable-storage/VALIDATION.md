# Validation – V1 / v0.1.0-alpha

Status: experimental, unpowered mechanical fit prototype only. No physical, electrical or thermal tests have been made. The handover reports local OpenSCAD 2021.01 (CGAL) exports of both parts; the pinned repository checks are listed below.

## Handover checks (reported by the handover, nominal static solid checks)

| Test | Result |
| --- | --- |
| Base and cover watertight, one component each, consistent winding | Pass |
| Degenerate triangle count (area < 1e-12 mm²) | 0 both |
| Base vs cover CAD intersection with 0.01 mm interface offset | Empty |
| Base vs nominal 50 × 50 × 25 mm proxy with 0.01 mm support offset | Empty |
| Cover vs nominal proxy | Empty |
| Actual module mounting and screws | Pending |
| Cable routing, bend radius, storage capacity and suitable strain relief | Pending |
| Physical print, mechanical retention, serviceability | Pending |
| Thermal and electrical assessment | Pending; no energized use approved |
| Pinned repository CI and PrusaSlicer estimates | See "Repository checks" below |

Intersection checks are static solid checks only, do not model cords, fasteners, insertion path or actual factory contours. The offsets remove deliberate contact surfaces; they do not prove tolerance or retention. Reproduce with `cad/check_base_lid.scad`, `cad/check_module_base.scad`, `cad/check_module_lid.scad`; OpenSCAD reports an empty top-level object (no STL generated) on success. Local mesh checks do not qualify the accessory for powered operation.

Intersection checks are static solid checks only; they do not model cords, fasteners, insertion path or actual factory contours. The offsets remove deliberate contact surfaces; they do not prove tolerance or retention. They are reproducible with `cad/check_base_lid.scad`, `cad/check_module_base.scad` and `cad/check_module_lid.scad`; OpenSCAD reports an empty top-level object (no STL generated) on success. On integration all three were re-run with OpenSCAD 2026.11-RC0 (Manifold) and again reported an empty object. Local mesh checks do not qualify the accessory for powered operation.

## Repository checks

Run on 2026-12-06 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d and OpenSCAD 2026.11-RC0 with the Manifold backend. Vertices welded to 8 decimal digits.

| Check | Base | Lid |
| --- | --- | --- |
| STL | `DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base.stl` | `DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_lid.stl` |
| SHA-256 | `f90cfc41a839ec481fc1da205fda46564fbc07ef7b18810c03f11af5f924d5db` | `a4001de019727b8a2e2d041e84b7e2a8c6b42b572255af821034c7e3c7789b14` |
| File size | 653639 bytes (ASCII STL) | 1620379 bytes (ASCII STL) |
| Bounds | (-33, -75, 0) to (33, 75, 25) mm | (-33, -75, 0) to (33, 75, 35) mm |
| Dimensions | 66 × 150 × 25 mm | 66 × 150 × 35 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 42975.5386 mm³ | 45274.2925 mm³ |
| Surface area | 31285.9226 mm² | 46034.2068 mm² |
| Triangles | 4068 | 9584 |
| Raw / welded vertices | 12204 / 2014 | 28752 / 4714 |
| Faces ≤ 1e-8 mm² | 0 | 0 |
| Faces < 1e-4 mm² (kept) | 4 | 128 |
| Euler characteristic | -20 | -78 |
| Local wall thickness | Not checked | Not checked |
| Theoretical solid PLA mass | 53.29 g | 56.14 g |
| Theoretical solid PETG mass | 54.58 g | 57.50 g |

| Comparison | Base | Lid | Tolerance |
| --- | ---: | ---: | ---: |
| Bounding box | 0.0e+00 mm | 0.0e+00 mm | 0.05 mm |
| Volume | 0.005 mm³ | 0.007 mm³ | 50 mm³ / 0.2% |
| Surface area | 6.8e-08 relative | 2.6e-07 relative | 0.5% relative |
| Centre of mass | 4.7e-06 mm | 3.0e-06 mm | 0.20 mm |
| Sampled surface deviation (max) | 0.0001 mm | 0.0007 mm | 0.15 mm |

Mass values assume 100% infill and are not slicer consumption.

`scripts/build_models.py --check`: passed for both parts. The CAD source was rebuilt and compared with the committed STL; file hashes were not used and the committed STL files were not replaced. The comparison confirms that the committed STL contains the recessed AEGIS Protect logo: removing the logo import from the cover changes the rebuilt volume by 25.65 mm³, while the committed lid matches the rebuild with the logo to 0.007 mm³.

The handover STL files are ASCII STL; the repository rebuild is binary STL from OpenSCAD 2026.11-RC0 (Manifold), so file bytes differ while the geometry matches within the tolerances above. The CAD previews `*_base_preview.png` and `*_lid_preview.png` were rendered by `scripts/generate_previews.py`; the other images in `images/` are handover renders of the STL files.

`scripts/slice_models.py --write`: PrusaSlicer 2.8.1 with the repository reference profile and PETG; both parts sliced separately in the documented orientation. Results are in the print information of the [README](README.md) and in `model.json`. These are estimates, not measured values.

## Printability notes (not verified by printing)

No supports are specified (provisionally off); bridges, screw bores, the recessed logo, flatness and the long cover are the features to inspect in the slicer. No silent design change was made; if they need support or a change, that requires a documented new revision.

## Outstanding physical verification

Print quality and flatness, fit of the original module (nominal 50 × 48 × 25 mm) and the photo-derived M3 slot positions, nut channels and fastener lengths, saddle interface and strain relief (none supplied), cable routing, bend radius and capacity of the lower guide, cover closing and screws, ventilation and temperature, flammability and electrical suitability (a qualified professional is required for any powered evaluation). No measured print data. No certification or manufacturer approval.
