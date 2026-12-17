# Teewy

A terminal music player for your local library, built with [Textual](https://textual.textualize.io/).

Teewy can play audio from various audio and video media files via FFMPEG. Youtube streaming coming soon.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)
- [ffmpeg](https://ffmpeg.org/) on your `PATH` (decodes audio and extracts cover art)
- [PortAudio](http://www.portaudio.com/), which PyAudio needs
- A terminal with truecolor support (check with `echo $COLORTERM`, which should print `truecolor` or `24bit`)

Install the system packages:

```bash
# Debian / Ubuntu
sudo apt install ffmpeg portaudio19-dev

# macOS
brew install ffmpeg portaudio

# Windows
winget install ffmpeg
# PyAudio ships prebuilt wheels, so no extra step is needed
```

## Usage

```bash
uv run teewy
```

### Keys

| Key      | Action                 |
|----------|------------------------|
| `c`      | Change music directory |
| `d`      | Toggle dark mode       |
| `ctrl+p` | Command Pallete        |
| `ctrl+q` | Quit                   |

## License

This project is licensed under GPL-3.0; check the LICENSE file for more details.
