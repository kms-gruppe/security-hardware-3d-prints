# Raspberry Pi 5 – Compact Enclosure V2

**V2 · v0.2.0-alpha · Experimental design · Physical and thermal validation pending**

Independent two-part indoor low-voltage enclosure designed for Raspberry Pi 5 with the original Active Cooler installed. Intended for 4 GB and 8 GB variants; fit has not been verified on actual hardware. Not a Raspberry Pi product or endorsement. No IP, electrical safety, thermal or fire rating is claimed.

> **Experimental, unverified.** No print, fit, wall-mount retention, ventilation or thermal test has been recorded. Physical and thermal validation are pending. Indoor low-voltage prototype use only; do not rely on it in an operational security installation.

![Actual STL geometry, assembled](images/Raspberry_Pi_5_Compact_Enclosure_V2_assembled.png)

## Files

| Part | STL | CAD | Preview |
| --- | --- | --- | --- |
| Base | [STL](stl/Raspberry_Pi_5_Compact_Enclosure_V2_base.stl) | [OpenSCAD](cad/Raspberry_Pi_5_Compact_Enclosure_V2_base.scad) | [preview](images/Raspberry_Pi_5_Compact_Enclosure_V2_base_preview.png) |
| Lid | [STL](stl/Raspberry_Pi_5_Compact_Enclosure_V2_lid.stl) | [OpenSCAD](cad/Raspberry_Pi_5_Compact_Enclosure_V2_lid.scad) | [preview](images/Raspberry_Pi_5_Compact_Enclosure_V2_lid_preview.png) |

Shared source: [enclosure.scad](cad/enclosure.scad), [original logo](cad/aegis-protect-logo-c.svg). [Model metadata](model.json), [validation record](VALIDATION.md), [changelog](CHANGELOG.md), [third-party notices](THIRD_PARTY_NOTICES.md). [Exploded STL render](images/Raspberry_Pi_5_Compact_Enclosure_V2_exploded.png), [rear render](images/Raspberry_Pi_5_Compact_Enclosure_V2_rear.png), [USB/LAN face](images/Raspberry_Pi_5_Compact_Enclosure_V2_ports.png).

## Design

- Main body 96 × 66 × 32 mm, overall 96 × 90 × 32 mm including integral wall mounting ears, corner radius 4 mm, wall 2 mm, base and lid 2.5 mm. No printed clip or snap joint; flat lid located by four screws. Board underside sits 5 mm above internal floor. Four M2.5 screw pilot posts at the nominal 58 × 49 mm pattern. PCB envelope 85 × 56 × 1.6 mm, with rounded corners; board thickness is nominal.
- Active Cooler reference envelope 63.5 × 42.5 × 13.7 mm. Conservative modeled cooler top at Z=22.8 mm; lid underside Z=29.5 mm, giving 6.7 mm nominal clearance. Cooler location and intake position are inferred from the manufacturer drawings and must be checked on the actual device.
- Seven rounded 4 × 38 mm fan grille slots on 5.6 mm pitch, two 3 × 28 mm additional top slots, 22 side slots 3.2 × 15 mm and 12 rounded 3 × 6 mm floor slots. Total geometric opening area about 2,453 mm², not a measured airflow rating. Use nonconductive adhesive feet for desk use or four separate 5 mm spacers behind the mounting ears for wall use, to keep the bottom vents clear. Do not cover side or lid vents.
- Separate USB-C and two micro-HDMI cutouts. Three individual USB/LAN windows (the earlier V1 handover had one shared top-open aperture): LAN 17.8 × 21.5 mm, two USB-stack windows 14.8 × 21.5 mm each, with vertical webs and a 2 mm top rail. Window centres along Y are 10.2, 29.1 and 47 mm. Inspect bridges in slicer; actual plug fit remains unverified. Power/status access and microSD slot with floor finger relief at the opposite short edge. Actual connector shells, cable overmolds, insertion path and button operation not verified.
- Optional GPIO side exit, FFC lid slot and RTC side exit are parametrized and disabled in the supplied STLs. Enabled variants are not validated; confirm cable routing and connector position before generating them. No HAT or NVMe compatibility claimed.
- Original AEGIS Protect logo recessed into the lid; no independent new product branding.
- Four integral bed-flat wall-mount ears, 4 mm thick, Ø4.5 mm clearance holes, Ø12 mm rounded ends. Hole centres in CAD board-origin coordinates: (12,67), (74,67), (55,-11), (76,-11) mm. Relative to the full outside bounding rectangle lower-left corner: (16.5,84), (78.5,84), (59.5,6), (80.5,6) mm. Offset lower ears avoid USB-C/HDMI cable area. Use four 5 mm nonconductive spacers with suitable washers and fasteners for the substrate; keep all vents unobstructed. Wall retention and actual cable clearances remain untested. `wall_mount=false` provides a parametric no-ear base; that optional export is not supplied or validated. No TH35 or NVMe compatibility claimed. The handover reports the lid geometry and STL bytes as unchanged from the earlier V1 handover. V1 was never committed to or released from this repository, so that statement cannot be verified here; the lid checksum is listed in [VALIDATION.md](VALIDATION.md).

