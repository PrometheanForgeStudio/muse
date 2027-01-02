# Changelog

## Unreleased

- A workflow, "Pixel art drawn and checked by an agent": the agent is shown its drawing, enlarged, and
  corrects its script before the picture is drawn again. It needs a model that reads pictures.

## 0.7.0

- The code is in `server/` and `web/`, as the plugin standard has it. It needs an app whose loader looks in
  `server/`.
- `muse_studio` is renamed `muse_server`: an app changes its imports.

## 0.6.0

- pixel-engine (2080online/pixel-engine, GPL-2.0-only) as a download, pinned by checksum. No build for Intel Macs. The app decides who gets its MCP tools.
- A `image.pixel_script` workflow node that draws pixel art from a script, typed or wired from an
  agent, and two workflows that use it. A script reads and writes only its own stage folder.

## 0.5.0

- Fixed: a Blender script left Python caches in the installed plugin, and the app then took it for
  changed: its pages and menu entries went away, and it would not load at the next start.
- The Files and Reviews pages and their sidebar entries are the plugin's. It needs an app that shares
  their modules and tells them, with `studio-web/page-options`, which folders to show and what a
  download's approval shows.

## 0.4.0

- The plugin adds the Runs entry to the sidebar's Activity group. It needs an app whose plugin
  menu entries take an `area`.

## 0.3.0

- The Blender Lab MCP server as a download, with the `blender-mcp` command and the script that starts
  Blender for it. The app decides who gets its tools.
- UniRig, a second auto-rig on NVIDIA cards: `provider.rig=unirig`, with SkinTokens' bone names. It has
  never run on an NVIDIA card. Part of its code is GPL-3.0, so its licence is conditional.
- The `agent.run` node and the studio's roles can name skills to read first.

## 0.2.0

- The Runs page is the plugin's. It needs an app that shares `studio-web`'s modules (Apollo).

## 0.1.0

- Media and 3D models, pipelines and the production studio, moved from Apollo, as a plugin.
