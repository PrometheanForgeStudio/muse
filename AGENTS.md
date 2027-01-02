# Muse: rules for coding agents

- Never commit on `main`: work on a feature branch and merge through a squashed pull request.
- What belongs here: What both Apollo (games) and Dionysus (video) need.
- Dependencies point one way. Depends on: Hephaestus and prometheus-shadcn.
- Never claim a test, feature or licence clearance that was not verified.
- Run on Windows, Linux and macOS. Secrets come from the environment or the OS keychain.
- Ask before downloads, paid services or publishing anything.
- Follow the [plugin standard](https://github.com/PrometheanForgeStudio/prometheus-shadcn/blob/main/docs/PLUGIN_STANDARD.md) for layout, names and releases.
  `prometheus check-plugin`, from the template, holds this repository to it.
