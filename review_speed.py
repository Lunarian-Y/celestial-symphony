from pathlib import Path
import math,json,numpy as np
from PIL import Image
root=Path('Review')
out={}
def read(dir):
 data=json.loads((root/dir/'travel.json').read_text())
 for k,trial in data.items():
  a=np.array(trial['stop'])-trial['start']
  target=a/np.linalg.norm(a)
  if k=='normal':reference=target
  trial['off_axis_deg']=math.degrees(math.acos(np.clip(target@reference,-1,1)))
 return data
for d in ['Distance','AxisTest']:
 out[d]=read(d)
 print(d,[(k,round(v['metres'],2),round(v['off_axis_deg'],4)) for k,v in out[d].items()])
assert out['Distance']['slow']['off_axis_deg']>30
tests=out['AxisTest']
assert max(v['off_axis_deg'] for v in tests.values())<.1
meters=[tests[x]['metres'] for x in ('slow','down','normal','up','fast')]
assert all(x<y for x,y in zip(meters,meters[1:]))
assert abs(tests['reset']['metres']-meters[2])<.2
(root/'speeds.json').write_text(json.dumps(out,indent=2))
if not (root/'Precision/home.png').exists():quit()
def view(folder,name):
 return np.array(Image.open(root/folder/(name+'.png')).convert('RGB').resize((640,360)),dtype=float)
def delta(a,b):return round(abs(a-b).mean(),3)
start=view('Precision','home')
out['Shipping']={}
for key in ['ctrlOnly','slow','normal','fast','down','up','reset']:
 f=view('Precision',key)
 result={'vs_home':delta(f,start)}
 if key!='ctrlOnly':
  result['vs_development']=delta(f,view('AxisTest',key))
  result['vs_before']=delta(f,view('DistanceShip',key))
 out['Shipping'][key]=result
print(out['Shipping'])
assert out['Shipping']['ctrlOnly']['vs_home']<10
assert out['Shipping']['slow']['vs_development']<out['Shipping']['slow']['vs_before']
(root/'speeds.json').write_text(json.dumps(out,indent=2))

