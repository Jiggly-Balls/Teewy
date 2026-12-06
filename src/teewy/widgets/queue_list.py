from __future__ import annotations

import time
from typing import TYPE_CHECKING

import textual
from rich.text import Text
from textual.widget import Widget
from textual.widgets import Label, ListItem, ListView

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.app import Teewy
    from teewy.records import LocalSong

__all__ = ("QueueList",)


class QueueList(Widget):
    app: Teewy

    def __init__(self, song_data: list[LocalSong]) -> None:
        super().__init__()

        self.song_data = song_data
        self._last_play: float = 0.0
        list_view_data: list[ListItem] = []

        for song in self.song_data:
            rich_text = Text(f"\n{song.title}")
            rich_text.append(f"\n — {song.author}", style="magenta italic")

            list_view_data.append(ListItem(Label(rich_text)))

        self.song_list_view = ListView(*list_view_data)

    @textual.on(ListView.Selected)
    def on_list_view_select(self, message: ListView.Selected) -> None:
        if (time.time() - self._last_play) > -0.4:
            item: LocalSong = self.song_data[message.index]

            self.app.player.play_song(item)
            self._last_play = time.time()
            # play_thread = threading.Thread(target=play_file, args=(item.path,))
            # play_thread.run()
            # play_file(self, item.path)
            # self.run_worker(
            #     partial(play_file, self, item.path),
            #     exclusive=True,
            #     thread=True,
            # )

    def compose(self) -> ComposeResult:
        yield self.song_list_view
