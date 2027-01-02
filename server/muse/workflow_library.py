"""The library of template workflows: ready graphs to copy into a project and change.

Most are written by `workflow.export` from a built-in pipeline and a set of its parameters, so each
builds what that pipeline builds; the app's profile adds graphs written as they are. A parameter named in `asked` needs a value before the pipeline can
be written at all: it is exported with a stand-in, and the input it lands in is asked for at every
run.
"""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Callable

from muse.workflow import writing
from hephaestus import app_plugins
from hephaestus import profile, workflow
from muse import quality
from muse.pipelines import REDUCES, get


@dataclass(frozen=True)
class Template:
    id: str
    pipeline: str
    category: str
    title: str
    description: str
    params: dict = field(default_factory=dict)     # what is written into the graph
    asked: dict = field(default_factory=dict)      # parameter -> (stand-in, the input it becomes)
    # Written as it is, or made by a function, instead of from a pipeline.
    graph: dict | Callable[[], dict] | None = None


def _asked(**params: str) -> dict:
    return {name: (stand_in, name) for name, stand_in in params.items()}


_PROMPT = {"prompt": ("-", "prompt")}
_PICTURE = {"image": ("picture.png", "path")}
_MODEL = {"path": ("model.glb", "path")}
_VERSION = {"change_version": ("v0001", "version")}


# What a script has to work with, said to the agent that writes one: it has not seen pixel-engine.
PIXEL_BRIEF = """Write one JavaScript script that draws the asked pixel art with pixel-engine, and reply with only
that script in a ```js block. It runs as the body of an async function, under 60 seconds.
- const sprite = command.NewFile({width, height}); const image = app.activeImage;
- const colour = app.pixelColor.rgba(r, g, b, a); image.putPixel(x, y, colour);
- tools.stroke({points: [[x, y], [x, y]], color: colour}); tool: 'contour' fills the shape.
- command.NewLayer({name}); command.NewFrame();
- Finish with sprite.saveAs(OUT, true), and sprite.saveAs(SPRITE) to keep the layers.
- OUT, SPRITE and INPUT are already defined. INPUT is the picture to start from, or null.
Use a small canvas, a limited palette and clean alpha."""

EXAMPLE_SCRIPT = """const ink = app.pixelColor.rgba(20, 24, 36, 255), red = app.pixelColor.rgba(190, 60, 70, 255);
const rows = ['.kkk.', 'krrrk', 'krrrk', '.kkk.'];
const sprite = command.NewFile({width: rows[0].length, height: rows.length});
rows.forEach((row, y) => [...row].forEach((c, x) => {
  if (c !== '.') app.activeImage.putPixel(x, y, c === 'k' ? ink : red);
}));
sprite.saveAs(OUT, true);
"""

PIXEL_SCRIPT = {
    "inputs": {"script": {"title": "Script", "default": EXAMPLE_SCRIPT}},
    "nodes": [{"id": "draw", "type": "image.pixel_script", "params": {"script": {"input": "script"}}}],
    "edges": [],
}

PIXEL_AGENT = {
    "inputs": {"asked": {"title": "What to draw"}},
    "nodes": [
        {"id": "writer", "type": "agent.run",
         "params": {"prompt": {"input": "asked"}, "instructions": PIXEL_BRIEF}},
        {"id": "draw", "type": "image.pixel_script"},
    ],
    "edges": [{"source": "writer", "sourcePort": "text", "target": "draw", "targetPort": "code"}],
}

# The second look: the agent is given its drawing, enlarged so that single pixels can be told apart,
# and the script that made it.
PIXEL_REVIEW = """You are checking pixel art. The first attachment is the drawing, enlarged 12 times; the
second is the script that drew it. Look at the picture, not at what the script meant to draw. Find
what is wrong: gaps or breaks in the outline, stray pixels, parts that float or do not join, shapes
that do not read as what was asked, uneven shading, colours that disappear into each other. Fix
those and keep what already works, the canvas size included. Reply with only the whole corrected
script in a ```js block; if nothing is wrong, reply with the script unchanged.

The script keeps these rules:
""" + PIXEL_BRIEF

