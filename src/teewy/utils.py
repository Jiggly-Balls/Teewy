from __future__ import annotations

import contextlib
import json
import os
import subprocess
from pathlib import Path
from typing import TYPE_CHECKING

import mutagen
from mutagen.flac import FLAC
from mutagen.id3 import ID3
from mutagen.mp4 import MP4

from teewy.settings import CONFIG_PATH

if TYPE_CHECKING:
    from collections.abc import Generator
    from typing import Any


__all__ = (
    "MISSING",
    "cover_bytes",
    "load_music_dir",
    "quiet_stderr",
    "save_music_dir",
)

MISSING: Any = object()


@contextlib.contextmanager
def quiet_stderr() -> Generator[None, None, None]:
    saved = os.dup(2)
    devnull = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull, 2)
    try:
        yield
    finally:
        os.dup2(saved, 2)
        os.close(devnull)
        os.close(saved)


def cover_bytes(path: Path) -> bytes | None:
    f = mutagen.File(path)
    if (isinstance(f.tags, ID3) or hasattr(f, "tags")) and (
        f.tags and "APIC:" in str(f.tags.keys())
    ):
        for k in f.tags:
            if k.startswith("APIC"):
                return f.tags[k].data
    if isinstance(f, MP4):
        try:
            covr = f.tags.get("covr")
            return bytes(covr[0]) if covr else None
        except AttributeError:
            # fmt: off
            result = subprocess.run([  # noqa: S607
                    "ffmpeg", "-ss", "00:00:04", "-i", str(path),
                    "-vframes", "1", "-f", "image2pipe", "-vcodec", "mjpeg", "-"
                ],
                check=False,
                capture_output=True
            )
            # fmt: on
            return result.stdout or None
    if isinstance(f, FLAC):
        return f.pictures[0].data if f.pictures else None
    return None


def load_music_dir() -> Path | None:
    try:
        return Path(json.loads(CONFIG_PATH.read_text())["music_dir"])
    except (OSError, KeyError, ValueError):
        return None


def save_music_dir(path: Path) -> None:
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps({"music_dir": str(path)}))
