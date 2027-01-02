"""Tests of `muse` with no game code: an app with no game engine. The engine is a checkout of
hephaestus, named in `HEPHAESTUS` or beside this repository.

`python3 -m unittest discover -s tests -t .`"""

import os
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ENGINE = os.environ.get("HEPHAESTUS") or str(_HERE.parents[1] / "hephaestus")
# An engine from before it kept its code in server/ has it at its root.
sys.path[:0] = [str(_HERE.parent / "server"), str(Path(_ENGINE) / "server"), _ENGINE, str(_HERE)]

from hephaestus import profile  # noqa: E402

profile.use("muse_profile", name="apollo")  # the name tests and their files use
