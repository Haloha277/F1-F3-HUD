#!/usr/bin/env python3
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "pack"
DIST = ROOT / "dist"
OUT = DIST / "F1-F3-HUD.mcpack"

subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_pack.py")], check=True)
DIST.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for path in sorted(PACK.rglob("*")):
        if path.is_file():
            archive.write(path, path.relative_to(PACK).as_posix())
print(f"Built {OUT}")
