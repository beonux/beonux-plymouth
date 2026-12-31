#!/usr/bin/env bash
# SPDX-License-Identifier: MIT OR Apache-2.0
# Preview the Beonux Plymouth theme locally (requires root and plymouth-x11 or drm)
set -euo pipefail

THEME="${1:-beonux}"
DURATION="${2:-6}"

if [ "$(id -u)" -ne 0 ]; then
    echo "Run as root: sudo $0 [beonux|beonux-porcelain] [seconds]" >&2
    exit 1
fi

plymouth-set-default-theme "$THEME"
plymouthd --debug --tty=/dev/tty1 --mode=boot
plymouth --show-splash
for step in 1 2 3 4 5; do
    plymouth --update="beonux-step-${step}"
    sleep "$((DURATION / 5 > 0 ? DURATION / 5 : 1))"
done
plymouth --quit
