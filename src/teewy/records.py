from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, StrEnum, auto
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


class PlayerControlButtons(StrEnum):
    REWIND = auto()
    PLAY_PAUSE = auto()
    FAST_FORWARD = auto()
    REPEAT = auto()
    SHUFFLE = auto()


class RepeatModes(Enum):
    PLAYLIST = auto()
    CURRENT = auto()
    OFF = auto()


class ShuffleModes(Enum):
    ON = auto()
    OFF = auto()
