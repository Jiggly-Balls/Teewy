from __future__ import annotations

from typing import TYPE_CHECKING

from textual.app import App

from teewy.music.local import Player
from teewy.screens import ScreenEnum
from teewy.screens.home import HomeScreen
from teewy.screens.playlists import PlayLists
from teewy.settings import SELECTED_THEME_STYLE, THEMES_STYLE_DIR

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Any, ClassVar

    from textual.app import BindingType
    from textual.screen import Screen


class Teewy(App[None]):
    BINDINGS: ClassVar[list[BindingType]] = [("d", "toggle_dark", "Toggle dark mode")]
    SCREENS: ClassVar[dict[str, Callable[[], Screen[Any]]]] = {
        ScreenEnum.HOME: HomeScreen,
        ScreenEnum.PLAYLISTS: PlayLists,
    }
    CSS_PATH = [THEMES_STYLE_DIR / SELECTED_THEME_STYLE]

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)

        self.player: Player = Player(self)

    def on_mount(self) -> None:
        self.push_screen(ScreenEnum.HOME)

    async def action_quit(self) -> None:
        self.player.stop_song()
        await super().action_quit()


def main() -> None:
    app = Teewy()
    app.run()
