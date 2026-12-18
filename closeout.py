from pathlib import Path
import json,hashlib,re,sys
D=Path('Review')
def digest(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
a=load(D/'archive.json')
m=load('ASSET_MANIFEST.json')
proof=load(D/'recheck.json')
inventory=load(D/'hashes.json')
assert len(inventory)==a['runtime_count'] and proof['passed'] and proof['runtime_sha256']==inventory
assert all(c['ok'] for c in proof['checks'])
assert digest(a['file'])==a['sha256']
for name,key in inventory.items():
 assert digest(Path(a['extracted'])/name)==digest(name)==key,name
src=load(D/'readback.json')
assert src['active']==m['gameplay'] and 'AstralModeFinal.' in src['active'][0]
assert set(src['paths'])=={e['name'] for e in m['assets']}
assert len(m['assets'])==42 and len(m['presets'])==18
mesh={e['name']:e for e in load(D/'Blender.json')}
for e in m['assets']:
 n=e['name']
 assert mesh[n]['tri']==e['tri'] and mesh[n]['invalid']==0 and mesh[n]['materials']==e['slots'],n
 assert src[n][2]=='NoCollision' and e['ue']==src['paths'][n].split('.')[0]
 assert digest(e['fbx'])==e['sha256']
 assert all(Path('Source/Unreal/Content/Finish/LilyB',k+'.uasset').is_file() for k in src[n][3]),n
stage=Path('Windows/Astral/Content/Paks/Astral-Windows.pak').stat().st_mtime
for key in ['Precision','FinalKeys','PointerFinal','Screenshots']:
 f=D/key/'input.txt'
 assert f.stat().st_mtime>stage and f.read_text().strip().endswith('exit 0 False'),key
for key in ['ZIP-launch.txt','finalLaunch.txt']:
 f=D/key
 assert f.stat().st_mtime>stage and f.read_text().strip().endswith('escape 0 False'),key
v=load(D/'views.json')
assert len(v)==18 and all(digest(D/'Screenshots'/p)==s['sha256'] and (D/'Screenshots'/p).stat().st_mtime>stage for p,s in v.items())
assert digest(D/'Voyage/Flight.mp4')==load(D/'Voyage/summary.json')['sha256']
assert load(D/'speeds.json')['Shipping']['ctrlOnly']['vs_home']<10
for p in [Path('README.md'),Path('PROGRESS.md'),*D.glob('*.md')]:
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
  assert (p.parent/target).exists(),(p,target)
files=['Source/Blender/Symphony.blend','Source/Unreal/Astral.uproject','Source/Unreal/Content/Maps/L_Astral.umap','Source/Unreal/Config/DefaultInput.ini','Source/Unreal/Config/DefaultEngine.ini','ASSET_MANIFEST.json','README.md','PROGRESS.md','Review/验收报告.md','Review/性能实测.md','Review/空间与美术.md','Review/Voyage/Flight.mp4','Review/Comparisons.jpg','Review/Views.jpg','Review/hashes.json',a['file']]
(D/'SHA256SUMS.txt').write_text(''.join(digest(f)+'  '+f+'\n' for f in files),encoding='utf8')
print('OK',len(inventory),'runtime files',len(mesh),'mesh assets',len(v),'Shipping views',len(files),'key deliverables')

