"""Smoke tests confirming the package installs and imports."""

import stella_forge


def test_package_imports() -> None:
    assert stella_forge.__name__ == "stella_forge"


def test_version_is_set() -> None:
    assert isinstance(stella_forge.__version__, str)
    assert stella_forge.__version__
