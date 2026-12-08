from dataclasses import dataclass
from pathlib import Path

__all__ = ("STATIC_SETTINGS",)


@dataclass(frozen=True)
class _StaticSettings:
    music_dir: str


STATIC_SETTINGS: _StaticSettings = _StaticSettings("music_test/")

BASE_DIR = Path(__file__).parent.parent.parent
STYLE_DIR = BASE_DIR / "src" / "teewy" / "styles"
MUSIC_DIR = BASE_DIR / "music_test"
MUSIC_DIR = Path("/home/krish/Music/YTMusic/Type Shi")

if not MUSIC_DIR.exists():
    raise IndexError(str(MUSIC_DIR))
