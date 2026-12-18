import unreal as u,os,sys,json
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path[:0]=[str(R),str(R.parents[1]/'.agents/skills/live-scene-ue5/scripts')]
from ue5_import_and_materials import import_file
from layout import *
E=u.EditorAssetLibrary
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
S=u.get_editor_subsystem(u.EditorActorSubsystem)
def setp(o,**args):
 for k,v in args.items():o.set_editor_property(k,v)
 return o
def spawn(c,p=(0,0,0),pitch=0,yaw=0):
 return S.spawn_actor_from_class(c,u.Vector(*(v*100 for v in p)),u.Rotator(0,pitch,yaw))
mp='/Game/Maps/L_Astral'
mode=(R/'tmp/mode').read_text()
title=os.getenv('PASS','Draft')
L.new_level(mp) if not E.does_asset_exist(mp) else L.load_level(mp)
for a in S.get_all_level_actors():
 if isinstance(a,(u.StaticMeshActor,u.Light,u.PostProcessVolume,u.PlayerStart,u.SkyLight)):S.destroy_actor(a)
world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
setp(world.get_world_settings(),default_game_mode=u.load_class(None,mode))
spawn(u.PlayerStart,cams[0][0])
def light(p,pitch,yaw,intensity,rgb,rad=0):
 a=spawn(u.PointLight if rad else u.DirectionalLight,p,pitch,yaw)
 c=a.light_component;c.set_mobility(u.ComponentMobility.MOVABLE)
 c.set_light_color(u.LinearColor(*rgb,1));c.set_intensity(intensity)
 if rad:setp(c,attenuation_radius=rad*100,cast_shadows=False,source_radius=30)
 elif intensity<2:setp(c,cast_shadows=False)
light((0,0,65),-46,36,2.93,(1,.81,.65))
light((0,0,60),-17,-142,1.13,(.44,.38,1))
pp=spawn(u.PostProcessVolume);setp(pp,unbound=True)
ps=pp.get_editor_property('settings')
for k,v in dict(auto_exposure_min_brightness=0.,auto_exposure_max_brightness=0.,auto_exposure_bias=-.26,bloom_intensity=.29,motion_blur_amount=0.,vignette_intensity=.15).items():
 setp(ps,**{'override_'+k:True,k:v})
setp(pp,settings=ps)
materials={}
if title!='Draft':exec((R/'shade.py').read_text(encoding='utf8'))
log=open(R/('tmp/'+title+'Import.txt'),'w')
for row in json.loads((R/f'Art/{title}.json').read_text()):
 name=row['name']
 if name in ('SM_Inlay','SM_Filigree','SM_Bowers'):title_dir='Cantabile'
 elif title=='Symphony' and not name.startswith(('SM_Flora','SM_Cosmos')):title_dir='SymphonyGold'
 else:title_dir=title
 asset='/Game/'+title_dir+'/'+name
 if not E.does_asset_exist(asset):
  paths=import_file(str(R/'Art'/(name+'.fbx')),'/Game/'+title_dir,True,False,False)
  print(paths,file=log)
  asset=paths[0]
 sm=E.load_asset(asset)
 slots=[str(k.material_slot_name) for k in sm.get_editor_property('static_materials')]
 print(name,sm.get_bounding_box(),slots,file=log,flush=True)
 if name=='SM_Proof':continue
 a=spawn(u.StaticMeshActor);a.set_actor_label(name)
 c=a.static_mesh_component;c.set_static_mesh(sm)
 c.set_collision_profile_name('NoCollision')
 if name.startswith(('SM_Cosmos','SM_Dust','SM_Staff','SM_Flora','SM_Grove','SM_Bowers','SM_Filigree','SM_Inlay')):setp(c,cast_shadow=False,affect_distance_field_lighting=False)
 for j,k in enumerate(slots):
  if materials:c.set_material(j,materials[k])
exec((R/'extra.py').read_text(encoding='utf8')) if title!='Draft' else None
E.save_directory('/Game',True,True)
assert L.save_current_level()
u.log('ASTRAL_OK '+str(world.get_world_settings().get_editor_property('default_game_mode')))
