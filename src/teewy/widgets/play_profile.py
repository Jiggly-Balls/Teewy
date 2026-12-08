from __future__ import annotations

import io
from typing import TYPE_CHECKING

from PIL import Image
from rich_pixels import Pixels
from textual.widget import Widget
from textual.widgets import Static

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

        self.page = Static()
        image = Pixels.from_image(Image.open(io.BytesIO(data)), resize=(20, 20))
        self.page.update(image)

    def compose(self) -> ComposeResult:
        yield self.page
