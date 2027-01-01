# Muse

What Promethean Forge's creative apps share: media and 3D models and a production studio.

**Status:** moved from [Apollo](https://github.com/PrometheanForgeStudio/apollo) (its history stays
there). The studio's web pages are moving in, from `src/`.

## A plugin

This repository is a plugin of an app made from
[prometheus-shadcn](https://github.com/PrometheanForgeStudio/prometheus-shadcn), loaded as the app
starts. It needs [hephaestus](https://github.com/PrometheanForgeStudio/hephaestus).

| Folder | What it is |
| --- | --- |
| `muse/` | media and 3D models, nodes and pipelines |
| `muse_studio/` | the production studio's server side, which the app configures with `host.configure` |

## Web code

After changing `src/`, build from Apollo's checkout and commit `web/`:

```bash
pnpm build-plugin <this folder>
```

## Checks

```bash
python3 -m unittest discover -s tests -t .                        # hephaestus beside this folder
python3 scripts/check_plugin.py <app server> <hephaestus folder>  # it loads as a plugin
```

## What belongs here

What both Apollo (games) and Dionysus (video) need.

## Depends on

Hephaestus and prometheus-shadcn.

## Licence

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
