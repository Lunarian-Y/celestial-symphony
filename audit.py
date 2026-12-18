import bpy,json
from pathlib import Path
R=Path(__file__).parent
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
report=[]
for o in meshes:
 me=o.data
 report.append(dict(name=o.name,materials=[m.name for m in me.materials],dimensions_m=list(o.dimensions),uv=len(me.uv_layers),tri=len(me.loops)-2*len(me.polygons),scale=list(o.scale),invalid=sum(p.area<1e-10 for p in me.polygons)))
assert all(x['uv'] and x['scale']==[1]*3 for x in report)
(R/'Review/Blender.json').write_text(json.dumps(report,indent=2))
print(len(report),sum(m['tri'] for m in report),sum(m['invalid'] for m in report))
