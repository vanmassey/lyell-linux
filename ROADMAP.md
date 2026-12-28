# Roadmap

## First milestone

- Build a Debian Stable amd64 live ISO with MATE.
- Establish project branding and a small package selection.
- Run configuration checks in CI.
- Test boot, install, networking, sound, suspend, and updates in virtual machines and on a small set of real PCs.

## Next milestone: tested recovery

- Design a Btrfs subvolume layout that keeps user files outside automatic system rollback.
- Create Snapper snapshots before package transactions and define retention limits.
- Integrate snapshot selection with the boot menu and provide a clear recovery guide.
- Test rollback after interrupted upgrades, kernel changes, encrypted installs, and low disk space.

Do not describe Lyell as rollback-safe until these flows work in repeated end-to-end tests.

## Later

- Publish signed release images and checksums.
- Document release support windows and upgrade paths.
- Expand hardware coverage based on reports from users.
