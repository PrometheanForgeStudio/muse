"""Fetch pixel-engine (2080online/pixel-engine, GPL-2.0-only): agents draw pixel art with scripts.

    python -m tools.core.pixel_engine_setup --yes      (in packages/pipeline)

A release binary, pinned by checksum and run as a program of its own: nothing of it is part of
this code. A script it runs reads and writes only inside the folders it is allowed.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import os
import platform
import shutil
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

VERSION = "0.1.1"
RELEASES = f"https://github.com/2080online/pixel-engine/releases/download/v{VERSION}/"
# (system, machine): (target, sha256), from the release's SHA256SUMS. No build for Intel Macs.
BUILDS = {
    ("darwin", "arm64"): ("aarch64-apple-darwin.tar.gz",
                          "63b523a7b5015d557a70a88816061707b9de681503fbf06c4ec7b526b468da3d"),
    ("linux", "x86_64"): ("x86_64-unknown-linux-gnu.tar.gz",
                          "31b299a69c7eb7af5a2e0272d814bac0c6f4382539cf8c696ca76398a1c8132d"),
    ("linux", "aarch64"): ("aarch64-unknown-linux-gnu.tar.gz",
                           "3a6546d0eafa3e346b6133e7f00d04ff67bacb46ea346785eb09d680516d9fab"),
    ("windows", "amd64"): ("x86_64-pc-windows-msvc.zip",
                           "b5295da5a3d5541865502185065d62d477fd24bac10086ad5b7399316a3cdaa3"),
}
TOOLS = ("run_script", "view_sprite", "get_docs")


def build() -> tuple[str, str] | None:
    return BUILDS.get((platform.system().lower(), platform.machine().lower()))


def folder() -> Path:
    override = os.environ.get("APOLLO_PIXEL_ENGINE_DIR")
    return Path(override).expanduser() if override else Path.home() / "apollo" / "engines" / "pixel-engine"


def _name() -> str:
    return "pixel-engine.exe" if sys.platform == "win32" else "pixel-engine"


def ours() -> Path:
    return folder() / _name()


def executable() -> str | None:
    """The one Apollo downloaded, or one the person named. Not one found on PATH: agents use it
    without asking, so it is the pinned build or the person's own choice."""
    if ours().is_file():
        return str(ours())
    named = os.environ.get("APOLLO_PIXEL_ENGINE")
    return named if named and Path(named).is_file() else None


def status() -> dict:
    found = executable()
    return {"installed": bool(found), "command": found or "", "tools": list(TOOLS), "version": VERSION}


def remove() -> None:
    shutil.rmtree(folder(), ignore_errors=True)


def unpack(archive: str, data: bytes) -> dict[str, bytes]:
    """The program and its licence out of a release archive, by name: nothing else is written."""
    wanted = {_name(), "LICENSE"}
    found: dict[str, bytes] = {}
    if archive.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for member in z.namelist():
                if (name := member.rsplit("/", 1)[-1]) in wanted:
                    found[name] = z.read(member)
    else:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as t:
            for member in t.getmembers():
                if member.isfile() and (name := member.name.rsplit("/", 1)[-1]) in wanted:
                    found[name] = t.extractfile(member).read()
    if _name() not in found:
        raise RuntimeError(f"{archive} has no {_name()} in it")
    return found


def download() -> None:
    found = build()
    if not found:
        raise RuntimeError("pixel-engine has no release build for this machine: build it from "
                           "https://github.com/2080online/pixel-engine and set APOLLO_PIXEL_ENGINE")
    target, sha256 = found
    name = f"pixel-engine-{VERSION}-{target}"
    print(f"downloading {RELEASES + name}", flush=True)
    with urllib.request.urlopen(RELEASES + name, timeout=60) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != sha256:
        raise RuntimeError("the download does not match its expected checksum: not kept")
    files = unpack(name, data)
    folder().mkdir(parents=True, exist_ok=True)
    for file, content in files.items():
        (folder() / file).write_bytes(content)
    ours().chmod(0o755)
    print(f"ready: {ours()}", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--yes", action="store_true", help="download about 2 MB without asking")
    if not ap.parse_args().yes:
        print("This downloads about 2 MB. Run again with --yes to agree.")
        return 1
    download()
    return 0


if __name__ == "__main__":
    sys.exit(main())
