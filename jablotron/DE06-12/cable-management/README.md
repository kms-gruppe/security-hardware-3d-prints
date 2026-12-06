# Jablotron DE06-12 – Cable Management V1

**V1 · v0.1.0-alpha · Superseded (previously Experimental) · Physical validation was never completed**

Two-part decorative cable-storage box (base plate and ventilated cover) for use next to the intact factory Jablotron DE06-12 module, 66 × 84 × 38 mm assembled. Independent accessory, not a manufacturer product or endorsement.

> **Superseded.** This separate cable box is replaced by the extended [Wall-Mount Enclosure with Cable Storage V1](../wall-mount-enclosure-cable-storage/README.md), which combines the module mount and the cable guide in one enclosure. The compact [Wall-Mount Enclosure V2](../wall-mount-enclosure/README.md) remains a current design. This design is no longer part of the current portfolio and is kept for reference only: its files, Git history and the published pre-release `jablotron-de06-12-cable-management-v0.1.0-alpha` are unchanged and remain available. No new work is planned on it. The safety notice below still applies.

> **Unpowered mechanical fit prototype only (previously Experimental).** Independent decorative accessory for the intact factory product/cable. No electrical safety, thermal, IP, fire or operational suitability approval. Not approved for energized use. Qualified electrical assessment required before any powered evaluation; otherwise use suitable approved accessories. Never alter original mains cable, plug, insulation or enclosure.
>
> **Safety.** These parts are intended to be fitted over an *intact, unmodified* factory product and cable, **without power connected**, to evaluate mechanical fit only. The repository makes no claim of electrical suitability: no electrical safety, insulation, creepage/clearance, thermal, ventilation, flame/fire, IP, strain-relief or mains approval of any kind. PETG is not a flame-retardant material and no temperature rise inside the housing has been measured. Do not use any part of this design on an energized mains installation unless a qualified electrical professional has independently assessed it.

![Actual STL geometry, assembled (handover render of the STL files)](images/DE06-12_Cable_Management_V1_assembled.png)

## Files

| Part | STL | OpenSCAD entry point | CAD preview |
| --- | --- | --- | --- |
| Base | [STL](stl/DE06-12_Cable_Management_V1_base.stl) | [DE06-12_Cable_Management_V1_base.scad](cad/DE06-12_Cable_Management_V1_base.scad) | [preview](images/DE06-12_Cable_Management_V1_base_preview.png) |
| Cover (lid) | [STL](stl/DE06-12_Cable_Management_V1_lid.stl) | [DE06-12_Cable_Management_V1_lid.scad](cad/DE06-12_Cable_Management_V1_lid.scad) | [preview](images/DE06-12_Cable_Management_V1_lid_preview.png) |

- Shared parametric geometry: [enclosure.scad](cad/enclosure.scad); [logo dependency](cad/aegis-protect-logo-c.svg) (original AEGIS Protect logo, recessed into the outer front face of the cover)
- [Model metadata](model.json), [changelog](CHANGELOG.md), [validation record](VALIDATION.md), [third-party notices](THIRD_PARTY_NOTICES.md)
- Handover render of the STL files: [assembled](images/DE06-12_Cable_Management_V1_assembled.png)

## Design

- External assembled size 66 × 84 × 38 mm; base 3 mm, wall 2 mm, front 2.4 mm, corner radius 5 mm.
- 20 side slots (10 per side), nominal 3 × 22 mm each; geometric opening area 1,320 mm². Effective airflow and temperature are unverified. Keep side openings free, including if used alongside the compact [Wall-Mount Enclosure V2](../wall-mount-enclosure/README.md). This design is superseded; the current extended alternative is the [Wall-Mount Enclosure with Cable Storage V1](../wall-mount-enclosure-cable-storage/README.md).
- Two side cover screws; original AEGIS logo recessed.
- Separate matching wall cover for the intact factory cable; no exposed mains terminals, splices, plug storage or electrical junctions inside.
- Open-topped oblong guide 40 × 54 mm, nominal outside end radius 20 mm, height 22 mm. Use only loose routing without tension; actual bend radius and cable capacity unverified. Do not force excess cable into the box. Not approved for storage of an energized cord; a qualified electrical professional must confirm allowable routing and thermal behavior before any powered application.
- Rear-open top and bottom notches 16 mm wide, original plug stays attached.
- Two wall screw holes at (-20,-34), (20,34) mm. If used next to the compact [Wall-Mount Enclosure V2](../wall-mount-enclosure/README.md), do not obstruct its side vents.

## Print settings

Unfilled PETG for unpowered prototypes, 1.75 mm filament, 0.4 mm nozzle, 0.20 mm layers, 4 walls, 30% infill, no brim. Supports are off provisionally: no supports are specified, and bridges, screw bores and the recessed logo have to be inspected in the slicer. Both STLs are already in the documented print orientation (base wall face down, cover front face down with the cavity upward). No print has been made and nothing has been measured. The estimates below are generated from `model.json` by the repository tooling.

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
| base | 34.42 g | 29.46 g / 9.65 m | 2h 13m 53s | EUR 0.59 | not measured | not measured |
| lid | 35.07 g | 32.56 g / 10.66 m | 3h 2m 23s | EUR 0.65 | not measured | not measured |
| **Total** | 69.49 g | 62.02 g / 20.31 m | 5h 16m 16s | EUR 1.24 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 25 mm; lid: 35 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

CAD: [`cad/DE06-12_Cable_Management_V1_base.scad`](cad/DE06-12_Cable_Management_V1_base.scad) and [`cad/DE06-12_Cable_Management_V1_lid.scad`](cad/DE06-12_Cable_Management_V1_lid.scad) are the export entry points. They share [`cad/enclosure.scad`](cad/enclosure.scad) and the original AEGIS logo SVG; no third-party CAD is incorporated (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).

```sh
openscad -o DE06-12_Cable_Management_V1_base.stl cad/DE06-12_Cable_Management_V1_base.scad
openscad -o DE06-12_Cable_Management_V1_lid.stl cad/DE06-12_Cable_Management_V1_lid.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md).

## Sources

Manufacturer reference: [Jablotron DE06-12 installation instructions](https://portal.jablotron.com/de/file/962/de06-12_de_mzz22604.pdf). Manufacturer enclosure protection and approvals do not transfer. User photos used to estimate geometry; not redistributed. See [VALIDATION.md](VALIDATION.md).

## Limitations

Experimental, unpowered mechanical fit prototype only. This is not an electrical enclosure: no electrical safety, insulation, thermal, ventilation, flame, IP, strain-relief or mains approval exists, and manufacturer approvals of the original product do not transfer. Fit over the original product and cable, ventilation and temperature, cable routing and bend radius, fastener lengths, mounting-slot positions and printability are all unverified. Photo-derived positions are estimates.

## Status and licence

Status: Superseded (previously Experimental) by the [Wall-Mount Enclosure with Cable Storage V1](../wall-mount-enclosure-cable-storage/README.md). This is a lifecycle marker, not a validation result: no print, fit, ventilation or thermal test was ever recorded for this design.

Hardware source: CERN-OHL-S-2.0. AEGIS Protect marks are not licensed as trademarks by the hardware license. Jablotron and DE06-12 identify the intended compatibility only; this is an independent accessory, not a manufacturer product or endorsement.
