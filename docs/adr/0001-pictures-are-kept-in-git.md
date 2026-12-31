<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0001: The pictures are kept in Git

- **Status:** Accepted
- **Date:** 2026-12-23
- **Decided by:** Sebastien Rousseau

## Context

The themes need small pictures: the mark, the bar, the padlock and the field for the passphrase. They are drawn from SVG files with `rsvg-convert`. A package that draws them needs that program on the computer that builds it.

## Decision

`make assets` draws the pictures, and the results are kept in the repository. A package copies them and builds nothing.

## What follows

- A package needs `make` and nothing else.
- Whoever changes a drawing runs `make assets` and commits both, the SVG file and the pictures.
- The size of each theme is known, and a test compares it with the number in the README.
