#!/usr/bin/env python3
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PACK=ROOT/'pack'
def main():
    manifest=json.loads((PACK/'manifest.json').read_text(encoding='utf-8'))
    assert manifest['format_version']==2
    assert manifest['modules'][0]['type']=='resources'
    for path in sorted((PACK/'ui').glob('*.json')):
        json.loads(path.read_text(encoding='utf-8'))
        print('JSON OK:',path.relative_to(ROOT))
    for name in ('f1','eye','f3','chat','menu','f5'):
        assert (PACK/f'textures/ui/f1f3/{name}.png').is_file()
    print('Manifest, UI JSON and six button textures OK.')
    print('In-game compatibility and button action IDs still require client testing.')
if __name__=='__main__': main()
