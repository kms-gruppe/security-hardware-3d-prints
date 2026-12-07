# Automation

Workflows discover every `model.json` under the repository. Adding a manufacturer does not require a new workflow.

Nothing in these workflows commits, pushes, force-pushes or merges. A release is created only for a tag push, and an existing release is left untouched.

The commands and pins in this document apply to every contributor and every automated agent. They do not depend on a particular development tool or workstation.

## Tools

| Tool | Use |
| --- | --- |
| Python 3.12 and [`scripts/requirements.txt`](../scripts/requirements.txt) | Mesh checks, metadata and packaging |
| OpenSCAD | STL export and PNG preview |
| PrusaSlicer | Filament, print time and cost estimates from the committed STL |
| GitHub Actions | Runs the same commands on `ubuntu-24.04` with the pins in this document |

CI installs a **pre-release** of OpenSCAD, not a floating latest build.

| | |
| --- | --- |
| Version | 2026.11-RC0 |
| Status | Pre-release. The newest tag GitHub marks stable is still `openscad-2021.01`. |
| File | `OpenSCAD-2026.11-RC0-x86_64.AppImage` |
| Source | `https://github.com/openscad/openscad/releases/download/openscad-2026.11-RC0/OpenSCAD-2026.11-RC0-x86_64.AppImage` |
| SHA-256 | `78c2050aedcf52cca0186151cdcda1118a771491e3bec934b3172d0b03a9de96` |

`scripts/install_openscad.sh` downloads that exact file and checks the checksum. The URL does not point at `latest`.

When upstream publishes a stable release that should replace this pin: download its official Linux x86_64 AppImage from the OpenSCAD GitHub release, read the SHA-256 from the `.sha256` file published next to it, and change `VERSION`, `URL` and `SHA256` in `scripts/install_openscad.sh` together. Rebuild every committed STL with that build and compare geometry before merging the pin change. Do not switch CI to a channel that moves without a commit.

CI also installs one fixed PrusaSlicer build:

| | |
| --- | --- |
| Version | 2.8.1 |
| Status | Stable. It is the newest upstream release with an official Linux x86_64 AppImage on GitHub; later releases ship Linux builds through Flathub only. |
| File | `PrusaSlicer-2.8.1+linux-x64-newer-distros-GTK3-202409181416.AppImage` |
| Source | `https://github.com/prusa3d/PrusaSlicer/releases/download/version_2.8.1/PrusaSlicer-2.8.1+linux-x64-newer-distros-GTK3-202409181416.AppImage` |
| SHA-256 | `565f2f4bd4dbb05904a459d54db1916b6932124709c1d17b5aacfe9f5f2f1b03` |

Upstream publishes no checksum for that asset. The SHA-256 was computed from the official GitHub release asset when the pin was added. `scripts/install_prusaslicer.sh` downloads that exact file, checks the checksum and extracts it; the AppImage needs the system GTK 3 and WebKitGTK 4.1 libraries even for command-line use. `PRUSASLICER_VERSION` in `scripts/common.py` must match the pin. Set `PRUSASLICER_BIN` when the executable is not on `PATH` as `prusa-slicer`. `scripts/slice_models.py` runs PrusaSlicer with `--threads 1`: with several threads the tool paths of some parts, and so the estimated print time, differ from run to run, which would make the stored estimates impossible to reproduce.

The reference profile is [`slicer/reference-profile.ini`](../slicer/reference-profile.ini), a complete PrusaSlicer configuration with `profile_name` and `profile_version` in its header. Print information is mandatory for every existing and future design; the documentation check and the build workflow fail without fresh print estimates. Material files are in `slicer/materials/`, for example [`PETG.ini`](../slicer/materials/PETG.ini). Changing any of them, or the slicer pin, requires a new `profile_version` and recomputed estimates for every design.

Preview settings, all fixed:

- OpenSCAD perspective camera `0,0,0,55,0,35,0`, with `--autocenter` and `--viewall`
- The source is included from a temporary wrapper and rotated `[90, 0, 0]` so wall-up (model +Y) is screen-up
- Image size 1600 × 1200
- Colour scheme [`scripts/color-schemes/sh3d-neutral.json`](../scripts/color-schemes/sh3d-neutral.json)
- `--backend=Manifold` and, for STL, `--export-format=binstl`

