#!/usr/bin/env python3
# SPDX-License-Identifier: MIT OR Apache-2.0
"""Render crisp Dusk and Porcelain PNG assets for beonux-plymouth from the canonical plain b SVG."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

LOCK_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="{color}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="4.5" y="11" width="15" height="9.5" rx="2.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/></svg>"""
CAPS_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="{color}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5L4 11.5h4v4h8v-4h4z"/><rect x="8" y="18.5" width="8" height="2.5" rx="0.6"/></svg>"""
BULLET_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8" width="8" height="8"><circle cx="4" cy="4" r="3.5" fill="{color}"/></svg>"""
PILL_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect x="{i}" y="{i}" width="{iw}" height="{ih}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/></svg>"""


def render_svg_text(svg_text: str, out_png: Path, width: int | None = None, height: int | None = None) -> None:
    """Function `render_svg_text`."""
    cmd = ["rsvg-convert", "-f", "png"]
    if width:
        cmd += ["-w", str(width)]
    if height:
        cmd += ["-h", str(height)]
    cmd += ["-o", str(out_png)]
    subprocess.run(cmd, input=svg_text.encode("utf-8"), check=True)


def render_svg_file(svg_path: Path, out_png: Path, height: int) -> None:
    """Function `render_svg_file`."""
    subprocess.run(
        ["rsvg-convert", "-f", "png", "-h", str(height), "-o", str(out_png), str(svg_path)],
        check=True,
    )


def pill(w: int, h: int, r: float, fill: str, stroke: str = "none", sw: float = 0) -> str:
    """A rounded bar or field, with its edge inside the picture."""
    return PILL_SVG_TPL.format(w=w, h=h, i=sw / 2, iw=w - sw, ih=h - sw, r=r, fill=fill, stroke=stroke, sw=sw)


def preview(name: str, out_dir: Path, bg_hex: str) -> None:
    """Draw what the screen shows while the computer starts, for the documentation."""
    preview_out = ROOT / "assets" / f"preview-{name}.png"
    subprocess.run(
        [
            "magick",
            "-size",
            "1280x720",
            f"xc:{bg_hex}",
            "(",
            str(out_dir / "logo.png"),
            ")",
            "-gravity",
            "center",
            "-geometry",
            "+0-34",
            "-composite",
            "(",
            str(out_dir / "track.png"),
            "-resize",
            "233x5!",
            ")",
            "-gravity",
            "center",
            "-geometry",
            "+0+62",
            "-composite",
            "(",
            str(out_dir / "fill.png"),
            "-resize",
            "144x5!",
            ")",
            "-gravity",
            "center",
            "-geometry",
            "-44+62",
            "-composite",
            str(preview_out),
        ],
        check=True,
    )


def build_theme(
    name: str,
    logo_svg: Path,
    bg_hex: str,
    fg_hex: str,
    track_hex: str,
    fill_hex: str,
    entry_fill: str,
    entry_stroke: str,
) -> None:
    """Function `build_theme`."""
    out_dir = ROOT / "themes" / name
    out_dir.mkdir(parents=True, exist_ok=True)

    for unit, tail in ((1, ""), (2, "@2x")):
        render_svg_file(logo_svg, out_dir / f"logo{tail}.png", height=89 * unit)
        render_svg_text(pill(233, 34, 8, entry_fill, entry_stroke, 1), out_dir / f"entry{tail}.png", 233 * unit, 34 * unit)
        for sign, drawing, side in (("lock", LOCK_SVG_TPL, 21), ("caps", CAPS_SVG_TPL, 21), ("bullet", BULLET_SVG_TPL, 8)):
            render_svg_text(drawing.format(color=fg_hex), out_dir / f"{sign}{tail}.png", side * unit, side * unit)
    # The script scales these two to the width of the bar.
    render_svg_text(pill(233, 5, 2.5, track_hex), out_dir / "track.png", 466, 10)
    render_svg_text(pill(233, 5, 2.5, fill_hex), out_dir / "fill.png", 466, 10)

    if shutil.which("magick"):
        preview(name, out_dir, bg_hex)


def main() -> int:
    """Function `main`."""
    if not shutil.which("rsvg-convert"):
        raise SystemExit("rsvg-convert is required to regenerate PNG assets from SVGs.")
    build_theme(
        name="beonux",
        logo_svg=ASSETS / "beonux-symbol-white.svg",
        bg_hex="#0d0d18",
        fg_hex="#f1f0f8",
        track_hex="#26273c",
        fill_hex="#f1f0f8",
        entry_fill="#161626",
        entry_stroke="#7a7c98",
    )
    build_theme(
        name="beonux-porcelain",
        logo_svg=ASSETS / "beonux-symbol-black.svg",
        bg_hex="#f7f6f2",
        fg_hex="#14131a",
        track_hex="#dcdce6",
        fill_hex="#14131a",
        entry_fill="#ffffff",
        entry_stroke="#7c7e90",
    )
    print("[render-assets] Rendered Dusk (beonux) and Porcelain (beonux-porcelain) Plymouth assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