PIXEL_CHECKED = {
    "inputs": PIXEL_AGENT["inputs"],
    "nodes": [
        *PIXEL_AGENT["nodes"],
        {"id": "larger", "type": "image.resize", "params": {"scale": 12, "filter": "nearest"}},
        {"id": "reviewer", "type": "agent.run",
         "params": {"prompt": {"input": "asked"}, "instructions": PIXEL_REVIEW}},
        {"id": "final", "type": "image.pixel_script"},
    ],
    "edges": [
        *PIXEL_AGENT["edges"],
        {"source": "draw", "sourcePort": "image", "target": "larger", "targetPort": "image"},
        {"source": "larger", "sourcePort": "image", "target": "reviewer", "targetPort": "context_1"},
        {"source": "writer", "sourcePort": "text", "target": "reviewer", "targetPort": "context_2"},
        {"source": "reviewer", "sourcePort": "text", "target": "final", "targetPort": "code"},
    ],
}

TEMPLATES = {t.id: t for t in (
    Template("prop-3d", "prop-3d", "prop", "Prop from a built-in shape",
             "Make a simple shape in Blender, clean it up, check it and package it."),
    Template("prop-3d-from-brief", "prop-3d-from-brief", "prop", "Prop from a description",
             "Draw a concept, cut it out, draw the other sides and make the mesh.", asked=_PROMPT),
    Template("prop-3d-picture", "prop-3d", "prop", "Prop from a picture",
             "Make a mesh from your picture, then clean it up and package it.",
             {"source": "image"}, _PICTURE),
    Template("prop-3d-model", "prop-3d", "prop", "Clean up a model",
             "Bring a model file, clean it up for a game engine, check it and package it.",
             {"source": "import"}, _MODEL),
    Template("prop-3d-kiln", "prop-3d", "prop", "Prop from Kiln", "Make a prop from a Kiln template.",
             {"source": "kiln"}),
    Template("prop-sheet-3d", "prop-sheet-3d", "prop", "Prop sheet from a picture",
             "Several props from one picture, split, cleaned and packaged together.", asked=_PICTURE),
    Template("prop-sheet-model", "prop-sheet-3d", "prop", "Prop sheet from a model",
             "Split a model of several props, clean each one and package them together.",
             {"source": "import"}, _MODEL),
    Template("create-3d", "create-3d", "prop", "Model from a script",
             "Build a model with a Blender script that you read and approve.",
             asked={"script": ("pass", "script")}),
    Template("copy-3d", "copy-3d", "prop", "Bring in a model", "Package a model file as it is.",
             asked=_MODEL),
    Template("market-3d", "market-3d", "prop", "Model from a marketplace",
             "Download a model after you have seen who made it and its licence.",
             {"source": "sketchfab"}, {"model_id": ("model", "model_id")}),
    Template("character-3d", "character-3d", "character", "Character from a model",
             "Clean up a character model, rig it and package it.", asked=_MODEL),
    Template("character-3d-picture", "character-3d", "character", "Character from a picture",
             "Make a character's mesh from your picture, rig it and package it.",
             {"source": "image"}, _PICTURE),
    Template("character-3d-quadruped", "character-3d", "character", "Four-legged character from a model",
             "Clean up an animal model, rig it on four legs and package it.", {"body": "quadruped"}, _MODEL),
    # The motions keep a default: the same ones are often wanted again.
    Template("animate-3d", "animate-3d", "character", "Animate a rigged model",
             "Add preset motions to a version that has a rig.", {"motions": "walk,idle"},
             {"from_version": ("v0001", "version")}),
    Template("change-3d", "change-3d", "change", "Change with a script",
             "Change a version with a Blender script that you read and approve.",
             asked={**_VERSION, "script": ("pass", "script")}),
    Template("finishes-3d", "finishes-3d", "change", "Add finishes", "Colour variants inside one model.",
             asked={**_VERSION, "finishes": ("-", "finishes")}),
    Template("sprite-2d", "sprite-2d", "sprite", "Sprite from a description",
             "Draw a picture, cut out its background and pack it.", asked=_PROMPT),
    Template("sprite-2d-pixel", "sprite-2d", "sprite", "Pixel art sprite",
             "Draw a picture and turn it into pixel art.", {"style": "pixel"}, _PROMPT),
    Template("sprite-2d-picture", "sprite-2d", "sprite", "Sprite from a picture",
             "Cut out your picture's background and pack it.", {"source": "import"}, _PICTURE),
    Template("pixel-art-agent", "", "sprite", "Pixel art drawn by an agent",
             "An agent writes a drawing script and pixel-engine draws it. Needs pixel-engine and an agent.",
             graph=PIXEL_AGENT),
    Template("pixel-art-checked", "", "sprite", "Pixel art drawn and checked by an agent",
             "An agent draws, looks at the picture and corrects it. Needs pixel-engine and an agent "
             "whose model reads pictures.", graph=PIXEL_CHECKED),
    Template("pixel-art-script", "", "sprite", "Pixel art from a script",
             "pixel-engine draws your script. Needs pixel-engine.", graph=PIXEL_SCRIPT),
    Template("tileset-2d", "tileset-2d", "sprite", "Tileset from a list",
             "Draw square tiles for a 2D map and make a Godot TileSet.", asked=_PROMPT),
    Template("tileset-2d-sheet", "tileset-2d", "sprite", "Tileset from a sheet",
             "Cut your sheet into tiles and make a Godot TileSet.", {"source": "import"}, _PICTURE),
    Template("texture-pbr", "texture-pbr", "texture", "Material from a description",
             "Draw a repeating surface and make its maps.", asked=_PROMPT),
    Template("texture-pbr-picture", "texture-pbr", "texture", "Material from a picture",
             "Make the maps of a surface from your picture.", {"source": "import"}, _PICTURE),
    Template("music", "music", "music", "Music from a description",
             "Make a piece of music, loop it and set its loudness.", asked=_PROMPT),
    Template("music-file", "music", "music", "Prepare a music file",
             "Loop your music on whole bars and set its loudness.", {"source": "import"},
             {"audio": ("music.wav", "path")}),
    Template("sfx", "sfx", "audio", "Synthesised sound effect",
             "Retro and interface sounds from the built-in synthesiser."),
    Template("sfx-prompt", "sfx", "audio", "Sound effect from a description",
             "Make short sounds from a description.", {"source": "prompt"}, _PROMPT),
    Template("sfx-file", "sfx", "audio", "Prepare a sound file",
             "Trim your sound, level it and export it.", {"source": "import"},
             {"audio": ("sound.wav", "path")}),
    *(Template(name, "", category, title, description, graph=graph)
      # A plugin's are named after it, and never take a built-in one's place.
      for name, (category, title, description, graph)
      in {**app_plugins.templates(), **profile.current().templates()}.items()),
)}


