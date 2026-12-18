"""Reconcile the current delivery with its recorded source and runtime evidence."""
from pathlib import Path
import json
import re

from portable import digest, inventory, verify

D = Path('Review')


def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8-sig'))


root = Path.cwd()
a = load(D/'archive.json')
m = load('ASSET_MANIFEST.json')
proof = load(D/'recheck.json')
hashes = load(D/'hashes.json')
verify(hashes and len(hashes)==a['runtime_count'] and proof['passed'] is True
       and proof['runtime_sha256']==hashes, 'Wrong delivery manifest')
verify(proof['checks'] and all(c['ok'] is True for c in proof['checks']), 'Missing or failed release checks')
verify(digest(Path(a['file']))==a['sha256'], 'Archive checksum')
verify(inventory(root,True)==hashes, 'Shipping inventory changed')
extracted = root/a['extracted']
verify(load(extracted/'hashes.json')==hashes and inventory(extracted,False)==hashes, 'Extracted build mismatch')
src = load(D/'readback.json')
verify(src['active']==m['gameplay'] and 'AstralModeFinal.' in src['active'][0], 'Wrong game mode')
verify(len(m['assets'])==42 and len(m['presets'])==18, 'Missing scene assets or views')
mesh = {e['name']:e for e in load(D/'Blender.json')}
verify(len(mesh)==42 and set(src['paths'])==set(mesh)=={e['name'] for e in m['assets']}, 'Asset list mismatch')
for e in m['assets']:
    n = e['name']
    verify(mesh[n]['tri']==e['tri'] and mesh[n]['invalid']==0 and mesh[n]['materials']==e['slots'], n)
    verify(src[n][2]=='NoCollision' and e['ue']==src['paths'][n].split('.')[0], n)
    verify(digest(Path(e['fbx']))==e['sha256'], e['fbx'])
    verify(src[n][3] and all(Path('Source/Unreal/Content/Finish/LilyB',k+'.uasset').is_file()
                             for k in src[n][3]), n+' materials')
stage = Path('Windows/Astral/Content/Paks/Astral-Windows.pak').stat().st_mtime
for key in ['Precision','FinalKeys','PointerFinal','Screenshots']:
    f = D/key/'input.txt'
    verify(f.stat().st_mtime>stage and f.read_text().strip().endswith('exit 0 False'), key)
for key in ['ZIP-launch.txt','finalLaunch.txt']:
    f = D/key
    verify(f.stat().st_mtime>stage and f.read_text().strip().endswith('escape 0 False'), key)
v = load(D/'views.json')
verify(len(v)==18, 'Missing Shipping views')
for name, view in v.items():
    image = D/'Screenshots'/name
    verify(digest(image)==view['sha256'] and image.stat().st_mtime>stage, name)
verify(digest(D/'Voyage/Flight.mp4')==load(D/'Voyage/summary.json')['sha256'], 'Flight recording')
verify(load(D/'speeds.json')['Shipping']['ctrlOnly']['vs_home']<10, 'Precision movement')
for p in [Path('README.md'),Path('PROGRESS.md'),*D.glob('*.md')]:
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
        verify((p.parent/target).exists(),(p,target))
files=['Source/Blender/Symphony.blend','Source/Unreal/Astral.uproject','Source/Unreal/Content/Maps/L_Astral.umap','Source/Unreal/Config/DefaultInput.ini','Source/Unreal/Config/DefaultEngine.ini','ASSET_MANIFEST.json','README.md','PROGRESS.md','Review/验收报告.md','Review/性能实测.md','Review/空间与美术.md','Review/Voyage/Flight.mp4','Review/Comparisons.jpg','Review/Views.jpg','Review/hashes.json',a['file']]
(D/'SHA256SUMS.txt').write_text(''.join(digest(Path(f))+'  '+f+'\n' for f in files),encoding='utf8')
print('OK',len(hashes),'runtime files',len(mesh),'mesh assets',len(v),'Shipping views',len(files),'key deliverables')

