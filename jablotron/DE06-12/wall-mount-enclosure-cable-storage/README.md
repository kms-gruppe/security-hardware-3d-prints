# Jablotron DE06-12 – Wall-Mount Enclosure with Cable Storage V1

**V1 · v0.1.0-alpha · Experimental design · Physical validation pending**

Two printed parts (one wall-mounted base and one removable ventilated cover) for the intact factory DE06-12 power adapter and optional loose cable reserve. Assembled dimensions: **66 × 150 × 38 mm**. This is the extended alternative to the existing compact [Wall-Mount Enclosure V2](../wall-mount-enclosure/README.md), not a companion cable box. The compact variant remains a current design; the two enclosures are alternatives, not a set. This design supersedes the separate [Cable Management V1](../cable-management/README.md), which is no longer part of the current portfolio and is kept for reference only (its files, Git history and published release are unchanged).

> **Unpowered mechanical fit prototype only.** Do not use energized. No electrical, thermal, fire, IP, strain-relief or operational approval. A qualified electrical professional must independently assess the enclosure, cord routing, heat dissipation and suitability before any powered evaluation. Use suitable approved equipment otherwise. Do not cut the plug, modify the factory cable or insulation, or open/drill the original module. No splices, mains terminals or plug storage in this cover. The original factory enclosure and markings must remain intact and accessible for service.
>
> **Safety.** These parts are intended to be fitted over an *intact, unmodified* factory product and cable, **without power connected**, to evaluate mechanical fit only. The repository makes no claim of electrical suitability: no electrical safety, insulation, creepage/clearance, thermal, ventilation, flame/fire, IP, strain-relief or mains approval of any kind. PETG is not a flame-retardant material and no temperature rise inside the housing has been measured. The cable guide is for loose reserve of the intact factory cable only; it is not approved for storing an energized cord.

![Actual STL geometry – assembled and individual parts](images/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_preview.png)

## Files

| Part | STL | OpenSCAD entry point | Preview |
| --- | --- | --- | --- |
| Base | [STL](stl/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base.stl) | [CAD](cad/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base.scad) | [image](images/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base_preview.png) |
| Cover | [STL](stl/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_lid.stl) | [CAD](cad/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_lid.scad) | [image](images/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_lid_preview.png) |

Related designs: [Wall-Mount Enclosure V2](../wall-mount-enclosure/README.md) (compact alternative, unchanged) and the superseded [Cable Management V1](../cable-management/README.md). Shared parametric geometry: [enclosure.scad](cad/enclosure.scad), original [logo SVG](cad/aegis-protect-logo-c.svg). [Assembled render](images/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_assembled.png). [Metadata](model.json) · [Validation](VALIDATION.md) · [Changelog](CHANGELOG.md) · [Third-party notices](THIRD_PARTY_NOTICES.md).

## Design

- 66 × 150 × 38 mm assembled; base 3 mm, walls 2 mm, front 2.4 mm, corner radius 5 mm. One continuous base and one continuous cover, four side cover screws (pilot Ø2.2 mm, cover clearance Ø3 mm). Screw type/length pending fit verification.
- 36 side vents, 18 per half of the enclosure across both sides, nominal 3 × 22 mm each; nominal geometric opening area 2,376 mm². The effective airflow and thermal performance are unknown. Keep vents unobstructed. Compared with compact V2, nominal opening area is 80% greater; this does not establish a lower operating temperature.
- Upper cradle retains the compact V2 nominal 50 × 50 × 25 mm rectangular proxy for the 50 × 48 × 25 mm factory module. Module centre is at Y=+37 mm; 51.6 mm nominal pocket, 2 mm lift. Optional M3 attachment through the original diagonal holes; slot centres (-12,+16) and (+12,+58) mm in assembly coordinates. These are inherited photo-derived estimates, NOT verified. Slots Ø3.6 × 8.6 mm; rear nut channels 5.8 × 12 × 2.6 mm nominal. Confirm hardware fit and retention without modifying the original module. Fit before attaching the base to the wall if access to rear nut channels is needed.
- Two trial mounting slots for a separately selected suitable cable saddle at Y=0, X=±6.5 to ±10 mm. No supplied or validated strain relief. Do not clamp the moulded factory boot or pinch the cord. Suitable clamp and available straight length need verification.
- Lower open oblong cable guide 40 × 50 mm outside, nominal end radius 20 mm, height 22 mm; centre Y=-38 mm. Clearance between guide and inner side walls is 11 mm nominal. Loose routing only; actual permissible bend radius and cable capacity unverified. No promise that the entire 1.1 m cord fits. Do not tightly wind or force the cable into the cover; do not obstruct vents. Two low rounded routing stops separate the regions; they are not a thermal or fire barrier.
- Top rear-open cable notch 16 mm wide for the 12 V leads, bottom notch 14 mm wide for intact factory cord. No plug removal. Two wall screw holes centred at (-19,-66) and (+19,+66) mm, Ø4.2 mm with nominal Ø8.2 mm head clearance. Verify substrate and fasteners; do not drill into hidden services.
- Original AEGIS logo recessed into front; independent accessory, no manufacturer endorsement.

