from palette import *
mel=u.MaterialEditingLibrary
tools=u.AssetToolsHelpers.get_asset_tools()
variant=os.getenv('VARIANT','C')
folder='/Game/Finish/'+os.getenv('FINISH','Opus')+variant
def expr(cls,x,y,**kw):
 return setp(mel.create_material_expression(mat,getattr(u,'MaterialExpression'+cls),x,y),**kw)
def link(n,prop):assert mel.connect_material_property(n,'',getattr(u.MaterialProperty,'MP_'+prop))
def shader(code,y,channels=3,**inputs):
 pins=[setp(u.CustomInput(),input_name=k) for k in inputs]
 n=expr('Custom',-450,y,code=code,inputs=pins,output_type=getattr(u.CustomMaterialOutputType,'CMOT_FLOAT'+str(channels)))
 for k,a in inputs.items():assert mel.connect_material_expressions(a,'RGB' if isinstance(a,u.MaterialExpressionTextureSample) else '',n,k),k
 return n
def asset(n,cls,f):
 return tools.create_asset(n,folder,cls,f())
masters={}
def master(kind):
 global mat
 name='M_'+kind
 if E.does_asset_exist(folder+'/'+name):return E.load_asset(folder+'/'+name)
 mat=asset(name,u.Material,u.MaterialFactoryNew)
 setp(mat,two_sided=True)
 sky=kind=='Sky'
 trans=kind in ('Glass','Veil','Clear')
 if trans:setp(mat,blend_mode=u.BlendMode.BLEND_TRANSLUCENT)
 if sky or trans:setp(mat,shading_model=u.MaterialShadingModel.MSM_UNLIT)
 time=expr('Time',-1400,500)
 pos=expr('WorldPosition',-1400,300)
 if sky:
  uv=shader('return float2(.5+atan2(-v.y,-v.x)*.15915494,.5+asin(clamp(v.z,-1.,1.))*.31830989)+float2(.00025*sin(t*.12),0);',-250,2,v=expr('CameraVectorWS',-1300,-400),t=time)
  tex=E.load_asset('/Game/Stars/Night') if E.does_asset_exist('/Game/Stars/Night') else E.load_asset(import_file(str(R/'Art/Night.png'),'/Game/Stars')[0])
  sample1=expr('TextureSample',-150,-250,texture=tex)
  assert mel.connect_material_expressions(uv,'',sample1,'UVs')
  # Second cloud field has a finite world-space radius. The stars stay at infinity.
  ray=expr('CameraVectorWS',-1650,800)
  eye=expr('CameraPositionWS',-1650,1000)
  cloud_uv=shader('float3 d=normalize(v-eye/47000.);return float2(.13+atan2(-d.y,-d.x)*.15915494,.48+asin(clamp(d.z,-1.,1.))*.29+.002*sin(.09*t));',450,2,v=ray,eye=eye,t=time)
  cloud=expr('TextureSample',-140,540,texture=tex)
  assert mel.connect_material_expressions(cloud_uv,'',cloud,'UVs')
  link(shader('float3 mist=min(fog,float3(.28,.16,.39))*.28;return float3(.013,.019,.054)+mist+col*(1.16+0.055*sin(t*.32+col.x*8));',100,col=sample1,fog=cloud,t=time),'EMISSIVE_COLOR')
 else:
  tint=expr('VectorParameter',-1350,-320,parameter_name='Tint',default_value=u.LinearColor(1,1,1,1))
  def scalar(k,v,y):return expr('ScalarParameter',-1000,y,parameter_name=k,default_value=float(v))
  energy=scalar('Radiance',.5,0)
  inputs=dict(p=pos,t=time,c=tint,e=energy)
  code='float3 w=p*.01;float s=sin(w.x*3+w.z*4+2.*sin(w.y*3.2+w.z))+cos(w.y*6+w.x*.77+sin(w.z*4.));'
  out='c*e*(1.+s*.065)'
  if kind in ('Track','Clear','Veil'):
   out='c*e*(.79+.18*s+.46*pow(abs(sin(dot(w,float3(.61,.5,.46))-t*1.24+.26*s)),10.))'
  if kind in ('Glass','Jewel','Metal','Nacre'):
   inputs['facing']=expr('Fresnel',-1000,780,exponent=2.6)
   out='c*e*(.72+.12*s+facing*1.65)+facing*float3(.12,.07,.13)' if kind=='Metal' else 'c*e*(.91+.1*s+facing*.58)+(.04+facing*.21)*(.5+.5*sin(float3(0,2,4)+s*2+w.z*2+t*.1))'
  if kind=='Nacre':
   code+='float g=sin(7.3*w.y+4.*sin(1.3*w.x+w.y)+sin(w.z*7.5+w.y*9.));'
   out='c*e*(.8+.17*s+facing*.53)+(.05+facing*.095)*(.5+.5*sin(float3(0,2,4)+s*2+2.2*g))'
  if kind in ('Bass','Fiddle'):
   code+='float u=sin(125.*dot(w.xy,float2(-.53,.848))+2.1*sin(w.z*3.1+w.y*4.));'
   out='c*e*(.82+.22*s+.2*u)'
  if kind in ('Dust','Star','Lantern','Comet'):out='c*e*(.72+.28*sin(t*1.84+w.x*3.+w.y*5.))'
  link(shader(code+'return '+out+';',100,**inputs),'EMISSIVE_COLOR')
  if trans:link(scalar('Alpha',dict(Glass=.65,Veil=.26,Clear=.58)[kind],1000),'OPACITY')
  else:
   link(tint,'BASE_COLOR');link(scalar('Metal',0,-560),'METALLIC')
   link(shader(code+'return saturate(r+s*.037);',-280,1,p=pos,r=scalar('Polish',.3,-760)),'ROUGHNESS')
  motion={'Flora':'float3(1.3*sin(t*1.5+p.y*.022+p.z*.01),.7*cos(t*1.4+p.x*.011),.4*sin(t+p.y*.025))',
  'Dust':'float3(14*sin(t*.63+p.y*.004),10*cos(t*.42+p.x*.007),24*sin(t*.49+p.x*.002))',
  'Comet':'float3(-800,850,-280)*frac(t*.12+floor(p.y/10000)*.19)',
  'Note':'float3(0,0,18*sin(t*.72+floor(p.x*.001)))'}
  if kind in ('Fiddle','Bass','Harp','Horn'):
   m=['Fiddle','Bass','Harp','Horn'].index(kind)
   cx,cy,cz=T(15,[-9,-3,8,3][m],6)
   motion[kind]=f'float3(-(p.y-{cy*100}),(p.x-{cx*100}),0)*.078*sin(t*.43+{m})+float3(0,0,18*sin(t*{.73+m*.062}+{m}))'
  if kind=='Ripple':
   # Scale the ring around the track centre encoded by nearest knot.
   cs=[path[i] for i in range(24,len(path),21)]
   body='float2 q=float2(0,0); float best=9999999; float seed=0;'
   for j,(x,y,z) in enumerate(cs):
    body+=f'{{float2 r=p.xy-float2({x*100:.4f},{y*100:.4f}); if(dot(r,r)<best){{best=dot(r,r);q=r;seed={j};}}}}'
   link(shader(body+'return float3(q*(.29+.46*sin(t*2+seed)),0);',610,p=pos,t=time),'WORLD_POSITION_OFFSET')
  if kind in motion:link(shader('return '+motion[kind]+';',670,p=pos,t=time),'WORLD_POSITION_OFFSET')
 mel.layout_material_expressions(mat);mel.recompile_material(mat);E.save_loaded_asset(mat,False)
 return mat
