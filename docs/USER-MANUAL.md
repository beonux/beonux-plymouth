<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# User Manual

Beonux Plymouth is the picture your computer shows while it starts. On Beonux it is there already. This page is for another Linux.

## Install

```sh
git clone --branch feat/v0.0.1 https://github.com/beonux/beonux-plymouth.git
cd beonux-plymouth
sudo make install
```

You need Plymouth with its `script` plugin: `plymouth-themes` on Debian and Ubuntu, `plymouth-plugin-script` on Fedora, `plymouth` on Arch. Installing changes nothing yet.

## Choose a Theme

First look which one you have, so that you can go back:

```sh
plymouth-set-default-theme
```

Then choose the dark one, `beonux`, or the light one, `beonux-porcelain`:

```sh
sudo plymouth-set-default-theme -R beonux
```

This writes the start files again, and takes up to a minute. You see the picture at the next start.

## While the Computer Starts

- The bar fills as the start goes on.
- **Esc** shows the messages of the system, and hides them again.
- An encrypted disk asks for its passphrase. Type it and press **Enter**. Each letter shows as a dot.
- The screen says when the answer was wrong, and when **Caps Lock** is on. A recovery key works in the same field.

## Go Back

Choose the theme you had before, by its name:

```sh
sudo plymouth-set-default-theme -R bgrt
```

After that you may delete the two folders `beonux` and `beonux-porcelain` in `/usr/share/plymouth/themes`, and `/usr/share/licenses/beonux-plymouth`. Never delete the theme that is in use.

## When Something Is Wrong

| What You See | What It Means |
| :--- | :--- |
| Text and no picture | The `script` plugin is missing, or the word `splash` is not on the command line of the kernel. |
| The old picture | The start files are the old ones. Run the command that chooses a theme again, with `-R`. |
| The picture is small on a sharp screen | The large pictures are used from 2200 by 1350 points on. |

Report anything else in [the issues](https://github.com/beonux/beonux-plymouth/issues). [SECURITY.md](../SECURITY.md) says how to report a vulnerability.
