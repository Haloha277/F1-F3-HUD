#!/usr/bin/env python3
import subprocess,sys,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/'pack'
DIST=ROOT/'dist'
OUT=DIST/'F1-F3-HUD.mcpack'
subprocess.run([sys.executable,str(ROOT/'scripts'/'validate_pack.py')],check=True)
DIST.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(PACK.rglob('*')):
        if p.is_file(): z.write(p,p.relative_to(PACK).as_posix())
with zipfile.ZipFile(OUT) as z:
    names=z.namelist()
    assert 'manifest.json' in names and 'ui/hud_screen.json' in names
print('Built',OUT,'with',len(names),'files')
