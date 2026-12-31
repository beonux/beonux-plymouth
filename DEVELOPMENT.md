# Development (beonux-plymouth)

You need Git, Make and Python 3.12 or later. Everything else is named beside the command that needs it, and [explained here](docs/DEPENDENCIES.md).

## Each Check in CI, and How to Run It Here

| Check | Command | What it holds |
| :--- | :--- | :--- |
| Check & Test | `make test coverage bench` | Both themes, the links and versions of the pages, every line of every Python program, and the time of the checks |
| Staged install | `make verify-install` | `make install` writes a whole theme into an empty folder |
| Uninstall | `python3 -m unittest tests.test_uninstall` | `make uninstall` takes away every file of ours, and none of somebody else |
| Package for Debian, Fedora, Arch | `scripts/release.sh source`, `scripts/release.sh sums`, then the command in [pkg/try.sh](pkg/try.sh) | The package builds, brings the right files, is known to Plymouth, and leaves nothing when it is removed. Needs Docker |
| make complexity | `make complexity` | No function is hard to read. Needs `cargo install --locked rust-code-analysis-cli --version =0.0.25` |
| Python lint | `ruff check .` | Faults that ruff finds, by [ruff.toml](ruff.toml) |
| Licence of every file | `make licences` | Needs reuse 6.3.0 |
| Release | `scripts/release.sh twice` | The same commit gives the same files |

`make check` is the quick part of `make test`. `make assets` draws the pictures again, `make sbom` lists the files of the repository. CodeQL, Scorecard and the fuzzing run on GitHub only.

## Tests

[tests](tests) uses the standard library of Python. A test of a check makes the fault and looks that it is named.

[.pre-commit-config.yaml](.pre-commit-config.yaml) runs `make check` before a commit and `make test` before a push. The container in [.devcontainer](.devcontainer) has every program for both, and CI builds and uses it.

## Release

A signed tag `vX.Y.Z` starts [release.yml](.github/workflows/release.yml). It asks whether the checks of that commit passed, writes the files, attests who built them, and leaves a draft that the owner publishes. Without a tag the same steps are a trial: start the workflow by hand, or change one of its files on a `night/` branch. A trial keeps its files for a week and publishes nothing.

## More

[Architecture](docs/ARCHITECTURE.md), [decisions](docs/adr/README.md), the [threat model](docs/THREAT_MODEL.md) and the rules in [AGENTS.md](AGENTS.md), with versions in steps of `0.0.1`.
