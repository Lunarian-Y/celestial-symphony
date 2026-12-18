from pathlib import Path
def edit(file,*pairs):
 p=Path(file)
 s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('extra.py',('720,','138,'),('4600,','265 if p[0]<100 else 710,'))
edit('level.py',("or os.getenv('REIMPORT')","or name in os.getenv('REIMPORT','').split(',')"),("asset='/Game/'+title","if name in os.getenv('REIMPORT','').split(','): title_dir=title+os.getenv('REVISION','Plus')\n else:title_dir=title\n asset='/Game/'+title_dir"),("if not E.does_asset_exist(asset) or name in os.getenv('REIMPORT','').split(','):","if not E.does_asset_exist(asset):"),("name+'.fbx')),'/Game/'+title,","name+'.fbx')),'/Game/'+title_dir,"),("'SM_Dust','SM_Flora'","'SM_Dust','SM_Staff','SM_Flora'"),('auto_exposure_bias=0.','auto_exposure_bias=-.26'))
edit('palace.py',("tube(m,rows[k]","tube(m+'Rim',rows[k]"),("box(m,o+Z*1.99","box(m+'Ink',o+Z*1.99"),("tube(m,[o+V((-.325","tube(m+'Ink',[o+V((-.325"),("line(m,o+V((-.31","line(m+'Rim',o+V((-.365"),(",-1.34))*s,o+V((-.22",",-1.34))*s,o+V((-.29"),(".017*s,4)",".028*s,5)"),("box(m,o+V((-.34","box(m+'Ink',o+V((-.34"),("line('Harp',o+Y*a","line('HarpRim',o+Y*a"),("line('Horn',o+Y*j","line('HornRim',o+Y*j"),
("frame(T(16),radians(yaw))",'''# Gallery along the full piano silhouette
for i in range(0,len(outline)-4,4):
 x,y=outline[i];xx,yy=outline[i+4]
 p=V((x,y,0));q=V((xx,yy,0))
 v=(q-p).normalized();r=(q-p).length/2
 h=min(8,roof(x,y)-1.7,roof(xx,yy)-1.7)
 pier(p,h,.58)
 lancet((p+q)*.5,v,r,h-2.3,2.35,G,.127)
 line(M,p+Z*h,q+Z*h,.188)
 line(G,p+Z*1.12,q+Z*1.12,.083)
 lamp((p+q)*.5,2.68)
 for j in [-1,1]:lyre((p+q)*.5+v*r*.5*j,v,Z,.44*r,1.08,G,.04)
frame(T(16),radians(yaw))'''))
edit('shade.py',("if k in ['Leaf'","if k.endswith(('Rim','Ink')):kind=k[:-3]\n if k in ['Leaf'"))
with open('palette.py','a') as f:f.write("""
for m in ['Fiddle','Bass','Harp','Horn']:
 pal[m+'Rim']=('ffda75',1,.24,1.27)
 pal[m+'Ink']=('250e16',0,.22,.075)
""")
edit('play.py',("'-NoHighDPI',",""),("sleep(5)","sleep(float(os.getenv('WARM','5')))"))
edit('detail.py',('Y*2.4*t-X*2.1*t','Y*1.1*t-X*3.46*t'),('(-r*.39,1,0)','(-r*.39,0,0)'),('if idx%4==2:line(G,(-r*.63,0,r*1.42),(-r*.63,r*.68,r*1.42),.14);line(G,(-r*.63,r*.68,r*1.42),(-r*.63,r*.68,0),.08)','if idx%4==2:line(G,(-r*.39,0,r*1.42),(-r*.39,r*.68,r*1.42),.14);line(G,(-r*.39,r*.68,r*1.42),(-r*.39,r*.68,0),.08)'))
edit('coda.py',("flagdummy" if False else 'if idx!=9:lathe','if idx!=9:lathe'))
edit('model.py',('if os.getenv(\'PART\')','if os.getenv(\'PART\')'))
