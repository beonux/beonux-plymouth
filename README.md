<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-plymouth</h1>

<p align="center">
  The first thing you see when Beonux starts: a plain <strong>b</strong>, and a thin line that shows how far it is.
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
  <img src="https://cloudcdn.pro/beonux-plymouth/v1/images/demo-0.0.1.webp" alt="The start screen of Beonux in the dark: a plain white b in the middle, and a thin line below it." width="100%" />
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

`make install` puts both themes into `/usr/share/plymouth/themes`: Dusk (`beonux`) and Porcelain (`beonux-porcelain`). [`pkg/`](pkg/) has recipes for Arch, Debian and Fedora.

The [user manual](docs/USER-MANUAL.md) shows how to choose a theme, how to go back, and what to do when something looks wrong. It is also [in the Beonux handbook](https://docs.beonux.com/manuals/plymouth/) from release 0.0.1 on.

```sh
git clone https://github.com/beonux/beonux-plymouth.git
cd beonux-plymouth
sudo make install
sudo plymouth-set-default-theme -R beonux
```

---

## Requirements

The themes need Linux and `plymouth` with its `script` module. To draw the pictures again from the SVG files of `beonux-icons`, you need `rsvg-convert` and `python3`. `magick` is only for the preview.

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
| [beonux-app-store](https://github.com/beonux/beonux-app-store) | A small set of apps, each tried on Beonux, installed with one press. In preparation. | Apps |
| [beonux-text-editor](https://github.com/beonux/beonux-text-editor) | Write and change texts and code. In preparation. | Apps |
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
| Dusk and Porcelain | A dark ground, `#0d0d18`, and a light one, `#f7f6f2` | Included |
| Fine screens | The `@2x` pictures from 2200 pixels wide or 1350 high | Included |
| Encrypted disk | A field for the passphrase, with a lock and a dot for each letter, in English or French | Included |
| Messages of the system | `Esc` shows them at any time during the start | Part of Plymouth |

---

## Ecosystem comparison

| Theme | What you see | On a fine screen | For an encrypted disk |
| :--- | :---: | :---: | :---: |
| `beonux-plymouth` | A plain `b` and a thin line | The `@2x` pictures | A field with a lock |
| `bgrt`, part of Plymouth | The logo of the maker of the computer, and a spinner | As the firmware draws it | The field of `spinner` |

See [the comparison](docs/COMPARISON.md) for details.

---

## Benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Files of one theme | 19 KB dark, 20 KB light | Counted from the files, and checked by a test |

See [how to measure what it adds to the start](docs/BENCHMARKS.md).

---

## Features

### A quiet start

The messages of the system stay behind a plain ground, dark or light, with the **b** in the middle. The b fades in, and a thin line below it shows how far the start is. Press **Esc** at any time to read the messages.

### Sharp on a fine screen

A screen from 2200 pixels wide or 1350 high gets `logo@2x.png`, and a line and a field twice as large. So the **b** stays sharp on a laptop with a fine screen and on a 4K display.

### A field for an encrypted disk

With an encrypted disk, a field for the passphrase takes the place of the line until the disk is open. After a wrong answer it says so, and that the recovery key works too.

---

## Configuration

Set the default theme in `/etc/plymouth/plymouthd.conf`:

```ini
[Daemon]
Theme=beonux
ShowDelay=0
DeviceTimeout=5
```

For the light theme write `Theme=beonux-porcelain`. Then build your initramfs again, for example with `mkinitcpio -P`.

---

## Examples

Look at the start screen on a Linux console:

```sh
sudo ./scripts/preview-plymouth.sh beonux 6
```

Draw all pictures again from the SVG files:

```sh
make assets
```

---

## When not to use beonux-plymouth

Do not use it if you want to read the messages of the system at every start. Leave `splash` out of the kernel command line, and no theme is shown.

---

## Development

```sh
make test
```

`make test` checks the README and both themes: their scripts, the size of each picture, and the pictures for fine screens. It runs [tests/test_plymouth.py](tests/test_plymouth.py) and installs everything into an empty folder.

---

## Security

Plymouth runs in the initramfs, before the disk is open. The themes are scripts and finished pictures, and use no network. Report a vulnerability through the [security policy](SECURITY.md), not a public issue.

---

## Documentation

- [Dusk theme script](themes/beonux/beonux.script)
- [Porcelain theme script](themes/beonux-porcelain/beonux-porcelain.script)
- [Packaging](docs/packaging.md): for the maintainers of a distribution
- [The program that draws the pictures](scripts/render-assets.py)
- [Beonux Wiki](https://wiki.beonux.com)

---

## Stability guarantees

Theme paths (`/usr/share/plymouth/themes/beonux` and `/usr/share/plymouth/themes/beonux-porcelain`) stay the same in every version `0.0.x`.

---

## License

MIT OR Apache-2.0, at your option: see [LICENSE](LICENSE). The logo in the pictures is not under it: all rights reserved, as [beonux-icons](https://github.com/beonux/beonux-icons) says.
