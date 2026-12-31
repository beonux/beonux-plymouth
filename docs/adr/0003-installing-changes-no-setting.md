<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0003: Installing a theme does not choose it

- **Status:** Accepted
- **Date:** 2026-12-23
- **Decided by:** Sebastien Rousseau

## Context

A theme is used at the next start only when it is written into the start files again. If that goes wrong, the computer shows no picture, or does not ask for the passphrase.

## Decision

A package puts the files in place and says which command chooses a theme. It never runs that command.

## What follows

- A person decides when the start files change, with `plymouth-set-default-theme -R beonux`.
- The Beonux image makes that choice itself, in beonux-core.
