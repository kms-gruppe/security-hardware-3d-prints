#!/usr/bin/env bash

# SPDX-FileCopyrightText: 2026 AEGIS Protect GmbH
#
# SPDX-License-Identifier: MIT

# Install one pinned OpenSCAD build for GitHub Actions.
# 2026.11-RC0 is a pre-release. The newest stable upstream tag is still
# openscad-2021.01. Do not replace this URL with a floating latest release.
# To move to a later stable build, change VERSION, URL and SHA256 together
# after checking the checksum published by the OpenSCAD project, then compare
# rebuilt geometry with the committed STL files. See docs/AUTOMATION.md.
set -euo pipefail

VERSION="2026.11-RC0"
FILENAME="OpenSCAD-${VERSION}-x86_64.AppImage"
URL="https://github.com/openscad/openscad/releases/download/openscad-${VERSION}/${FILENAME}"
SHA256="78c2050aedcf52cca0186151cdcda1118a771491e3bec934b3172d0b03a9de96"

sudo apt-get update
sudo apt-get install -y --no-install-recommends \
  ca-certificates \
  curl \
  xvfb \
  libgl1 \
  libglu1-mesa \
  libegl1 \
  libx11-6 \
  libxi6 \
  libxext6 \
  libxrender1 \
  libfontconfig1
if apt-cache show libfuse2t64 >/dev/null 2>&1; then
  sudo apt-get install -y --no-install-recommends libfuse2t64
else
  sudo apt-get install -y --no-install-recommends libfuse2
fi

workdir="$(mktemp -d)"
trap 'rm -rf "$workdir"' EXIT
curl -fsSL --retry 3 -o "${workdir}/${FILENAME}" "$URL"
echo "${SHA256}  ${workdir}/${FILENAME}" | sha256sum -c -
chmod +x "${workdir}/${FILENAME}"
(cd "$workdir" && "./${FILENAME}" --appimage-extract)

install_dir="${HOME}/.local/opt/openscad-${VERSION}"
rm -rf "$install_dir"
mkdir -p "${HOME}/.local/opt" "${HOME}/.local/bin"
mv "${workdir}/squashfs-root" "$install_dir"
if [[ -x "${install_dir}/usr/bin/openscad" ]]; then
  binary="${install_dir}/usr/bin/openscad"
elif [[ -x "${install_dir}/AppRun" ]]; then
  binary="${install_dir}/AppRun"
else
  echo "OpenSCAD AppImage did not contain a runnable binary." >&2
  exit 1
fi
ln -sfn "$binary" "${HOME}/.local/bin/openscad"
if [[ -n "${GITHUB_PATH:-}" ]]; then
  echo "${HOME}/.local/bin" >> "$GITHUB_PATH"
fi
export PATH="${HOME}/.local/bin:${PATH}"
openscad --version
