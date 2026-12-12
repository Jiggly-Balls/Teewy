from __future__ import annotations

import subprocess
import threading
from functools import partial
from typing import TYPE_CHECKING

import pyaudio

from teewy.utils import quiet_stderr

if TYPE_CHECKING:
    from threading import Event

    from pyaudio import Stream
    from textual.app import App

    from teewy.records import LocalSong

CHANNELS = 2
RATE = 48_000
FRAMES = 2048
CHUNK = FRAMES * CHANNELS * 2
BYTES_PER_SEC = RATE * CHANNELS * 2


class Player:
    def __init__(self, app: App[None]) -> None:
        self.app = app
        self.is_playing = False
        self.current_song: LocalSong | None = None
        self.time_elapsed: float = 0.0

        self._play_lock = threading.Lock()
        self._stop_event = threading.Event()
        self._ffmpeg: subprocess.Popen[bytes] | None = None
        self._done = threading.Event()
        self._done.set()

        with quiet_stderr():
            self._pa = pyaudio.PyAudio()
        # self.debug_file = open("teewy_ffmpeg.log", "a")

    def play_song(self, song: LocalSong, start: int = 0) -> None:
        with self._play_lock:
            self._stop_current()

            stop_event = threading.Event()
            done = threading.Event()
            self._stop_event = stop_event
            self._done = done
            self.is_playing = True
            self.current_song = song

            self.app.run_worker(
                partial(self._play_song, song, start, stop_event, done),
                thread=True,
            )

    def stop(self) -> None:
        with self._play_lock:
            self._stop_current()
            self.is_playing = False
            self.current_song = None

    def _stop_current(self) -> None:
        self._stop_event.set()
        if self._ffmpeg is not None:
            self._ffmpeg.kill()
            self._done.wait(timeout=2)

    def _play_song(
        self,
        song: LocalSong,
        start: int,
        stop_event: Event,
        done: Event,
    ) -> None:
        # fmt: off
        ffmpeg = subprocess.Popen([  # noqa: S607
                "ffmpeg", "-loglevel", "error", "-ss", str(start),
                "-i", str(song.path), "-vn",
                "-f", "s16le", "-ac", str(CHANNELS), "-ar", str(RATE), "pipe:1"
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,  # self.debug_file,
        )
        # fmt: on
        self._ffmpeg = ffmpeg
        if ffmpeg.stdout is None:
            msg = "Could not read FFMPEG stdout"
            raise RuntimeError(msg)

        self.time_elapsed = start
        try:
            stream: Stream = self._pa.open(
                format=pyaudio.paInt16,
                channels=CHANNELS,
                rate=RATE,
                output=True,
                frames_per_buffer=FRAMES,
            )
            while not stop_event.is_set():
                data = ffmpeg.stdout.read(CHUNK)
                if not data:
                    break
                stream.write(data)
                self.time_elapsed += len(data) / BYTES_PER_SEC
        finally:
            ffmpeg.kill()
            ffmpeg.wait()
            try:
                if stream is not None:
                    stream.stop_stream()
                    stream.close()
            except:  # noqa: E722 S110
                pass
            if self._stop_event is stop_event:
                self.is_playing = False
            done.set()