def material(k):
 kinds={'Gold':'Metal','Satin':'Metal','Pearl':'Nacre','Ice':'Jewel','Light':'Lantern','Lumen':'Lantern'}
 kind=kinds.get(k,k if k in ['Glass','Dust','Star','Sky','Fiddle','Bass','Harp','Horn','Note','Comet','Veil','Ripple'] else 'Body')
 if k.endswith(('Rim','Ink')):kind=k[:-3]
 if k in ['Leaf','Jade','Petal','Pink','Orchid','Bell','Fir']:kind='Flora'
 if k in ('Ray','Moon'):kind='Clear' if variant=='B' else 'Track'
 if k=='Veil' and variant!='C':kind='Track' if variant=='A' else 'Clear'
 name='MI_'+k
 if E.does_asset_exist(folder+'/'+name):return E.load_asset(folder+'/'+name)
 if kind not in masters:masters[kind]=master(kind)
 a=asset(name,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew)
 mel.set_material_instance_parent(a,masters[kind])
 if k!='Sky':
  mel.set_material_instance_vector_parameter_value(a,'Tint',u.LinearColor(*rgb(k),1))
  for par,v in zip(['Metal','Polish','Radiance'],pal[k][1:]):mel.set_material_instance_scalar_parameter_value(a,par,v)
 mel.update_material_instance(a);E.save_loaded_asset(a,False)
 return a
for k in pal:materials[k]=material(k)
