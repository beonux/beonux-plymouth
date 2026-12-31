# Runbook

What to do when the start screen, a check or a release goes wrong.

## The Computer Shows No Picture, or No Question for the Passphrase

1. Press **Esc**. The messages of the system show, and the question for the passphrase with them. Type it there.
2. If the screen stays black, start once without the picture: in the start menu, take `splash` off the command line of the kernel.
3. Go back to the theme of your system: `sudo plymouth-set-default-theme -R bgrt`.
4. Report it with the version of Plymouth and a photo.

## Plymouth Changed a Call

A call that Plymouth does not know does nothing and says nothing. `make check` compares each call with the list in `scripts/check-plymouth.py`, which was read from one version of Plymouth. When a new version has other calls, read them from its `script.so`, correct the list, and look at the start screen on a computer.

## A Package Fails in CI

Run the same container here, as [Packaging](packaging.md) shows. The message names the file that is missing or too many.

## A Bad Release

The files of a release never change. Publish the next version with the repair, and write into the notes of the bad one which version repairs it. A package manager can go back to the version before; the theme in the start files stays until `plymouth-set-default-theme -R` runs again.

## A Check Fails

[DEVELOPMENT.md](../DEVELOPMENT.md) has the command for each. Repair the cause, and never lower a limit.
