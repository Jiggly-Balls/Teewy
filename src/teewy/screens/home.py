from __future__ import annotations

from typing import TYPE_CHECKING

from textual.screen import Screen

from teewy.records import Song
from teewy.widgets import QueueList

if TYPE_CHECKING:
    from textual.app import ComposeResult

__all__ = ("HomeScreen",)


class HomeScreen(Screen):
    def compose(self) -> ComposeResult:
        yield QueueList(
            [
                Song("Lady of Namek", "Tory Lanez"),
                Song("Stay Strange", "akiaura, Lonown & Olya Holiday"),
            ]
        )
