"""A pixel art script as a workflow step, run by pixel-engine.

The script may read and write only its own stage folder, so one that came down a wire, which
nobody has read, is as safe to run as one a person wrote."""

from __future__ import annotations

import json
import re
import shutil

from hephaestus import procs
from hephaestus.licensing import LicenceRecord
from hephaestus.providers import Capability, Provider, ProviderStatus, Requirements, StageContext, StageOutput
from muse.models.pixel_engine import install as pixel_engine_setup

LIMIT = 100_000


def script_in(reply: str) -> str:
    """The script of a reply: its first fenced block, or the whole of it."""
    found = re.search(r"```(?:javascript|js)?[ \t]*\n(.*?)```", reply, re.S)
    return (found.group(1) if found else reply).strip()


def script_error(tail: str) -> str:
    """The program's own message, with its lines numbered as the author wrote them: the line of
    names put above the script is not theirs."""
    start = tail.find("Error")
    found = tail[start:] if start >= 0 else tail
    back = lambda m: f"{m[1]}{int(m[2]) - 1}"
    found = re.sub(r"(at line )(\d+)", back, found)
    found = re.sub(r"(?m)^(\s*)(\d+)(?= \|)", back, found)
    return "\n".join(line for line in found.splitlines() if "const OUT = " not in line).strip()[:700]


class PixelEngine(Provider):
    order = 725
    id = "pixel-engine"
    name = "pixel-engine"
    kind = "local-process"
    homepage = "https://github.com/2080online/pixel-engine"
    install_hint = "Install pixel-engine from Models & tools"
    # Usually written by an agent: counted as AI for the disclosure, which errs towards saying so.
    generative_ai = True
    capabilities = [Capability("image.script", "Draw pixel art with a script",
                               inputs={"code": "text (or the script setting)", "image": "a picture to start from"},
                               outputs={"image": "image.png", "sprite": "layered .ase, when the script saves one"})]
    requirements = Requirements(min_memory_gb=2, disk_gb=1, evidence="a script has 60 seconds and 1 GB")
    licences = [LicenceRecord("pixel-engine", "not-applicable", code_licence="GPL-2.0-only",
                              source_url="https://github.com/2080online/pixel-engine/blob/main/LICENSE",
                              verified_on="2027-01-02")]

    def detect(self) -> ProviderStatus:
        exe = pixel_engine_setup.executable()
        return ProviderStatus(bool(exe), location=exe,
                              missing=[] if exe else ["pixel-engine not found: " + self.install_hint])

    def run(self, ctx: StageContext) -> StageOutput:
        status = self.detect()
        if not status.installed:
            raise RuntimeError("; ".join(status.missing))
        wired = ctx.inputs.get("code")
        code = script_in(wired.read_text(encoding="utf-8")) if wired else str(ctx.params.get("script") or "").strip()
        if not code or len(code) > LIMIT:
            raise RuntimeError(f"give a script, under {LIMIT} characters")
        work = ctx.work_dir.resolve()
        image, sprite, script = work / "image.png", work / "sprite.ase", work / "draw.js"
        for old in (image, sprite):
            old.unlink(missing_ok=True)
        given = None
        if "image" in ctx.inputs:
            given = work / f"input{ctx.inputs['image'].suffix.lower()}"
            shutil.copyfile(ctx.inputs["image"], given)
        names = {"OUT": image, "SPRITE": sprite, "INPUT": given}
        head = "".join(f"const {n} = {json.dumps(p.as_posix() if p else None)};" for n, p in names.items())
        script.write_text(f"{head}\n{code}", encoding="utf-8")
        try:
            procs.run([status.location, "run", script, "--allow", work], ctx.log, cwd=work,
                      timeout_s=ctx.timeout_s, cancelled=ctx.cancelled)
        except procs.ProcessFailed as e:
            raise RuntimeError(f"the script failed: {script_error(e.tail)}") from None
        if not image.is_file():
            raise RuntimeError("the script saved no picture: save one to OUT, with sprite.saveAs(OUT, true)")
        artifacts, kinds = {"image": image}, {"image": "image.png"}
        if sprite.is_file():
            artifacts["sprite"], kinds["sprite"] = sprite, "image.ase"
        return StageOutput(artifacts, kinds=kinds, licences=self.licences)


PROVIDERS = (PixelEngine,)
