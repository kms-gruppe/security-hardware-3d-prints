# Seeed Studio XIAO ESP32-C3 – Compact Enclosure V1

**V1 · v0.1.0-alpha · Experimental design · Physical validation pending**

Two-part PETG enclosure for low-voltage indoor prototyping with the XIAO ESP32-C3 (bare PCB, without installed pin headers). It is an independent open hardware mounting accessory, not a Seeed product or a certified security component.

![Overview rendered from the V1 STL files](images/XIAO_ESP32C3_Compact_Enclosure_V1_preview.png)

## Files

| Part | STL | OpenSCAD entry point | CAD preview |
| --- | --- | --- | --- |
| Base | [STL](stl/XIAO_ESP32C3_Compact_Enclosure_V1_base.stl) | [XIAO_ESP32C3_Compact_Enclosure_V1_base.scad](cad/XIAO_ESP32C3_Compact_Enclosure_V1_base.scad) | [preview](images/XIAO_ESP32C3_Compact_Enclosure_V1_base_preview.png) |
| Lid | [STL](stl/XIAO_ESP32C3_Compact_Enclosure_V1_lid.stl) | [XIAO_ESP32C3_Compact_Enclosure_V1_lid.scad](cad/XIAO_ESP32C3_Compact_Enclosure_V1_lid.scad) | [preview](images/XIAO_ESP32C3_Compact_Enclosure_V1_lid_preview.png) |

- Shared parametric geometry: [enclosure.scad](cad/enclosure.scad); [logo dependency](cad/aegis-protect-logo-c.svg) (engraved on the lid exterior)
- [Model metadata](model.json), [changelog](CHANGELOG.md), [validation record](VALIDATION.md), [third-party notices](THIRD_PARTY_NOTICES.md)
- Handover renders of the STL files: [assembled](images/XIAO_ESP32C3_Compact_Enclosure_V1_assembled.png), [exploded](images/XIAO_ESP32C3_Compact_Enclosure_V1_exploded.png), [base](images/XIAO_ESP32C3_Compact_Enclosure_V1_base.png), [lid](images/XIAO_ESP32C3_Compact_Enclosure_V1_lid.png)

## Design

| Parameter | Nominal dimension (mm) |
|---|---:|
| Assembled envelope | 72 × 34 × 22 |
| Base STL envelope | 72 × 34 × 19.8 |
| Lid STL envelope (including retention posts) | 72 × 34 × 14.9 |
| Wall / floor / lid thickness | 2 / 2 / 2.2 |
| PCB nominal outline | 21 × 17.8 |
| PCB edge clearance | 0.3 per side |
| PCB thickness (assumed) | 1.6 |
| PCB underside height above exterior floor | 5 |
| USB opening | 15 × 10 |
| Wire exit width | 9 |
| FPC antenna target zone inside lid | 42 × 22 |
| Lid screw holes / base blind pilots | 2.8 / 2.1 diameter |
| Locating lip clearance | 0.25 per side |

Use non-conductive, unfilled PETG. The PCB is dropped into a cradle and retained vertically by the closed lid; verify that posts bear only on unobstructed PCB edges, with no pressure on solder pads or components. GPIO wiring must avoid the posts; pre-soldered headers and battery mounting are not validated. The antenna is attached inside the lid with suitable nonconductive adhesive; keep the coax away from screw bosses and retention posts. No antenna or electronic components are supplied as printable models. Boot/reset access requires lid removal.

## Print and assembly

- Print base floor down and lid exterior down, as supplied. 0.2 mm layers, 4 walls, 30–40% infill are initial settings; test fit before installing electronics.
- The base has a 15 mm USB opening roof bridge. Try bridging without supports; use local supports if bridging fails. The lid engraving has small bridges. No slicer validation has been performed.
- Four nominal 2.5 × 8 mm pan-head plastic-thread screws are a provisional choice; verify the screw manufacturer's pilot recommendation and actual head/length before installation. Do not overtighten; pilots are blind (7 mm depth). No metal inserts needed.
- Check the PCB, USB plug insertion depth and overmold, cable bend radius, solder clearance and retention post contact. Route GPIO wires through the open-top exit. Provide strain relief externally as needed.
- Attach the FPC antenna to the lid, allow coax slack for opening and do not pinch it. Check wireless performance, heating and retention with the intended wiring.
- Remove power before assembly/service. Indoor SELV/low-voltage only; no mains, no IP rating, no fire rating or security certification. Not a battery enclosure. No wall mounting on this compact variant.

<!-- BEGIN GENERATED BOM -->
## Bill of materials (BOM)

