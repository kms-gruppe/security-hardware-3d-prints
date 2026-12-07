# Espressif ESP32-DevKitC V4 — DIN Rail Enclosure V1

**V1 · v0.1.0-alpha · Experimental design · Physical validation pending**

Two-part ventilated low-voltage enclosure for the original Espressif ESP32-DevKitC V4 (38 pins, Micro-USB, onboard antenna), directly compatible with the project's [Universal TH35 DIN Rail Mount V1](../../../generic/TH35/din-rail-mount/README.md). Adapter and hardware are separate; no changes to the existing adapter. Independent accessory, not a manufacturer product or endorsement.

![Actual enclosure and existing adapter STL geometry; rail and PCB are schematic fixtures](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_preview.png)

## Files

| Part | STL | OpenSCAD entry point | CAD preview |
| --- | --- | --- | --- |
| Base | [STL](stl/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.stl) | [ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.scad](cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.scad) | [preview](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base_preview.png) |
| Lid | [STL](stl/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.stl) | [ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.scad](cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.scad) | [preview](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid_preview.png) |

- Shared parametric geometry: [enclosure.scad](cad/enclosure.scad); [logo dependency](cad/aegis-protect-logo-c.svg) (engraved on the outer face of the lid)
- [Model metadata](model.json), [changelog](CHANGELOG.md), [validation record](VALIDATION.md), [third-party notices](THIRD_PARTY_NOTICES.md)
- Handover renders of the STL files: [mounted](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_mounted.png), [rear](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_rear.png), [exploded](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_exploded.png), [base](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.png), [lid](images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.png)

## Compatibility with the Universal TH35 DIN Rail Mount V1

This enclosure is designed to be mounted on a nominal TH35/7.5 rail with the project's existing [Universal TH35 DIN Rail Mount V1](../../../generic/TH35/din-rail-mount/README.md) ([model.json](../../../generic/TH35/din-rail-mount/model.json), [shared adapter source `mount.scad`](../../../generic/TH35/din-rail-mount/cad/mount.scad)). The adapter is a separate design and is not changed, copied or redistributed here.

- The two M3 mounting positions of the enclosure (24 mm pitch, X = 0, Y = ±12) coincide with the adapter's equipment mounting holes (24 mm pitch).
- The adapter's clamp screws (X = ±9, Y = −30.5) sit below the case; the nominal distance to the lower case edge is 8.5 mm. The CAD checks found a Ø10 mm cylindrical driver envelope around them unobstructed (USB cable disconnected).
- The nominal CAD check against the adapter geometry found no positive-volume interference. Screw heads, nuts, fastener tolerances and the dynamic assembly are not verified, and the adapter itself is still experimental.
- The adapter interface was compared with the current `main` source of `mount.scad` (git blob `82dc348c8fc71edf54a6330640963614e941c0d9`); it is identical to the reference the enclosure was checked against.

## Design dimensions (mm)

| Item | Nominal |
|---|---:|
| Enclosure width × height × depth | 44 × 72 × 34 |
| Combined depth with adapter (excluding rail) | 45 |
| Wall / floor / lid thickness | 2 / 3.2 / 2.4 |
| PCB width × main carrier length | 27.94 × 48.26 |
| Antenna overhang (in addition to PCB carrier) | 6.04 |
| PCB nominal bottom height / thickness (assumed) | 11 / 1.6 |
| Mounting hole pitch / diameter | 24 / 3.4 |
| M3 nut pocket across flats / depth | 5.8 / 2.6 |
| USB opening | 15 × 10 |
| Side cable openings | 16 × 9.6 (base, closed by lid) |
| Boot/EN tool openings | Ø5.5, provisional |

Assembly axes: X along rail, Y up, Z outward. Enclosure bounds X ±22, Y −22…50, Z 0…34. Adapter mounting centres X=0, Y=±12. Existing clamp screw centres X=±9, Y=−30.5; nominal distance to case lower edge is 8.5 mm. An unobstructed Ø10 mm cylindrical driver envelope exists in the nominal assembly (USB cable disconnected). The adapter mounts against the flat case rear. The board faces outward with USB down and antenna up. The nominal antenna begins at Y=28.61, beyond the rail flange; RF performance not measured.

