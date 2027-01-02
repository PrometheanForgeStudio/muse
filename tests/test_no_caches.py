"""An app turns an installed plugin off when a file appears in it. Blender ignores
PYTHONDONTWRITEBYTECODE, so a script that imports its neighbours must ask for no caches itself."""

import re
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1] / "server" / "muse"


class NoCaches(unittest.TestCase):
    def test_scripts_that_add_to_the_path_write_no_caches_first(self):
        missing = []
        for script in PACKAGE.rglob("*.py"):
            text = script.read_text(encoding="utf-8")
            added = re.search(r"^[ \t]*sys\.path\.(insert|append)\(", text, re.M)
            if added and "sys.dont_write_bytecode = True" not in text[: added.start()]:
                missing.append(script.relative_to(PACKAGE).as_posix())
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
