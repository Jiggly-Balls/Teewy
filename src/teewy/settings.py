from __future__ import annotations

import pathlib
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path

__all__ = ("STATIC_SETTINGS",)


@dataclass(frozen=True)
class _StaticSettings:
    music_dir: str


STATIC_SETTINGS: _StaticSettings = _StaticSettings("music_test/")

BASE_DIR: Path = pathlib.Path(__file__).parent
STYLE_DIR: Path = BASE_DIR / "styles"
SCREEN_STYLE_DIR: Path = STYLE_DIR / "screens"
WIDGETS_STYLE_DIR: Path = STYLE_DIR / "widgets"
UNKNOWN_ARTWORK: Path = BASE_DIR / "assets" / "unknown-artwork.png"

MUSIC_DIR: Path | None = BASE_DIR / "music_test"  # TEST
MUSIC_DIR = pathlib.Path("/home/krish/Music/YTMusic/Type Shi")  # TEST
