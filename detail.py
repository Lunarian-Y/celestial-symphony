title=os.environ['PASS']
full=title=='Symphony'
G='Gold';L='Light';N='Blue';P='Pearl';H='Lumen';M='Satin'
def line(m,a,b,r=.04,n=6):tube(m,[a,b],r,n)
def tor(m,p,s,r,n=48):tube(m,circle(p,s,n),r)
def arc(m,p,r,a,b,w):
 tube(m,[V(p)+D(a+(b-a)*j/22)*r for j in range(23)],w)
def lyre(o,x,z,w,h,mat=G,th=.034):
 for sign in [1,-1]:
  pts=spline([(0,0),(.15,.22),(.91,.59),(.94,.83),(.64,.94),(.42,.71),(.59,.56),(.74,.68)],3)
  tube(mat,[o+x*(sign*w*a)+z*(h*b) for a,b in pts],th*(1+.08*sign),5)
  bead(mat,o+x*(sign*w*.74)+z*h*.68,th*2,5)
def star(o,r,m=L,n=8,ax=X,ay=Y):
 for i in range(n):
  a=i*tau/n;v=ax*cos(a)+ay*sin(a);b=ay*cos(a)-ax*sin(a)
  tip=o+v*r*(1 if i%2==0 else .61)
  mesh(m,[o,tip,o+v*.17*r+b*.042*r,o+v*.17*r-b*.042*r,o+v*.17*r+ax.cross(ay)*.045*r],[(0,3,4),(3,1,4),(1,2,4),(2,0,4),(0,2,1,3)])
def leaf(o,d,v,s,m):
 p=[V(o)+V(d)*i/4+Z*s*(.62*sin(i*.785)) for i in range(5)]
 rows=[]
 for i,q in enumerate(p):
  w=[.055,.71,1,.81,.02][i]*s
  rows.append([q-v*w,q+Z*w*.46,q+v*w,q-Z*w*.12])
 skin(m,rows)
def lily(o,r,m='Petal',high=True):
 for j in range(6):
  v=D(j*pi/3+o.x)
  leaf(o,(v+Z*(.62+.41*(j%2)))*r,v.cross(Z),r*.35,m)
 bead(G,o+Z*.17*r,.25*r,6)
 if high:
  for j in range(5):
   q=o+(D(j*1.257)*.22+Z*.94)*r;line(M,o,q,r*.021,4);bead(L,q,.062*r,5)
def lamp(o,h):
 lathe(M,o,[(0,.19),(.18,.17),(.38,.077),(h-.44,.046),(h-.41,.16)],10)
 lathe(H,o,[(h-.4,.15),(h-.06,.24),(h,.12)],6)
 lathe(G,o,[(h-.06,.26),(h+.02,.19),(h+.26,.025)],6)
 for i in range(6):line(G,o+D(i*pi/3)*.15+Z*(h-.4),o+D(i*pi/3)*.24+Z*(h-.06),.018,4)
 bead(L,o+Z*(h+.26),.05)
def bench(o,a):
 for k in [-1,1]:
  p=o+D(a)*k*1.07
  lathe(G,p,[(0,.19),(.1,.18),(.31,.095),(.46,.19)])
 box(P,o+Z*.52,2.95,.71,.16,a,.05)
 box(G,o+Z*.42,2.82,.68,.056,a)
def medallion(r,z=.01):
 for i,f in enumerate([.18,.23,.32,.57,.59,.8,.96,.99]):
  tor(G,Z*(z+.004),r*f,.032 if i%2 else .056,96)
 for i in range(32):
  a=tau*i/32;b=a+tau/32
  for j,(f,g) in enumerate([(.23,.32),(.59,.8)]):
   pts=[D(q)*k*r for q,k in [(a,f),(a,g),((a+b)/2,g),(b,g),(b,f),((a+b)/2,f)]]
   skin(['Tile','Pearl','Stone','Tile'][(i+j)%4],[[p+Z*h for p in pts] for h in [z-.05,z+.024]])
   line(G,D(a)*f*r+Z*(z+.03),D(a)*g*r+Z*(z+.03),.019)
  if i%2==0:star(D(a)*r*.44+Z*(z+.031),r*.067,G,4)
 star(Z*(z+.045),r*.297,G)
 star(Z*(z+.06),r*.21,L,4)
