import unreal as u,sys,json
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parents[1]/'.agents/skills/live-scene-ue5/scripts'))
from ue5_import_and_materials import import_file
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
E=u.EditorAssetLibrary
assert L.load_level('/Game/Maps/L_Astral')
actors=u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()
tracks=[a for a in actors if a.get_actor_label()=='SM_Staff']
assert len(tracks)==1
c=tracks[0].static_mesh_component
mats=c.get_materials()
p='/Game/SymphonyGold/SM_Staff'
if not E.does_asset_exist(p):p=import_file(str(R/'Art/SM_Staff.fbx'),'/Game/SymphonyGold',True,False,False)[0]
mesh=E.load_asset(p)
assert [str(v.material_slot_name) for v in mesh.get_editor_property('static_materials')]==[m.get_name()[3:] for m in mats]
c.set_static_mesh(mesh)
for i,m in enumerate(mats):c.set_material(i,m)
c.set_collision_profile_name('NoCollision')
exec((R/'releaseMode.py').read_text().replace("assert L.load_level('/Game/Maps/L_Astral')",""))

