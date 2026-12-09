from __future__ import annotations

import io
from typing import TYPE_CHECKING

from PIL import Image
from rich_pixels import Pixels
from textual.containers import Middle
from textual.widget import Widget
from textual.widgets import ProgressBar, Static

from teewy.records import SongStartEvent
from teewy.utils import cover_bytes

if TYPE_CHECKING:
    from textual.app import ComposeResult

    from teewy.app import Teewy
    from teewy.records import LocalSong

__all__ = ("PlayProfile",)


class PlayProfile(Widget):
    app: Teewy

    def __init__(self, song: LocalSong) -> None:
        super().__init__(id="play-profile")

        data = cover_bytes(song.path)
        if data is None:
            msg = "No artwork detected"
            raise RuntimeError(msg)

        image = Pixels.from_image(
            Image.open(io.BytesIO(data)),
            resize=(20, 20),
        )
        self.artwork: Static = Static(image, id="artwork")
        self.progress_bar: ProgressBar = ProgressBar()

    def push_song_start(self, message: SongStartEvent) -> None:
        data = cover_bytes(message.song.path)
        if data is None:
            msg = "No artwork detected"
            raise RuntimeError(msg)

        image = Pixels.from_image(
            Image.open(io.BytesIO(data)),
            resize=(20, 20),
        )
        self.artwork.update(image)

    def compose(self) -> ComposeResult:
        yield self.artwork
        with Middle():
            yield self.progress_bar