On Linux without `DISPLAY`, PNG export is prefixed with `xvfb-run -a`. A failed render deletes its output and does not replace a committed PNG.

Set `OPENSCAD_BIN` when the executable is not on `PATH`.

## Commands

`scripts/requirements.txt` pins versions and the SHA-256 hash of every published artefact for those pins. Install with `--require-hashes`. To change a pin, edit `scripts/requirements.in` and regenerate the lock file; do not add an unhashed line to `requirements.txt`.

From the repository root, after `python3 -m pip install --require-hashes -r scripts/requirements.txt`:

```sh
python3 scripts/check_documentation.py
python3 scripts/check_documentation.py --update
python3 scripts/validate_models.py
python3 scripts/build_models.py --check
python3 scripts/generate_previews.py --write
python3 scripts/slice_models.py --write
python3 scripts/slice_models.py --check
python3 scripts/package_release.py --tag <id>-v<version> --output dist
```

`--update` rewrites only the generated blocks: the model index in the root README, and the "Bill of materials (BOM)" and "Print information" sections in each design README. `slice_models.py --write` slices every committed STL and stores the estimates in `model.json`; `--check` recomputes them and fails on any difference. Neither changes an STL. `--check` on the build rebuilds into `reports/` and leaves committed STL files unchanged. `generate_previews.py --check` writes into `reports/previews/` and also requires the committed PNG to be a non-blank 1600 × 1200 image. Packaging refuses to overwrite an existing ZIP and does not call the GitHub API.

`reports/`, `dist/` and `.venv/` are local output.

`generate_previews.py --check` does not compare PNG bytes with the committed preview. It checks that the fresh render and the committed file are both non-blank 1600 × 1200 images.

## Workflows

| Workflow | What it runs |
| --- | --- |
| `build-openscad.yml` | Pinned OpenSCAD, geometry comparison, preview render, pinned PrusaSlicer recomputing the print estimates, artifacts |
| `validate-stl.yml` | Mesh checks on the committed STL files |
| `documentation-check.yml` | Documentation check on every pull request and on `main`, including the print-information freshness check (STL SHA-256, profile version and digest, slicer pin, input hash) and the bill of materials check (presence, printed parts, references to other designs, generated README section) |
| `dependency-review.yml` | Dependency review on every pull request |
| `release.yml` | Only for a tag that exactly matches `{id}-v{version}` in a `model.json`, and only when that commit is on `main`: rebuild and compare, validate, preview, ZIP with the committed STL, attach the ZIP and the committed STL files, draft GitHub Release |

Permissions are read-only except the release job, which has `contents: write`. Pull request code is not built with `pull_request_target`. Fork builds do not receive secrets. Action SHAs are pinned. Concurrency cancels superseded build, validation and documentation runs; it does not cancel a release.

Comparison tolerances and the mass calculation are specified in [`VALIDATION_STANDARD.md`](VALIDATION_STANDARD.md).

## Add a design

