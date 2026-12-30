# SPDX-License-Identifier: MIT
"""Unit tests for beonux-plymouth themes and scripts."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestBeonuxPlymouth(unittest.TestCase):
    """Class `TestBeonuxPlymouth`."""
    def test_the_themes_pass_their_check(self) -> None:
        """Function `test_the_themes_pass_their_check`."""
        res = subprocess.run(
            ["python3", str(ROOT / "scripts/check-plymouth.py")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("verified 2 themes", res.stdout)

    def test_both_themes_have_their_colours_and_sharp_pictures(self) -> None:
        """Function `test_both_themes_have_their_colours_and_sharp_pictures`."""
        dusk = (ROOT / "themes/beonux/beonux.script").read_text(encoding="utf-8")
        porcelain = (ROOT / "themes/beonux-porcelain/beonux-porcelain.script").read_text(encoding="utf-8")

        self.assertIn("ground.r = 0.051;\nground.g = 0.051;\nground.b = 0.094;\n", dusk)
        self.assertIn("ground.r = 0.969;\nground.g = 0.965;\nground.b = 0.949;\n", porcelain)
        self.assertIn('Image("logo@2x.png")', dusk)
        self.assertIn('Image("logo@2x.png")', porcelain)
        self.assertIn("display_password_cb", dusk)
        self.assertIn("display_password_cb", porcelain)

    def test_only_the_colours_differ(self) -> None:
        """After the lines with the colours, both scripts are the same."""
        rest = [
            (ROOT / f"themes/{name}/{name}.script").read_text(encoding="utf-8").split("ink.b = ")[1].split("\n", 1)[1]
            for name in ("beonux", "beonux-porcelain")
        ]
        self.assertIn("fun display_password_cb", rest[0])
        self.assertEqual(*rest)

    def test_canonical_plain_b_svg_has_no_circle(self) -> None:
        """Function `test_canonical_plain_b_svg_has_no_circle`."""
        for name in ("beonux-symbol-white.svg", "beonux-symbol-black.svg"):
            svg = (ROOT / "assets" / name).read_text(encoding="utf-8")
            self.assertNotIn("<circle", svg)
            self.assertIn("<path", svg)


if __name__ == "__main__":
    unittest.main()
