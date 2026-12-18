import numpy as np,json,re,hashlib
from pathlib import Path
from PIL import Image
from layout import *
r=Path('Review')
v=r/'Voyage'
def checksum(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
logs=(v/'input.txt').read_text().splitlines()
track=np.array([[float(i) for i in s.split() if i!='pose'] for s in logs if ' pose ' in s])
t,ind,x,y,z,pitch,yaw=track.T[:7]
points=np.stack([x,y,z],1)
step=np.linalg.norm(np.diff(points,axis=0),axis=1)
ts=np.loadtxt(v/'Flight.txt')
assert np.all(np.diff(ind)>=0) and '689 692' in ''.join(logs[-8:])
assert np.all(np.diff(ts)>0)
cross=points[np.argmin(abs(x))]
entry=points[np.argmin(np.linalg.norm(points-np.array(T(0,0,3)),axis=1))]
rec={'controls':'WM_KEYDOWN/WM_KEYUP using pose readback, only starting preset before record','start':points[0].tolist(),'treble_m':cross.tolist(),'threshold_m':entry.tolist(),'hall_m':points[-1].tolist(),'max_interval_m':step.max(),'max_sample_gap_s':np.diff(t).max(),'distance_m':step.sum(),'grab_count':len(ts),'sec':ts[-1],'max_grab_interval_s':np.diff(ts).max(),'sha256':checksum(v/'Flight.mp4')}
(v/'summary.json').write_text(json.dumps(rec,indent=2))
print(rec)
def directions(P):
 v=np.diff(np.asarray(P),axis=0);return v/np.linalg.norm(v,axis=1)[:,None]
paths=[np.array([sample(i,j*2) for i in range(len(path))]) for j in range(-2,3)]
offsets=np.linalg.norm(np.diff(paths,axis=0),axis=2)
report={'lengths_m':[sum(np.linalg.norm(np.diff(P,axis=0),axis=1)) for P in paths],'min_spacing':offsets.min(),'max_spacing':offsets.max(),'min_forward_dot':[np.sum(directions(P)*directions(path),axis=1).min() for P in paths], 'max_heading_change_deg':[np.degrees(np.arccos(np.clip(np.sum(directions(P)[1:]*directions(P)[:-1],axis=1),-1.,1.))).max() for P in paths]}
assert min(report['min_forward_dot'])>.99 and report['min_spacing']>1.99
(r/'track.json').write_text(json.dumps(report,indent=2))
print(report)

