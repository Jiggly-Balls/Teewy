from __future__ import annotations

from typing import TYPE_CHECKING

from textual.screen import Screen
from textual.widgets import Label

from teewy.screens import ScreenEnum

if TYPE_CHECKING:
    from textual.app import ComposeResult

__all__ = ("PlayLists",)


class PlayLists(Screen):
    def on_click(self) -> None:
        self.app.push_screen(ScreenEnum.HOME)

    def compose(self) -> ComposeResult:
        yield Label("This the playlist screen!")