def listing() -> list[dict]:
    return [{"id": t.id, "pipeline": t.pipeline, "category": t.category, "title": t.title,
             "description": t.description,
             "needs_version": any(name in ("change_version", "from_version") for name in (*t.params, *t.asked))}
            for t in TEMPLATES.values()]


def build(template_id: str, asset: dict | None = None) -> dict:
    """The template's graph, with the triangle budget of the detail tier of the `asset` it is for.
    Raises ValueError for one there is none of."""
    template = TEMPLATES.get(template_id)
    if template is None:
        raise ValueError(f"no template {template_id[:64]!r}; known: {', '.join(TEMPLATES)}")
    if template.graph:
        data = {"schema": workflow.SCHEMA, "id": template.id, "label": template.title,
                **(template.graph() if callable(template.graph) else copy.deepcopy(template.graph))}
        workflow.compile_workflow(data)
        return data
    params = template.params | {name: stand_in for name, (stand_in, _) in template.asked.items()}
    budget = quality.tier_budget(asset or {})
    if budget and template.pipeline in REDUCES:
        params["max_triangles"] = str(budget)
    data = writing.export(get(template.pipeline), params)
    for _, name in template.asked.values():
        data["inputs"][name].pop("default")
    data.update(id=template.id, label=template.title)
    return data
