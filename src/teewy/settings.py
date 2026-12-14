from __future__ import annotations

import pathlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path

__all__ = (
    "BASE_DIR",
    "MUSIC_DIR",
    "SCREEN_STYLE_DIR",
    "SELECTED_THEME_STYLE",
    "STYLE_DIR",
    "THEMES_STYLE_DIR",
    "UNKNOWN_ARTWORK",
    "WIDGETS_STYLE_DIR",
)

BASE_DIR: Path = pathlib.Path(__file__).parent
STYLE_DIR: Path = BASE_DIR / "styles"
SCREEN_STYLE_DIR: Path = STYLE_DIR / "screens"
WIDGETS_STYLE_DIR: Path = STYLE_DIR / "widgets"
THEMES_STYLE_DIR: Path = STYLE_DIR / "themes"
SELECTED_THEME_STYLE: str = "eye-bleed.tcss"
UNKNOWN_ARTWORK: Path = BASE_DIR / "assets" / "unknown-artwork.png"

MUSIC_DIR: Path | None = BASE_DIR / "music_test"  # TEST
MUSIC_DIR = pathlib.Path("/home/krish/Music/YTMusic/Type Shi")  # TEST
