"""Pixel art drawn by a script: the `image.pixel_script` node."""

from __future__ import annotations

from hephaestus.workflow.node_type import NodeType


TYPE = "image.pixel_script"


NODE = NodeType(
    "image.script",
    "pixel-engine",
    # `code`: a script made during the run, by an agent say. It runs sandboxed, so no gate is forced.
    inputs={"code": "text", "image": "image"},
    optional_inputs=("code", "image"),
    outputs={"image": ("image", "image")},
    params={"script": str},
    title="Draw pixel art with a script",
    marks="generated",
    timeout_s=120,
    lines=("script",),
)
