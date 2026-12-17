from __future__ import annotations

import itertools
from typing import TYPE_CHECKING

from textual.containers import Horizontal
from textual.widget import Widget
from textual.widgets import Button, Label, ProgressBar

from teewy.records import PlayerControlButtons, RepeatModes, SongStartEvent

if TYPE_CHECKING:
    from itertools import cycle

    from textual.app import ComposeResult

    from teewy.app import Teewy
    from teewy.records import LocalSong


__all__ = ("PlayerControl",)


class PlayerControl(Widget):
    app: Teewy

    def __init__(self, song_data: list[LocalSong]) -> None:
        super().__init__(id="player-controller")

        self.song_data: list[LocalSong] = song_data

        self.progress_bar: ProgressBar = ProgressBar(
            id="song-progress-bar", show_eta=False, show_percentage=False
        )
        self.time_elapsed: Label = Label("00:00", classes="player-control-labels")
        self.total_time: Label = Label("--:--", classes="player-control-labels")

        self.rewind: Button = Button(
            "⏮", classes="player-control-buttons", name=PlayerControlButtons.REWIND
        )
        self.play_pause: Button = Button(
            "⏸", classes="player-control-buttons", name=PlayerControlButtons.PLAY_PAUSE
        )
        self.fast_forward: Button = Button(
            "⏭", classes="player-control-buttons", name=PlayerControlButtons.FAST_FORWARD
        )

        self.repeat_modes: cycle[tuple[str, RepeatModes]] = itertools.cycle(
            [
                ("🔁︎", RepeatModes.PLAYLIST),
                ("🔂︎", RepeatModes.CURRENT),
                ("🔁︎", RepeatModes.OFF),
            ]
        )
        self.current_repeat_mode: tuple[str, RepeatModes] = next(self.repeat_modes)
        self.shuffle_enabled: bool = False

        self.repeat: Button = Button(
            self.current_repeat_mode[0],
            classes="player-control-buttons",
            name=PlayerControlButtons.REPEAT,
        )
        # self.shuffle: Button = Button(
        #     "🔀",
        #     variant="warning",
        #     classes="player-control-buttons",
        #     name=PlayerControlButtons.SHUFFLE,
        # )

    def on_mount(self) -> None:
        self.set_interval(0.25, self.update_playbar)
        self.set_interval(0.25, self.play_next)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.name is PlayerControlButtons.REWIND:
            current = self.app.player.current_song
            if current is None:
                return
            try:
                next_index = self.song_data.index(current) - 1
            except ValueError:
                next_index = 0

            next_song = self.song_data[next_index]
            self.play_pause.label = "⏸"
            self.app.player.stop_song()
            self.app.player.play_song(next_song)
            self.post_message(SongStartEvent(next_song))

        elif event.button.name is PlayerControlButtons.PLAY_PAUSE:
            if self.app.player.is_paused:
                self.play_pause.label = "⏸"
                self.app.player.resume_song()
            else:
                self.play_pause.label = "▶"
                self.app.player.pause_song()

        elif event.button.name is PlayerControlButtons.FAST_FORWARD:
            current = self.app.player.current_song
            if current is None:
                return
            try:
                next_index = self.song_data.index(current) + 1
            except ValueError:
                next_index = 0
            if next_index > len(self.song_data) - 1:
                next_index = 0

            next_song = self.song_data[next_index]
            self.play_pause.label = "⏸"
            self.app.player.stop_song()
            self.app.player.play_song(next_song)
            self.post_message(SongStartEvent(next_song))

        elif event.button.name is PlayerControlButtons.REPEAT:
            self.current_repeat_mode = next(self.repeat_modes)
            self.repeat.label = self.current_repeat_mode[0]

            if self.current_repeat_mode[1] is RepeatModes.OFF:
                self.repeat.variant = "warning"
            else:
                self.repeat.variant = "default"

        # elif event.button.name is PlayerControlButtons.SHUFFLE:
        #     self.shuffle_enabled = not self.shuffle_enabled
        #     if not self.shuffle_enabled:
        #         self.shuffle.variant = "warning"
        #     else:
        #         self.shuffle.variant = "default"

    def push_song_start(self, message: SongStartEvent) -> None:
        self.play_pause.label = "⏸"

    def play_next(self) -> None:
        current_song = self.app.player.current_song
        if current_song is None or self.current_repeat_mode[1] is RepeatModes.OFF:
            return

        if int(current_song.length) == int(self.app.player.time_elapsed):
            if self.current_repeat_mode[1] is RepeatModes.CURRENT:
                self.app.player.play_song(current_song)
                self.post_message(SongStartEvent(current_song))

            elif self.current_repeat_mode[1] is RepeatModes.PLAYLIST:
                next_index = self.song_data.index(current_song) + 1
                if next_index > len(self.song_data) - 1:
                    next_index = 0
                self.app.player.play_song(self.song_data[next_index])
                self.post_message(SongStartEvent(self.song_data[next_index]))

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
            yield self.rewind
            yield self.play_pause
            yield self.fast_forward

            yield self.time_elapsed
            yield self.progress_bar
            yield self.total_time

            yield self.repeat
            # yield self.shuffle
