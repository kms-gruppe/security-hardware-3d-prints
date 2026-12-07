# Jablotron DE06-12 – Wall-Mount Enclosure V2

**V2 · v0.2.0-alpha · Physically tested · Unpowered mechanical fit and wall mounting only**

Two-part decorative wall-mount cover (base plate and ventilated cover) for the intact factory Jablotron DE06-12 module, 66 × 90 × 38 mm assembled. Independent accessory, not a manufacturer product or endorsement. Related design: the extended variant [Wall-Mount Enclosure with Cable Storage V1](../wall-mount-enclosure-cable-storage/README.md) adds a lower cable guide in one longer enclosure; it also replaces the separate Cable Management V1, which is superseded. The two enclosures are alternatives, not a set.

> **Physically tested for unpowered mechanical fit and wall mounting only.** Independent decorative accessory for the intact factory product/cable. No electrical safety, thermal, IP, fire or operational suitability approval. Not approved for energized use. Qualified electrical assessment required before any powered evaluation; otherwise use suitable approved accessories. Never alter original mains cable, plug, insulation or enclosure.
>
> **Safety.** These parts are intended to be fitted over an *intact, unmodified* factory product and cable, **without power connected**. A print, mechanical fit on the original hardware and wall mounting were recorded on 2026-12-07. The repository still makes no claim of electrical suitability: no electrical safety, insulation, creepage/clearance, thermal, ventilation, flame/fire, IP, strain-relief or mains approval of any kind. PETG is not a flame-retardant material and no temperature rise inside the housing has been measured. Exact fastener specifications and long-term durability remain unverified. Do not use any part of this design on an energized mains installation unless a qualified electrical professional has independently assessed it.

![Actual STL geometry, assembled (handover render of the STL files)](images/DE06-12_Wall_Mount_Enclosure_V2_assembled.png)

## Files

| Part | STL | OpenSCAD entry point | CAD preview |
| --- | --- | --- | --- |
| Base | [STL](stl/DE06-12_Wall_Mount_Enclosure_V2_base.stl) | [DE06-12_Wall_Mount_Enclosure_V2_base.scad](cad/DE06-12_Wall_Mount_Enclosure_V2_base.scad) | [preview](images/DE06-12_Wall_Mount_Enclosure_V2_base_preview.png) |
| Cover (lid) | [STL](stl/DE06-12_Wall_Mount_Enclosure_V2_lid.stl) | [DE06-12_Wall_Mount_Enclosure_V2_lid.scad](cad/DE06-12_Wall_Mount_Enclosure_V2_lid.scad) | [preview](images/DE06-12_Wall_Mount_Enclosure_V2_lid_preview.png) |

- Shared parametric geometry: [enclosure.scad](cad/enclosure.scad); [logo dependency](cad/aegis-protect-logo-c.svg) (original AEGIS Protect logo, recessed into the outer front face of the cover)
- [Model metadata](model.json), [changelog](CHANGELOG.md), [validation record](VALIDATION.md), [third-party notices](THIRD_PARTY_NOTICES.md)
- Handover render of the STL files: [assembled](images/DE06-12_Wall_Mount_Enclosure_V2_assembled.png)

## Design

- External assembled size 66 × 90 × 38 mm; base 3 mm, wall 2 mm, front 2.4 mm, corner radius 5 mm.
- 20 side slots (10 per side), nominal 3 × 22 mm each; geometric opening area 1,320 mm². Effective airflow and temperature are unverified. Keep side openings free. This compact enclosure has no cable-storage compartment; for combined module mount and cable guide in one longer enclosure, see the [Wall-Mount Enclosure with Cable Storage V1](../wall-mount-enclosure-cable-storage/README.md).
- Two side cover screws; original AEGIS logo recessed.
- Original module nominal 50 × 48 × 25 mm; cradle retains V1 conservative 50 × 50 × 25 mm proxy and 51.6 mm nominal pocket.
- Optional M3 attachment via original diagonal holes; estimated slot centers (-12,-21), (12,21) mm, from front with mains lead downward. Slots Ø3.6 × 8.6 mm, rear nut channels 5.8 × 12 × 2.6 mm. These photo-derived positions are **not verified**. Check exact mounting axes and hardware length; never drill or alter the factory enclosure. Fit the original module without power. Do not rely on the optional holes if they do not align.
- Separate saddle mounting slots at Y=-37 mm, X=±6.5 to ±10 mm (nominal pitch 13–20 mm). This is only a mounting interface, not a supplied or tested strain relief. A qualified installer must choose a suitable clamp for the actual intact cable, its height, bend radius, fastening and available straight length. Avoid pinching or clamping the molded original boot. If the interface is unsuitable, redesign it before any use.
- Top notch 16 mm wide (12 V), bottom 14 mm wide (mains cord). No plug removal. Original strain relief remains untouched.
- Two wall screw holes at (-19,-38), (19,38) mm.

## Print settings

Unfilled PETG for unpowered prototypes, 1.75 mm filament, 0.4 mm nozzle, 0.20 mm layers, 4 walls, 30% infill, no brim. Supports are off provisionally: no supports are specified, and bridges, screw bores and the recessed logo have to be inspected in the slicer. Both STLs are already in the documented print orientation (base wall face down, cover front face down with the cavity upward). A physical print was made on 2026-12-07 (see [VALIDATION.md](VALIDATION.md)); no measured filament mass or print time has been recorded. The estimates below are generated from `model.json` by the repository tooling.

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
| `cover-screws` | Side cover screws | Fastener | 2 | Nominal design recommendation: Ø2.5 × 6 mm pan-head thread-forming screws for plastics, for the two side bores (Ø2.2 mm pilots in the base bosses, Ø3 mm clearance in the 2 mm cover wall). CAD has two side-screw bosses and two cover clearance holes. | always | Nominal design recommendation; not physically verified |
| `wall-screws` | Wall screws, countersunk | Fastener | 2 | Nominal design recommendation: 4 × 30 mm countersunk screws, as a reference combination with 6 mm wall plugs for suitable masonry. CAD: Ø4.2 mm through holes with Ø8.2 mm head countersink, at (−19,−38) and (19,38) mm. | Wall mounting; the actual fastener always depends on the substrate. | Nominal design recommendation; not physically verified |
| `de06-12-module` | Jablotron DE06-12 power adapter | Host device | 1 | Intact, unmodified factory module (nominal 50 × 48 × 25 mm) with its original cord and plug. Do not alter or drill. | always | Nominal design recommendation; not physically verified |

