import unreal as u
from pathlib import Path
p=Path(__file__).parent/'tmp/api'
b=u.BlueprintEditorLibrary
p.write_text(str(dir(b))+'\n'+str(b.create_node_from_reference.__doc__)+'\n'+str(dir(u.FloatingPawnMovement))+'\n'+str(dir(u.HUD))+'\n'+str(dir(u.Pawn))+'\n'+str(dir(u.MaterialExpressionCustom)))

