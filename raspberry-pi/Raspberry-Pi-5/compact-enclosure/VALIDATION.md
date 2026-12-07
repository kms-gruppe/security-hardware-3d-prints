# Validation – V2 / v0.2.0-alpha

Status: experimental. Physical and thermal validation are pending; no print, fit, wall-mount retention, airflow or temperature test has been recorded. The pinned repository checks are listed under "Repository checks".

## Digital results from the handover

OpenSCAD 2021.01 CGAL exports checked with trimesh. Single watertight mesh per part, consistent winding, positive volume and no triangle below 1e-10 mm².

| Part | Dimensions mm | Faces | SHA-256 |
| --- | --- | ---: | --- |
| base | 96.0 × 90.0 × 29.5 | 7516 | `370982e61b072e4b2a77c22ffbb10221ab94b0835aef8675371be522264ce149` |
| lid | 96.0 × 66.0 × 2.5 | 10428 | `ab83ddee4aee8a08ba0c50a7d62aab6f34ae5ab02b78b8189677608b26a949c6` |

All four static nominal CAD intersection checks returned empty (logs in validation/). Checks include board, simplified connector/cooler proxies, lid and nominal USB/LAN access corridors. Board/lid raised 0.01 mm where appropriate to exclude intended contacts. No complete plug overmold, insertion-path, wall fastener load, airflow or thermal simulation. The handover states that the rebuilt lid triangle vertex sets equal those of an earlier V1 and that the V1 lid STL bytes were retained. V1 was never committed to this repository and no V1 file was supplied for comparison, so this statement is not verified here. No actual print.

## Repository checks

Run on 2026-12-07 against the committed STL files, which are byte-identical to the handover files, with the pins in [docs/AUTOMATION.md](../../../docs/AUTOMATION.md): Trimesh 5.2.2, manifold3d 3.5.5, OpenSCAD 2026.11-RC0 with the Manifold backend and PrusaSlicer 2.8.1. Vertices welded to 8 decimal digits.

| Check | Base | Lid |
| --- | --- | --- |
| STL | `Raspberry_Pi_5_Compact_Enclosure_V2_base.stl` | `Raspberry_Pi_5_Compact_Enclosure_V2_lid.stl` |
| SHA-256 | `370982e61b072e4b2a77c22ffbb10221ab94b0835aef8675371be522264ce149` | `ab83ddee4aee8a08ba0c50a7d62aab6f34ae5ab02b78b8189677608b26a949c6` |
| File size | 1177494 bytes (ASCII STL) | 1711585 bytes (ASCII STL) |
| Bounds | (-4.5, -17, 0) to (91.5, 73, 29.5) mm | (-4.5, -5, 0) to (91.5, 61, 2.5) mm |
| Dimensions | 96 × 90 × 29.5 mm | 96 × 66 × 2.5 mm |
| Watertight / winding consistent | Yes / yes | Yes / yes |
| Connected components | 1 | 1 |
| manifold3d | NoError | NoError |
| Volume | 29985.7258 mm³ | 12704.2765 mm³ |
| Surface area | 29290.8944 mm² | 12886.0000 mm² |
| Triangles | 7516 | 10428 |
| Raw / welded vertices | 22548 / 3668 | 31284 / 5190 |
| Theoretical solid PETG mass | 38.08 g | 16.13 g |

- **OpenSCAD rebuild:** both parts were rebuilt from the committed CAD with the pinned OpenSCAD 2026.11-RC0 and compared with the committed STL within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); bounding box, volume, surface area, centre of mass and sampled surface deviation all pass (largest sampled surface deviation: 0.0021 mm, lid). The committed STL files were not changed.
- **Logo:** the original AEGIS Protect mark is recessed 0.45 mm into the exterior face of the lid (source: `enclosure.scad`). The recess is present in the committed lid STL; removing it in CAD changes the lid volume by about 25.6 mm³. The base carries no logo.
- **Print estimate:** PrusaSlicer 2.8.1 with the reference profile v1.0.0 and PETG; see the generated print information in the [README](README.md) and `model.json`.
- **Not verified:** physical fit, connector and plug fit, wall-mount retention, 5 mm spacer clearance, airflow, temperature, WLAN impact, material suitability, manufacturer requirements.

## Physical test plan (pending)

- Wall mounting: verify 4 ear holes and fasteners, washer contact, 5 mm spacers, screw access, actual cable/plug overmolds, wall retention and ventilation clearance. Test mechanical load before operation.
- Print both parts in the recommended orientation; inspect all bridges, wall finish, screw bosses, dimensional accuracy and actual mass/time. Check standoff engagement and no unintended PCB contact or screw protrusion.
- Fit a real Raspberry Pi 5 with official Active Cooler, unpowered. Verify 4 mounting holes, PCB edge clearance, pins underneath, full insertion path, connector accessibility (actual USB-C, micro-HDMI, USB-A and RJ45 plugs), button/LED and microSD. Verify lid alignment and retention. Optional cable openings are not validated.
- Inspect grille relative to actual blower intake and exhaust. Compare open bench with cased board using the same installed cooler, ambient temperature, fan curve, firmware, workload and supply. Log CPU temperature, fan speed if available, frequency/throttling, and external enclosure temperature. Suggested durations: 30 minutes idle, 60 minutes sustained CPU load per configuration, then 24 h monitored run after initial checks pass. Record ambient temperature and hardware/software revision. Initial target: no throttling and no more than 5 °C additional CPU temperature at stabilized matched load; stop on overheating, deformation or other unsafe conditions. Verify material suitability, not just CPU temperature.
- Compare WLAN signal in matched conditions. Check side and floor airflow unobstructed. Do not use for unattended operational security installations before appropriate qualification.
- Record actual print mass, duration, printer and profile separately from slicer estimates. No test completed yet.

## Outstanding

Physical and thermal tests, and future DIN rail/NVMe variants. No safety, fire, IP or manufacturer approval.