The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. Mechanical components and operating accessories are listed separately. **No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.

**5 item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.

### Printed parts

| Part | Qty | Note |
| --- | ---: | --- |
| base | 1 |  |
| lid | 1 |  |

### Required components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `lid-screws` | Lid screws | Fastener | 4 | Pan-head plastic-thread screws, nominal 2.5 × 8 mm; Ø2.8 mm lid holes, Ø2.1 mm blind pilots 7 mm deep. No metal inserts. | always | **Unconfirmed (specification):** Provisional choice (README). Verify the screw manufacturer's pilot recommendation and the actual head and length. |
| `xiao-esp32-c3` | Seeed Studio XIAO ESP32-C3 | Host device | 1 | Bare PCB without installed pin headers, nominal 21 × 17.8 mm; held by the cradle and the lid posts, no PCB screws. | always | **Unconfirmed (dimensions):** PCB thickness 1.6 mm is assumed. |
| `fpc-antenna` | FPC antenna | Host device | 1 | 2.4 GHz FPC antenna, 40 × 20 mm reference variant, attached inside the lid (target zone 42 × 22 mm). | always | **Unconfirmed (compatibility):** Actual antenna, coax routing and RF performance not verified. |
| `antenna-adhesive` | Nonconductive adhesive for the antenna | Installation material | as required | Suitable nonconductive adhesive to attach the FPC antenna inside the lid. | always | **Unconfirmed (quantity, specification):** Amount and product not specified. |

### Optional components

None.

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `usb-c-cable` | USB-C cable | Operational accessory | 1 | A USB-C cable for the enclosure's 15 × 10 mm USB opening. Operational accessory, not a printed part. Purpose: Power and data for the hosted XIAO ESP32-C3. | always | **Unconfirmed (specification):** No particular cable or overmold is specified. Plug insertion depth, overmold clearance and cable bend radius are not verified. |

### Dependencies on other designs in this repository

None.

- No wall or rail mounting on this compact variant.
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
| Wall count | 4 |
| Infill | 30% |

Reference values for the slicer estimate: PETG, 0.2 mm layers, 4 walls, 30% infill. Material, layer height and walls follow the design README. 30% infill is the project reference value. Filament diameter (1.75 mm) and nozzle diameter (0.4 mm) are the repository reference values; the README does not state them. No brim.

| Part | Print orientation | Slicer rotation | Supports | Brim |
| --- | --- | --- | --- | --- |
| base | Floor down, as exported. | none (STL as committed) | none. README: try the 15 mm USB opening bridge without supports; add local supports only if bridging fails. | none |
| lid | Exterior face down, as exported. | none (STL as committed) | none. README: the lid engraving has small bridges; no supports specified. | none |

| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| base | 17.83 g | 17.62 g / 5.77 m | 1h 38m 33s | EUR 0.35 | not measured | not measured |
| lid | 7.15 g | 6.90 g / 2.26 m | 40m 7s | EUR 0.14 | not measured | not measured |
| **Total** | 24.98 g | 24.52 g / 8.03 m | 2h 18m 40s | EUR 0.49 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 19.8 mm; lid: 14.8 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

`cad/enclosure.scad` contains the common editable parametric geometry. The part wrappers `cad/XIAO_ESP32C3_Compact_Enclosure_V1_base.scad` and `cad/XIAO_ESP32C3_Compact_Enclosure_V1_lid.scad` are the entry points for export. The original logo SVG is required by the lid. Parameter changes require a new fit and geometry check; board retention and openings are coordinated for the nominal dimensions above.

```sh
openscad -o XIAO_ESP32C3_Compact_Enclosure_V1_base.stl cad/XIAO_ESP32C3_Compact_Enclosure_V1_base.scad
openscad -o XIAO_ESP32C3_Compact_Enclosure_V1_lid.stl cad/XIAO_ESP32C3_Compact_Enclosure_V1_lid.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md).

## Sources

- Seeed Studio XIAO ESP32-C3 documentation (PCB outline and functions): https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/
- Seeed antenna data (40 × 20 mm FPC variant): https://www.seeedstudio.com/2-4GHz-2-81dBi-Antenna-for-XIAO-ESP32C3-p-5475.html
- YAPP_Box was evaluated as a potential generator but was not used in this implementation. See THIRD_PARTY_NOTICES.md.

## Status and licence

Status: Experimental. Physical validation is pending: no print, fit, retention, RF or thermal test has been recorded. Fitment reports are welcome via the issue forms.

Hardware source: CERN-OHL-S-2.0. AEGIS Protect marks are not licensed as trademarks by the hardware license. Seeed and XIAO identify the intended compatibility only.
