# SPDX-License-Identifier: MIT OR Apache-2.0
"""Validate Beonux Plymouth theme files, scripts, and PNG assets."""

from __future__ import annotations

import configparser
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# What a script may call, read from script.so of plymouth 26.134.222. Any other name does nothing, and says so nowhere.
CALLS = {f"Set{name}Function" for name in (
    "Refresh", "BootProgress", "RootMounted", "KeyboardInput", "UpdateStatus", "DisplayNormal", "DisplayPassword",
    "DisplayQuestion", "DisplayPrompt", "ValidateInput", "DisplayHotplug", "DisplayMessage", "HideMessage", "Quit",
    "SystemUpdate")} | {"GetMode", "GetCapslockState", "SetRefreshRate"}
# The one file from outside. It is there only when the start speaks French.
LANGUAGE = "../../../../../run/beonux/french.png"
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def fail(msg: str) -> None:
    """Function `fail`."""
    print(f"[check-plymouth] ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def png_size(path: Path) -> tuple[int, int]:
    """Function `png_size`."""
    raw = path.read_bytes()
    if len(raw) < 24 or raw[:8] != PNG_SIG:
        fail(f"Not a valid PNG: {path.relative_to(ROOT)}")
    return struct.unpack(">II", raw[16:24])


def check_script(script_file: Path, src: str) -> None:
    """The brackets close, each needed function is set, and Plymouth knows every name."""
    # Balance check for braces and parentheses (ignoring comments)
    stripped = re.sub(r"//.*", "", src)
    if stripped.count("{") != stripped.count("}"):
        fail(f"Unbalanced braces in {script_file.relative_to(ROOT)}")
    if stripped.count("(") != stripped.count(")"):
        fail(f"Unbalanced parentheses in {script_file.relative_to(ROOT)}")

    required_cbs = [
        "Plymouth.SetRefreshFunction",
        "Plymouth.SetBootProgressFunction",
        "Plymouth.SetDisplayPasswordFunction",
        "Plymouth.SetDisplayNormalFunction",
        "Plymouth.SetDisplayMessageFunction",
        "Plymouth.SetHideMessageFunction",
        "Plymouth.SetQuitFunction",
    ]
    for cb in required_cbs:
        if cb not in src:
            fail(f"Missing callback {cb} in {script_file.relative_to(ROOT)}")

    for call in sorted(set(re.findall(r"Plymouth\.(\w+)", stripped)) - CALLS):
        fail(f"Plymouth has no {call}: {script_file.relative_to(ROOT)}")


def check_image(tdir: Path, img_name: str) -> None:
    """Stop when a picture that the theme names is not there, or is empty."""
    img_path = tdir / img_name
    if not img_path.is_file():
        fail(f"Missing referenced image {img_name} in {tdir.relative_to(ROOT)}")
    w, h = png_size(img_path)
    if w <= 0 or h <= 0:
        fail(f"Zero-sized PNG: {img_path.relative_to(ROOT)}")


def check_theme(theme_name: str) -> int:
    """Function `check_theme`."""
    tdir = ROOT / "themes" / theme_name
    ply = tdir / f"{theme_name}.plymouth"
    if not ply.is_file():
        fail(f"Missing theme descriptor: {ply.relative_to(ROOT)}")

    cfg = configparser.ConfigParser(interpolation=None)
    cfg.read(ply, encoding="utf-8")
    if "Plymouth Theme" not in cfg or "script" not in cfg:
        fail(f"Missing required sections in {ply.relative_to(ROOT)}")
    if cfg["Plymouth Theme"].get("ModuleName") != "script":
        fail(f"Expected ModuleName=script in {ply.relative_to(ROOT)}")

    script_file = tdir / Path(cfg["script"]["ScriptFile"]).name
    if not script_file.is_file():
        fail(f"Missing script file: {script_file.relative_to(ROOT)}")

    src = script_file.read_text(encoding="utf-8")
    check_script(script_file, src)
    images = sorted(set(re.findall(r'Image\("([^"]+)"\)', src)) - {LANGUAGE})
    if not images:
        fail(f"No Image() references in {script_file.relative_to(ROOT)}")
    for img_name in images:
        check_image(tdir, img_name)

    # Verify HiDPI logo is strictly larger than standard logo
    w1, h1 = png_size(tdir / "logo.png")
    w2, h2 = png_size(tdir / "logo@2x.png")
    if h2 < h1 * 2 - 2:
        fail(f"HiDPI logo@2x.png ({w2}x{h2}) must be 2x logo.png ({w1}x{h1}) in {theme_name}")
    return len(images)


def main() -> int:
    """Function `main`."""
    total_imgs = 0
    for theme in ("beonux", "beonux-porcelain"):
        total_imgs += check_theme(theme)
    print(f"[check-plymouth] OK: verified 2 themes (beonux, beonux-porcelain), {total_imgs} PNG assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
