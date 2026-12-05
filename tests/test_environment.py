"""Fails if the local environment does not match the pinned requirements.txt."""
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _pinned():
    pins = {}
    for line in (ROOT / "requirements.txt").read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "==" in line:
            name, ver = line.split("==")
            pins[name.strip()] = ver.strip()
    return pins


def test_environment_matches_requirements():
    mismatches = {
        name: (installed, wanted)
        for name, wanted in _pinned().items()
        if (installed := version(name)) != wanted
    }
    assert not mismatches, (
        f"Environment differs from requirements.txt {mismatches}. "
        "Create a fresh venv and run: pip install -r requirements.txt"
    )
