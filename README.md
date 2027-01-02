# Muse

What Promethean Forge's creative apps share: media and 3D models and a production studio.

**Status:** moved from [Apollo](https://github.com/PrometheanForgeStudio/apollo) (its history stays
there). The studio's web pages are moving in, from `web/src/`.

## A plugin

This repository is a plugin of an app made from
[prometheus-shadcn](https://github.com/PrometheanForgeStudio/prometheus-shadcn), loaded as the app
starts. It needs [hephaestus](https://github.com/PrometheanForgeStudio/hephaestus).

| Folder | What it is |
| --- | --- |
| `server/muse/` | media and 3D models, nodes and pipelines |
| `server/muse_server/` | the production studio's server side, which the app configures with `host.configure` |

## Web code

After changing `web/src/`, build from Apollo's checkout and commit `web/dist/`:

```bash
pnpm build-plugin <this folder>
```

## Checks

```bash
python3 -m unittest discover -s tests -t .                        # hephaestus beside this folder
# in the template's apps/server: it follows the standard and loads
uv run prometheus check-plugin <this folder> --with <hephaestus folder>
```

## What belongs here

What both Apollo (games) and Dionysus (video) need.

## Depends on

Hephaestus and prometheus-shadcn.

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
