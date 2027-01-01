# Changelog

All notable changes to this project will be documented in this file.

## [0.0.1] - Unreleased

### Highlights

* **A quiet start**: the Beonux mark and a thin line that shows how far the start is, in light or dark.
* **It helps with the passphrase**: it says when an answer was wrong and when Caps Lock is on, and that the recovery key works too.
* **Sharp on large screens**: from 2200 pixels wide or 1350 high it takes the larger pictures.

### Changes

- The start screen asks for the passphrase in our own words, in English or French. It says when an answer was wrong, when Caps Lock is on, and that the recovery key works too. Messages of the system are shown.
- `make uninstall` works on a Mac too, for those who build a package there.
- `make uninstall` takes the themes away again: each file by its name, and a folder only when it is empty.
- A release has its list of files as CycloneDX too, beside SPDX.
- Steps for people who [come from another theme](docs/USER-MANUAL.md#coming-from-another-theme).
- CI checks the licence of each file and the number of packages, and builds and uses the container for editors. [How to check who signed](docs/VERIFYING.md).
- The logo in the pictures is all rights reserved, and the files say so now. Scripts and drawings stay under MIT OR Apache-2.0.
- Removed: a translation catalogue and a report that nothing used, and an older second recipe for Arch.
- Packages for three systems: recipes for Arch, Debian and Fedora are in `pkg/`. CI builds, installs, uses and removes each of them.
- Releases that can be checked: a release makes itself from a signed tag, as a draft with the source, a list of its files, checksums and who built them. Without a tag it is a trial.
- Pages for [decisions](docs/adr/README.md) and [dependencies](docs/DEPENDENCIES.md), and each check of CI with its command.
- A [page](docs/packaging.md) for those who package the themes.
- A check for functions that are hard to read (`make complexity`), of every Rust and Python file. None is over a limit.
- Remove the copied Lean proofs. They described no code of this repository; the rules for updates are proven in beonux-decisions.
- Follow standards v0.0.27. Diagrams say what they show, in light and dark, and a check keeps them so.
- Measure every Python script, also the ones that a test starts, and cover each of their lines with a test. The old check counted three scripts.
