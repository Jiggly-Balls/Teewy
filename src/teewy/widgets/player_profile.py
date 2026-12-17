from __future__ import annotations

import asyncio
import io
from typing import TYPE_CHECKING

import textual
from PIL import Image
from rich_pixels import Pixels
from textual.containers import CenterMiddle
from textual.widget import Widget
from textual.widgets import Label, Static

from teewy.settings import UNKNOWN_ARTWORK
from teewy.utils import cover_bytes

if TYPE_CHECKING:
    from typing import Literal

    from textual.app import ComposeResult

    from teewy.app import Teewy
    from teewy.records import LocalSong, SongStartEvent

__all__ = ("PlayerProfile",)


class PlayerProfile(Widget):
    app: Teewy

    def __init__(self, song: LocalSong | None) -> None:
        super().__init__(id="player-profile")

        self.text_window: int = 18
        self.title_label: Label = Label("-" * self.text_window)
        self.author_label: Label = Label("-" * self.text_window)
        self.window_slide_delay: float = 0.3
        self.UNKNOWN_COVER_ART: Pixels = Pixels.from_image(
            Image.open(UNKNOWN_ARTWORK),
            resize=(20, 20),
        )
        self.artwork: Static = Static()

        if song:
            data = cover_bytes(song.path)
            if data:
                image: Pixels = Pixels.from_image(
                    Image.open(io.BytesIO(data)),
                    resize=(20, 20),
                )
                self.artwork = Static(image, id="artwork")
            else:
                self.artwork = Static(self.UNKNOWN_COVER_ART, id="artwork")

    @textual.work
    async def label_slider(self, label: Label, string: str) -> None:
        if len(string) <= self.text_window:
            label.update(string)
            label.render()
        else:
            window_index = 0
            window_direction: Literal[1, -1] = 1

            label.update(string[window_index : self.text_window + window_index])
            label.render()
            await asyncio.sleep(1)
            while True:
                label.update(string[window_index : self.text_window + window_index])
                await asyncio.sleep(self.window_slide_delay)
                window_index += window_direction

                if window_index + self.text_window > len(string):
                    window_index -= 1
                    window_direction = -1
                    await asyncio.sleep(1)

                elif window_index < 0:
                    window_index = 0
                    window_direction = 1
                    await asyncio.sleep(1)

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

        self.app.workers.cancel_all()
        self.label_slider(self.title_label, message.song.title)
        self.label_slider(self.author_label, f" — {message.song.author}")

    def compose(self) -> ComposeResult:
        yield self.artwork
        with CenterMiddle():
            yield self.title_label
            yield self.author_label
