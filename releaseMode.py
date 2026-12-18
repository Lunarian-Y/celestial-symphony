import unreal as u
from pathlib import Path
R=Path(__file__).parent
L=u.get_editor_subsystem(u.LevelEditorSubsystem)
assert L.load_level('/Game/Maps/L_Astral')
ws=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world().get_world_settings()
mode=(R/'tmp/mode').read_text().strip()
assert mode in (R/'Source/Unreal/Config/DefaultEngine.ini').read_text()
c=u.load_class(None,mode)
assert c
ws.set_editor_property('default_game_mode',c)
assert L.save_current_level()
u.log('ASTRAL_MODE_OK '+mode)
