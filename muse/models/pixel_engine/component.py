"""pixel-engine on the Downloads tab."""

from __future__ import annotations

from hephaestus.components.model import Component, Recipe, setup_module
from muse.models.pixel_engine import install as pixel_engine_setup


def pixel_engine() -> Component:
    found = pixel_engine_setup.executable()
    mine = pixel_engine_setup.ours().is_file()
    return Component("pixel-engine", "pixel-engine", "tool",
                     "pixel art drawn by scripts: a workflow node, and tools agents use without asking you",
                     "GPL-2.0-only", "https://github.com/2080online/pixel-engine", 0.01, bool(found),
                     found or str(pixel_engine_setup.folder()), None, [], "" if found else "not downloaded",
                     installable=not found and pixel_engine_setup.build() is not None, removable=mine,
                     hint="" if found or pixel_engine_setup.build() else "No release build for this machine.")


# (place on the Downloads tab, what makes the row or rows)
ROWS = ((1230, pixel_engine),)
RECIPES = {"pixel-engine": Recipe(setup_module("pixel_engine_setup"), lambda c, folder: pixel_engine_setup.remove())}
