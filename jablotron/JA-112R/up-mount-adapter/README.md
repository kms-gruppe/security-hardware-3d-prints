# Jablotron JA-112R – Flush-Mount Box Adapter

**V8 · v0.8.0-alpha · Experimental design**

![CAD preview of V8](images/JA112R_UP-Montageadapter_V8_preview.png)

A one-piece 3D-printable mounting adapter designed for the Jablotron JA-112R BUS radio module in its PLV-JA111R housing. It covers an existing low-voltage flush-mounted wall box (for example, a former TAE telephone outlet) while providing a continuous backing surface, side guides and a generous cable access opening.

## Files

| File | Purpose |
| --- | --- |
| [JA112R_UP-Montageadapter_V8.stl](stl/JA112R_UP-Montageadapter_V8.stl) | Printable V8 mesh, in millimetres |
| [JA112R_UP-Montageadapter_V8.scad](cad/JA112R_UP-Montageadapter_V8.scad) | Editable parametric OpenSCAD source |
| [model.json](model.json) | Design metadata used by the build and validation scripts |
| [CHANGELOG.md](CHANGELOG.md) | Revision history |
| [VALIDATION.md](VALIDATION.md) | Digital checks and pending physical tests |

## Design features

- 90 × 90 mm cover with 4 mm corner radius and a nominal 0.6 mm front-edge bevel.
- Straight full-height backing for the radio module; no rounded top corners.
- 60 mm nominal vertical wall-box fixing pitch, with two recessed slots.
- 44 mm internal guide width for the nominal 43 mm wide housing.
- Low side locating lips and two interrupted bottom stops; original fasteners must secure the module.
- 20 mm lower clearance for cable routing and access.
- Centred 38 × 32 mm rounded cable opening, intended to accommodate two BUS cables where their bend radius and the actual housing entry allow it.

## Dimensions

| Parameter | Value |
| --- | ---: |
| Overall width × height × max. depth | 90 × 180 × 7 mm |
| Cover | 90 × 90 mm |
| Backing thickness | 4 mm |
| Cover corner radius | 4 mm |
| Neck width | 48 mm |
| Housing nominal width × height × depth | 43 × 160 × 23 mm |
| Device side clearance | 0.5 mm per side nominal |
| Guide width × height | 2 × 3 mm |
| Guide length | 64 mm |
| Lower free space | 20 mm |
| Wall-box fixing pitch | 60 mm, assumed |
| Wall-box slots | 4.2 × 9 mm |
| Cable opening | 38 × 32 mm, R4 |
| Lower device pilot | Ø 2.8 mm, provisional |
| Upper device slot | 4.2 × 9 mm, provisional |

The housing outer dimensions are recorded in the existing design source with reference to the PLV-JA111R documentation (MLR53301). The actual device fixing positions were estimated from reference photographs, not a dimensioned manufacturer drawing. Measure them on the hardware before use. The lower wall-box screw lies below the device footprint in V8 and may be visible.

## Suggested print settings

| Setting | Recommendation |
| --- | --- |
| Material | Non-carbon-filled PETG (white suggested) |
| Layer height | 0.20 mm |
| Perimeters | 5 |
| Infill | 40% |
| Supports | Normally none; verify in slicer |
| Orientation | Rear face flat on the build plate |

These are starting settings, not validated mechanical specifications. Check extrusion, dimensional accuracy and screw-head fit. Do not use the printed part as the structural fastener for the module.

## Installation considerations

This is an experimental accessory for low-voltage installation boxes only, not a mains-voltage cover or a certified enclosure. Do not place it over live mains wiring or a connected telephone network. Ensure any reused cable is disconnected and tested by a competent person. Isolate the alarm system in accordance with the manufacturer's instructions before wiring.

Check the box pitch, available wall area, enclosure variant, device fixing positions, suitable screws and anchors, access to the release latch, cable routing and strain relief before installation. The original module and its tamper protection must remain fully functional. The adapter must not hold or bridge a tamper actuator in a way that defeats removal detection. Confirm secure mounting and functional radio/BUS operation after installation with a competent installer.

Do not deploy the alpha revision as part of an operational or certified security installation until physical fit, retention, tamper operation and applicable requirements have been independently validated.

## Rebuild or customise

Open `cad/JA112R_UP-Montageadapter_V8.scad` in [OpenSCAD](https://openscad.org/). Change the parameters at the top of the file, render (F6), and export STL. Or run from this directory:

```sh
openscad --export-format=binstl -o stl/JA112R_UP-Montageadapter_V8.stl cad/JA112R_UP-Montageadapter_V8.scad
```

The published CAD and STL include the AEGIS Protect logo. There is no official logo-free build. The name and logo are trademarks, and CERN-OHL-S-2.0 does not grant any right to use them. The licence's rights to modify the hardware design are unchanged. The logo must not affect fit, strength or printability.

The origin is at the centre of the bottom edge of the cover. X is horizontal, Y points upward, and Z points away from the wall. The device footprint spans Y = 20–180 mm. Check the effect of every parameter change on hole clearances and mounting strength. Repository build commands are in the root [automation guide](../../../docs/AUTOMATION.md).

## Status and licence

The V8 STL is a digitally checked, watertight single body. Its physical fit, mechanical strength, cable access and tamper operation are not yet confirmed. See [VALIDATION.md](VALIDATION.md).

Hardware design (CAD, STL and this design's documentation): CERN-OHL-S-2.0; see the repository [LICENSE](../../../LICENSE) and [notices](../../../NOTICE.md). Repository tooling is under the MIT Licence. Independent accessory; no manufacturer approval or certification is claimed.
