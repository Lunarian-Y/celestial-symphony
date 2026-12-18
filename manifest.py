import json,hashlib
from pathlib import Path
from palette import pal
def load(n):return json.loads(Path(n).read_text())
m=load('ASSET_MANIFEST.json')
m.update(assets=load('Art/Symphony.json'),materials=pal,art_source='Source/Blender/Symphony.blend',level='/Game/Maps/L_Astral',gameplay=load('Review/readback.json')['active'],sources={'reference':'Review/ref1..3.png (private, reference only)','original':'model.py / detail.py / palace.py / coda.py / filigree.py / cosmos.py / shade.py / palette.py','controls':'bp.py with project skill Blueprint helper','font':'Windows Microsoft YaHei rasterized guide (no font bundled)'},camera_model='13.5mm 36mm sensor horizontal; 16:9 HFOV 106.26, UE nominal 90 at 4:3, EV min=max 0 bias -0.26',collision='free flight, mesh collision disabled',last_good_build={'version':'Shipping','path':'Windows/Astral.exe','inventory':'Review/hashes.json'})
m['coordinate_contract'].update(transform='UE cm = 100 * (Blender X, -Blender Y, Blender Z); shared world origin',hero_forward_blender='scene specific; see layout.py')
for a in m['assets']:
 a['fbx']='Art/'+a['name']+'.fbx'
 a['sha256']=hashlib.sha256(Path(a['fbx']).read_bytes()).hexdigest()
 a['ue']='/Game/'+('Cantabile' if a['name'] in ('SM_Inlay','SM_Filigree','SM_Bowers') else 'Symphony' if a['name'].startswith(('SM_Flora','SM_Cosmos')) else 'SymphonyGold')+'/'+a['name']
 assert Path('Source/Unreal/Content/'+a['ue'][6:]+'.uasset').exists(),a
 assert load('Review/readback.json')['paths'][a['name']].split('.')[0]==a['ue']
 assert [s[3:] for s in load('Review/readback.json')[a['name']][3]]==a['slots']
Path('ASSET_MANIFEST.json').write_text(json.dumps(m,indent=2,ensure_ascii=False),encoding='utf8')
print(len(m['assets']),sum(a['tri'] for a in m['assets']))
