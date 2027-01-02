<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Dependencies

What this repository takes from elsewhere, and why. The themes contain no code of others.

## To use a theme

| Program | Why it is there |
| :--- | :--- |
| Plymouth, with its `script` plugin | Runs the theme while the computer starts. Debian has the plugin in `plymouth-themes`, Fedora in `plymouth-plugin-script`, Arch in `plymouth`. |

## To work on it

| Program | Why it is there |
| :--- | :--- |
| Python 3.12 or later | The checks and tests. They use its standard library only. |
| `rsvg-convert` | Draws the pictures from the SVG files, in `make assets` only. |
| ImageMagick (`magick`) | Draws a look at each theme for people who change it, and may be missing. |
| `ruff` | Finds faults in the Python programs. CI installs the version that [ruff.txt](../.github/ruff.txt) pins by digest. |
| reuse 6.3.0 | Checks that every file names its licence, in `make licences`. |
| rust-code-analysis-cli 0.0.25 | Counts how hard a function is to read, in `make complexity`. |
| `atheris`, in ClusterFuzzLite | Sends made-up input to the checks. It runs on GitHub only. |

## In CI

Every action is pinned to a commit, and the images of Debian, Fedora and Arch to a digest. Dependabot proposes newer actions.

[dependency-baseline.json](../dependency-baseline.json) holds the number of packages, which may only get smaller. The container for editors starts from Ubuntu 26.04, by its digest.
