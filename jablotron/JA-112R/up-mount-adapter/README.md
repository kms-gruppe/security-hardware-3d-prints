# Jablotron JA-112R – Flush-Mount Box Adapter

**V10 · v0.10.0-alpha · Experimental design**

![CAD preview of V10](images/JA112R_UP-Montageadapter_V10_preview.png)

A one-piece 3D-printable adapter for the JA-112R BUS radio module in its PLV-JA111R housing, covering a disconnected low-voltage flush-mounted device box (for example a former TAE outlet). Not manufacturer-approved or certified.

## Status

Status: Experimental. On 2026-12-07 the repository owner recorded a successful print and confirmed physical fitment on the original hardware. Wall mounting has not been performed. Mounting, tamper protection and functional validation remain outstanding. The 80/82 mm housing pitch discrepancy was not reported and is not resolved. See [VALIDATION.md](VALIDATION.md).

## Files

- [STL](stl/JA112R_UP-Montageadapter_V10.stl)
- [OpenSCAD source](cad/JA112R_UP-Montageadapter_V10.scad) and [logo dependency](cad/aegis-protect-logo-c.svg)
- [Model metadata](model.json), [changelog](CHANGELOG.md), [validation record](VALIDATION.md)
- [Front view](images/JA112R_UP-Montageadapter_V10_front.png) and [rear view](images/JA112R_UP-Montageadapter_V10_rear.png)

## Dimensions

| Parameter | Value |
| --- | ---: |
| Overall width × height × max. depth | 90 × 193 × 7 mm |
| Cover | 90 × 90 mm, R4 |
| Backing thickness | 4 mm |
| Neck width | 48 mm |
| Guide inner width | 44 mm |
| Housing nominal width × height × depth | 43 × 160 × 23 mm |
| Device bottom above cover bottom | 33 mm |
| Box fixing pitch (horizontal and vertical) | 60 mm nominal |
| Exposed box screw holes | Ø 4.2 mm, countersink Ø 8 mm nominal |
| Shared upper box fixing | Ø 4.2 mm, no countersink |
| Hidden upper wall anchor slot | 4.2 × 9 mm |
| Cable opening | 38 × 32 mm, R4 |
| Logo | 46 mm wide, 0.8 mm relief |
| Rear centering collar | None; flat back |

Origin: centre of bottom edge of cover, X horizontal, Y upwards, Z away from wall. The two measured housing offsets (42 and 122 mm from bottom) were used; their calculated pitch of 80 mm conflicts with a separately reported 82 mm measurement. Check on the actual device. The box screw spacing is assumed, not measured.

## Installation concept

For a vertically oriented 60 mm box, the lower original housing fixing (tamper segment) shares the upper box screw at Y=75 mm; the upper original housing fixing passes through the hidden adapter slot at Y=155 mm into a suitable wall anchor. The lower box screw at Y=15 mm secures the adapter. Horizontal box screw holes at X=±30 mm, Y=45 mm are additional options, not a guarantee of compatibility. A horizontal-only box has no upper shared anchor: an independent lower housing fixing must be designed and verified before use. Verify that the box screw fits the original 3 mm housing slot and that the tamper segment remains effective. Never enlarge or bypass the original tamper feature. Select fasteners according to actual housing, box and wall; check wiring before drilling. The printed part must not be the sole structural fastening.

## Suggested print settings

Non-carbon-filled PETG (white suggested), 0.20 mm layers, 5 perimeters, 40% infill. Print flat rear face down. Supports are not expected to be necessary for this geometry; verify in slicer. These are unvalidated starting settings. The guides position the housing; do not force it into place.

<!-- BEGIN GENERATED BOM -->
## Bill of materials (BOM)

The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. Mechanical components and operating accessories are listed separately. **No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.

**7 item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.

### Printed parts

| Part | Qty | Note |
| --- | ---: | --- |
| jablotron-ja112r-up-mount-adapter | 1 |  |

