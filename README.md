# Security Hardware 3D Prints

![Security Hardware 3D Prints](github/preview-image/preview-light.png)

[![Hardware licence: CERN-OHL-S-2.0](https://img.shields.io/badge/Hardware%20licence-CERN--OHL--S--2.0-blue)](LICENSE)
[![Tooling licence: MIT](https://img.shields.io/badge/Tooling%20licence-MIT-yellow)](LICENSES/MIT.txt)
[![Status: experimental](https://img.shields.io/badge/Status-experimental-orange)](#project-status)

**Open-source mounting adapters, brackets and practical 3D-printable accessories for security and alarm systems like JABLOTRON, AJAX Systems, ReconEyez by Vosker and more.**

An AEGIS Protect initiative to share useful, repairable and adaptable hardware designs with installers, makers and the security community.

## Available designs

<!-- BEGIN GENERATED MODEL INDEX -->
| Manufacturer | Device | Design | Revision | Status | Material | Filament (est.) | Print time (est.) | Material cost (est.) |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| Espressif | ESP32-DevKitC V4 | [DIN Rail Enclosure](espressif/ESP32-DevKitC-V4/din-rail-enclosure/README.md) | V1 / `v0.1.0-alpha` | Experimental | PETG | 39.25 g / 12.85 m (sum of 2 separately sliced parts) | 3h 53m 1s (sum of 2 separately sliced parts) | EUR 0.79 (sum of 2 separately sliced parts) |
| Generic | TH35/7.5 | [Universal TH35 DIN Rail Mount](generic/TH35/din-rail-mount/README.md) | V1 / `v0.1.0-alpha` | Experimental | PETG | 17.04 g / 5.58 m (sum of 2 separately sliced parts) | 1h 32m 25s (sum of 2 separately sliced parts) | EUR 0.34 (sum of 2 separately sliced parts) |
| Jablotron | DE06-12 | [Wall-Mount Enclosure](jablotron/DE06-12/wall-mount-enclosure/README.md) | V2 / `v0.2.0-alpha` | Physically tested | PETG | 57.61 g / 18.86 m (sum of 2 separately sliced parts) | 5h 12m 32s (sum of 2 separately sliced parts) | EUR 1.15 (sum of 2 separately sliced parts) |
| Jablotron | DE06-12 | [Wall-Mount Enclosure with Cable Storage](jablotron/DE06-12/wall-mount-enclosure-cable-storage/README.md) | V1 / `v0.1.0-alpha` | Experimental | PETG | 99.00 g / 32.41 m (sum of 2 separately sliced parts) | 8h 36m 20s (sum of 2 separately sliced parts) | EUR 1.98 (sum of 2 separately sliced parts) |
| Jablotron | JA-112R | [Flush-Mount Box Adapter](jablotron/JA-112R/up-mount-adapter/README.md) | V10 / `v0.10.0-alpha` | Experimental | PETG | 44.65 g / 14.62 m | 3h 25m 4s | EUR 0.89 |
| Raspberry Pi | Raspberry Pi 5 | [Compact Enclosure](raspberry-pi/Raspberry-Pi-5/compact-enclosure/README.md) | V2 / `v0.2.0-alpha` | Experimental | PETG | 49.37 g / 16.16 m (sum of 2 separately sliced parts) | 4h 45m 21s (sum of 2 separately sliced parts) | EUR 0.99 (sum of 2 separately sliced parts) |
| Seeed Studio | XIAO ESP32-C3 | [Compact Enclosure](seeed-studio/XIAO-ESP32-C3/compact-enclosure/README.md) | V1 / `v0.1.0-alpha` | Experimental | PETG | 24.52 g / 8.03 m (sum of 2 separately sliced parts) | 2h 18m 40s (sum of 2 separately sliced parts) | EUR 0.49 (sum of 2 separately sliced parts) |

Print information is mandatory for every design. Filament, print time and cost are PrusaSlicer estimates with the repository reference profile (cost at EUR 20/kg). They are not measured values. For multi-part designs the figures are the sum of the separately sliced parts, not a combined print plate. See each design's README.

[![DIN Rail Enclosure](espressif/ESP32-DevKitC-V4/din-rail-enclosure/images/ESP32_DevKitC_V4_DIN_Rail_Enclosure_V1_base_preview.png)](espressif/ESP32-DevKitC-V4/din-rail-enclosure/README.md)
[![Universal TH35 DIN Rail Mount](generic/TH35/din-rail-mount/images/TH35_DIN_Rail_Mount_V1_base_preview.png)](generic/TH35/din-rail-mount/README.md)
[![Wall-Mount Enclosure](jablotron/DE06-12/wall-mount-enclosure/images/DE06-12_Wall_Mount_Enclosure_V2_base_preview.png)](jablotron/DE06-12/wall-mount-enclosure/README.md)
[![Wall-Mount Enclosure with Cable Storage](jablotron/DE06-12/wall-mount-enclosure-cable-storage/images/DE06-12_Wall_Mount_Enclosure_Cable_Storage_V1_base_preview.png)](jablotron/DE06-12/wall-mount-enclosure-cable-storage/README.md)
[![Flush-Mount Box Adapter](jablotron/JA-112R/up-mount-adapter/images/JA112R_UP-Montageadapter_V10_preview.png)](jablotron/JA-112R/up-mount-adapter/README.md)
[![Compact Enclosure](raspberry-pi/Raspberry-Pi-5/compact-enclosure/images/Raspberry_Pi_5_Compact_Enclosure_V2_base_preview.png)](raspberry-pi/Raspberry-Pi-5/compact-enclosure/README.md)
[![Compact Enclosure](seeed-studio/XIAO-ESP32-C3/compact-enclosure/images/XIAO_ESP32C3_Compact_Enclosure_V1_base_preview.png)](seeed-studio/XIAO-ESP32-C3/compact-enclosure/README.md)

**Superseded designs.** These designs are no longer part of the current portfolio. Their files, Git history and published releases are kept for reference. See each README for the replacement.

- Jablotron DE06-12: [Cable Management](jablotron/DE06-12/cable-management/README.md), V1 / `v0.1.0-alpha`
<!-- END GENERATED MODEL INDEX -->

## Getting started

Open a design's README to find the printable STL, editable CAD source, dimensions, printing recommendations, installation considerations and validation status. All dimensions are in millimetres unless stated otherwise. Build and validation commands are in [docs/AUTOMATION.md](docs/AUTOMATION.md).

- **Print:** download the STL and open it in your preferred slicer. Check the dimensions before printing.
- **Modify:** open the `.scad` file in [OpenSCAD](https://openscad.org/) and adjust the documented parameters.
- **Improve:** open an issue or submit a pull request with measurements, design changes and test results.

## Project status

This repository contains independent designs. Each design has its own status: experimental, digitally validated, physically tested or stable. Digital geometry validation is not physical validation, manufacturer approval or security-system certification, and the automated checks do not raise a design to physically tested or stable. The criteria are in [docs/VALIDATION_STANDARD.md](docs/VALIDATION_STANDARD.md). Do not rely on unvalidated accessories for operational security installations or use them where certification is required.

## Contributing

Contributions, fitment reports and improvements are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes. Do not publish alarm credentials, serial numbers, site details or customer information. Report a security or safety concern privately, as described in [SECURITY.md](SECURITY.md).

## Licence

This repository uses two licences. Trademark rights are separate from both; see [NOTICE.md](NOTICE.md).

- **Hardware designs:** The original hardware design files (CAD and STL) and their associated design documentation are made available under the **CERN Open Hardware Licence Version 2 – Strongly Reciprocal (CERN-OHL-S-2.0)**, to the extent the project has rights to license them. See [LICENSE](LICENSE) and [LICENSES/CERN-OHL-S-2.0.txt](LICENSES/CERN-OHL-S-2.0.txt). Private and commercial use are permitted under the licence's conditions. Redistribution of covered designs or products is subject to its source-sharing and notice obligations. The licence text governs; this summary is not a substitute for it.
- **Tooling:** Python scripts, shell scripts, GitHub workflows and JSON schemas are made available under the **MIT Licence**. See [LICENSES/MIT.txt](LICENSES/MIT.txt).

## Independence and trademarks

AEGIS Protect is the intended project maintainer. Manufacturer names and model numbers identify intended compatibility only. This is not an official product or an endorsement by any manufacturer. The AEGIS Protect name, logo and brand identity are not licensed under CERN-OHL-S-2.0 or MIT. Third-party trademarks remain with their respective owners; no rights in third-party products or documentation are granted.

[AEGIS Protect](https://www.aegis-protect.de)
