# Universal TH35 DIN Rail Mount — V1

**V1 · v0.1.0-alpha · Experimental design · Physical validation pending**

Two-part, reusable screw-locked adapter for mounting small low-voltage enclosures on a nominal TH35/7.5 steel rail. The fixed upper hook engages the upper flange; a separate lower jaw slides 5 mm to release the lower flange. No printed spring, no proprietary enclosure interface. The original AEGIS Protect logo is engraved; trademark rights are not granted by the hardware license.

![Actual STL parts, schematic rail fixture](images/TH35_DIN_Rail_Mount_V1_preview.png)

## Files

| Part | STL | OpenSCAD entry point | CAD preview |
| --- | --- | --- | --- |
| Base | [STL](stl/TH35_DIN_Rail_Mount_V1_base.stl) | [TH35_DIN_Rail_Mount_V1_base.scad](cad/TH35_DIN_Rail_Mount_V1_base.scad) | [preview](images/TH35_DIN_Rail_Mount_V1_base_preview.png) |
| Jaw | [STL](stl/TH35_DIN_Rail_Mount_V1_jaw.stl) | [TH35_DIN_Rail_Mount_V1_jaw.scad](cad/TH35_DIN_Rail_Mount_V1_jaw.scad) | [preview](images/TH35_DIN_Rail_Mount_V1_jaw_preview.png) |

- Shared parametric geometry: [mount.scad](cad/mount.scad); [logo dependency](cad/aegis-protect-logo-c.svg) (recessed on the equipment face of the base and on the rear of the jaw)
- Nominal fixture check (not a print part): [check_interference.scad](cad/check_interference.scad)
- [Model metadata](model.json), [changelog](CHANGELOG.md), [validation record](VALIDATION.md), [third-party notices](THIRD_PARTY_NOTICES.md)
- Handover renders of the STL files: [assembled](images/TH35_DIN_Rail_Mount_V1_assembled.png), [exploded](images/TH35_DIN_Rail_Mount_V1_exploded.png), [mounted](images/TH35_DIN_Rail_Mount_V1_mounted.png), [open](images/TH35_DIN_Rail_Mount_V1_open.png), [equipment side](images/TH35_DIN_Rail_Mount_V1_equipment_side.png), [base](images/TH35_DIN_Rail_Mount_V1_base.png), [jaw](images/TH35_DIN_Rail_Mount_V1_jaw.png)

## Design dimensions (mm)

| Item | Nominal |
|---|---:|
| Reference rail width / depth / sheet thickness | 35 / 7.5 / 1 |
| Adapter width along rail | 30 |
| Base height across rail | 62 |
| Base plate thickness | 6 |
| Closed overall height / depth | 66 / 11 |
| Open overall height / depth | 71 / 11 |
| Hook overlap at each nominal flange | 2.3 |
| Flange throat height | 1.6 |
| Jaw nominal travel | 5 |
| Equipment mounting hole pitch across rail | 24 |
| Equipment mounting hole diameter / head recess | 3.4 / approx. 6.5 |
| Jaw clamp screw pitch along rail | 18 |
| Jaw clamp through-slot | 3.4 × 12 |
| Nut track | 5.8 × 16 × 2.6 |

Assembly axes: X along rail, Y across rail, Z toward rail. Equipment face Z=0; rail front Z=6. Base extends Y=-36..26; jaw closed Y=-40..-15.2. Clamp screw axes X=±9, Y=-30.5; equipment screw axes X=0, Y=±12. The two clamp screw heads are on the equipment-facing side: the enclosure must leave these heads and tool access unobstructed. Do not mount an enclosure over them. Plan enclosure offset/clearance accordingly; this does not bolt straight onto the existing XIAO compact enclosure without an appropriate mounting interface.

## Hardware (proposed; verify on first build)

