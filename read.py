import unreal as u, json, os
from pathlib import Path
R=Path(__file__).parent
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
if not L.load_level('/Game/Maps/L_Astral'):raise RuntimeError('Cannot reopen L_Astral')
a=u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()
def get(o,k):return o.get_editor_property(k)
c=get(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world().get_world_settings(),'default_game_mode')
data={'paths':{},'active':[c.get_path_name()]+[get(u.get_default_object(c),k).get_path_name() for k in ['hud_class','default_pawn_class']]}
for x in a:
 if isinstance(x,u.WorldSettings):
  c=get(x,'default_game_mode')
  data['mode']=[c.get_path_name()]+[get(u.get_default_object(c),k).get_path_name() for k in ['hud_class','default_pawn_class']]
 if isinstance(x,u.StaticMeshActor):
  m=x.static_mesh_component
  data['paths'][x.get_actor_label()]=m.static_mesh.get_path_name()
  data[x.get_actor_label()]=[str(x.get_actor_location()),str(x.get_actor_rotation()),str(m.get_collision_profile_name()),[v.get_name() for v in m.get_materials()]]
 if isinstance(x,u.PlayerStart):data['player']=str(x.get_actor_location())
(R/os.getenv('ASTRAL_READOUT','Review/readback.json')).write_text(json.dumps(data,indent=2))
u.log('ASTRAL_READ_OK '+str(len(data)))
