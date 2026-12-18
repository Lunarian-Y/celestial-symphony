from pathlib import Path
p=Path('detail.py')
s=p.read_text().replace('(-18,-6),(0,0)','(-17.96,-6),(-.049,0)').replace('z+.012','z+.004').replace('-.09','-.09')
# Full island 10 is seen along Y. Place the silk across that line of sight.
s=s.replace("flag(V((-r*.39,0,0)),r*1.51)","""if idx==9:
   pole=V((-r*.3,-1.36,0))
   lathe('Glass',pole,[(0,.78),(.75,.84),(5.71,.48),(7,.02)],6)
   for j in range(6):
    a=j*pi/3;line(G,pole+D(a)*.82+Z*.62,pole+D(a)*.46+Z*5.8,.034)
   tube(L,[pole+Z*(.1+j*.068)+D(.154*j)*(.98-j*.004) for j in range(104)],.027)
   flag(pole,7.3)
   for a in [0,2,4]:lily(pole+D(a)*1.13,.87)
  else:flag(V((-r*.39,0,0)),r*1.51)""")
s=s.replace('Y*1.1*t-X*3.46*t','Y*1.1*t-X*3.46*t')
p.write_text(s)
p=Path('model.py')
s=p.read_text().replace('  rows[-1]=rows[0]\n  skin(m,rows,False)','''  l=len(rows)-1
  mesh(m,[p for row in rows[:-1] for p in row],[(i*n+j,i*n+(j+1)%n,((i+1)%l)*n+(j+1)%n,((i+1)%l)*n+j) for i in range(l) for j in range(n)])''')
p.write_text(s)
p=Path('coda.py')
s=p.read_text().replace('r,.012,26)','r,.012,26)').replace("tor('Light',q","tor('Ripple',q")
p.write_text(s)
p=Path('palette.py')
p.write_text(p.read_text()+"\npal['Ripple']=('ffe6a1',0,.32,3)\n")
p=Path('shade.py')
s=p.read_text().replace("if kind in motion:","""if kind=='Ripple':
   # Scale the ring around the track centre encoded by nearest knot.
   cs=[path[i] for i in range(24,len(path),21)]
   body='float2 q=float2(0,0); float best=9999999; float seed=0;'
   for j,(x,y,z) in enumerate(cs):
    body+=f'{{float2 r=p.xy-float2({x*100:.4f},{y*100:.4f}); if(dot(r,r)<best){{best=dot(r,r);q=r;seed={j};}}}}'
   link(shader(body+'return float3(q*(.29+.46*sin(t*2+seed)),0);',610,p=pos,t=time),'WORLD_POSITION_OFFSET')
  if kind in motion:""").replace("'Comet','Veil'","'Comet','Veil','Ripple'")
p.write_text(s)

