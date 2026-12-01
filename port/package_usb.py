#!/usr/bin/env python3
"""Pack the already built Doom 3 port as a standalone Fluid Games USB game."""
import argparse
import json
from pathlib import Path
import subprocess
import tarfile
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
RUNTIME_LIBS = ("libopenal.so.1", "libsndio.so.7.0", "libbsd.so.0", "libmd.so.0")
LICENSES = ("openal-soft", "sndio", "libbsd", "libmd")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("module", "entry", "notices", "strip", "output"):
        parser.add_argument("--" + arg, type=Path, required=True)
    args = parser.parse_args()
    prefix = "fluid-games/adapters/doom3/"
    runtime = ["bin/dhewm3-u1-offscreen", "alsoft.conf", *("lib/" + name for name in RUNTIME_LIBS)]
    with tarfile.open(args.module) as original:
        paths = {name: original.extractfile(prefix + name).read() for name in [runtime[0], *runtime[2:]]}
        paths["licenses/doom3-engine.txt"] = original.extractfile(prefix + "COPYING.txt").read()
    paths["bin/game"] = args.entry.read_bytes()
    with tempfile.TemporaryDirectory() as tmp:
        for name in [runtime[0], *runtime[2:], "bin/game"]:
            executable = Path(tmp) / Path(name).name
            executable.write_bytes(paths[name])
            subprocess.run([args.strip, "--strip-debug", executable], check=True)
            data = executable.read_bytes()
            if data[:7] != b"\x7fELF\x02\x01\x01" or data[18:20] != b"\xb7\x00":
                raise ValueError(f"{name} is not AArch64 ELF")
            paths[name] = data
    for name in LICENSES:
        paths[f"licenses/{name}.txt"] = (args.notices / f"{name}-copyright.txt").read_bytes()
    paths["alsoft.conf"] = b"period_size = 2048\nperiods = 4\nhrtf = false\n\n[alsa]\nmmap = false\n"
    paths["fluid-game.json"] = json.dumps({
        "format": "u1-game", "version": 1, "id": "doom3", "title": "Doom 3",
        "entry": "bin/game", "runtime": runtime,
    }, indent=2).encode("ascii") + b"\n"
    paths["USB-SETUP.md"] = (ROOT / "USB-SETUP.md").read_bytes()
    paths["THIRD-PARTY.md"] = (ROOT / "THIRD-PARTY.md").read_bytes()
    paths["base/"] = b""
    with ZipFile(args.output, "x", ZIP_DEFLATED, compresslevel=7) as package:
        for name, data in paths.items():
            package.writestr("Doom 3/" + name, data)
    with ZipFile(args.output) as package:
        for name, expected in paths.items():
            if package.read("Doom 3/" + name) != expected:
                raise ValueError(f"Package readback failed for {name}")


if __name__ == "__main__":
    main()