def island(r,idx):
 lathe(N,(0,0,0),[(-max(r*.54,1.68),.22),(-max(r*.32,1.37),r*.59),(-1.22,r*.974),(-.25,r),(-.15,r*.99)],72)
 lathe('Stone',(0,0,0),[(-.16,r),(-.07,r),(.001,r-.1)],96)
 for h,s in [(-.1,1),(-.23,1),(-1.17,.98),(-1.29,.947),(-r*.305,.62)]:tor(G,Z*h,r*s,.083,80)
 lathe(G,(0,0,0),[(-r*.82,.035),(-r*.63,r*.067),(-r*.58,r*.05),(-r*.46,r*.25)],12)
 bead('Ice',-Z*r*.825,.185,8,2)
 medallion(r)
 n=round(r*3)
 for i in range(n):
  a=i*tau/n;v=D(a);w=D(a+pi/2)
  lyre(v*r*.982-Z*1.15,w,Z+v*.16,.91,.9,G,.037)
  if i%2==0:
   tube(G,[v*(r*t)-h*Z for t,h in [(.985,1.19),(.8,1.55),(.48,r*.41),(.08,r*.61)]],[.09,.13,.095,.044])
   bead('Ice',v*r*.97-Z*1.36,.12,5,2)
  if cos(a)>.76 or idx<0 and sin(a)>.5:continue
  o=v*(r-.24)
  for z in [.16,1.02]:arc(G,Z*z,r-.24,a-pi/n,a+pi/n,.052)
  line(G,o,o+Z*1.16,.058)
  bead(L,o+Z*1.18,.089)
  lyre(D(a+pi/n)*(r-.24)+Z*.16,w,Z,.94,.92,G,.035)
  if i%4==1:lamp(v*(r-.58),2.55)
  if i%6==2:bench(v*(r-2.15),a+pi/2)
def planting(r,idx,rich):
 n=int(r*(9 if rich else 3.1))
 for i in range(n):
  a=U(.7,tau-.7)
  if idx<0 and sin(a)>.55:continue
  v=D(a);w=v.cross(Z);o=v*(r-U(.19,1.29))
  h=U(.36,1.29)
  tube('Leaf',[o,o+Z*h],.025,4)
  for j in range(6 if rich else 3):
   q=D(j*2.4+a);leaf(o+Z*h*.16,q*U(.25,.59)+Z*U(.25,.63),q.cross(Z),.124,choice(['Leaf','Jade','Fir']))
  lily(o+Z*h,U(.2,.52),choice([['Petal','Orchid'],['Bell','Pink'],['Petal','Petal'],['Orchid','Pink']][idx%4]),rich)
  if i%3:continue
  p=v*(r+.18);length=U(1.8,4.8)
  pts=[p+v*(sin(q*.3)*.23)+w*.19*sin(q*.8)-Z*q*.21 for q in range(int(length/.21))]
  tube('Leaf',[o+Z*.27]+pts,.029,4)
  for j,p in enumerate(pts):
   x=w*(-1)**j
   leaf(p,x*.24+v*.12-Z*.33,v*.7+x*.5,.136,'Jade' if j%3 else 'Leaf')
   if i%2 and j<13:bead(choice(['Bell','Orchid','Pink']),p+v*.21,.215*(1-j/16),5,1.25)
