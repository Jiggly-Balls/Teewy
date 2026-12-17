from __future__ import annotations

from typing import TYPE_CHECKING

import mutagen
import textual
from textual.containers import Container, Vertical
from textual.screen import Screen

from teewy.records import LocalSong, SongStartEvent
from teewy.settings import SCREEN_STYLE_DIR, WIDGETS_STYLE_DIR
from teewy.widgets import PlayerControl, PlayerProfile, QueueList

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Any

    from textual.app import ComposeResult

    from teewy.app import Teewy

__all__ = ("HomeScreen",)


class HomeScreen(Screen):
    app: Teewy

    CSS_PATH = [
        SCREEN_STYLE_DIR / "home.tcss",
        WIDGETS_STYLE_DIR / "player-controller.tcss",
    ]

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        self.song_data: list[LocalSong] = []

        for song in self.app.music_dir.iterdir():
            if song.is_file():
                metadata: Any | None = mutagen.File(song, easy=True)
                if metadata is None:
                    continue

                title: tuple[str] | None = metadata.get("title")
                author: tuple[str] | None = metadata.get("artist")

                if title is None:
                    song_title = song.name
                else:
                    song_title = title[0]
                if author is None:
                    song_author = "Unknown"
                else:
                    song_author = author[0]

                self.song_data.append(
                    LocalSong(
                        song_title,
                        song_author,
                        song,
                        int(metadata.info.length),
                    )
                )

        self.queue_list = QueueList(self.song_data)
        self.play_profile = PlayerProfile(self.song_data[0] if self.song_data else None)
        self.player_controller = PlayerControl(self.song_data)

        self._song_start_subs: tuple[Callable[[SongStartEvent], None], ...] = (
            self.play_profile.push_song_start,
            self.player_controller.push_song_start,
        )

    @textual.on(SongStartEvent)
    def song_start_event(self, song: SongStartEvent) -> None:
        for func in self._song_start_subs:
            func(song)

    def compose(self) -> ComposeResult:
        with Container(id="app-grid"):
            with Vertical(id="left-widgets"):
                yield self.queue_list
                yield self.player_controller

            with Vertical(id="right-pane"):
                yield self.play_profile
