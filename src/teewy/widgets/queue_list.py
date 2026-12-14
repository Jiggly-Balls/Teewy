from __future__ import annotations

import time
from typing import TYPE_CHECKING

import textual
from rich.text import Text
from textual.widget import Widget
from textual.widgets import Label, ListItem, ListView

from teewy.records import SongStartEvent

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.app import Teewy
    from teewy.records import LocalSong

__all__ = ("QueueList",)


class QueueList(Widget):
    app: Teewy

    def __init__(self, song_data: list[LocalSong]) -> None:
        super().__init__(id="queue-list")

        self.song_data: list[LocalSong] = song_data
        self._last_play: float = 0.0
        list_view_data: list[ListItem] = []

        for song in self.song_data:
            rich_text = Text(f"\n{song.title}")
            rich_text.append(f"\n — {song.author}", style="magenta italic")

            list_view_data.append(
                ListItem(
                    Label(
                        rich_text,
                        classes="queue-label",
                    ),
                    classes="queue-item",
                )
            )

        self.song_list_view = ListView(*list_view_data)

    @textual.on(ListView.Selected)
    async def on_list_view_select(self, message: ListView.Selected) -> None:
        if (time.time() - self._last_play) > 0.4:
            self._last_play = time.time()

            item: LocalSong = self.song_data[message.index]
            if not item.path.exists():
                self.song_data.remove(item)
                await self.song_list_view.remove_items((message.index,))
                return

            self.app.player.play_song(item)
            self.post_message(SongStartEvent(item))

    def compose(self) -> ComposeResult:
        yield self.song_list_view
