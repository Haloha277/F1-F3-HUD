#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / "pack"

def main():
    manifest = json.loads((PACK / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["format_version"] == 2
    assert len(manifest["modules"]) == 1
    assert manifest["modules"][0]["type"] == "resources"
    for path in sorted((PACK / "ui").glob("*.json")):
        json.loads(path.read_text(encoding="utf-8"))
        print(f"JSON OK: {path.relative_to(ROOT)}")
    print("Manifest OK")
    print("JSON validation does not prove in-game UI compatibility.")

if __name__ == "__main__":
    main()
