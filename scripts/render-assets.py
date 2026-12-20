#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Render crisp Dusk and Porcelain PNG assets for beonux-plymouth from the canonical plain b SVG."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

LOCK_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="{color}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><rect x="4.5" y="11" width="15" height="9.5" rx="2.5"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11"/></svg>"""
BULLET_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 12 12" width="12" height="12"><circle cx="6" cy="6" r="3.5" fill="{color}"/></svg>"""
PILL_SVG_TPL = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect x="0" y="0" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/></svg>"""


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

    render_svg_file(logo_svg, out_dir / "logo.png", height=88)
    render_svg_file(logo_svg, out_dir / "logo@2x.png", height=176)
    render_svg_text(PILL_SVG_TPL.format(w=320, h=6, r=3, fill=track_hex, stroke="none", sw=0), out_dir / "track.png")
    render_svg_text(PILL_SVG_TPL.format(w=320, h=6, r=3, fill=fill_hex, stroke="none", sw=0), out_dir / "fill.png")
    render_svg_text(
        PILL_SVG_TPL.format(w=360, h=44, r=12, fill=entry_fill, stroke=entry_stroke, sw=1.5),
        out_dir / "entry.png",
    )
    render_svg_text(LOCK_SVG_TPL.format(color=fg_hex), out_dir / "lock.png", width=20, height=20)
    render_svg_text(BULLET_SVG_TPL.format(color=fg_hex), out_dir / "bullet.png", width=8, height=8)

    # Render a 1280x720 preview PNG for documentation & visual verification
    preview_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">
      <rect width="1280" height="720" fill="{bg_hex}"/>
      <g transform="translate(608, 298) scale(4.09)">
        {logo_svg.read_text(encoding='utf-8').split('<path', 1)[1].rsplit('</svg>', 1)[0].replace('d="', '<path fill="' + fg_hex + '" d="', 1) if False else ''}
      </g>
    </svg>"""
    _ = preview_svg  # composite cleanly with ImageMagick if available
    if shutil.which("magick"):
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
                "+0-18",
                "-composite",
                "(",
                str(out_dir / "track.png"),
                "-resize",
                "180x4!",
                ")",
                "-gravity",
                "center",
                "-geometry",
                "+0+54",
                "-composite",
                "(",
                str(out_dir / "fill.png"),
                "-resize",
                "112x4!",
                ")",
                "-gravity",
                "center",
                "-geometry",
                "-34+54",
                "-composite",
                str(preview_out),
            ],
            check=True,
        )


def main() -> int:
    """Function `main`."""
    if not shutil.which("rsvg-convert"):
        raise SystemExit("rsvg-convert is required to regenerate PNG assets from SVGs.")
    build_theme(
        name="beonux",
        logo_svg=ASSETS / "beonux-symbol-white.svg",
        bg_hex="#0d0d18",
        fg_hex="#ffffff",
        track_hex="#26273c",
        fill_hex="#f3f4f8",
        entry_fill="#161626",
        entry_stroke="#464860",
    )
    build_theme(
        name="beonux-porcelain",
        logo_svg=ASSETS / "beonux-symbol-black.svg",
        bg_hex="#f7f6f2",
        fg_hex="#14131a",
        track_hex="#dcdce6",
        fill_hex="#14131a",
        entry_fill="#ffffff",
        entry_stroke="#b8bac9",
    )
    print("[render-assets] Rendered Dusk (beonux) and Porcelain (beonux-porcelain) Plymouth assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