## Print settings

Unfilled PETG for an unpowered fit prototype only, 1.75 mm filament, 0.4 mm nozzle, 0.20 mm layers, 4 walls, 30% infill, no brim. Base wall face down; cover exterior face down, cavity upward. Supports are off as a provisional reference setting; inspect screw bores, bridges, the recessed logo, flatness and the long cover before printing. Both STLs are already in print orientation. No print has been made and nothing has been measured. The estimates below are generated from `model.json` by the repository tooling.

<!-- BEGIN GENERATED BOM -->
## Bill of materials (BOM)

The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. Mechanical components and operating accessories are listed separately. **No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.

**4 item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.

### Printed parts

| Part | Qty | Note |
| --- | ---: | --- |
| base | 1 |  |
| lid | 1 | Cover |

### Required components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `cover-screws` | Side cover screws | Fastener | 4 | Nominal design recommendation: Ø2.5 × 6 mm pan-head thread-forming screws for plastics, for the four side bores (Ø2.2 mm pilots in the base bosses, Ø3 mm clearance in the 2 mm cover wall). CAD has four side-screw bosses and four cover clearance holes. The side bosses are 5 mm wide (compact V2: 6.6 mm); check engagement and protrusion. | always | Nominal design recommendation; not physically verified |
| `wall-screws` | Wall screws, countersunk | Fastener | 2 | Nominal design recommendation: 4 × 30 mm countersunk screws, as a reference combination with 6 mm wall plugs for suitable masonry. CAD: Ø4.2 mm through holes with nominal Ø8.2 mm head clearance, at (−19,−66) and (+19,+66) mm. | Wall mounting; the actual fastener always depends on the substrate. | Nominal design recommendation; not physically verified |
| `de06-12-module` | Jablotron DE06-12 power adapter | Host device | 1 | Intact, unmodified factory module (nominal 50 × 48 × 25 mm) with its original cord (nominal 1.1 m) and plug. Do not alter or drill. | always | Nominal design recommendation; not physically verified |