- 2 × M3 × 12 mm machine screws (length under head), with 2 × M3 washers approximately 0.5 mm thick.
- 2 × standard M3 hex nuts, nominal 5.5 mm across flats, 2.4 mm thick; insert in rear jaw tracks before mounting.
- 2 × M3 countersunk machine screws for equipment mounting; length depends on enclosure and its nut/thread arrangement. Heads must sit flush or below the rail-facing surface; verify actual countersink match. Use suitable backing/nuts or enclosure bosses.
- TH35/7.5 rail, nominal 1 mm sheet, and appropriate end stops where required (particularly for vertical rails). Hardware and fixture are not included in the STL files.

## Assembly

1. Verify rail profile and printed fit, away from energized equipment. Attach base to equipment using the two flush countersunk mounting screws; leave clamp heads exposed below equipment.
2. Insert M3 nuts into the jaw tracks, join the jaw to the base from the rail side and insert clamp screws from the equipment side. Check nut engagement and screw-tip clearance to the panel. Keep screws loosely engaged.
3. Slide jaw downward approximately 5 mm. Hook the fixed lip over the upper rail flange, rotate the assembly toward the rail, and slide jaw up to engage the lower flange. Tighten clamp screws gently and evenly; no specified torque or load rating yet. Confirm both lips engage and the mount cannot lift off or rock excessively. If it does not fit, do not force or use it.
4. Release by loosening both accessible screws (do not remove), retracting jaw, then lifting away. Use end stops to prevent unintended sliding along rail.

## Print settings (starting point)

Non-conductive, unfilled PETG; 0.4 mm nozzle, 0.20 mm layer height, 5 walls, 40–60% infill. Both STLs are exported on their sides, hook cross-section in layer plane. Use a brim for the narrow jaw. No large support regions designed; verify horizontal small bores and nut recesses in slicer, use support only if required. Test dimensional compensation, layer adhesion, and screw fit. Do not assume filament flame or temperature ratings from PETG designation.

<!-- BEGIN GENERATED BOM -->
## Bill of materials (BOM)

The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. Mechanical components and operating accessories are listed separately. **No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.

**3 item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.

### Printed parts

| Part | Qty | Note |
| --- | ---: | --- |
| base | 1 |  |
| jaw | 1 |  |

### Required components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `clamp-screws` | Clamp screws, M3 × 12 | Fastener | 2 | M3 × 12 mm machine screws (length under head) through Ø3.4 mm holes and the 3.4 × 12 mm jaw slots, inserted from the equipment side. | always | Nominal design recommendation; not physically verified |
| `clamp-washers` | Clamp washers, M3 | Fastener | 2 | M3 washers, approximately 0.5 mm thick. | always | Nominal design recommendation; not physically verified |
| `clamp-nuts` | Clamp nuts, M3 | Fastener | 2 | Standard M3 hex nuts, nominal 5.5 mm across flats × 2.4 mm, in the rear jaw tracks (5.8 × 16 × 2.6 mm). | always | Nominal design recommendation; not physically verified |
| `equipment-mounting-screws` | Equipment mounting screws, M3 countersunk | Fastener | 2 | M3 countersunk machine screws through the Ø3.4 mm holes (head recess approx. Ø6.5 mm) at 24 mm pitch; heads flush or below the rail-facing surface. | always | **Unconfirmed (length, head):** Length depends on the equipment and its nut/thread arrangement; verify the countersink match. |
| `din-rail` | TH35/7.5 rail | Installation material | 1 | TH35/7.5 rail, nominal 1 mm sheet; length depends on the installation. Thicker flanges and TH35/15 are not verified. | always | Nominal design recommendation; not physically verified |

### Optional components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `equipment-mating-hardware` | Equipment-side nuts or backing | Fastener | as required | Suitable backing, M3 nuts or enclosure bosses for the equipment mounting screws. | always | **Unconfirmed (quantity, specification):** Depends on the mounted equipment. |
| `end-stops` | Rail end stops | Installation material | as required | End stops suited to the rail, to prevent sliding along it. | Where required, particularly on vertical rails | **Unconfirmed (quantity, specification):** Depends on the installation. |

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

None.

### Dependencies on other designs in this repository

None.

