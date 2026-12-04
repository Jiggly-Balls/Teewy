from __future__ import annotations

from typing import TYPE_CHECKING

from textual.screen import Screen
from textual.widgets import Label

from teewy.screens import ScreenEnum

if TYPE_CHECKING:
    from textual.app import ComposeResult

__all__ = ("HomeScreen",)


class HomeScreen(Screen):
    def compose(self) -> ComposeResult:
        yield Label("This the home screen!")

    def on_click(self) -> None:
        self.app.push_screen(ScreenEnum.PLAYLISTS)
