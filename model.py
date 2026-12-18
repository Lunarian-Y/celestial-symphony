import bpy,os,sys,json,random
from functools import lru_cache
from mathutils import Vector as V
from pathlib import Path
R=Path(__file__).parent
sys.path.insert(0,str(R))
from layout import *
from random import uniform as U,choice
random.seed(94)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
sc.render.resolution_x=1920;sc.render.resolution_y=1080
Z=V((0,0,1));X=V((1,0,0));Y=V((0,1,0))
def D(a):return V((cos(a),sin(a),0))
def B(p):return (p[0],-p[1],p[2])
@lru_cache(maxsize=64)
def unit_circle_pairs(n):
 return tuple((cos(tau*i/n),sin(tau*i/n)) for i in range(n))
@lru_cache(maxsize=64)
def radial_axes(n):
 return tuple(V((x,y,0)) for x,y in unit_circle_pairs(n))
def ring(p,r,n=64):
 center=V(p)
 return [center+r*axis for axis in radial_axes(n)]
def circle(p,r,n=64):return ring(p,r,n)+[V(p)+X*r]
def frame(p,a=0):
 global O,A,frame_x,frame_y
 O=V(p);A=a
 frame_x,frame_y=D(a),D(a+pi/2)
def W(p):return O+frame_x*p[0]+frame_y*p[1]+Z*p[2]
frame((0,0,0))
def start(name):
 global verts,faces,mats,ids,obj
 verts=[];faces=[];mats={};ids=[];obj=name
def mesh(m,P,F):
 if obj in ('Filigree','Bowers','Inlay'):
  local=[V(p)-V(P[0]) for p in P]
  volume=sum(local[f[0]].dot(local[f[k]].cross(local[f[k+1]])) for f in F for k in range(1,len(f)-1))
  if volume<0:F=[f[::-1] for f in F]
 idx=len(verts);verts.extend(B(W(p)) for p in P)
 slot=mats.setdefault(m,len(mats))
 for f in F:
  faces.append(tuple(idx+i for i in reversed(f)));ids.append(slot)
def skin(m,rows,cap=True):
 n=len(rows[0]);l=n*len(rows)
 F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(rows)-1) for j in range(n)]
 if cap:F+=[tuple(reversed(range(n))),tuple(range(l-n,l))]
 mesh(m,[p for row in rows for p in row],F)
def lathe(m,p,profile,n=16):
 skin(m,[ring(V(p)+z*Z,r,n) for z,r in profile])
def box(m,p,l,w,h,a=0,be=0):
 center,x_axis,y_axis=V(p),D(a),D(a+pi/2)
 def row(z,t):
  x=l/2-t;y=w/2-t;c=min(x*.35,y*.35,be*.6)
  pts=[(-x,-y),(x,-y),(x,y),(-x,y)] if not be else [(-x+c,-y),(x-c,-y),(x,-y+c),(x,y-c),(x-c,y),(-x+c,y),(-x,y-c),(-x,-y+c)]
  return [center+x_axis*i+y_axis*j+Z*z for i,j in pts]
 skin(m,[row(-h/2,be),row(-h/2+be,0),row(h/2-be,0),row(h/2,be)] if be else [row(-h/2,0),row(h/2,0)])
def tube(m,points,r,n=6,flat=1):
 P=list(map(V,points));rows=[];prev=None
 for i,p in enumerate(P):
  t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized()
  if prev is None:prev=Z if abs(t.z)<.94 else X
  v=t.cross(prev).normalized();prev=v.cross(t).normalized()
  s=r if isinstance(r,(float,int)) else r[i]
  normal=flat*prev
  rows.append([p+s*(normal*x+v*y) for x,y in unit_circle_pairs(n)])
 if (P[0]-P[-1]).length<.0002:
  l=len(rows)-1
  mesh(m,[p for row in rows[:-1] for p in row],[(i*n+j,i*n+(j+1)%n,((i+1)%l)*n+(j+1)%n,((i+1)%l)*n+j) for i in range(l) for j in range(n)])
 else:skin(m,rows)
def bead(m,p,r,n=7,h=1):
 lathe(m,p,[(r*h*sin(a),r*cos(a)) for a in [-1.46,-.75,0,.75,1.46]],n)
