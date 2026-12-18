from pathlib import Path
import json,numpy as np
from PIL import Image
r=Path('Review')
def picture(s):
 p=r/(s+'.png')
 assert p.stat().st_mtime>Path('Windows/Astral/Content/Paks/Astral-Windows.pak').stat().st_mtime,p
 im=Image.open(p).convert('RGB')
 return np.array(im.resize((640,360),Image.Resampling.LANCZOS),dtype='float32')
def compare(a,b,region=None):
 d=abs(picture(a)-picture(b))
 return round(float((d if region is None else d[region]).mean()),3)
data={}
def add(key,a,b,where=None):
 data[key]=compare(a,b,where)
for i in range(10):
 add('WASDQE←→IK'[i],'Screenshots/02',f'FinalKeys/b{i}')
for t in ['base','slow','fast']:
 add(t,'FinalKeys/'+t+'idle','FinalKeys/'+t+'move')
for t in ['up','down']:
 add(t,'Screenshots/02','FinalKeys/'+t)
for t in ['home','repeat','a01','a02mouse']:
 add(t,'Screenshots/01','FinalKeys/'+t)
add('idle motion','FinalKeys/motion0','FinalKeys/motion5')
add('help bar','FinalKeys/help','FinalKeys/hidden',np.s_[:32,:360])
for t in ['after','move','restored']:
 add('pointer '+t,'PointerFinal/before','PointerFinal/'+t)
for i,t in enumerate(['before','rail','temple'],1):
 add('preset '+str(i),f'Screenshots/{i:02}','PointerFinal/'+t)
for t in ['Launch','Unpacked']:
 add(t,'Screenshots/00help',t+'/startup')
print(data)
(r/'input-comparisons.json').write_text(json.dumps(data,indent=2))