## Hardware and assembly

- 2 × M3 countersunk machine screws, nominal 14 mm overall length (verify actual head/recess, nut engagement and tip clearance before fitting PCB; 16 mm may fit nominally but do not assume).
- 2 × standard M3 hex nuts, nominal 5.5 mm across flats × 2.4 mm thick, in internal pockets.
- 4 × nominal 2.5 × 7 mm plastic-compatible pan-head screws for the lid; verify fit in Ø2.1 mm pilot and do not overtighten.
- Existing TH35/7.5 adapter V1, both printed parts and hardware per its own README, not duplicated in the print pack.

Fit nuts with board removed; fasten adapter from its rail-facing side so heads are flush. Check screw tips are below PCB and no conductive hardware contacts board. Seat PCB on underside ledges; verify component/header clearance and retention pad alignment, Micro-USB plug engagement, cable bend radius, and boot/EN access. Do not force board or lid. Route insulated GPIO leads through side openings with external strain relief as needed. Fit lid, then mount on the rail using the original adapter procedure. Unplug USB if needed before reaching clamp screws. Leave lower tool clearance and access to both clamp screws. No support for clones, 30-pin boards or USB-C variants is asserted. Vertical component/connector envelopes are assumptions, not manufacturer dimensions.

## Print settings

Unfilled nonconductive PETG, 1.75 mm filament, 0.4 mm nozzle, 0.20 mm layers, 4 walls, 30% infill. Both STLs are already in print orientation: base exterior floor down, lid exterior face down. No supports intended; inspect the USB bridge (15 mm), boss pilots, lip and slender retention posts in the slicer. No brim in the reference setting. No print has been measured. The estimates below are generated from `model.json` by the repository tooling.

<!-- BEGIN GENERATED BOM -->
## Bill of materials (BOM)

The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. Mechanical components and operating accessories are listed separately. **No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.

**3 item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.

### Printed parts

| Part | Qty | Note |
| --- | ---: | --- |
| base | 1 |  |
| lid | 1 |  |

### Required components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `lid-screws` | Lid screws | Fastener | 4 | Plastic-compatible pan-head screws, nominal 2.5 × 7 mm; Ø2.1 mm pilots, Ø2.8 mm lid holes. Do not overtighten. | always | Nominal design recommendation; not physically verified |
| `adapter-screws` | Adapter mounting screws, M3 countersunk | Fastener | 2 | M3 countersunk machine screws, nominal 14 mm overall length, at 24 mm pitch through Ø3.4 mm holes into the TH35 adapter's equipment holes. | always | **Unconfirmed (length, head):** Verify the actual head/recess, nut engagement and tip clearance before fitting the PCB; 16 mm may fit nominally but is not assumed. |
| `adapter-nuts` | Adapter mounting nuts, M3 | Fastener | 2 | Standard M3 hex nuts, nominal 5.5 mm across flats × 2.4 mm, in the internal pockets (5.8 mm across flats, 2.6 mm deep). | always | Nominal design recommendation; not physically verified |
| `esp32-devkitc-v4` | Espressif ESP32-DevKitC V4 | Host device | 1 | Original board, 38 pins, Micro-USB, onboard antenna; rests on ledges, no PCB screws. No clones, 30-pin or USB-C variants. | always | **Unconfirmed (dimensions):** Vertical component and connector envelopes are assumptions, not manufacturer dimensions. |

### Optional components

None.

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `micro-usb-cable` | Micro-USB cable | Operational accessory | 1 | A Micro-USB cable for the enclosure's 15 × 10 mm USB opening. Operational accessory, not a printed part. Purpose: Power and data for the hosted ESP32-DevKitC V4. | always | **Unconfirmed (specification):** No particular cable or overmold is specified. Plug engagement and cable bend radius are not verified. |

