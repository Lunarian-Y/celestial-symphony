# Hall. All dimensions expressed in the entrance frame.
def casing(m,outline,f,h,trim=True):
 rows=[[V((x,y,f(x,y)+z)) for x,y in outline] for z in [-h,0]]
 skin(m,rows)
 if trim:
  for row in rows:tube(G,row+[row[0]],.163,9)
def pier(o,h,r=1):
 def piece(m,pts):lathe(m,o,[(a*h,b*r) for a,b in pts],12)
 piece(N,[(.006,1.22),(.12,1),(.19,.67),(.74,.49),(.89,.75),(1,1.48)])
 for a,s in [(0,1.45),(.11,1.12),(.19,.8),(.78,.66),(.85,.93),(.945,1.4)]:
  piece(G,[(a,s),(a+.014,s*1.1),(a+.035,s*.93)])
 for i in range(6):
  v=D(i*pi/3)
  tube(G,[o+v*r*b+Z*(a*h) for a,b in [(.12,1),(.19,.66),(.75,.49),(.89,.82),(.96,1.38)]],r*.076)
  leaf(o+v*r*.6+Z*h*.77,Z*h*.19+v*r*1.16,v.cross(Z),r*.29,G)
def lancet(o,v,r,h,rise,m=G,th=.1):
 pts=[o+v*(cos(a)*r)+Z*(h+rise*(1-abs(cos(a))**1.42)**.6) for a in [i*pi/34 for i in range(35)]]
 tube(m,pts,th,8)
 return pts
def rosette(o,x,y,r):
 for i in range(12):
  a=i*pi/6;v=x*cos(a)+y*sin(a);q=y*cos(a)-x*sin(a)
  tube(G,[o+v*r*(.17+.37*(1-cos(t)))+q*r*.123*sin(t) for t in [j*pi/10 for j in range(21)]],r*.011,5)
 star(o,r*.69,L,8,x,y)
def portal():
 for s in [-1,1]:
  o=Y*7.8*s
  pier(o,9,1)
  pier(o+Y*1.65*s+X*.75,10,.76)
  for j in range(3):
   p=o-X*1.16+Y*s*j*.85+Z*7.5
   tube(G,[p,p+Z*(2+j)+Y*s,p+Z*(3+j)+Y*s*(1+j*.55)], [.17,.13,.05])
   lily(p+Z*(3+j)+Y*s*(1+j*.55),1.09)
 for depth in [-.8,.65]:
  o=X*depth
  for r,h,rs,m,t in [(7.55,8,6,G,.29),(7.2,8,5.7,L,.069),(9.37,8.8,7.3,G,.24),(8.95,8.6,7.1,M,.14)]:
   lancet(o,Y,r,h,rs,m,t)
  band=[]
  for i in range(49):
   a=i*pi/48
   v=Y*cos(a)+Z*sin(a)
   b=o+Y*8.39*cos(a)+Z*(8.34+6.7*(1-abs(cos(a))**1.42)**.6)
   band.append([b+v*w+X*d for w,d in [(-.84,-.14),(.84,-.14),(.84,.14),(-.84,.14)]])
   if i%3==1:lyre(b-X*.22-v*.73,Y*sin(a)-Z*cos(a),v,.69,1.5,G,.055)
  skin('Glass',band)
  for k in [0,1]:tube(G,[r[k] for r in band],.124)
 for s in [-1,1]:
  for i in range(3):
   o=V((-1,s*(3+i*1.8),14.2-i*.93))
   leaf(o,Y*s*3.8+Z*3.4,Y+X*.65,.66,G)
 lily(V((-1.2,0,15)),2.31)
 rosette(V((-1.38,0,14.4)),Y,Z,1.48)
 bead(H,(-1,0,13.7),.41,10,1.6)
start('Piano')
outline=spline([(0,-35),(12,-35),(33,-34),(47,-29),(54,-18),(53,-7),(44,1),(28,8),(23,21),(16,29),(6,32),(0,30)],8)
casing(N,outline,lambda x,y:0,4)
for h in [-.38,-3.52,-3.78]:tube(M,[(x,y,h) for x,y in outline]+[(0,-35,h)],.089)
for i in range(-16,15):
 lyre(V((-.08,i*2, -3.53)),Y,Z,.965,2.98,G,.072)
 if abs(i)>4:star(V((-.15,i*2,-1.45)),.55,L,4,Y,Z)
for i in range(0,len(outline)-4,3):
 x,y=outline[i];x1,y1=outline[i+3]
 v=V((x1-x,y1-y,0)).normalized();q=v.cross(Z)
 lyre(V(((x+x1)/2,(y+y1)/2,-3.48))+q*.32,v,Z,1.43,2.88,G,.067)
for x,y in [(5,-28),(6,24),(43,-16),(22,3)]:
 pier(V((x,y,-20)),16,2.2)
 lathe(G,(x,y,-20),[(-3,.07),(-.8,1.48),(0,2.71)])
 bead('Ice',(x,y,-23),.55,8,2.1)
def roof(x,y):return 21-.361*y-.023*x
casing(N,outline,roof,1.11)
for x,y in [(2,-30),(33,-29),(12,27)]:
 v=V((x,y,0));q=v+Z*(roof(x,y)-.43)+Y*3
 tube(G,[v,q],.34,10)
 tube(M,[v+X*.74,q+X*.74],.21,9)
 for i in range(10):line(G,v.lerp(q,i/10),v.lerp(q,(i+1)/10)+X*.74,.097)
