from __future__ import annotations

from typing import TYPE_CHECKING

import textual
from textual.widget import Widget
from textual.widgets import DataTable, Button
from textual.coordinate import Coordinate

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.records import Song

__all__ = ("QueueList",)


class QueueList(Widget):
    def __init__(self, song_data: list[Song]) -> None:
        super().__init__()

        self.queue_table: DataTable[str] = DataTable()

        self.queue_table.add_columns("Title", "Author")
        self.queue_table.cursor_type = "row"
        for song in song_data:
            self.queue_table.add_row(song.title, song.author)

    @textual.on(DataTable.RowSelected)
    def on_row_select(self, message: DataTable.RowSelected) -> None:
        row = self.queue_table.get_row(message.row_key)
        self.queue_table.add_row(*row)

    def compose(self) -> ComposeResult:
        yield self.queue_table
