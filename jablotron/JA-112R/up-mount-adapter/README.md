# Jablotron JA-112R – Flush-Mount Box Adapter

**V10 · v0.10.0-alpha · Experimental design**

![CAD preview of V10](images/JA112R_UP-Montageadapter_V10_preview.png)

A one-piece 3D-printable adapter for the JA-112R BUS radio module in its PLV-JA111R housing, covering a disconnected low-voltage flush-mounted device box (for example a former TAE outlet). Not manufacturer-approved or certified.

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

## Safety and licence

Use only a disconnected low-voltage box, not a live mains or telephone installation. Isolate the BUS according to manufacturer instructions before work. Verify secure retention, removal and housing tamper, cable routing, service access, material suitability and radio/BUS operation with a competent installer before operational use. All physical checks remain open. No universal box compatibility, certification or manufacturer endorsement is claimed.

Hardware: CERN-OHL-S-2.0, see [LICENSE](../../../LICENSE) and [NOTICE](../../../NOTICE.md). AEGIS Protect branding remains subject to separate trademark rights; hardware modification rights are unchanged. No official logo-free build is provided.

Rebuild and validate using [the repository automation guide](../../../docs/AUTOMATION.md).