### Dependencies on other designs in this repository

| Design | Requirement | Sets | Purpose | When needed | Not counted again |
| --- | --- | ---: | --- | --- | --- |
| [Universal TH35 DIN Rail Mount V1](../../../generic/TH35/din-rail-mount/README.md) (`generic-th35-din-rail-mount`) | required | 1 | Mounts the enclosure on a TH35/7.5 rail. Printed base and jaw, clamp hardware and rail come from that design's BOM. The adapter-screws and adapter-nuts of this BOM are its equipment mounting hardware. | Rail mounting (the documented use of this enclosure) | `equipment-mounting-screws`, `equipment-mating-hardware` |

Hardware of a referenced design comes from that design's own BOM. Items listed under "Not counted again" are replaced by items of this BOM and are not bought twice.
<!-- END GENERATED BOM -->

<!-- BEGIN GENERATED PRINT INFO -->
## Print information

Print information is mandatory for every design. The settings below are the reference values for the estimate; they are not validated by a physical print.

| Setting | Value |
| --- | --- |
| Recommended material | PETG – Unfilled nonconductive PETG; indoor low-voltage prototype only. |
| Filament diameter | 1.75 mm |
| Nozzle diameter | 0.4 mm |
| Layer height | 0.2 mm |
| Wall count | 4 |
| Infill | 30% |

Reference values for the slicer estimate, taken from the design README: unfilled nonconductive PETG, 1.75 mm filament, 0.4 mm nozzle, 0.2 mm layers, 4 walls, 30% infill, no supports, no brim. Each part is sliced as a separate job in the documented orientation; both STLs are already exported in that orientation.

| Part | Print orientation | Slicer rotation | Supports | Brim |
| --- | --- | --- | --- | --- |
| base | Exterior floor down | none (STL as committed) | none. No supports intended; inspect the 15 mm USB bridge, boss pilots and slender retention posts in the slicer. Not physically verified. | none |
| lid | Exterior lid face down; retention posts up | none (STL as committed) | none. No supports intended; inspect the 15 mm USB bridge, boss pilots and slender retention posts in the slicer. Not physically verified. | none |

| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| base | 33.72 g | 30.45 g / 9.97 m | 2h 59m 18s | EUR 0.61 | not measured | not measured |
| lid | 9.42 g | 8.80 g / 2.88 m | 53m 43s | EUR 0.18 | not measured | not measured |
| **Total** | 43.14 g | 39.25 g / 12.85 m | 3h 53m 1s | EUR 0.79 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 31.6 mm; lid: 21 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

CAD: [`cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.scad`](cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.scad) and [`cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.scad`](cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.scad) are the export entry points. They share [`cad/enclosure.scad`](cad/enclosure.scad) and the original AEGIS logo SVG. The design follows the approach of this project's XIAO enclosure V1; no third-party CAD is copied (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).

```sh
openscad -o ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.stl cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base.scad
openscad -o ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.stl cad/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_lid.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md).

## Sources

- Espressif ESP32-DevKitC V4 mechanical drawing: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
- Espressif ESP32-DevKitC user guide: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html

## Limitations

Experimental indoor low-voltage only; no mains enclosure, certified DIN-rail mounting, IP rating, thermal rating, flame rating or load rating. Do not use in an energized mains cabinet or safety-critical installation. Actual board fit, retention, service access, cable/plug fit, antenna/RF, temperature, printability and mechanical suitability remain unverified. Connector and component heights, the board retention pads and the button access openings are provisional, and the hardware lengths above are nominal.

## Status and licence

Status: Experimental. Physical validation is pending: no print, fit, retention, RF or thermal test has been recorded. Fitment reports are welcome via the issue forms; the tracking issue is linked in the pull request.

Hardware source: CERN-OHL-S-2.0. AEGIS Protect marks are not licensed as trademarks by the hardware license. Espressif and ESP32 identify the intended compatibility only; this is an independent accessory, not a manufacturer product or endorsement.
