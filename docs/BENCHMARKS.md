# beonux-plymouth · benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Files of one theme | 19 KB dark, 20 KB light | Counted from the files, and checked by a test |

Measure boot timing with `systemd-analyze` and `systemd-analyze blame` comparing `quiet splash` against `nosplash` on target hardware.
