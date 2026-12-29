"""The pictures are drawn in a temporary folder, by small stand-ins for rsvg-convert and magick."""

import contextlib
import importlib.util
import io
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/render-assets.py"
SPEC = importlib.util.spec_from_file_location("render_assets", SCRIPT)
render_assets = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render_assets)

# Writes the start of a PNG in the size that was asked for, or in the size of the SVG, and notes the call.
# Like the real program, it rounds a size up.
RSVG = r"""
import json, math, re, struct, sys
args = sys.argv[1:]
out = args[args.index("-o") + 1]
text = open(args[-1], encoding="utf-8").read() if args[-1].endswith(".svg") else sys.stdin.read()
_, _, wide, high = map(float, re.search(r'viewBox="([^"]+)"', text)[1].split())
height = float(args[args.index("-h") + 1]) if "-h" in args else high
width = float(args[args.index("-w") + 1]) if "-w" in args else wide * height / high
with open(out, "wb") as file:
    file.write(b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR" + struct.pack(">II", math.ceil(width), math.ceil(height)))
with open(LOG, "a", encoding="utf-8") as file:
    file.write(json.dumps([out, text]) + "\n")
"""
MAGICK = """
import json, sys
with open(sys.argv[-1], "w", encoding="utf-8") as file:
    json.dump(sys.argv[1:], file)
"""


def pictures(root: Path) -> dict[str, tuple[int, ...]]:
    """The size of each theme picture below a folder."""
    return {
        path.relative_to(root).as_posix(): struct.unpack(">II", path.read_bytes()[16:24])
        for path in root.glob("themes/*/*.png")
    }


class TestRenderAssets(unittest.TestCase):
    """Nothing here writes to the pictures of this repository."""

    def setUp(self) -> None:
        """Point the script at a temporary folder, with only the stand-in for rsvg-convert on PATH."""
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.bin, self.log = self.root / "bin", self.root / "calls"
        self.bin.mkdir()
        shutil.copytree(ROOT / "assets", self.root / "assets", ignore=shutil.ignore_patterns("*.png"))
        self.stand_in("rsvg-convert", RSVG.replace("LOG", repr(str(self.log))))
        for change in (
            mock.patch.multiple(render_assets, ROOT=self.root, ASSETS=self.root / "assets"),
            mock.patch.dict(os.environ, PATH=str(self.bin)),
        ):
            change.start()
            self.addCleanup(change.stop)

    def stand_in(self, name: str, text: str) -> None:
        """Put a small program on PATH."""
        path = self.bin / name
        path.write_text(f"#!{sys.executable}\n{text}", encoding="utf-8")
        path.chmod(0o755)

    def render(self) -> str:
        """Draw everything, and return what is printed."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(render_assets.main(), 0)
        return out.getvalue()

    def drawn(self) -> dict[str, str]:
        """The SVG that each picture was drawn from."""
        calls = map(json.loads, self.log.read_text(encoding="utf-8").splitlines())
        return {Path(out).relative_to(self.root).as_posix(): text for out, text in calls}

    def test_it_draws_the_committed_pictures(self) -> None:
        """It draws the pictures that the themes have, each in the committed size."""
        self.assertIn("Rendered Dusk (beonux) and Porcelain (beonux-porcelain)", self.render())
        self.assertEqual(pictures(self.root), pictures(ROOT))

    def test_each_theme_has_its_own_logo_and_colours(self) -> None:
        """Each theme gets its own logo and its own colours."""
        self.render()
        drawn = self.drawn()
        for theme, logo, colours in (
            ("beonux", "white", ("#26273c", "#f1f0f8", "#161626", "#f1f0f8", "#f1f0f8", "#f1f0f8")),
            ("beonux-porcelain", "black", ("#dcdce6", "#14131a", "#ffffff", "#14131a", "#14131a", "#14131a")),
        ):
            source = (ROOT / f"assets/beonux-symbol-{logo}.svg").read_text(encoding="utf-8")
            for name in ("logo.png", "logo@2x.png"):
                self.assertEqual(drawn[f"themes/{theme}/{name}"], source)
            for name, colour in zip(("track", "fill", "entry", "lock", "bullet", "caps@2x"), colours, strict=True):
                self.assertIn(f'"{colour}"', drawn[f"themes/{theme}/{name}.png"], (theme, name))

    def test_previews_need_magick(self) -> None:
        """Without magick there is no preview; with it, each theme has one on its own background."""
        self.render()
        self.assertEqual(list((self.root / "assets").glob("*.png")), [])
        self.stand_in("magick", MAGICK)
        self.render()
        for theme, background in (("beonux", "#0d0d18"), ("beonux-porcelain", "#f7f6f2")):
            preview = self.root / f"assets/preview-{theme}.png"
            args = json.loads(preview.read_text(encoding="utf-8"))
            self.assertEqual(args[:3], ["-size", "1280x720", f"xc:{background}"])
            for name in ("logo", "track", "fill"):
                self.assertIn(str(self.root / f"themes/{theme}/{name}.png"), args)

    def test_a_failed_program_stops_it(self) -> None:
        """When a picture cannot be drawn, it stops and does not say that all is well."""
        for name in ("logo.png", "bullet.png"):
            with self.subTest(name):
                self.stand_in("rsvg-convert", f"import sys\nsys.exit(3 if {name!r} in ' '.join(sys.argv) else 0)")
                out = io.StringIO()
                with contextlib.redirect_stdout(out), self.assertRaises(subprocess.CalledProcessError) as stop:
                    render_assets.main()
                self.assertEqual((stop.exception.returncode, out.getvalue()), (3, ""))

    def test_without_rsvg_convert_it_says_what_is_missing(self) -> None:
        """Started by itself without rsvg-convert, it says what is missing and draws nothing."""
        (self.bin / "rsvg-convert").unlink()
        before = pictures(ROOT)
        done = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(done.returncode, 1)
        self.assertIn("rsvg-convert is required", done.stderr)
        self.assertEqual(pictures(ROOT), before)


if __name__ == "__main__":
    unittest.main()
