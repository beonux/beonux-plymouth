# Architecture: Beonux Plymouth Boot Splash Themes (`beonux-plymouth`)

## Overview

`beonux/beonux-plymouth` provides the Dusk and Porcelain Plymouth boot themes, initramfs asset verification, and FHS install validation.
Every build, test, and supply-chain verification step executes
deterministically with zero unapproved third-party dependencies.

## System Boundaries

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    SRC["<b>Sources</b><br/>Code and configuration"]:::ingress
    TEST["<b>Tests and fuzzing</b><br/>tests/ and fuzz/"]:::security
    LIST["<b>Contents list</b><br/>The SBOM"]:::security
    REPORT["<b>Packages</b><br/>Arch, Debian and Fedora"]:::storage
    CI["<b>CI</b><br/>Pinned actions and CodeQL"]:::control
    SRC --> TEST
    SRC --> LIST
    TEST --> REPORT
    LIST --> REPORT
    REPORT --> CI
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. What checks a change - the sources are tested, fuzzed and listed, and CI builds the packages from them for every change.

**Legend:** blue is what goes in, green is a check, grey is what is kept, amber
is what runs the checks. A solid line shows the order.

**Terms & units:** CI: continuous integration, the checks GitHub runs. CodeQL:
GitHub's code scanner. Fuzzing: running code on made-up input to find faults.
SBOM: software bill of materials, the list of contents. SHA-256: a
fingerprint of 256 bits.

## Core Components

- **Domain Boundary:** Initramfs `/usr/share/plymouth/themes` asset tree and Plymouth script interpreter.
- **Fuzzing (`fuzz/`):** ClusterFuzzLite targets with deterministic seed corpora
  for continuous PR and batch fuzzing.
- **Release (`scripts/release.sh`, `scripts/sbom.py`, `pkg/`):** The source, a list of
  its files, checksums, and recipes that CI builds and installs.

## Key Engineering Invariants

1. **Hermetic & Reproducible:** Repeated builds and SBOM generations produce
   byte-identical outputs.
2. **Fail Safe:** Every state transition validates inputs and digests before
   mutating persistent state.
3. **Zero Listening Ports:** No runtime component opens an unauthenticated
   network listener.
4. **100% Verification Discipline:** Automated tests, fuzzing,
   linting, and benchmarks run as blocking CI gates.