### Optional components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `wall-anchors` | Wall plugs, 6 mm | Installation material | 2 | Nominal design recommendation: 6 mm wall plugs, the reference combination with the 4 × 30 mm countersunk wall screws for suitable masonry. | Where the substrate requires anchors; wall fastening always depends on the substrate. | Nominal design recommendation; not physically verified |
| `module-screws` | Module screws, M3 | Fastener | 2 | M3 machine screws through the original diagonal module holes and the Ø3.6 × 8.6 mm base slots. | Optional M3 attachment of the original module | **Unconfirmed (length, position):** Screw length stays unconfirmed (depends on the original housing, base support and nut stack). Slot centres (−12,−21) and (12,21) mm are photo-derived estimates and not verified. |
| `module-nuts` | Module nuts, M3 | Fastener | 2 | M3 hex nuts in the rear nut channels (5.8 × 12 × 2.6 mm nominal). | Optional M3 attachment of the original module | **Unconfirmed (dimensions):** Nut size is not stated in the design documentation (standard M3, nominal 5.5 mm across flats × 2.4 mm assumed). Fit in the channels and no rear protrusion not verified. |
| `cable-saddle` | Cable saddle | Hardware | 1 | Separately selected suitable cable saddle for the slots at Y=-37 mm, X=±6.5 to ±10 mm (nominal pitch 13–20 mm, Ø3.4 mm slots). | Only if a qualified installer selects a suitable clamp | **Unconfirmed (specification, compatibility):** Mounting interface only, not a supplied or tested strain relief. Do not clamp the moulded factory boot or pinch the cord. |
| `cable-saddle-fasteners` | Cable saddle fasteners | Fastener | 2 | Fasteners for the selected saddle through the Ø3.4 mm slots (rear countersink Ø6.6 mm in CAD). | Only with a cable saddle | **Unconfirmed (specification, length):** Type and length depend on the selected saddle; no protrusion against wall or cord. Not specified. |

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

None.

### Dependencies on other designs in this repository

None.

- Unpowered mechanical fit prototype only. This BOM does not imply approval for powered use; cord routing, clamp selection, cable capacity and thermal behaviour remain unverified.
- Alternative to the Wall-Mount Enclosure with Cable Storage V1, not a set; no shared hardware.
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
| base | 26.71 g | 22.14 g / 7.25 m | 1h 56m 7s | EUR 0.44 | not measured | not measured |
| lid | 38.21 g | 35.47 g / 11.61 m | 3h 16m 25s | EUR 0.71 | not measured | not measured |
| **Total** | 64.92 g | 57.61 g / 18.86 m | 5h 12m 32s | EUR 1.15 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 13 mm; lid: 35 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

CAD: [`cad/DE06-12_Wall_Mount_Enclosure_V2_base.scad`](cad/DE06-12_Wall_Mount_Enclosure_V2_base.scad) and [`cad/DE06-12_Wall_Mount_Enclosure_V2_lid.scad`](cad/DE06-12_Wall_Mount_Enclosure_V2_lid.scad) are the export entry points. They share [`cad/enclosure.scad`](cad/enclosure.scad) and the original AEGIS logo SVG; no third-party CAD is incorporated (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).

```sh
openscad -o DE06-12_Wall_Mount_Enclosure_V2_base.stl cad/DE06-12_Wall_Mount_Enclosure_V2_base.scad
openscad -o DE06-12_Wall_Mount_Enclosure_V2_lid.stl cad/DE06-12_Wall_Mount_Enclosure_V2_lid.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md).

## Sources

Manufacturer reference: [Jablotron DE06-12 installation instructions](https://portal.jablotron.com/de/file/962/de06-12_de_mzz22604.pdf). Manufacturer enclosure protection and approvals do not transfer. User photos used to estimate geometry; not redistributed. See [VALIDATION.md](VALIDATION.md).

## Limitations

Physically tested for unpowered mechanical fit and wall mounting only. This is not an electrical enclosure: no electrical safety, insulation, thermal, ventilation, flame, IP, strain-relief or mains approval exists, and manufacturer approvals of the original product do not transfer. A print, fit over the original hardware and wall mounting were recorded on 2026-12-07. Thermal and electrical suitability, exact fastener specifications, long-term durability, ventilation and temperature, cable routing and bend radius, and the photo-derived optional M3 slot positions remain unverified. This is not approval for mains or energized use.

## Status and licence

Status: Physically tested. On 2026-12-07 the repository owner recorded a successful print, confirmed physical fitment on the original hardware, and completed wall mounting. Thermal and electrical suitability, exact fastener specifications and long-term durability remain unverified. This is not approval for mains or energized use. Further fitment reports are welcome via the issue forms; the tracking issue is linked in the pull request.

Hardware source: CERN-OHL-S-2.0. AEGIS Protect marks are not licensed as trademarks by the hardware license. Jablotron and DE06-12 identify the intended compatibility only; this is an independent accessory, not a manufacturer product or endorsement.
