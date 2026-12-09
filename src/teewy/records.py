from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from textual.message import Message

if TYPE_CHECKING:
    from pathlib import Path


@dataclass(frozen=True)
class LocalSong:
    title: str
    author: str
    path: Path
    length: int


class SongStartEvent(Message):
    def __init__(self, song: LocalSong) -> None:
        super().__init__()
        self.song: LocalSong = song


class SongPlayEvent(Message):
    def __init__(self, current: int, total: int, song: LocalSong) -> None:
        super().__init__()
        self.current: int = current
        self.total: int = total
        self.song: LocalSong = song