def flag(o,h):
 lathe('Ice',o,[(0,.39),(.6,.29),(h-.6,.105),(h,.018)],6)
 for a in (0,pi):tube(G,[o+Z*h*j/48+D(a+j*.29)*(.35-.24*j/48) for j in range(49)],.032)
 rows=[]
 for i in range(25):
  t=i/24;cen=o+Z*(h-.94-.9*t+.34*sin(tau*t))+Y*1.1*t-X*3.46*t+X*.32*sin(t*4)
  a=Z*(.89*(1-t)**.63+.014)
  rows.append([cen-a-X*.06,cen-a+X*.06,cen+a+X*.06,cen+a-X*.06])
 skin(N,[list(reversed(row)) for row in rows])
 for k in (0,3):tube(G,[p[k] for p in rows],.065)
 tube(L,[(p[2]+p[1])/2+X*.102 for p in rows],.033)
def keys():
 for i in range(24):
  x=-17.625+.75*i;z=-6+.25*(i+1)
  box(P,(x,0,z-.18),.751,15,.36,0,.043)
  line(G,(x-.38,-7.48,z-.055),(x-.38,7.48,z-.055),.029)
  for s in [-1,1]:
   if i%7 in [0,1,3,4,5]:
    box('Jet',(x+.27,s*5.94,z+.102),.43,3.14,.25,0,.048)
    box(G,(x+.054,s*5.94,z+.153),.021,3.1,.029)
   if i%3==0:
    lamp(V((x,s*7.19,z)),1.94)
    lyre(V((x+.7,s*7.25,z)),X,Z,1.02,1.52,G,.055)
 for s in [-1,1]:
  for h in [-.71,1.29]:line(G,(-18,7.3*s,-6+h),(0,7.3*s,h),.108)
 skin(N,[[(x,-7.363,z-.93),(x,7.363,z-.93),(x,7.363,z-.07),(x,-7.363,z-.07)] for x,z in [(-17.96,-6),(-.049,0)]])
start('Cosmos')
lathe('Sky',(0,0,0),[(1700*sin(a*pi/49),1700*cos(a*pi/49)) for a in range(-24,25)],80)
end()
start('Staff')
for j in range(-2,3):
 track(j,'Ray' if j%2==0 else 'Moon',True)
 tube('Veil',[V(sample(i,j*2+.12*sin(i*.16)))+Z*.047 for i in range(1,len(path)-1)],.076,5)
end()
for idx,(i,o,r) in enumerate(isles+[(0,0,13)]):
 if not full and idx!=9:continue
 if i==0:idx=-1
 frame(sample(i,o),0 if i==0 or idx==9 else atan2(-o,1)+atan2(path[i+1][1]-path[i][1],path[i+1][0]-path[i][0]))
 start('Garden'+str(idx+1));island(r,idx)
 if i:
  if idx==9:
   pole=V((-r*.3,-1.36,0))
   lathe('Glass',pole-Z*.023,[(0,.78),(.75,.84),(5.71,.48),(7,.02)],6)
   for j in range(6):
    a=j*pi/3;line(G,pole+D(a)*.82+Z*.62,pole+D(a)*.46+Z*5.8,.034)
   tube(L,[pole+Z*(.1+j*.068)+D(.154*j)*(.98-j*.004) for j in range(104)],.027)
   flag(pole,7.3)
   for a in [0,2,4]:lily(pole+D(a)*1.13,.87)
  else:flag(V((-r*.39,0,0)),r*1.51)
  if idx%4==2:line(G,(-r*.39,0,r*1.42),(-r*.39,r*.68,r*1.42),.14);line(G,(-r*.39,r*.68,r*1.42),(-r*.39,r*.68,0),.08)
 end()
 start('Flora'+str(idx+1));planting(r,idx,idx in (-1,9,0));end()
frame(T(0),radians(yaw));start('Keyboard');keys();end()
if full:exec((R/'palace.py').read_text(encoding='utf8'))
if full:exec((R/'filigree.py').read_text(encoding='utf8'))
save(title)
