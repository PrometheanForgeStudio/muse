"""The production studio that creative apps share: project folders, the asset library with its
reviews and notes, a task board, a team of agents and the autopilot that works through it, and
the page an agent can see.

An app says what it is with `host.configure`, and how its work is done and checked with the
protocols of `work`.
"""


def register(plugin: object) -> None:
    """Loads the plugin. The app adds the routes itself, once it has said what they need
    (`muse_server.host`), so there is nothing to add here."""
