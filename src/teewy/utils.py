from __future__ import annotations

import contextlib
import os
from typing import TYPE_CHECKING

import mutagen
from mutagen.flac import FLAC
from mutagen.id3 import ID3
from mutagen.mp4 import MP4

if TYPE_CHECKING:
    from collections.abc import Generator
    from pathlib import Path


__all__ = (
    "cover_bytes",
    "quiet_stderr",
)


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


def cover_bytes(path: Path) -> None | bytes:
    f = mutagen.File(path)
    if (
        isinstance(f.tags, ID3)
        or hasattr(f, "tags")
        and f.tags
        and "APIC:" in str(f.tags.keys())
    ):
        for k in f.tags.keys():
            if k.startswith("APIC"):
                return f.tags[k].data
    if isinstance(f, MP4):
        covr = f.tags.get("covr")
        return bytes(covr[0]) if covr else None
    if isinstance(f, FLAC):
        return f.pictures[0].data if f.pictures else None
    return None
