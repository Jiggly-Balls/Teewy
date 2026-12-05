from __future__ import annotations

import pathlib
from typing import TYPE_CHECKING

import mutagen
from textual.screen import Screen

from teewy.records import Song
from teewy.widgets import QueueList
from teewy.settings import MUSIC_DIR

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from typing import Any

__all__ = ("HomeScreen",)


class HomeScreen(Screen):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        self.song_data: list[Song] = []
        for song in MUSIC_DIR.iterdir():
            metadata = mutagen.File(song, easy=True)

            title = metadata.get("title") or song.name
            author = metadata.get("artist") or "Unavailable"

            self.song_data.append(
                Song(
                    title[0],
                    author[0],
                )
            )


    def compose(self) -> ComposeResult:
        yield QueueList(self.song_data)
