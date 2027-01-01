"""Tests of `muse` with no game code: an app with no game engine. The engine is a checkout of
hephaestus, named in `HEPHAESTUS` or beside this repository.

`python3 -m unittest discover -s tests -t .`"""

import os
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ENGINE = os.environ.get("HEPHAESTUS") or str(_HERE.parents[1] / "hephaestus")
sys.path[:0] = [str(_HERE.parent), _ENGINE, str(_HERE)]

from hephaestus import profile  # noqa: E402

profile.use("muse_profile", name="apollo")  # the name tests and their files use
