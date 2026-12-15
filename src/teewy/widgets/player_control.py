from __future__ import annotations

from typing import TYPE_CHECKING

from textual.containers import Center
from textual.widget import Widget
from textual.widgets import ProgressBar

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.app import Teewy

__all__ = ("PlayerControl",)


class PlayerControl(Widget):
    app: Teewy

    def __init__(self) -> None:
        super().__init__(id="player-controller")
        self.progress_bar: ProgressBar = ProgressBar(
            id="song-progress-bar", show_eta=False, show_percentage=False
        )

    def on_mount(self) -> None:
        self.set_interval(0.25, self.update_playbar)

    def update_playbar(self) -> None:
        current_song = self.app.player.current_song
        if current_song:
            self.progress_bar.update(
                total=current_song.length, progress=int(self.app.player.time_elapsed)
            )

    def compose(self) -> ComposeResult:
        with Center():
            yield self.progress_bar
