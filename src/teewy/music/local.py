from __future__ import annotations

import subprocess
import threading
from functools import partial
from typing import TYPE_CHECKING

import pyaudio

from teewy.logger import Logger
from teewy.utils import quiet_stderr

if TYPE_CHECKING:
    from threading import Event, Lock

    from textual.app import App
    from textual.worker import Worker

    from teewy.records import LocalSong

CHANNELS = 2
RATE = 48_000
FRAMES = 2048
CHUNK = FRAMES * CHANNELS * 2
BYTES_PER_SEC = RATE * CHANNELS * 2

L = Logger()


class Player:
    def __init__(self, app: App[None]) -> None:
        self.app: App[None] = app
        self.is_playing: bool = False
        self.current_song: None | LocalSong = None

        self._worker: None | Worker[None] = None
        self._stop_invoke: Event = threading.Event()
        self._done: Event = threading.Event()
        self._play_lock: Lock = threading.Lock()
        self.debug_file = open("teewy_ffmpeg.log", "a")

    def play_song(self, song: LocalSong, start: float = 0.0) -> None:
        if self.is_playing:
            self.stop_song()
        if not self._done.is_set():
            with self._play_lock:
                self.is_playing = True
                self.current_song = song
                self.worker = self.app.run_worker(
                    partial(self._play_song, song, start), exclusive=True, thread=True
                )
                # L.log(f"PLAY INVOKE: {len(self.app.workers)} WORKERS")

    def stop_song(self) -> None:
        with self._play_lock:
            # L.log(f"STOP: {len(self.app.workers)} WORKERS")
            self._stop_invoke.set()
            self.is_playing = False
            self.current_song = None
            self._done.clear()
            # self.app.workers.cancel_all()

    def _play_song(self, song: LocalSong, start: float = 0.0) -> None:
        if self._done.is_set():
            L.log("SET")
            return
        L.log("RUNNING")
        self._done.set()

        # fmt: off
        ffmpeg = subprocess.Popen([
                "ffmpeg", "-loglevel", "error",
                "-ss", str(start),
                "-i", str(song.path), "-vn",
                "-f", "s16le", "-ac", str(CHANNELS), "-ar", str(RATE),
                "pipe:1"
            ],
            stdout=subprocess.PIPE,
            stderr=self.debug_file,
        )
        # fmt: on

        if ffmpeg.stdout is None:
            raise

        with quiet_stderr():
            audio = pyaudio.PyAudio()
            audio_stream = audio.open(
                format=pyaudio.paInt16,
                channels=CHANNELS,
                rate=RATE,
                output=True,
                frames_per_buffer=FRAMES,
            )

        # played = int(start * BYTES_PER_SEC)
        try:
            while (data := ffmpeg.stdout.read(CHUNK)) and not self._stop_invoke.is_set():
                audio_stream.write(data)
                # played += len(data)
                # print(f"\r{played / BYTES_PER_SEC:6.1f}s", end="", flush=True)
        finally:
            self._stop_invoke.clear()
            ffmpeg.kill()
            ffmpeg.wait()
            audio_stream.stop_stream()
            audio_stream.close()
            self._done.clear()
            L.log("CLEAR")
