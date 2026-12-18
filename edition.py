from pathlib import Path
def patch(f,*edits):
 p=Path(f)
 s=p.read_text(encoding='utf8')
 for before,after in edits:
  assert before in s,before
  s=s.replace(before,after)
 p.write_text(s,encoding='utf8')
patch('detail.py',("save(title)","if full:exec((R/'filigree.py').read_text(encoding='utf8'))\nsave(title)"))
patch('layout.py',("((-34,-4,28),-19,0), (sample(457)[:2]+(9.6,),-6,99),(T(-20,0,-4.5),18,17)","((-29,1.3,26.3),-23,-1.8), ((91.15,-14.5,10.1),-13.2,112),((97.76,99.42,12.77),17.34,4.39)"),("rotation_deg=[-19,0,0]","rotation_deg=m['presets'][0]['rotation']"),("fov_deg=90","fov_deg=106.2602047"))
patch('model.py',('cam.lens=18','cam.lens=13.5'))
patch('bp.py',("if tag=='Pilot':","if tag in ('Pilot','Dress'):"),
 ("tex=E.load_asset(import_file(str(root/'Art/Guide.png'),'/Game/Flight')[0])","tex=E.load_asset('/Game/Flight/Guide')"))
patch('palette.py',("d16a24","99451b"),("aa4922","712913"),("0,.23,.53","0,.31,.34"),("0,.21,.6","0,.3,.36"),("ffa" if False else "ffbd59","f7b860"),("f6e5df","e8d2c9"),("0,.24,.26","0,.29,.23"))
patch('perf.py',("39,.132","39,.273"))
patch('level.py',("if name in os.getenv('REIMPORT','').split(','): title_dir=title+os.getenv('REVISION','Plus')","if name in ('SM_Inlay','SM_Filigree','SM_Bowers'):title_dir='Lily'\n elif title=='Symphony' and not name.startswith(('SM_Flora','SM_Cosmos')):title_dir='SymphonyGold'"),
 ("'SM_Grove'))","'SM_Grove','SM_Bowers','SM_Filigree','SM_Inlay'))"))
patch('shade.py',("link(shader('return col*(1.23+0.045*sin(t*.32+col.x*8));',100,col=sample1,t=time),'EMISSIVE_COLOR')",
 """# Second cloud field has a finite world-space radius. The stars stay at infinity.
  ray=expr('CameraVectorWS',-1650,800)
  eye=expr('CameraPositionWS',-1650,1000)
  cloud_uv=shader('float3 d=normalize(v-eye/47000.);return float2(.13+atan2(-d.y,-d.x)*.15915494,.48+asin(clamp(d.z,-1.,1.))*.29+.002*sin(.09*t));',450,2,v=ray,eye=eye,t=time)
  cloud=expr('TextureSample',-140,540,texture=tex)
  assert mel.connect_material_expressions(cloud_uv,'',cloud,'UVs')
  link(shader('float3 mist=min(fog,float3(.28,.16,.39))*.28;return float3(.013,.019,.054)+mist+col*(1.16+0.055*sin(t*.32+col.x*8));',100,col=sample1,fog=cloud,t=time),'EMISSIVE_COLOR')"""),
 ("if kind in ('Dust','Star','Lantern','Comet'):out=", """if kind=='Nacre':
   code+='float g=sin(7.3*w.y+4.*sin(1.3*w.x+w.y)+sin(w.z*7.5+w.y*9.));'
   out='c*e*(.8+.17*s+facing*.53)+(.05+facing*.095)*(.5+.5*sin(float3(0,2,4)+s*2+2.2*g))'
  if kind in ('Bass','Fiddle'):
   code+='float u=sin(125.*dot(w.xy,float2(-.53,.848))+2.1*sin(w.z*3.1+w.y*4.));'
   out='c*e*(.82+.22*s+.2*u)'
  if kind in ('Dust','Star','Lantern','Comet'):out="""))
patch('manifest.py',("18mm 36mm sensor fit horizontal; 16:9 HFOV 90","13.5mm 36mm sensor horizontal; 16:9 HFOV 106.26, UE nominal 90 at 4:3"),("coda.py /","coda.py / filigree.py /"),("('Symphony' if a","('Lily' if a['name'] in ('SM_Inlay','SM_Filigree','SM_Bowers') else 'Symphony' if a"))
patch('read.py',("data={'active'","data={'paths':{},'active'"),("m=x.static_mesh_component","m=x.static_mesh_component\n  data['paths'][x.get_actor_label()]=m.static_mesh.get_path_name()"))
patch('rebuild.ps1',('AstralModeB','AstralModeLily'))