## Hardware and trial assembly

For wall use, additionally select four suitable nominal 4 mm wall screws, washers, anchors as required by the substrate and four 5 mm spacers (not included as printed parts). Do not overtighten the ears. With power disconnected, mount and verify stability before installing cables. Use four M2.5 thread-forming screws suitable for plastic and the PCB mounting holes (nominal 5 mm length, subject to fit), plus four approximately 2.5 × 8 mm thread-forming screws for the lid. Lid clearance holes are 2.9 mm, trial pilots 2.15 mm; board pilots are 2.1 mm. Verify screw type, length, head diameter, thread engagement and underside clearance before assembly. Do not force machine screws into unthreaded plastic or let screws damage the board. No inserts included. With power disconnected, mount the original Active Cooler in accordance with Raspberry Pi instructions, check protruding pins and components, install the board, verify all connectors/card access and attach the lid without preloading the board. Check airflow before operation. Use only appropriate low-voltage equipment and avoid conductive filament.

## Print settings

Unfilled PETG, 1.75 mm filament, 0.4 mm nozzle, 0.20 mm layers, 4 walls, 30% infill. Base exterior floor down; lid interior down, engraved exterior up. Both STLs are already in print orientation. Supports off provisionally; inspect the 17.8 mm LAN bridge, 14.8 mm USB bridges, 13.8 mm USB-C bridge and 11.6 mm HDMI bridges, SD/button opening, vent bridges and pilot holes in the slicer. Use supports if required and recompute the estimates. Brim off in the reference settings. No print has been measured. The estimates below are generated from `model.json` by the repository tooling.

<!-- BEGIN GENERATED BOM -->
## Bill of materials (BOM)

The bill of materials is mandatory for every design. It is generated from `model.json` and lists nominal selections taken from the design documentation and CAD. Mechanical components and operating accessories are listed separately. **No item has been physically verified.** Specifications without an Unconfirmed marker are nominal design recommendations, not physically validated selections. A complete BOM is not evidence of fit, retention or safety.

**9 item(s) are marked Unconfirmed:** their specification, length, dimensions or quantity are not established. Check them on the real parts before buying or assembling.

### Printed parts

| Part | Qty | Note |
| --- | ---: | --- |
| base | 1 |  |
| lid | 1 |  |

### Required components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `pcb-screws` | PCB screws, M2.5 thread-forming | Fastener | 4 | M2.5 thread-forming screws suitable for plastic, nominal 5 mm length, into the Ø2.1 mm board pilots (58 × 49 mm pattern). | always | **Unconfirmed (length, head):** Length subject to fit; verify head diameter, thread engagement and that no tip protrudes. |
| `lid-screws` | Lid screws, thread-forming | Fastener | 4 | Thread-forming screws approximately 2.5 × 8 mm; Ø2.9 mm lid clearance holes, Ø2.15 mm trial pilots. | always | **Unconfirmed (specification, length):** The README gives an approximate size and trial pilot diameters; verify type, length and engagement. |
| `raspberry-pi-5` | Raspberry Pi 5 | Host device | 1 | 4 GB or 8 GB variant intended. | always | **Unconfirmed (compatibility):** Fit has not been verified on actual hardware. |
| `active-cooler` | Raspberry Pi Active Cooler | Host device | 1 | Official Active Cooler, installed with its own hardware according to Raspberry Pi instructions. | always | **Unconfirmed (position):** Cooler location and intake position are inferred from the manufacturer drawings. |

