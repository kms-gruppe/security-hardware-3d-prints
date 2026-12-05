# Validation – V8 / v0.8.0-alpha

Status remains **experimental**. The measurements below are from the committed STL and from an OpenSCAD 2026.11-RC0 rebuild on 2026-12-05. They do not show strength, screw fit or tamper behaviour.

## Shipped mesh

Checked with Trimesh 4.12.2 and manifold3d 3.5.5. Vertices were welded to 8 decimal digits (1e-8 mm) because an STL does not share vertices. No face was at or below 1e-8 mm².

| Check | Result |
| --- | --- |
| File | `JA112R_UP-Montageadapter_V8.stl` |
| Bounding box | 90 × 180 × 7 mm, from (−45, 0, 0) to (45, 180, 7) |
| Watertight | Yes |
| Winding | Consistent |
| Connected components | 1 |
| Volume | 45200.6548 mm³ |
| Surface area | 26219.2246 mm² |
| Triangles | 10748 |
| Vertices in the file / after welding | 32244 / 5366 |
| Faces below 1e-4 mm² | 350, kept; none have zero area |
| manifold3d | NoError |
| Euler characteristic | −8, consistent with five through-holes; informational |
| Local wall thickness | Not checked |

Theoretical mass of this solid volume at 100% infill, using 1.24 g/cm³ for PLA and 1.27 g/cm³ for PETG: **PLA 56.05 g, PETG 57.40 g**. This is not the filament mass of a sliced print.

## Rebuild comparison

OpenSCAD 2026.11-RC0, Manifold backend, was compared with the shipped STL. The published source includes the AEGIS Protect logo. File hashes were not used. The rebuilt mesh has a different triangle count (26874 faces before removing zero-area bodies).

| Comparison | Measured | Tolerance |
| --- | ---: | ---: |
| Bounding box | 0 mm | 0.05 mm |
| Volume | 0.044 mm³ | 50 mm³ |
| Centre of mass | below 0.001 mm | 0.20 mm |
| Sampled surface deviation | below 0.01 mm | 0.15 mm |

The Manifold export also contains 164 zero-area bodies (328 faces). Those bodies are excluded before the topology check. The remaining solid is watertight, accepted by manifold3d, and is the body compared above. The committed STL file itself was not replaced.

## Pending physical verification

- [ ] Measure the wall-box pitch and cover footprint.
- [ ] Measure the device mounting positions, screw head and latch clearances.
- [ ] Print a prototype and check the guide fit without forcing the enclosure.
- [ ] Verify suitable fasteners and secure retention on the actual wall.
- [ ] Check one- and two-cable routing, bend radius, clearance and strain relief.
- [ ] Confirm the original enclosure can be serviced without damage.
- [ ] Verify original tamper operation and alarm communication with a competent installer.
- [ ] Assess material durability and applicable security-system requirements.

Do not mark this design physically tested or stable until the relevant physical checks have been completed and documented. A passing digital check does not certify the part or imply manufacturer approval.
