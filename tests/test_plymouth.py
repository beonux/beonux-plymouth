# SPDX-License-Identifier: MIT
"""Unit tests for beonux-plymouth themes and scripts."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestBeonuxPlymouth(unittest.TestCase):
    """Class `TestBeonuxPlymouth`."""
    def test_validator_passes(self) -> None:
        """Function `test_validator_passes`."""
        res = subprocess.run(
            ["python3", str(ROOT / "scripts/check-plymouth.py")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("verified 2 themes", res.stdout)

    def test_dusk_and_porcelain_colors_and_hidpi(self) -> None:
        """Function `test_dusk_and_porcelain_colors_and_hidpi`."""
        dusk = (ROOT / "themes/beonux/beonux.script").read_text(encoding="utf-8")
        porcelain = (ROOT / "themes/beonux-porcelain/beonux-porcelain.script").read_text(encoding="utf-8")

        self.assertIn("Window.SetBackgroundTopColor(0.051, 0.051, 0.094)", dusk)
        self.assertIn("Window.SetBackgroundTopColor(0.969, 0.965, 0.949)", porcelain)
        self.assertIn('Image("logo@2x.png")', dusk)
        self.assertIn('Image("logo@2x.png")', porcelain)
        self.assertIn("display_password_cb", dusk)
        self.assertIn("display_password_cb", porcelain)

    def test_canonical_plain_b_svg_has_no_circle(self) -> None:
        """Function `test_canonical_plain_b_svg_has_no_circle`."""
        for name in ("beonux-symbol-white.svg", "beonux-symbol-black.svg"):
            svg = (ROOT / "assets" / name).read_text(encoding="utf-8")
            self.assertNotIn("<circle", svg)
            self.assertIn("<path", svg)


if __name__ == "__main__":
    unittest.main()
