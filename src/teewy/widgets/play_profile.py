from __future__ import annotations

import io
from typing import TYPE_CHECKING

from PIL import Image
from rich_pixels import Pixels
from textual.containers import Middle
from textual.widget import Widget
from textual.widgets import ProgressBar, Static

from teewy.settings import UNKNOWN_ARTWORK
from teewy.utils import cover_bytes

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.app import Teewy
    from teewy.records import LocalSong, SongStartEvent

__all__ = ("PlayProfile",)


class PlayProfile(Widget):
    app: Teewy

    def __init__(self, song: LocalSong) -> None:
        super().__init__(id="play-profile")

        self.progress_bar: ProgressBar = ProgressBar(song.length, id="song-progress-bar")
        self.UNKNOWN_COVER_ART: Pixels = Pixels.from_image(
            Image.open(UNKNOWN_ARTWORK),
            resize=(20, 20),
        )
        self.artwork: Static

        data = cover_bytes(song.path)
        if data:
            image: Pixels = Pixels.from_image(
                Image.open(io.BytesIO(data)),
                resize=(20, 20),
            )
            self.artwork = Static(image, id="artwork")
        else:
            self.artwork = Static(self.UNKNOWN_COVER_ART, id="artwork")

    def on_mount(self) -> None:
        self.set_interval(0.25, self.update_playbar)

    def push_song_start(self, message: SongStartEvent) -> None:
        data = cover_bytes(message.song.path)
        if data:
            image = Pixels.from_image(
                Image.open(io.BytesIO(data)),
                resize=(20, 20),
            )
            self.artwork.update(image)
        else:
            self.artwork.update(self.UNKNOWN_COVER_ART)

        self.progress_bar.update(
            total=message.song.length, progress=self.app.player.time_elapsed
        )

    def update_playbar(self) -> None:
        self.progress_bar.update(progress=int(self.app.player.time_elapsed))

    def compose(self) -> ComposeResult:
        yield self.artwork
        with Middle():
            yield self.progress_bar
