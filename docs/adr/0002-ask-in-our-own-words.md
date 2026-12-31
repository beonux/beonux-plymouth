<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# ADR 0002: The passphrase is asked for in our own words

- **Status:** Accepted
- **Date:** 2026-12-28
- **Decided by:** Sebastien Rousseau

## Context

Plymouth hands the question of the system to the theme. That question names the disk by its device, which most people do not know. Our script also used the name of a message call that Plymouth does not have, so messages of the system were never shown.

## Decision

The start screen asks in its own words. It says when an answer was wrong, when Caps Lock is on, and that the recovery key works too. Messages of the system are shown.

## What follows

- The words stand in the script of both themes, and tests hold them the same.
- The name of the device is not on the screen. **Esc** shows the messages of the system, where it is.