### Optional components

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `wall-screws` | Wall screws | Fastener | 4 | Suitable nominal 4 mm wall screws through the Ø4.5 mm holes in the 4 mm mounting ears. | Wall mounting | **Unconfirmed (specification, length):** Type and length depend on the substrate and the 5 mm spacer stack; not specified. |
| `wall-washers` | Washers for the wall screws | Fastener | 4 | Washers suited to the wall screws and the ears. | Wall mounting | **Unconfirmed (specification):** Not specified. |
| `wall-spacers` | Non-conductive wall spacers, 5 mm | Hardware | 4 | Nominal design recommendation: non-conductive spacers, outside diameter 10 mm, bore 4.5 mm, height 5 mm, behind the mounting ears to keep the bottom vents clear. Not supplied as printed parts. The 4.5 mm bore matches the Ø4.5 mm ear holes (CAD ear_hole) and the nominal 4 mm wall screws; spacer height matches the documented 5 mm ventilation gap. | Wall mounting (needed in that configuration) | Nominal design recommendation; not physically verified |
| `wall-anchors` | Wall anchors | Installation material | as required | Anchors as required by the substrate. | Wall mounting, where the substrate requires anchors | **Unconfirmed (quantity, specification):** Depends on substrate; up to one per wall screw. |
| `adhesive-feet` | Self-adhesive rubber feet, Ø8 × 5 mm | Hardware | 4 | Nominal design recommendation: four self-adhesive rubber feet, Ø8 × 5 mm, to keep the bottom vents clear in desk use. | Desk use | Nominal design recommendation; not physically verified |

### Operating accessories

Power supplies, connection cables, memory cards and similar accessories, listed separately from the mechanical assembly. They are not required to print or assemble the parts.

| ID | Item | Type | Qty | Specification | When needed | Confirmation |
| --- | --- | --- | ---: | --- | --- | --- |
| `usb-c-power-supply` | USB-C power supply | Operational accessory | 1 | A USB-C power supply suitable for Raspberry Pi 5, used with the enclosure's USB-C opening. The design documentation requires appropriate low-voltage equipment and does not name a particular supply. Purpose: Power the hosted Raspberry Pi 5. | always | **Unconfirmed (specification):** No particular wattage, connector overmold or cable is specified. Plug clearance through the USB-C opening is not verified. |
| `boot-media` | Boot media (microSD) | Operational accessory | 1 | A microSD card or other boot media used with the enclosure's microSD slot and floor finger relief. The design claims no HAT or NVMe compatibility, so an SSD is not a documented accessory. Purpose: Boot and store the hosted Raspberry Pi 5. | always | **Unconfirmed (specification):** Capacity, speed class and the actual card/slot fit are not specified or verified. |

### Dependencies on other designs in this repository

None.

- No HAT, NVMe or TH35 compatibility is claimed.
- Newly stated foot and spacer sizes are nominal design recommendations, not physically validated.
<!-- END GENERATED BOM -->

<!-- BEGIN GENERATED PRINT INFO -->
## Print information

Print information is mandatory for every design. The settings below are the reference values for the estimate; they are not validated by a physical print.

| Setting | Value |
| --- | --- |
| Recommended material | PETG – Unfilled nonconductive PETG for an indoor low-voltage prototype; thermal suitability not verified. |
| Filament diameter | 1.75 mm |
| Nozzle diameter | 0.4 mm |
| Layer height | 0.2 mm |
| Wall count | 4 |
| Infill | 30% |

Reference settings; slicer estimates pending pinned pipeline. Slice parts separately in supplied orientation.

| Part | Print orientation | Slicer rotation | Supports | Brim |
| --- | --- | --- | --- | --- |
| base | Exterior floor down | none (STL as committed) | none. Provisional reference setting; inspect 17.8 mm LAN and 14.8 mm USB bridges, other openings and screw bosses. Add supports and recompute estimates if required. | none |
| lid | Interior lid face down; engraved exterior upward | none (STL as committed) | none. Flat lid; no supports expected. Physical print not tested. | none |

