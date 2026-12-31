<!-- SPDX-License-Identifier: MIT -->

# For Those Who Package the Start Picture

This page is for the maintainers of a distribution. The themes have no release yet. [`pkg/`](../pkg/) has recipes for Arch, Debian and Fedora that you may copy.

## Licence

Scripts and drawings are under MIT OR Apache-2.0. The mark in `logo.png` and `logo@2x.png` is the logo of Beonux, all rights reserved: please ship the theme under its own name, not as the start picture of another system.

## What It Needs

Plymouth, with its `script` plugin. Nothing is built: the pictures are in the repository, drawn by `scripts/render-assets.py`.

```sh
make install DESTDIR="$PWD/package"
```

There is no `PREFIX`, because each theme names its folder below `/usr/share/plymouth/themes` itself. `make uninstall` is for people without a package; your package manager knows the files.

## What It Installs

| Folder | What Is in It |
| :--- | :--- |
| `/usr/share/plymouth/themes/beonux` | the dark theme, Dusk |
| `/usr/share/plymouth/themes/beonux-porcelain` | the light theme, Porcelain |
| `/usr/share/licenses/beonux-plymouth` | the licence |

Installing changes nothing at the next start. A person chooses the theme with `plymouth-set-default-theme -R beonux`, which also builds the start files again. If your package takes away a theme that is in use, set your own theme first.

## Check It

`make test` checks both themes and installs them into an empty folder.

## Tested Recipes

CI builds each recipe on Debian, Fedora and Arch, installs the package, compares every file with what `make install` writes, uses it, and removes it again. To do the same here, with Docker:

```sh
scripts/release.sh source && scripts/release.sh sums
docker run --rm -e DISPOSABLE=1 -v "$PWD:/repo:ro" debian:trixie-slim /repo/pkg/try.sh debian
```

## Check a Release

`SHA256SUMS` lies beside each release, with a list of every source file, as SPDX (`.spdx.json`) and as CycloneDX (`.cdx.json`), and a `PKGBUILD` that holds the checksum. GitHub attests which commit and which workflow made them:

```sh
gh attestation verify beonux-plymouth-VERSION.tar.gz --repo beonux/beonux-plymouth
```

The same commit gives the same archive, byte for byte: `scripts/release.sh twice` makes it two times and compares.

## Problems

Please report a fault of the package itself to your distribution, and one of a theme to [the issues](https://github.com/beonux/beonux-plymouth/issues). [SECURITY.md](../SECURITY.md) says how to report a vulnerability.