Used by:
- [DIN Rail Enclosure V1](../../../espressif/ESP32-DevKitC-V4/din-rail-enclosure/README.md) (`espressif-esp32-devkitc-v4-din-rail-enclosure`), required. It replaces `equipment-mounting-screws`, `equipment-mating-hardware` of this BOM with its own hardware.

- No load or torque rating. Not for energized mains cabinets.
<!-- END GENERATED BOM -->

<!-- BEGIN GENERATED PRINT INFO -->
## Print information

Print information is mandatory for every design. The settings below are the reference values for the estimate; they are not validated by a physical print.

| Setting | Value |
| --- | --- |
| Recommended material | PETG – Non-conductive, unfilled PETG (design README). |
| Filament diameter | 1.75 mm |
| Nozzle diameter | 0.4 mm |
| Layer height | 0.2 mm |
| Wall count | 5 |
| Infill | 40% |

Reference values for the slicer estimate: PETG, 0.4 mm nozzle, 0.2 mm layers, 5 walls, 40% infill. Material, nozzle, layer height and walls follow the design README. 40% infill is the project reference value. Filament diameter (1.75 mm) is the repository reference value. The jaw is estimated with a 3 mm brim, the project reference value for the brim the README recommends for the narrow jaw; the base has no brim.

| Part | Print orientation | Slicer rotation | Supports | Brim |
| --- | --- | --- | --- | --- |
| base | On its side, as exported (hook cross-section in the layer plane). | none (STL as committed) | none. README: no large support regions designed; check small horizontal bores in the slicer and support only if required. | none |
| jaw | On its side, as exported (hook cross-section in the layer plane). | none (STL as committed) | none. README: support only if required; check small horizontal bores and nut recesses in the slicer. | 3 mm. README: use a brim for the narrow jaw. The 3 mm width is the project reference value for the estimate. |

| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| base | 14.96 g | 13.22 g / 4.33 m | 1h 9m 11s | EUR 0.26 | not measured | not measured |
| jaw | 3.70 g | 3.82 g / 1.25 m | 23m 14s | EUR 0.08 | not measured | not measured |
| **Total** | 18.66 g | 17.04 g / 5.58 m | 1h 32m 25s | EUR 0.34 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 30 mm; jaw: 30 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

OpenSCAD CAD entry points `cad/TH35_DIN_Rail_Mount_V1_base.scad` and `cad/TH35_DIN_Rail_Mount_V1_jaw.scad` share `cad/mount.scad` and the original SVG logo. Export each entry point separately, for example:

```sh
openscad -o TH35_DIN_Rail_Mount_V1_base.stl cad/TH35_DIN_Rail_Mount_V1_base.scad
openscad -o TH35_DIN_Rail_Mount_V1_jaw.stl cad/TH35_DIN_Rail_Mount_V1_jaw.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md). CAD is parametrically editable. Export axes differ from assembly axes to support side printing; assembled dimensions above are not individual STL bounding boxes. No third-party CAD was copied; see THIRD_PARTY_NOTICES.md. `rail_fixture()` is only a simplified test model, not an STL part.

Reference: Phoenix Contact NS 35/7,5 UNPERF 1000MM, article 1207649, https://www.phoenixcontact.com/en-us/products/din-rail-ns-35-75-unperf-1000mm-1207649 . Nominal profile dimensions informed the design, not a manufacturer endorsement or a claim of EN 60715 compliance.

## Status and licence

Status: Experimental. Physical validation is pending: no print, rail fit, retention or load test has been recorded. Fitment reports are welcome via the issue forms. Hardware licence: CERN-OHL-S-2.0; the AEGIS Protect marks are not licensed by it.

## Limitations

For experimental small low-voltage devices only; no mains insulation, fire enclosure, certified mounting component or safety-critical load claims. No load or torque rating. Only nominal 1 mm TH35/7.5 profile assessed digitally; thicker flanges and TH35/15 are not verified. Physical fit, insertion path, retention, access, screw protrusion, temperature/creep, vibration and repeated assembly remain untested. Do not use in energized mains cabinets or rely on it for safety-critical retention until suitability has been established.
