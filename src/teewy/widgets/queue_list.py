from __future__ import annotations

from typing import TYPE_CHECKING

import textual
from rich.text import Text
from textual.containers import HorizontalGroup
from textual.widget import Widget
from textual.widgets import Label, ListItem, ListView

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.records import Song

__all__ = ("QueueList",)


class QueueList(Widget):
    def __init__(self, song_data: list[Song]) -> None:
        super().__init__()

        self.song_data = song_data
        list_view_data: list[ListItem] = []

        for song in self.song_data:
            rich_text = Text(f"\n{song.title}")
            rich_text.append(f"\n — {song.author}", style="magenta italic")

            list_view_data.append(ListItem(Label(rich_text)))

        self.title_list_view = ListView(*list_view_data)

    @textual.on(ListView.Selected)
    def on_list_view_select(self, message: ListView.Selected) -> None:
        item = self.song_data[message.index].title

    def compose(self) -> ComposeResult:
        yield HorizontalGroup(self.title_list_view)