### Required components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `lower-box-screw` | Device-box screw, lower position | Fastener | 1 | Screw matching the device-box thread, through the Ø4.2 mm hole with nominal Ø8 mm countersink in the 4 mm plate at Y=15 mm. | Vertically oriented 60 mm device box (documented configuration) | **Unconfirmed (specification, length, head):** Thread, head and length depend on the actual box and are not specified by the design. |
| `shared-box-screw` | Shared upper device-box screw | Fastener | 1 | Passes through the original lower housing fixing (tamper segment) and the adapter's Ø4.2 mm clearance hole (no countersink) at Y=75 mm into the box. | Vertically oriented 60 mm device box (documented configuration) | **Unconfirmed (specification, diameter, length, compatibility):** No screw size is fixed. It must fit the original 3 mm housing slot and the box thread, and the tamper segment must stay effective; not verified. |
| `upper-wall-screw` | Upper housing wall screw | Fastener | 1 | Through the original upper housing fixing and the hidden 4.2 × 9 mm adapter slot at Y=155 mm, into the substrate (and into a wall plug where the substrate requires one). | Always required (upper housing fixing of the original JA-112R). | **Unconfirmed (specification, length, head):** Select for the original housing slot, head clearance and substrate; not specified. |
| `ja112r-housing` | Jablotron JA-112R in PLV-JA111R housing | Host device | 1 | Intact original housing (nominal 43 × 160 × 23 mm); both original mounting points used. Never enlarge or bypass the original tamper feature. | always | **Unconfirmed (dimensions):** Housing hole pitch: the calculated 80 mm conflicts with a separately reported 82 mm; check on the actual device. |
| `device-box` | Flush-mounted device box | Installation material | 1 | Existing disconnected low-voltage flush-mounted device box (for example a former TAE outlet) with 60 mm fixing pitch. | always | **Unconfirmed (dimensions, compatibility):** The 60 mm box screw spacing is assumed, not measured. No universal box compatibility is claimed. |

### Optional components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `upper-wall-anchor` | Wall plug for the upper housing screw | Installation material | 1 | Suitable wall plug for the upper housing screw and the substrate. | Only where the substrate requires an anchor for the upper housing screw. | **Unconfirmed (specification):** Depends on substrate and screw; no size is specified. |
| `horizontal-box-screws` | Device-box screws, horizontal positions | Fastener | 2 | Screws matching the box thread through the Ø4.2 mm holes with nominal Ø8 mm countersink at X=±30 mm, Y=45 mm. | Additional horizontal box fixing | **Unconfirmed (specification, length, compatibility):** Additional option only, not a guarantee of compatibility. A horizontal-only box has no shared upper anchor: an independent lower housing fixing must be designed and verified before use. |

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

None.

### Dependencies on other designs in this repository

None.

- Use only a disconnected low-voltage box, not a live mains or telephone installation. The printed part must not be the sole structural fastening.
- The original Jablotron housing tamper function must stay effective. Never enlarge or bypass the original tamper feature. Select the shared upper box screw so that the tamper segment remains effective.
<!-- END GENERATED BOM -->

<!-- BEGIN GENERATED PRINT INFO -->
## Print information

Print information is mandatory for every design. The settings below are the reference values for the estimate; they are not validated by a physical print.

| Setting | Value |
| --- | --- |
| Recommended material | PETG – Non-carbon-filled PETG, white suggested (design README). |
| Filament diameter | 1.75 mm |
| Nozzle diameter | 0.4 mm |
| Layer height | 0.2 mm |
| Wall count | 5 |
| Infill | 40% |

Reference values for the slicer estimate: PETG, 0.2 mm layers, 5 walls, 40% infill, as in the design README (unvalidated starting settings). Filament diameter (1.75 mm) and nozzle diameter (0.4 mm) are the repository reference values; the README does not state them. No brim.

| Part | Print orientation | Slicer rotation | Supports | Brim |
| --- | --- | --- | --- | --- |
| jablotron-ja112r-up-mount-adapter | Flat rear face down, as exported (the STL's Z=0 plane is the rear face). | none (STL as committed) | none. README: supports are not expected to be necessary for this geometry; verify in the slicer. | none |

| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| jablotron-ja112r-up-mount-adapter | 60.59 g | 44.65 g / 14.62 m | 3h 25m 4s | EUR 0.89 | not measured | not measured |

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (jablotron-ja112r-up-mount-adapter: 7 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. The job includes one skirt loop. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Safety and licence

Use only a disconnected low-voltage box, not a live mains or telephone installation. Isolate the BUS according to manufacturer instructions before work. Verify secure retention, removal and housing tamper, cable routing, service access, material suitability and radio/BUS operation with a competent installer before operational use. A print and fitment on the original hardware were recorded on 2026-12-07; wall mounting, tamper protection and functional validation remain outstanding. No universal box compatibility, certification or manufacturer endorsement is claimed.

Hardware: CERN-OHL-S-2.0, see [LICENSE](../../../LICENSE) and [NOTICE](../../../NOTICE.md). AEGIS Protect branding remains subject to separate trademark rights; hardware modification rights are unchanged. No official logo-free build is provided.

Rebuild and validate using [the repository automation guide](../../../docs/AUTOMATION.md).