1. Create `manufacturer/device/design/` with `model.json`, `README.md`, `CHANGELOG.md`, `VALIDATION.md`, `cad/`, `stl/` and `images/`.
2. Put the revision token, such as `V8`, in the CAD, STL and preview file names.
3. Keep the OpenSCAD file as the only place geometry is edited. Add the SPDX line and the source URL.
4. If the model carries the AEGIS Protect logo, include it in the published CAD and STL. Do not add a switch that builds an official logo-free variant. See [DESIGN_STANDARD.md](DESIGN_STANDARD.md).
5. Set `status` to `experimental` until physical evidence exists.
6. Run the check, validation, build and preview commands.
7. Add the `print` block to `model.json` (material, diameters, layer height, walls, infill, and per-part orientation and supports from the design documentation, with `measured` values `null`). Run `python3 scripts/slice_models.py --write` with the pinned PrusaSlicer.
8. Add the `bom` block to `model.json` as described in [DESIGN_STANDARD.md](DESIGN_STANDARD.md#bill-of-materials): printed parts, required and optional mechanical components, operating accessories (or an empty list), dependencies on other designs by `model_id` with `excluded_items` against double counting, and unknown or unconfirmed values flagged as `unconfirmed` with a note.
9. Add the `<!-- BEGIN GENERATED BOM -->` / `<!-- END GENERATED BOM -->` and `<!-- BEGIN GENERATED PRINT INFO -->` / `<!-- END GENERATED PRINT INFO -->` markers to the design README, then run `python3 scripts/check_documentation.py --update` so the README gains its BOM and print sections and the root index gains one row and one preview.
10. Do not add a second revision of the same design beside the first.

## Publish a revision

1. Change the OpenSCAD source. Do not bump the revision only because scripts or documents changed.
2. When the geometry changes, increase `revision` and `version`, rename the CAD, STL and preview, and delete the previous revision's files.
3. Write the changelog and replace validation numbers with measurements from the new mesh. Review the bill of materials against the new geometry and update `bom` in `model.json`.
4. Rebuild, validate and render. Recompute the print estimates with `python3 scripts/slice_models.py --write` and refresh the generated sections with `python3 scripts/check_documentation.py --update`. Commit the new STL, preview and `model.json` yourself. The workflows will not commit them.
5. Tag exactly `{id}-v{version}`, for example `jablotron-ja112r-up-mount-adapter-v0.10.0-alpha`. The tag must point at a commit that is already on the protected `main` branch.
6. Push that tag. The release workflow fetches the full history, rejects a commit that is not on `main`, rebuilds the model to verify it against the committed STL, packages the committed STL in a ZIP, attaches that ZIP and the committed STL files, and opens a **draft** release. It does not publish the release. Versions containing `alpha`, `beta` or `rc` are also marked as pre-releases. The release job uses the protected `release` environment and does not restore a shared dependency cache.
7. The project owner reviews the draft and publishes it. That publication is manual.
8. The release notes repeat the status stored in `model.json`. They do not call a design physically tested or stable because the digital checks passed.
9. If the tag already has a release, including a draft, the workflow stops and leaves that release as it is. The check lists every release in the repository (`GET /repos/{owner}/{repo}/releases`). It does not use `GET /releases/tags/{tag}`, which returns only published releases, and it does not rely on `gh release view`.
10. The release ZIP contains the committed STL byte for byte, so its SHA-256 is the one reviewed and approved in the pull request. The release job rebuilds the CAD source with the pinned OpenSCAD only to verify it: the rebuilt STL is compared with the committed one using the tolerances in [`VALIDATION_STANDARD.md`](VALIDATION_STANDARD.md), a mismatch stops the release, and the rebuilt file is not shipped. The committed STL is also validated. Its SHA-256 is written to the ZIP's `SHA256SUMS.txt` and to the release notes. The same printable STL is attached to the GitHub Release as a separate file, next to the ZIP. A separate `SHA256SUMS.txt` asset is not attached; GitHub records a digest for each release asset. The preview in the ZIP is rendered for the release.
11. The release is per design. Do not move an existing tag onto another commit, and do not force-push tags or `main`.

Creating a `*-v*` tag is limited to the repository admin role. GitHub identifies that role, not a separate human approval, at the moment the tag is pushed. An automated agent that authenticates as the same GitHub user cannot be distinguished from that person. The rulesets do not grant a bypass to GitHub Actions or to any GitHub App. The environment approval and the draft are the human gates after the tag exists.

## Repository settings

- The default workflow token is read-only. Only the release job requests `contents: write`, and only after the `release` environment is approved.
- Dependabot uses [`.github/dependabot.yml`](../.github/dependabot.yml). Report security and safety concerns as described in [SECURITY.md](../SECURITY.md).

## Pull request status checks

These workflows have no path filters, so every pull request receives a result. In the main branch ruleset, require these check names. GitHub uses the job `name`:

- `Build OpenSCAD`
- `Validate STL`
- `Documentation`
- `Dependency review`

Do not require `Release model`. That job runs only when a tag is pushed, and a pull request would otherwise wait for a check that never starts.

## Licence

The workflows and the Python and shell scripts in `scripts/` are licensed under the MIT Licence. The hardware designs they build remain under CERN-OHL-S-2.0. See [NOTICE.md](../NOTICE.md).
