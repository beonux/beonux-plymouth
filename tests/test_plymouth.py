# SPDX-License-Identifier: MIT
"""Unit tests for beonux-plymouth themes and scripts."""

from __future__ import annotations

import re
import struct
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Each number is the sum of the two before it, so two neighbours stand to each other as 1 to 1.618.
GOLDEN = [5, 8, 13, 21, 34, 55, 89, 144, 233]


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

    def test_every_size_on_the_start_screen_is_in_the_golden_row(self) -> None:
        """Places, gaps and text in both scripts, and the pictures. A sharp screen gets twice each number."""
        for name in ("beonux", "beonux-porcelain"):
            script = (ROOT / f"themes/{name}/{name}.script").read_text(encoding="utf-8")
            sums = [int(number) for inside in re.findall(r"\(([\d+ ]+)\) \* unit", script) for number in inside.split("+")]
            sizes = [int(number) for number in re.findall(r"(\d+) \* unit", script)] + sums
            self.assertGreater(len(sizes), 12)
            self.assertLessEqual(set(sizes), set(GOLDEN), name)
            self.assertEqual(re.findall(r"Beonux Sans (\d+)px", script), ["26", "13"])
            for path in (ROOT / "themes" / name).glob("*.png"):
                width, height = struct.unpack(">II", path.read_bytes()[16:24])
                double = [2 * size for size in GOLDEN]
                self.assertIn(height, GOLDEN if height in GOLDEN else double, path.name)
                if not path.name.startswith("logo"):
                    self.assertIn(width, GOLDEN if height in GOLDEN else double, path.name)

    def test_the_readme_gives_the_real_size_of_a_theme(self) -> None:
        """It travels in the start file, so it may not grow unseen."""
        sizes = [sum(path.stat().st_size for path in (ROOT / "themes" / name).iterdir()) for name in ("beonux", "beonux-porcelain")]
        words = f"| {sizes[0] / 1000:.0f} KB dark, {sizes[1] / 1000:.0f} KB light |"
        for name in ("README.md", "docs/BENCHMARKS.md"):
            self.assertIn(words, (ROOT / name).read_text(encoding="utf-8"), name)
        self.assertLess(max(sizes), 25_000)

    def test_canonical_plain_b_svg_has_no_circle(self) -> None:
        """Function `test_canonical_plain_b_svg_has_no_circle`."""
        for name in ("beonux-symbol-white.svg", "beonux-symbol-black.svg"):
            svg = (ROOT / "assets" / name).read_text(encoding="utf-8")
            self.assertNotIn("<circle", svg)
            self.assertIn("<path", svg)


if __name__ == "__main__":
    unittest.main()
