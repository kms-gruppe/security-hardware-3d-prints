# Contributing

We welcome improvements to existing designs, fitment reports and new mounting accessories.

The [design](docs/DESIGN_STANDARD.md), [validation](docs/VALIDATION_STANDARD.md) and [automation](docs/AUTOMATION.md) standards apply to every contribution, whether made by a person or by an automated assistant.

1. Open an issue describing the problem or proposed design.
2. Fork the repository and create a descriptive branch.
3. Keep the editable CAD file as the source of truth. Include the updated STL export and change log.
4. Document actual measurements, intended hardware, tolerances, material and print orientation. Separate assumptions from verified values.
5. Report geometry checks and physical test results separately. Never describe untested designs as certified or production-ready.
6. Submit a pull request. By submitting original contributions, you agree, to the extent you hold the necessary rights, to make hardware design files (CAD, STL and associated hardware documentation) available under CERN-OHL-S-2.0, and to make Python scripts, shell scripts, GitHub workflows and JSON schemas available under the MIT Licence.

Preserve licence and source-location notices. Tooling files that support comments must keep their MIT SPDX headers; JSON schemas are annotated in `REUSE.toml`. Include dated modification notices for changes to covered source. Do not include manufacturer's proprietary files, customer information, access credentials, alarm layouts or identifiable device serial numbers. Remove photo metadata and redact identifying details before uploading.

## Automation

Keep `model.json` valid and treat the OpenSCAD file as the source of truth. From the repository root:

```sh
python3 scripts/check_documentation.py
python3 scripts/validate_models.py
python3 scripts/build_models.py --check
python3 scripts/generate_previews.py --write
python3 scripts/slice_models.py --write
python3 scripts/check_documentation.py --update
```

Print information and a bill of materials are mandatory for every existing and future design: a design without them is incomplete. The BOM requirements are in [docs/DESIGN_STANDARD.md](docs/DESIGN_STANDARD.md#bill-of-materials). Every design needs the print information described in [docs/DESIGN_STANDARD.md](docs/DESIGN_STANDARD.md#print-information). Slicer estimates come only from the pinned PrusaSlicer and the reference profile; measured print values stay empty until someone has actually printed, weighed and timed the part. OpenSCAD is required to rebuild an STL or a preview. The commands, tolerances and release steps are in [docs/AUTOMATION.md](docs/AUTOMATION.md). A passing digital check does not make a design physically tested or stable.
