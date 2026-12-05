from pathlib import Path
from dataclasses import dataclass

__all__ = ("STATIC_SETTINGS", "DYNAMIC_SETTINGS")

@dataclass(frozen=True)
class _StaticSettings:
    music_dir: str

STATIC_SETTINGS: _StaticSettings = _StaticSettings("music_test/")

MUSIC_DIR = Path(__file__).parent.parent.parent / "music_test"

if not MUSIC_DIR.exists():
    raise IndexError(str(MUSIC_DIR))