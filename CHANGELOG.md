# Changelog

All notable changes to this project will be documented in this file.

## [0.0.1] - 2026-12-20

- Recipes for Arch, Debian and Fedora in `pkg/`. CI builds, installs, uses and removes each of them.
- A release makes itself from a signed tag, as a draft: the source, a list of its files, checksums and who built them. Without a tag it is a trial.
- Pages for [decisions](docs/adr/README.md) and [dependencies](docs/DEPENDENCIES.md), and each check of CI with its command.
- A [page](docs/packaging.md) for those who package the themes.
- A check for functions that are hard to read (`make complexity`), of every Rust and Python file. None is over a limit.
- Remove the copied Lean proofs. They described no code of this repository; the rules for updates are proven in beonux-decisions.
- Initial `v0.0.1` release.
- Follow standards v0.0.27. Diagrams say what they show, in light and dark, and a check keeps them so.
- Measure every Python script, also the ones that a test starts, and cover each of their lines with a test. The old check counted three scripts.
- The start screen asks for the passphrase in our own words. It says when an answer was wrong, when Caps Lock is on, and that the recovery key works too. Messages of the system are shown; the script used a name that Plymouth does not have.