def track(j,m='Ray',edge=False):
 rows=[]
 for i in range(len(path)):
  rows.append([sample(i,j*2+d)[:2]+(path[i][2]+z,) for d,z in [(-.48,-.19),(.48,-.19),(.52,-.13),(.52,-.035),(.47,0),(-.47,0),(-.52,-.035),(-.52,-.13)]])
 skin(m,rows)
 if edge:
  for k in [4,5]:
   q=list(V(r[k]) for r in rows);q[0]=q[0].lerp(q[1],.28);q[-1]=q[-1].lerp(q[-2],.26);tube('Light',q,.024,5)
export=[]
def end():
 me=bpy.data.meshes.new(obj);me.from_pydata(verts,[],faces);me.update()
 ob=bpy.data.objects.new('SM_'+obj,me);sc.collection.objects.link(ob)
 for k in mats:
  mat=bpy.data.materials.get(k) or bpy.data.materials.new(k)
  from palette import rgb,pal;mat.diffuse_color=(*rgb(k),1);mat.metallic=pal[k][1];mat.roughness=pal[k][2];me.materials.append(mat)
 me.polygons.foreach_set('material_index',ids)
 me.validate()
 uv=me.uv_layers.new()
 import numpy as np
 co=np.array(verts,dtype='f');ix=np.empty(len(me.loops),dtype=np.int32);me.loops.foreach_get('vertex_index',ix)
 ns=np.empty(len(me.polygons)*3,dtype='f');me.polygons.foreach_get('normal',ns)
 cnt=np.empty(len(me.polygons),dtype=np.int32);me.polygons.foreach_get('loop_total',cnt)
 axis=np.repeat(np.argmax(abs(ns.reshape(-1,3)),axis=1),cnt)
 xy=np.stack([co[ix,(axis+1)%3],co[ix,(axis+2)%3]],axis=1)
 uv.data.foreach_set('uv',(xy*.125).ravel())
 export.append(dict(name=ob.name,slots=list(mats),tri=len(me.loops)-2*len(me.polygons),size=list(ob.dimensions)))
 print('mesh',export[-1],flush=True)
 return ob
def grey():
 start('Proof')
 box('Stone',(4,9,2),1,2,3);end()
 start('Draft')
 lathe('Stone',gate,[(-4,8),(0,13)],64)
 for i,d,r in isles:lathe('Stone',sample(i,d),[(-2,r*.78),(0,r)],32)
 for j in range(-2,3):track(j)
 frame(gate)
 tube('Stone',spline([(0,-3,0),(0,-7,7),(0,2,15),(0,0,24),(0,-3,19),(0,4,6),(0,3,0)]),1.1)
 frame(T(0),radians(yaw))
 box('Stone',(18,0,-2),36,64,4)
 for i in range(24):box('Pearl',(-18+.375+.75*i,0,-6+.25*i),.75,14,.5)
 for y in [-7,7]:box('Stone',(0,y,6),2,2,12)
 tube('Stone',[(0,7*cos(i*pi/40),12+6*sin(i*pi/40)) for i in range(41)],.75)
 skin('Stone',[[(x,y,z+14-.29*y) for x,y in [(0,-32),(36,-32),(36,16),(0,32)]] for z in [0,1]])
 end()
def save(title):
 for i,(p,pitch,yaw1) in enumerate(cams[:3]):
  cam=bpy.data.cameras.new('C'+str(i+1));cam.lens=13.5;cam.clip_end=10000
  ob=bpy.data.objects.new(cam.name,cam);sc.collection.objects.link(ob);ob.location=B(p)
  ob.rotation_euler=V(B(D(radians(yaw1))+Z*tan(radians(pitch)))).to_track_quat('-Z','Y').to_euler()
  if not i:sc.camera=ob
 bpy.ops.wm.save_as_mainfile(filepath=str(R/f'Art/{title}.blend'),compress=True)
 for row in export:
  if os.getenv('PART') and row['name'] not in os.environ['PART'].split(','):continue
  ob=bpy.data.objects[row['name']];ob.select_set(True);bpy.context.view_layer.objects.active=ob
  bpy.ops.export_scene.fbx(filepath=str(R/'Art'/(ob.name+'.fbx')),use_selection=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Z',axis_up='Y',mesh_smooth_type='FACE',use_triangles=True,bake_anim=False)
  ob.select_set(False)
 (R/f'Art/{title}.json').write_text(json.dumps(export,indent=2))
if os.getenv('PASS','Draft')=='Draft':grey();save('Draft')
else:exec((R/'detail.py').read_text(encoding='utf8'))
