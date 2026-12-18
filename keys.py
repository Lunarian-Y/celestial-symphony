import unreal as u
from pathlib import Path
b=u.BlueprintEditorLibrary
f=open(Path(__file__).parent/'tmp/pins','w')
for cls,refs in [(u.DefaultPawn,['self.GetMovementComponent','self.MovementComponent','cast FloatingPawnMovement','set FloatingPawnMovement.MaxSpeed','set FloatingPawnMovement.Acceleration','MovementComponent.StopMovementImmediately','PlayerController.GetHUD','HUD.ShowHUD','set HUD.bShowHUD','KismetMathLibrary.Multiply_DoubleDouble','KismetMathLibrary.FClamp','KismetMathLibrary.Add_DoubleDouble']), (u.HUD,['self.DrawTextureSimple','self.DrawTexture','self.DrawText','self.DrawRect'])]:
 bp=b.create_blueprint_asset_with_parent('/Game/Test'+cls.__name__,cls)
 eg=b.find_event_graph(bp)
 for ref in refs:
  n=b.create_node_from_reference(eg,ref,u.Vector2D(0,0))
  print(ref,[str(k.get_pin_name()) for k in b.list_input_pins(n)] if n else None,[str(k.get_pin_name()) for k in b.list_output_pins(n)] if n else None,file=f,flush=True)
print(dir(u.CustomInput),file=f)

