"""Stella Forge: simulation and tooling for printing curved metal shells in orbit."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("stella-forge")
except PackageNotFoundError:  # pragma: no cover - package not installed
    __version__ = "0.0.0"

__all__ = ["__version__"]
