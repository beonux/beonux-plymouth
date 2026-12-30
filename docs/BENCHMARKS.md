# beonux-plymouth · benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Theme asset footprint | ~15 KB per variant | Pre-rendered crisp PNGs in initramfs |

Measure boot timing with `systemd-analyze` and `systemd-analyze blame` comparing `quiet splash` against `nosplash` on target hardware.
