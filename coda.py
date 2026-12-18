frame(gate)
start('Treble')
# Two sculpted ribbons join around the traversable arch.
def jewel(control):
 pts=list(map(V,spline(control,7)));rows=[]
 for i,p in enumerate(pts):
  t=pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]
  v=X.cross(t).normalized();f=i/(len(pts)-1);w=.34+1.03*sqrt(sin(pi*f))
  rows.append([p+v*w*cos(a*pi/4)+X*(.45+w*.37)*sin(a*pi/4) for a in range(8)])
 skin('Glass',rows)
 for k in [0,1,3,4,5,7]:tube(G,[r[k] for r in rows],.105 if k%4==0 else .061,7)
 for i in range(0,len(rows)-4,4):
  a,b=rows[i],rows[i+4]
  for k in [1,5]:
   p=a[k];q=b[k+2];s=b[k];t=a[k+2];mid=(p+q+t+s)/4+X*(.36 if k==1 else -.36)
   mesh('Ice' if i%12 else 'Pearl',[p,q,s,t,mid],[(0,2,4),(2,1,4),(1,3,4),(3,0,4)])
   line(G,p,mid,.041);line(G,q,mid,.041)
   if i%8==0:star(mid-X*.07,.49,L,4,Y,Z)
jewel([(0,-3.3,.037),(0,-3.45,4),(0,-1.6,7.4),(0,2.9,8.2),(.1,5.65,6.6),(.28,6.24,4.16),(.31,5.32,1.71),(.15,3.36,.32)])
jewel([(0,-3.35,1),(.1,-7,5.5),(.1,-7.57,9),(.23,-5.8,11.9),(.63,1.73,17),(.37,3.24,21.5),(.27,1.2,25),(-.1,-1.66,23),(-.36,-2.32,19.5),(-1,1.08,11.7),(-1,3.12,8.33)])
for s in [-1,1]:
 pier(Y*3.38*s,4.1,.72)
 for j in range(4):
  o=Y*s*(6.1+j*.56)+Z*(4.9+j*2.4)-X*.52
  tube(G,[o-Y*s*(1+j*.67),o+Z*1.77,o+Y*s*1.31+Z*2.26],[.13,.083,.04])
  lily(o+Y*s*1.31+Z*2.26,1.12)
  lyre(o-X*.21,Y,Z,1.16,1.8,G,.063)
lancet(-X*.49,Y,3.27,3.7,2.66,G,.143)
lancet(-X*.48,Y,3.06,3.7,2.51,L,.043)
for i in range(9):
 a=i*pi/8;v=Y*cos(a)+Z*sin(a)
 lyre(Y*3.43*cos(a)+Z*(3.6+2.94*sin(a))-X*1.01,Y*sin(a)-Z*cos(a),v,.69,1.31,G,.057)
end()
def tree(o,h):
 tube('Wood',[o,o+Z*h*.37+X*.31,o+Z*h*.64-X*.14,o+Z*h],[.31,.19,.14,.044],8)
 for j in range(14):
  v=D(j*2.4)
  p=o+Z*h*U(.65,1.18)+v*U(1.27,h*.68)
  q=o+Z*h*.47
  tube('Wood',[q,q.lerp(p,.65)-Z*.34,p],[.129,.082,.024],5)
  for k in range(21):
   b=p+D(k*2.4)*U(.05,1.51)+Z*U(-.39,.47)
   if k%4==0:line('Wood',p,b,.021,4)
   bead(choice(['Petal','Pink','Orchid']),b,U(.13,.38),5,.71)
   if k%7==1:bead(L,b-Z*.35,.072,4)
frame((0,0,0));start('Grove')
for idx in (0,3,4,7,11,13):
 i,o,r=isles[idx]
 tree(V(sample(i,o))+Y*.34*r,4.27 if idx!=0 else 5.4)
for idx in [-1,0,9]:
 i,o,r=isles[idx] if idx>=0 else (0,0,13)
 p=V(sample(i,o))
 for j in range(54):
  a=U(.87,tau-.89)
  if idx<0 and sin(a)>.55:continue
  v=D(a);q=p+v*(r-U(.35,1.74));h=U(.26,.69)
  bead(choice(['Leaf','Fir','Jade']),q+Z*.17,U(.25,.57),6,.85)
  for b in range(3):lily(q+D(b*2.09)*.32+Z*h,U(.17,.37),choice(['Petal','Pink','Orchid','Bell']),False)
 for j in range(9):
  a=j*.64
  if idx<0 and sin(a)>.55:continue
  q=p+D(a)*(r-1.2)
  if idx!=9:lathe('Fir',q,[(0,.48),(.5,.56),(U(1.55,3.18),.033)],8)
end()
frame((0,0,0));start('Dust')
for i in range(3800):
 j=random.randrange(len(path));o=V(sample(j,U(-11,11)))+Z*U(-1,4)
 r=U(.009,.048)
 mesh('Dust',[o+X*r,o+Y*r,o+Z*r*1.84,o-X*r-Y*r-Z*r],[(0,1,2),(1,0,3),(2,1,3),(0,2,3)])
for i in range(1540):
 q=V((U(-235,281),U(-264,275),U(-184,190)))
 if q.length<82:continue
 star(q,U(.083,.69),'Star',4,Y,Z)
for i in range(16):
 o=V((U(145,385),U(-275,265),U(-22,121)))
 tube('Comet',[o,o+V((0,4,1.68)),o+V((0,32,13.44))],[.045,.17,.004],5)
for i in range(23):
 p=V((U(145,265),U(-185,154),U(-83,82)))
 pts=[p+V((U(-5,5),j*7,U(-6,6))) for j in range(6)]
 tube('Moon',pts,.045,4)
 for q in pts:bead('Star',q,.29,5)
for j in range(30):
 i=random.randrange(len(path));o=V(sample(i,choice([-1,1])*U(6,18)))+Z*U(2,11)
 bead('Note',o,.31,8,.76)
 tube('Note',[o+Y*.25,o+Y*.25+Z*1.85,o+Y*.82+Z*1.44,o+Y*1.02+Z],[.038,.061,.164,.022])
for i in range(24,len(path),21):
 q=V(path[i])+Z*.149
 for k in range(2):tor('Ripple',q,.26+.21*k,.012,26)
end()
