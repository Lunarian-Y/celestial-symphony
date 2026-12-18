from pathlib import Path
import sys,os,json,unreal as u
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parents[1]/'.agents/skills/live-scene-ue5/scripts'))
from ue5_build_explorer_bp import BP_LIB as b,connect,pin_by_name as pin,wire_teleport_chain
from ue5_import_and_materials import import_file
E=u.EditorAssetLibrary
cfg=json.loads((root/'ASSET_MANIFEST.json').read_text())
tag=os.getenv('VERSION','A')
def make(name,parent):
 path='/Game/Flight/'+name+tag
 assert not E.does_asset_exist(path)
 bp=b.create_blueprint_asset_with_parent(path,parent)
 return bp,b.find_event_graph(bp)
def node(ref,x,y):
 a=b.create_node_from_reference(eg,ref,u.Vector2D(x,y))
 assert a,ref
 return a
def inp(n,k):return pin(n,[k])
def out(n,k='ReturnValue'):return pin(n,[k],True)
def val(n,k,v):assert inp(n,k).set_pin_value(str(v)),k
def call(p,n,target=None):
 connect(p,b.find_execute_pin(n))
 if target:connect(target,inp(n,'self'))
 return b.find_then_pin(n)
def key(k,y):return b.create_entry_point(eg,'entry Key|'+k,u.Vector2D(0,y))
def save(bp,**kw):
 b.compile_blueprint(bp)
 c=u.get_default_object(bp.generated_class())
 for k,v in kw.items():c.set_editor_property(k,v)
 b.compile_blueprint(bp)
 assert E.save_loaded_asset(bp,False)
 return bp.generated_class()
tex=E.load_asset('/Game/Flight/Guide')
tex.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_EDITOR_ICON)
E.save_loaded_asset(tex,False)
hud,eg=make('Guide',u.HUD)
p=b.add_event_override(hud,'ReceiveDrawHUD',u.IntPoint(0,0))
n=node('self.DrawTextureSimple',400,0)
call(b.find_then_pin(p),n)
val(n,'Texture',tex.get_path_name());val(n,'ScreenX',18);val(n,'ScreenY',18)
hc=save(hud)
pawn,eg=make('Fly',u.DefaultPawn)
def speed(p,y,v):
 m=out(node('self.GetMovementComponent',220,y+110))
 c=node('cast FloatingPawnMovement',430,y)
 connect(m,inp(c,'Object'));p=call(p,c)
 obj=b.list_output_pins(c)[-1]
 for i,(k,w) in enumerate([('MaxSpeed',v),('Acceleration',11000),('Deceleration',15000)]):
  n=node('set FloatingPawnMovement.'+k,820+350*i,y)
  p=call(p,n,obj)
  val(n,k,w)
 return p
for i,cam in enumerate([cfg['presets'][0],dict(cfg['presets'][0],key='Home')]+cfg['presets']):
 y=i*620
 if not i:
  p=b.find_then_pin(b.add_event_override(pawn,'ReceiveBeginPlay',u.IntPoint(0,0)))
  n=node('SceneComponent.SetVisibility',340,0);val(n,'bNewVisibility','false')
  p=call(p,n,out(node('self.MeshComponent',120,120),'MeshComponent'))
 else:p=out(key(cam['key'],y),'Pressed')
 p=wire_teleport_chain(eg,p,cam['location'],cam['rotation'],750,y,str(i))
 p=call(p,node('MovementComponent.StopMovementImmediately',1650,y),out(node('self.GetMovementComponent',1650,y+140)))
 if i<3:speed(p,y+350,950)
for k,v in [('LeftShift',2950),('LeftControl',180),('MouseScrollUp',1750),('MouseScrollDown',420)]:
 y+=740;e=key(k,y);speed(out(e,'Pressed'),y,v)
 if k.startswith('Left'):speed(out(e,'Released'),y+325,950)
y+=850
pc=out(node('GameplayStatics.GetPlayerController',210,y+400))
h=node('PlayerController.GetHUD',510,y+420);connect(pc,inp(h,'self'))
ff=node('/Engine/EditorBlueprintResources/StandardMacros.FlipFlop',310,y)
connect(out(key('H',y),'Pressed'),b.list_input_pins(ff)[0])
for i,k in enumerate('AB'):
 n=node('set HUD.bShowHUD',870,y+185*i)
 call(out(ff,k),n,out(h));val(n,'bShowHUD',['false','true'][i])
n=node('KismetSystemLibrary.QuitGame',500,y+710)
call(out(key('Escape',y+710),'Pressed'),n);connect(pc,inp(n,'SpecificPlayer'))
if tag in ('Pilot','Dress','ConcertTour'):exec((root/'pilot.py').read_text())
fc=save(pawn,add_default_movement_bindings=True)
gm,eg=make('AstralMode',u.GameModeBase)
gc=save(gm,default_pawn_class=fc,hud_class=hc)
(root/'tmp/mode').write_text(gc.get_path_name())
u.log('ASTRAL_OK '+gc.get_path_name())