| Part | Theoretical solid mass (100% infill) | Slicer estimate: filament | Slicer estimate: print time | Estimated material cost | Measured filament | Measured print time |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| base | 38.08 g | 35.13 g / 11.50 m | 3h 39m 24s | EUR 0.70 | not measured | not measured |
| lid | 16.13 g | 14.24 g / 4.66 m | 1h 5m 57s | EUR 0.28 | not measured | not measured |
| **Total** | 54.21 g | 49.37 g / 16.16 m | 4h 45m 21s | EUR 0.99 | not measured | not measured |

The **Total** row is the sum of 2 separately sliced parts (one slicer job per part), not a combined print plate. Total print time and material are not the result of slicing all parts together.

- **Slicer orientation check:** the sliced object height matches the STL height in the documented orientation (base: 29.6 mm; lid: 2.4 mm). The STL files are never rotated or modified.
- **Slicer estimate:** PrusaSlicer 2.8.1, profile "AEGIS reference FFF 0.4 mm nozzle / 1.75 mm filament" v1.0.0 ([`slicer/reference-profile.ini`](../../../slicer/reference-profile.ini) with [`slicer/materials/PETG.ini`](../../../slicer/materials/PETG.ini)) and the settings above. Each part is sliced as a separate job, including one skirt loop; the total is the sum of the parts. Computed by `scripts/slice_models.py` from the committed STL. It is an estimate, not a measured value.
- **Estimated material cost:** slicer filament mass × EUR 20/kg reference price. Not a quote.
- **Theoretical solid mass:** mesh volume × PETG density (1.27 g/cm³). It is neither a slicer estimate nor a measured weight.
- **Measured values:** "not measured" until a printed part has been weighed and timed and the result has been recorded in `model.json`.
<!-- END GENERATED PRINT INFO -->

## Source and build

CAD: [`cad/Raspberry_Pi_5_Compact_Enclosure_V2_base.scad`](cad/Raspberry_Pi_5_Compact_Enclosure_V2_base.scad) and [`cad/Raspberry_Pi_5_Compact_Enclosure_V2_lid.scad`](cad/Raspberry_Pi_5_Compact_Enclosure_V2_lid.scad) are the export entry points. They share [`cad/enclosure.scad`](cad/enclosure.scad) and the original AEGIS logo SVG.

```sh
openscad -o Raspberry_Pi_5_Compact_Enclosure_V2_base.stl cad/Raspberry_Pi_5_Compact_Enclosure_V2_base.scad
openscad -o Raspberry_Pi_5_Compact_Enclosure_V2_lid.stl cad/Raspberry_Pi_5_Compact_Enclosure_V2_lid.scad
```

The committed STL files are the approved handover files, kept byte for byte (SHA-256 in [VALIDATION.md](VALIDATION.md)). Repository CI rebuilds both parts with the pinned OpenSCAD and compares the geometry within the tolerances in [docs/VALIDATION_STANDARD.md](../../../docs/VALIDATION_STANDARD.md); see [docs/AUTOMATION.md](../../../docs/AUTOMATION.md).

## References

- [Official Raspberry Pi 5 mechanical drawing](https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf)
- [Official Active Cooler mechanical drawing](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf)
- [Official Active Cooler product page](https://www.raspberrypi.com/products/active-cooler/)

Reference drawings state that dimensions are approximate and not for production data. This independent CAD was written against nominal dimensions, not manufacturer CAD or an upstream case. See THIRD_PARTY_NOTICES.md.

## Limitations

Experimental indoor low-voltage only; no IP rating, thermal rating, flame rating or load rating. Actual board fit, connector and plug fit, wall-mount retention, 5 mm spacer clearance, airflow, temperature under load, WLAN impact and printability remain unverified. Connector and cooler envelopes are inferred from manufacturer drawings and are not manufacturer CAD.

## Licence and status

Status: Experimental. Physical and thermal validation are pending; fitment and thermal reports are welcome via the issue forms (the tracking issue is linked in the pull request).

Hardware: CERN-OHL-S-2.0. Original AEGIS Protect marks remain trademarks, not licensed as trademarks by CERN-OHL-S-2.0. Raspberry Pi names identify intended compatibility only. Experimental; see VALIDATION.md. No suitability for operational security installations has been established.