for s in [-1,1]:
 center=V((17,-1,roof(17,-1)+(.07 if s==1 else -1.22)))
 ax=X-Z*.023;ay=Y-Z*.361
 for r in [3.4,6.6,7.2,10,13,13.52,16.2]:
  tube(G,[center+(ax*cos(i*tau/128)+ay*sin(i*tau/128))*r for i in range(129)],.071)
 star(center,6.4,L,12,ax,ay)
 for i in range(24):
  a=i*tau/24;v=ax*cos(a)+ay*sin(a);q=ay*cos(a)-ax*sin(a)
  rosette(center+v*8.61,v,q,1.04)
  lyre(center+v*10.2,q,v,1.52,2.8,G,.058)
  star(center+v*14.67,.89,G,4,v,q)
  line(M,center+v*3.4,center+v*6.6,.046)
for y in range(-30,30,5):
 o=V((-.11,y,roof(0,y)-.5))
 star(o,.432,L,4,Y-Z*.361,Z)
end()
start('Atrium')
portal()
for s in [-1,1]:
 for j in range(4):
  o=V((1,s*(10+j*5),0))
  pier(o,9,.68)
  lancet(o+Y*s*2.5,Y,2.5,7.8,2.4,G,.17)
  lamp(o-X*1.15,3.86)
# Gallery along the full piano silhouette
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
frame(T(16),radians(yaw))
medallion(15,.019)
for r in [2.6,5.6,11.8,14.1]:tor(L,Z*.086,r,.039,96)
for i in range(-10,11):
 a=i*.252;v=D(a);q=D(a+pi/2);p=v*15.3
 pier(p,8,.51);lamp(p-v*.92,2.83)
 if i==10:continue
 b=D(a+.252)*15.3
 for h in [1.2,7.9,8.23]:line(G,p+Z*h,b+Z*h,.089)
 lancet((p+b)/2,(b-p).normalized(),(b-p).length/2,5.82,1.96,G,.107)
 pts=[p.lerp(b,t/12)+Z*(10-1.22*sin(pi*t/12)) for t in range(13)]
 tube(G,pts,.029,4)
 for k in range(1,12,2):bead(H,pts[k],.079)
for i in range(9):
 a=i*pi/4.5
 pts=[D(a)*13*j/24+Z*(16.7-4.3*sin(pi*j/32)) for j in range(25)]
 tube(G,pts,.025,4)
 for p in pts[::2]:bead(H,p,.085,5)
end()
frame(T(0),radians(yaw))
start('Quartet')
for y,m,s in [(-9,'Fiddle',.79),(-3,'Bass',1.37)]:
 o=V((15,y,5.75))
 profile=spline([(-.1,1.2),(-.68,1.01),(-.73,.59),(-.48,.18),(-.62,-.31),(-.94,-.73),(-.88,-1.4),(0,-1.72),(.88,-1.4),(.94,-.73),(.62,-.31),(.48,.18),(.73,.59),(.68,1.01),(.1,1.2)],4)
 rows=[[o+V((z,a*t,b*t))*s for a,b in profile] for z,t in [(-.29,.85),(-.21,1),(.21,1),(.29,.85)]]
 skin(m,rows)
 for k in [1,2]:tube(m+'Rim',rows[k]+[rows[k][0]],.045)
 box(m+'Ink',o+Z*1.99*s,.21*s,.32*s,2.1*s)
 bead(m,o+Z*3.17*s,.275*s,11)
 for i in [-1,1]:
  for z in [2.61,2.94]:line(m,o+Z*z*s,o+Z*z*s+i*Y*.37*s,.071*s)
  tube(m+'Ink',[o+V((-.325,i*(.48+.11*sin(j*.55)),j*.091-.8))*s for j in range(13)],.044*s)
 for j in range(4):line(m+'Rim',o+V((-.365,.07*j-.105,-1.34))*s,o+V((-.29,.07*j-.105,2.8))*s,.028*s,5)
 box(m+'Ink',o+V((-.34,0,-.64))*s,.16,.72,.11)
o=V((15,8,4))
tube('Harp',[o+V((0,a,b)) for a,b in spline([(-1,0),(-1.54,4.7),(-1.28,5.6),(.16,5.41),(1.68,5.02),(2.1,5.39),(1.55,3.41),(-1,0)],6)],.195,10)
for i in range(17):
 a=-1.09+.17*i
 line('HarpRim',o+Y*a+Z*(a+1.22)*1.25,o+Y*a+Z*(5.31-.22*a),.024)
o=V((15,3,6))
for r in [1.2,.98,.8,.56]:tube('Horn',[o+r*(Y*cos(i*pi/24)+Z*sin(i*pi/24)) for i in range(49)],.091)
tube('Horn',[o+V((0,1,-.6)),o+V((0,1.5,.21)),o+V((0,2.48,1.04)),o+V((0,2.98,1.28))],[.113,.16,.38,.87],20)
for j in [-1,0,1]:line('HornRim',o+Y*j*.26-Z*.54,o+Y*j*.26+Z*.79,.079)
end()
exec((R/'coda.py').read_text(encoding='utf8'))
