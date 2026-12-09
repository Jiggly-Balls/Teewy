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
    UNKOWN_COVER_ART: Pixels = Pixels.from_image(
        Image.open(UNKNOWN_ARTWORK),
        resize=(20, 20),
    )

    def __init__(self, song: LocalSong) -> None:
        super().__init__(id="play-profile")

        data = cover_bytes(song.path)
        self.artwork: Static

        if data:
            image: Pixels = Pixels.from_image(
                Image.open(io.BytesIO(data)),
                resize=(20, 20),
            )
            self.artwork = Static(image, id="artwork")
        else:
            self.artwork = Static(self.UNKOWN_COVER_ART, id="artwork")

        self.progress_bar: ProgressBar = ProgressBar()

    def push_song_start(self, message: SongStartEvent) -> None:
        data = cover_bytes(message.song.path)
        if data:
            image = Pixels.from_image(
                Image.open(io.BytesIO(data)),
                resize=(20, 20),
            )
            self.artwork.update(image)
        else:
            self.artwork.update(self.UNKOWN_COVER_ART)

    def compose(self) -> ComposeResult:
        yield self.artwork
        with Middle():
            yield self.progress_bar
