from importlib.metadata import PackageNotFoundError, version


__all__ = ("__version__",)
__version__: str

try:
    __version__ = version("teewy")
except PackageNotFoundError:
    __version__ = "0.0.0+unknown"
