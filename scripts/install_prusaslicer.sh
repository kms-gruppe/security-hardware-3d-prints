#!/usr/bin/env bash

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

# Install one pinned PrusaSlicer build for GitHub Actions.
# PrusaSlicer 2.8.1 is the newest upstream release that publishes an official
# Linux x86_64 AppImage on GitHub; later releases ship Linux builds through
# Flathub only. The upstream release does not publish a checksum for this
# asset, so SHA256 below was computed from the official GitHub release asset
# when the pin was added. Do not replace this URL with a floating release.
# To move to another build, change VERSION, URL and SHA256 together, raise
# profile_version in slicer/reference-profile.ini and recompute every print
# estimate. See docs/AUTOMATION.md.
set -euo pipefail

VERSION="2.8.1"
FILENAME="PrusaSlicer-2.8.1+linux-x64-newer-distros-GTK3-202409181416.AppImage"
URL="https://github.com/prusa3d/PrusaSlicer/releases/download/version_${VERSION}/${FILENAME}"
SHA256="565f2f4bd4dbb05904a459d54db1916b6932124709c1d17b5aacfe9f5f2f1b03"

sudo apt-get update
# The AppImage links against the system GTK 3 and WebKitGTK 4.1 libraries,
# even when it is only used from the command line.
sudo apt-get install -y --no-install-recommends \
  ca-certificates \
  curl \
  libgtk-3-0t64 \
  libwebkit2gtk-4.1-0 \
  libegl1 \
  libgl1 \
  libglu1-mesa

workdir="$(mktemp -d)"
trap 'rm -rf "$workdir"' EXIT
curl -fsSL --retry 3 -o "${workdir}/PrusaSlicer.AppImage" "$URL"
echo "${SHA256}  ${workdir}/PrusaSlicer.AppImage" | sha256sum -c -
chmod +x "${workdir}/PrusaSlicer.AppImage"
(cd "$workdir" && ./PrusaSlicer.AppImage --appimage-extract >/dev/null)

install_dir="${HOME}/.local/opt/prusaslicer-${VERSION}"
rm -rf "$install_dir"
mkdir -p "${HOME}/.local/opt" "${HOME}/.local/bin"
mv "${workdir}/squashfs-root" "$install_dir"
if [[ ! -x "${install_dir}/AppRun" ]]; then
  echo "PrusaSlicer AppImage did not contain a runnable AppRun." >&2
  exit 1
fi
ln -sfn "${install_dir}/AppRun" "${HOME}/.local/bin/prusa-slicer"
if [[ -n "${GITHUB_PATH:-}" ]]; then
  echo "${HOME}/.local/bin" >> "$GITHUB_PATH"
fi
export PATH="${HOME}/.local/bin:${PATH}"
prusa-slicer --help | head -n 1
