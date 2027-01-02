"""pixel-engine: what is taken from a release, what the step gives the program, and its workflows."""

from __future__ import annotations

import io
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from muse import workflow_library
from muse.models.pixel_engine import install, provider
from hephaestus.providers import StageContext


class Release(unittest.TestCase):
    def test_only_the_program_and_its_licence_are_taken(self):
        data = io.BytesIO()
        with tarfile.open(fileobj=data, mode="w:gz") as archive:
            for name in (f"x/{install._name()}", "x/LICENSE", "../escape", "x/README.md"):
                info = tarfile.TarInfo(name)
                info.size = 2
                archive.addfile(info, io.BytesIO(b"ok"))
        self.assertEqual(set(install.unpack("a.tar.gz", data.getvalue())), {install._name(), "LICENSE"})

    def test_an_archive_without_the_program_is_refused(self):
        data = io.BytesIO()
        with tarfile.open(fileobj=data, mode="w:gz"):
            pass
        with self.assertRaises(RuntimeError):
            install.unpack("a.tar.gz", data.getvalue())


class Step(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name).resolve()

    def run_step(self, inputs=None, params=None, saves=True):
        seen = {}

        def ran(args, log, **kwargs):
            seen["args"] = args
            seen["script"] = Path(args[2]).read_text(encoding="utf-8")
            if saves:
                (self.work / "image.png").write_bytes(b"png")

        ctx = StageContext.__new__(StageContext)
        ctx.__dict__.update(inputs=inputs or {}, params=params or {}, work_dir=self.work, log=None,
                            timeout_s=60, cancelled=lambda: False)
        with mock.patch.object(install, "executable", return_value="pixel-engine"), \
                mock.patch.object(provider.procs, "run", ran):
            return provider.PixelEngine().run(ctx), seen

    def test_the_script_is_confined_to_the_stage_folder(self):
        out, seen = self.run_step(params={"script": "draw()"})
        self.assertEqual(seen["args"][3:], ["--allow", self.work])
        self.assertTrue(seen["script"].endswith("draw()"))
        self.assertEqual(set(out.artifacts), {"image"})

    def test_a_wired_reply_wins_and_only_its_code_runs(self):
        reply = self.work / "reply.txt"
        reply.write_text("Here:\n```js\nwired()\n```\nDone.", encoding="utf-8")
        _, seen = self.run_step(inputs={"code": reply}, params={"script": "typed()"})
        self.assertTrue(seen["script"].endswith("wired()"))
        self.assertNotIn("typed()", seen["script"])

    def test_an_error_names_the_authors_lines(self):
        said = "$ pixel-engine run x\nError at line 3, column 1: nope\n  1 | const OUT = 1;\n  3 | nope();"
        self.assertEqual(provider.script_error(said), "Error at line 2, column 1: nope\n  2 | nope();")

    def test_no_script_and_no_picture_are_said(self):
        with self.assertRaisesRegex(RuntimeError, "give a script"):
            self.run_step()
        with self.assertRaisesRegex(RuntimeError, "saved no picture"):
            self.run_step(params={"script": "x()"}, saves=False)


class Templates(unittest.TestCase):
    def test_both_workflows_compile(self):
        for name in ("pixel-art-script", "pixel-art-agent", "pixel-art-checked"):
            with self.subTest(name):
                workflow_library.build(name)

    def test_the_reviewer_sees_the_enlarged_drawing_and_its_script(self):
        graph = workflow_library.build("pixel-art-checked")
        wires = {(e["source"], e["target"], e["targetPort"]) for e in graph["edges"]}
        self.assertLessEqual({("draw", "larger", "image"), ("larger", "reviewer", "context_1"),
                              ("writer", "reviewer", "context_2"), ("reviewer", "final", "code")}, wires)


if __name__ == "__main__":
    unittest.main()
