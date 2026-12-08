from __future__ import annotations

from typing import TYPE_CHECKING

import mutagen
from textual.screen import Screen

from teewy.records import LocalSong
from teewy.settings import MUSIC_DIR, STYLE_DIR
from teewy.widgets import PlayProfile, QueueList

if TYPE_CHECKING:
    from typing import Any

    from textual.app import ComposeResult

__all__ = ("HomeScreen",)


class HomeScreen(Screen):
    CSS_PATH = [
        STYLE_DIR / "play_profile.tcss",
        STYLE_DIR / "home.tcss",
    ]

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        self.song_data: list[LocalSong] = []
        for song in MUSIC_DIR.iterdir():
            metadata = mutagen.File(song, easy=True)

            title = metadata.get("title") or song.name
            author = metadata.get("artist") or "Unavailable"

            self.song_data.append(
                LocalSong(
                    title[0],
                    author[0],
                    song,
                )
            )

    def compose(self) -> ComposeResult:
        yield QueueList(self.song_data)
        yield PlayProfile(self.song_data[0])
