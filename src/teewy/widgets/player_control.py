from __future__ import annotations

from typing import TYPE_CHECKING

from textual.containers import Horizontal
from textual.widget import Widget
from textual.widgets import Label, ProgressBar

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
        self.time_elapsed: Label = Label("00:00", classes="player-control-labels")
        self.total_time: Label = Label("--:--", classes="player-control-labels")

    def on_mount(self) -> None:
        self.set_interval(0.25, self.update_playbar)

    def update_playbar(self) -> None:
        current_song = self.app.player.current_song
        if current_song:
            self.progress_bar.update(
                total=current_song.length, progress=int(self.app.player.time_elapsed)
            )

            minutes, seconds = divmod(int(self.app.player.time_elapsed), 60)
            self.time_elapsed.update(f"{minutes:>02}:{seconds:>02}")

            minutes, seconds = divmod(current_song.length, 60)
            self.total_time.update(f"{minutes:>02}:{seconds:>02}")

    def compose(self) -> ComposeResult:
        with Horizontal(id="control-widgets"):
            yield self.time_elapsed
            yield self.progress_bar
            yield self.total_time
