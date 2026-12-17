from __future__ import annotations

from typing import TYPE_CHECKING

from textual.app import App
from textual_fspicker import SelectDirectory

from teewy.music.local import Player
from teewy.screens import ScreenEnum
from teewy.screens.home import HomeScreen
from teewy.screens.playlists import PlayLists
from teewy.settings import SELECTED_THEME_STYLE, THEMES_STYLE_DIR
from teewy.utils import MISSING, load_music_dir, save_music_dir

if TYPE_CHECKING:
    from collections.abc import Callable
    from pathlib import Path
    from typing import Any, ClassVar

    from textual.app import BindingType
    from textual.screen import Screen


class Teewy(App[None]):
    BINDINGS: ClassVar[list[BindingType]] = [
        ("d", "toggle_dark", "Toggle dark mode"),
        ("c", "change_music_dir", "Change music directory"),
    ]
    SCREENS: ClassVar[dict[str, Callable[[], Screen[Any]]]] = {
        ScreenEnum.HOME: HomeScreen,
        ScreenEnum.PLAYLISTS: PlayLists,
    }
    CSS_PATH = [THEMES_STYLE_DIR / SELECTED_THEME_STYLE]

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        self.player: Player = Player(self)
        self.music_dir: Path = load_music_dir() or MISSING

    def select_music_dir(self, path: Path | None) -> None:
        if path is None:
            self.push_screen(SelectDirectory(), self.select_music_dir)
        else:
            self.music_dir = path
            save_music_dir(path)
            if not self.is_screen_installed(ScreenEnum.HOME):
                self.install_screen(HomeScreen(), ScreenEnum.HOME)
            self.push_screen(ScreenEnum.HOME)

    def action_change_music_dir(self) -> None:
        current_screen = self.app.screen
        self.app.pop_screen()
        self.app.uninstall_screen(current_screen)
        self.app.push_screen(SelectDirectory(), self.select_music_dir)

    async def action_quit(self) -> None:
        self.player.stop_song()
        await super().action_quit()

    async def on_mount(self) -> None:
        if self.music_dir is MISSING:
            self.push_screen(SelectDirectory(), self.select_music_dir)
        else:
            self.push_screen(ScreenEnum.HOME)


def main() -> None:
    app = Teewy()
    app.run()
