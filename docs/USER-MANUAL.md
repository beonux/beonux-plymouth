<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# beonux-plymouth: user manual

Beonux Plymouth is the picture your computer shows while it starts. On Beonux it is there already. This page is for another Linux.

## Install

```sh
git clone https://github.com/beonux/beonux-plymouth.git
cd beonux-plymouth
sudo make install
```

You need Plymouth with its `script` plugin: `plymouth-themes` on Debian and Ubuntu, `plymouth-plugin-script` on Fedora, `plymouth` on Arch. Installing changes nothing yet.

## Choose a theme

First look which one you have, so that you can go back:

```sh
plymouth-set-default-theme
```

Then choose the dark one, `beonux`, or the light one, `beonux-porcelain`:

```sh
sudo plymouth-set-default-theme -R beonux
```

This writes the start files again, and takes up to a minute. You see the picture at the next start.

## Coming from another theme

You keep your old theme. Choosing a new one writes one line, `Theme=`, into `/etc/plymouth/plymouthd.conf`; your other settings there, such as `DeviceScale`, stay.

1. Write down the name of the theme you have: `plymouth-set-default-theme`.
2. Install Beonux Plymouth and choose `beonux` or `beonux-porcelain`, as above.
3. Restart once and look at the picture. With an encrypted disk, type the passphrase once more before you delete anything.

| You come from | What is different |
| :--- | :--- |
| `bgrt`, the default of many systems | The logo of the maker of your computer is gone; the Beonux mark is there. A thin line takes the place of the turning circle. |
| `spinner` or another theme with a circle | A thin line shows how far the start is. |
| `text` or `details` | The messages are hidden. **Esc** shows them. |
| A theme you changed yourself | Your files stay in their own folder. Beonux Plymouth never writes there. |

To follow the default of your system again, whatever it is: `sudo plymouth-set-default-theme --reset -R`.

## While the computer starts

- The thin line fills as the start goes on.
- **Esc** shows the messages of the system, and hides them again.
- An encrypted disk asks for its passphrase. Type it and press **Enter**. Each letter shows as a dot.
- The screen says when the answer was wrong, and when **Caps Lock** is on. A recovery key works in the same field. Type it in small letters and with its dashes.
- The words are English. They are French when any picture stands at `/run/beonux/french.png` before Plymouth starts; on Beonux the system puts it there.

## Go back

Choose the theme you had before, by its name:

```sh
sudo plymouth-set-default-theme -R bgrt
```

Now you can take Beonux Plymouth away, in the folder that you cloned:

```sh
sudo make uninstall
```

It takes away only the files that `make install` brought. A file of your own in those folders stays. Never do this while one of the two themes is in use.

## When something is wrong

| What you see | What it means |
| :--- | :--- |
| Text and no picture | The `script` plugin is missing, or the word `splash` is not on the command line of the kernel. |
| The old picture | The start files are the old ones. Run the command that chooses a theme again, with `-R`. |
| The picture is small on a sharp screen | The large pictures are used from 2200 by 1350 points on. |

Report anything else in [the issues](https://github.com/beonux/beonux-plymouth/issues). [SECURITY.md](../SECURITY.md) says how to report a vulnerability.
