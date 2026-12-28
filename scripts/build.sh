#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$project_dir"

if [[ "${EUID}" -ne 0 ]]; then
  echo "Run this build with sudo: sudo ./scripts/build.sh" >&2
  exit 1
fi

if ! command -v lb >/dev/null 2>&1; then
  echo "live-build is required. Install it with: apt install live-build" >&2
  exit 1
fi

suite="${LYELL_SUITE:-trixie}"

lb config \
  --mode debian \
  --distribution "$suite" \
  --architectures amd64 \
  --linux-packages linux-image \
  --linux-flavours amd64 \
  --initsystem systemd \
  --binary-images iso-hybrid \
  --mirror-bootstrap https://deb.debian.org/debian/ \
  --mirror-chroot https://deb.debian.org/debian/ \
  --mirror-chroot-security https://security.debian.org/debian-security/ \
  --mirror-binary https://deb.debian.org/debian/ \
  --mirror-binary-security https://security.debian.org/debian-security/ \
  --security false \
  --archive-areas "main contrib non-free-firmware" \
  --firmware-chroot false \
  --firmware-binary false \
  --debian-installer live \
  --bootappend-live "boot=live components quiet splash" \
  --iso-application "Lyell Linux" \
  --iso-publisher "Lyell Linux Project" \
  --iso-volume "LYELL_LINUX"

lb build