### Optional components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `wall-anchors` | Wall plugs, 6 mm | Installation material | 2 | Nominal design recommendation: 6 mm wall plugs, the reference combination with the 4 × 30 mm countersunk wall screws for suitable masonry. | Where the substrate requires anchors; wall fastening always depends on the substrate. | Nominal design recommendation; not physically verified |
| `module-screws` | Module screws, M3 | Fastener | 2 | M3 machine screws through the original diagonal module holes and the Ø3.6 × 8.6 mm base slots. | Optional M3 attachment of the original module | **Unconfirmed (length, position):** Screw length stays unconfirmed (depends on the original housing, base support and nut stack). Slot centres (−12,+16) and (+12,+58) mm are inherited photo-derived estimates and not verified. |
| `module-nuts` | Module nuts, M3 | Fastener | 2 | M3 hex nuts in the rear nut channels (5.8 × 12 × 2.6 mm nominal). | Optional M3 attachment of the original module | **Unconfirmed (dimensions):** Nut size is not stated in the design documentation (standard M3, nominal 5.5 mm across flats × 2.4 mm assumed). Fit in the channels not verified. |
| `cable-saddle` | Cable saddle | Hardware | 1 | Separately selected suitable cable saddle for the slots at Y=0, X=±6.5 to ±10 mm (Ø3.4 mm slots). | Only if a qualified installer selects a suitable clamp | **Unconfirmed (specification, compatibility):** No supplied or validated strain relief. Do not clamp the moulded factory boot or pinch the cord. |
| `cable-saddle-fasteners` | Cable saddle fasteners | Fastener | 2 | Fasteners for the selected saddle through the Ø3.4 mm slots. | Only with a cable saddle | **Unconfirmed (specification, length):** Type and length depend on the selected saddle; not specified. |

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

None.

### Dependencies on other designs in this repository

None.

- Unpowered mechanical fit prototype only. This BOM does not imply approval for powered use; cord routing, clamp selection, cable capacity and thermal behaviour remain unverified.
- Alternative to the compact Wall-Mount Enclosure V2, not a set; no shared hardware.
- Newly stated fastener and plug sizes are nominal design recommendations, not physically validated.
<!-- END GENERATED BOM -->

<!-- BEGIN GENERATED PRINT INFO -->
## Print information

Print information is mandatory for every design. The settings below are the reference values for the estimate; they are not validated by a physical print.

| Setting | Value |
| --- | --- |
| Recommended material | PETG – Unfilled PETG for an unpowered mechanical fit prototype only. No suitability for energized use established. |
| Filament diameter | 1.75 mm |
| Nozzle diameter | 0.4 mm |
| Layer height | 0.2 mm |
| Wall count | 4 |
| Infill | 30% |

Reference values for the slicer estimate, taken from the design handover: unfilled PETG for an unpowered mechanical fit prototype, 1.75 mm filament, 0.4 mm nozzle, 0.2 mm layers, 4 walls, 30% infill, supports off provisionally, no brim. Each part is sliced as a separate job in the documented orientation; both STLs are already exported in that orientation.

| Part | Print orientation | Slicer rotation | Supports | Brim |
| --- | --- | --- | --- | --- |
| base | Wall face down | none (STL as committed) | none. Reference setting only; inspect bridges, screw bores and recessed logo in slicer. Physical print not tested. | none |
| lid | Exterior front face down; cavity upward (as supplied STL) | none (STL as committed) | none. Reference setting only; inspect bridges, screw bores and recessed logo in slicer. Physical print not tested. | none |

| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| base | 54.58 g | 46.12 g / 15.10 m | 3h 41m 41s | EUR 0.92 | not measured | not measured |
| lid | 57.50 g | 52.88 g / 17.31 m | 4h 54m 39s | EUR 1.06 | not measured | not measured |
| **Total** | 112.08 g | 99.00 g / 32.41 m | 8h 36m 20s | EUR 1.98 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 25 mm; lid: 35 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

```sh
openscad -o DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base.stl cad/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base.scad
openscad -o DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_lid.stl cad/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_lid.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md).

## Sources and limitations

[Jablotron DE06-12 instructions](https://portal.jablotron.com/de/file/962/de06-12_de_mzz22604.pdf); original product nominal dimensions 50 × 48 × 25 mm, 12 V / 0.5 A output, mains cord nominal 1.1 m. User photos used to estimate mounting coordinates; not redistributed. All powered applications, retention, bend radius, clamp suitability, cable capacity, electrical and thermal safety, printability and actual module fit remain unverified. No manufacturer approvals transfer to this design.

Hardware licence CERN-OHL-S-2.0; original AEGIS marks remain trademarks. Independent accessory.

## Status

Status: Experimental. Physical validation is pending: no print, fit, ventilation or thermal test has been recorded. Fitment reports are welcome via the issue forms; the tracking issue is linked in the pull request.
