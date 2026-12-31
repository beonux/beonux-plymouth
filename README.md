<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-plymouth</h1>

<p align="center">
  An Apple-inspired minimal boot animation for Beonux OS, centering the plain <strong>b</strong> mark above a refined hairline progress bar.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-plymouth/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-plymouth/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux-plymouth/tree/main"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-4349C8?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-plymouth"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-plymouth?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19069"><img src="https://img.shields.io/cii/percentage/19069?style=for-the-badge&amp;label=OpenSSF%20Best%20Practices&amp;logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg?style=for-the-badge" alt="License: MIT OR Apache-2.0" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/Plymouth-0d0d18.svg?style=for-the-badge&amp;logo=linux" alt="Plymouth" height="28" /></a>
</p>

<p align="center">
  <img src="assets/preview-beonux.png" alt="Beonux Dusk Plymouth boot splash showing the centered plain white b mark above a hairline progress bar on a deep Dusk canvas." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The beonux-plymouth ecosystem**

- [The beonux-plymouth ecosystem](#the-beonux-plymouth-ecosystem)

**Boot splash reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use beonux-plymouth](#when-not-to-use-beonux-plymouth)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

Install both the Dusk (`beonux`) and Porcelain (`beonux-porcelain`) themes into `/usr/share/plymouth/themes` with `make install`. [`pkg/`](pkg/) has recipes for Arch, Debian and Fedora.

The [user manual](docs/USER-MANUAL.md) shows how to choose a theme, how to go back, and what to do when something looks wrong. It is also [in the Beonux handbook](https://docs.beonux.com/manuals/plymouth/) from release 0.0.1 on.

```sh
git clone https://github.com/beonux/beonux-plymouth.git
cd beonux-plymouth
sudo make install
sudo plymouth-set-default-theme -R beonux
```

---

## Requirements

Runtime requires `plymouth` with the `script` module on Linux (KMS/DRM framebuffer). Regenerating PNGs from the canonical `beonux-icons` SVGs requires `rsvg-convert` and `python3` (optional `magick` for preview renders).

---

## Quick Start

```sh
make test
stage=$(mktemp -d)
make install DESTDIR="$stage"
ls "$stage/usr/share/plymouth/themes/beonux"
```

---

## The beonux-plymouth ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-inventory](https://github.com/beonux/beonux-inventory) | Search everything that Beonux is made of. | System |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Dusk & Porcelain | Deep `#0d0d18` Dusk default and `#f7f6f2` Porcelain light variant | Included |
| HiDPI / Retina | Automatic `@2x` asset selection above 2200×1350 (MacBook Air 2019 & 4K) | Included |
| LUKS2 Unlock | Minimal FileVault-style passphrase pill with lock icon and bullet dots | Included |
| TUI Details | Press `Esc` at any point during boot to reveal kernel and systemd logs | Built-in Plymouth |

---

## Ecosystem comparison

| Theme | Aesthetic | HiDPI | LUKS2 Prompt |
| :--- | :---: | :---: | :---: |
| `beonux-plymouth` | Minimal centered `b` + hairline bar | Automatic `@2x` | Pill entry + lock glyph |
| Upstream `bgrt` | Vendor BIOS logo + spinner | Depends on firmware | Default spinner prompt |

See [the comparison](docs/COMPARISON.md) for details.

---

## Benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Files of one theme | 18 KB dark, 20 KB light | Counted from the files, and checked by a test |

See [how to measure boot overhead](docs/BENCHMARKS.md).

---

## Features

### Quiet, centered Apple-style startup

Kernel and systemd console noise stay hidden behind a uniform Dusk (`#0d0d18`) or Porcelain (`#f7f6f2`) canvas with the plain **b** mark centered vertically and horizontally. The logo fades in smoothly at 50 Hz while an eased hairline progress bar tracks real boot progress underneath. Press **Esc** at any time to switch to the text details view.

### Retina and 4K ready

Displays at or above `2200×1350` automatically load `logo@2x.png` and scale the progress track and passphrase dialog cleanly—keeping the `b` razor-sharp on both Apple Retina laptops (such as the 2019 MacBook Air) and external 4K monitors.

### Clean LUKS2 encryption unlock

When booting an encrypted disk, the progress bar steps aside for a minimal rounded passphrase input box paired with a padlock glyph and bullet indicators, returning to the progress bar as soon as unlock completes.

---

## Configuration

Set the default theme in `/etc/plymouth/plymouthd.conf`:

```ini
[Daemon]
Theme=beonux
ShowDelay=0
DeviceTimeout=5
```

Switch to the light variant with `Theme=beonux-porcelain` and rebuild your initramfs (`mkinitcpio -P` or `mkosi`).

---

## Examples

Preview the splash locally on a Linux console:

```sh
sudo ./scripts/preview-plymouth.sh beonux 6
```

Regenerate all 1x and 2x PNGs from the canonical SVGs:

```sh
make assets
```

---

## When not to use beonux-plymouth

If you prefer raw scrolling kernel logs on every boot without pressing `Esc`, omit `splash` from your kernel command line instead of installing a Plymouth theme.

---

## Development

```sh
make test
```

`make test` checks README structure, validates both `.plymouth` descriptors and `.script` files (balanced syntax, required callbacks, PNG dimensions, and 2x HiDPI scaling), runs [tests/test_plymouth.py](tests/test_plymouth.py), and verifies a staged `DESTDIR` installation.

---

## Security

Plymouth runs in early userspace inside the initramfs. Every asset is pre-rendered static PNG with zero external network fetches. Report security issues privately via [SECURITY.md](SECURITY.md).

---

## Documentation

- [Dusk theme script](themes/beonux/beonux.script)
- [Porcelain theme script](themes/beonux-porcelain/beonux-porcelain.script)
- [Packaging](docs/packaging.md): for the maintainers of a distribution
- [Asset generator](scripts/render-assets.py)
- [Beonux Wiki](https://wiki.beonux.com)

---

## Stability guarantees

Theme paths (`/usr/share/plymouth/themes/beonux` and `/usr/share/plymouth/themes/beonux-porcelain`) remain stable across `0.0.x` previews.

---

## License

MIT OR Apache-2.0, at your option: see [LICENSE](LICENSE). The logo in the pictures is not under it: all rights reserved, as [beonux-icons](https://github.com/beonux/beonux-icons) says.
