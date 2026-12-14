from __future__ import annotations

from typing import TYPE_CHECKING

import mutagen
import textual
from textual.screen import Screen

from teewy.records import LocalSong, SongStartEvent
from teewy.settings import MUSIC_DIR, SCREEN_STYLE_DIR, WIDGETS_STYLE_DIR
from teewy.widgets import PlayProfile, QueueList

if TYPE_CHECKING:
    from typing import Any

    from textual.app import ComposeResult

    from teewy.app import Teewy

__all__ = ("HomeScreen",)


class HomeScreen(Screen):
    app: Teewy

    CSS_PATH = [
        SCREEN_STYLE_DIR / "home.tcss",
        WIDGETS_STYLE_DIR / "play_profile.tcss",
        WIDGETS_STYLE_DIR / "queue_list.tcss",
    ]

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        self.song_data: list[LocalSong] = []
        if MUSIC_DIR is None:
            raise ValueError

        for song in MUSIC_DIR.iterdir():
            if song.is_file():
                metadata = mutagen.File(song, easy=True)

                title = metadata.get("title") or song.name
                author = metadata.get("artist") or "Unavailable"

                self.song_data.append(
                    LocalSong(
                        title[0],
                        author[0],
                        song,
                        int(metadata.info.length),
                    )
                )

        self.queue_list = QueueList(self.song_data)
        self.play_profile = PlayProfile(self.song_data[0])

    @textual.on(SongStartEvent)
    def song_start_event(self, song: SongStartEvent) -> None:
        self.play_profile.push_song_start(song)

    def compose(self) -> ComposeResult:
        yield self.queue_list
        yield self.play_profile
