# Lyell Linux

Lyell Linux is a Debian Stable (Trixie) live image with the MATE desktop, sensible everyday applications, and a quiet, recognizable identity. It aims to make a conventional Linux desktop easy to install and maintain.

## Quick start

Build on a Debian Stable or compatible Linux machine with `live-build` installed:

```sh
sudo apt install live-build
git clone <repository-url> lyell-linux
cd lyell-linux
sudo bash ./scripts/build.sh
```

The resulting hybrid ISO is written in the project directory. Write it to a USB drive with your usual image-writing tool, boot the drive, and select the live installer. **The installer and ISO have not yet been validated on physical hardware.**

To check project configuration without building an ISO:

```sh
python3 -m unittest discover -s tests -v
```

To build on a hosted Linux runner, open the repository's **Actions → Build Lyell ISO → Run workflow**. The resulting ISO is attached as a downloadable artifact for 14 days. Pushing a version tag such as `v0.1.0` also starts an ISO build. The build script defaults to Trixie; set `LYELL_SUITE` to select another Debian suite.

## What is included

- Debian Stable, amd64, using Debian packages and APT
- MATE desktop and LightDM
- Firefox ESR, LibreOffice Writer, and common desktop utilities
- Firmware from Debian's `non-free-firmware` component where needed for hardware support
- A Lyell SVG mark installed at `/usr/share/pixmaps/lyell-logo.svg`

Lyell currently builds a conventional live desktop image. It does **not** yet provide the proposed whole-system snapshot and rollback experience. That requires a Btrfs installer layout, snapshot automation around package upgrades, boot-menu integration, and tested recovery flows; see [ROADMAP.md](ROADMAP.md).

## Build requirements and limits

Build from a Debian-based Linux host with root access, `live-build`, and a working network connection. Image construction downloads Debian packages. The build script intentionally refuses to run as an unprivileged user because live-build needs to configure and stage system files.

The project currently targets 64-bit PCs. Secure Boot, encrypted installation, Btrfs rollback, upgrade behavior, and physical hardware compatibility have not yet been validated. Do not use this prototype as the only copy of data or as a production deployment.

## Project layout

- `config/` — live-build settings, package selection, and chroot assets
- `scripts/build.sh` — repeatable image build entry point
- `tests/` — automated checks for the distro's build inputs
- `assets/lyell-logo.svg` — source logo

## License

Project-authored files are licensed under MIT; see [LICENSE](LICENSE). Debian packages retain their own licenses and copyright notices.
