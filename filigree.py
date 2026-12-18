# Extra engravings and lilies attached to real supporting surfaces
random.seed(175)
frame(T(0),radians(yaw))
start('Filigree')
for side in [-1,1]:
 # Layered bell flowers on the stair posts
 for i in range(0,24,3):
  o=V((-17.625+.75*i,side*7.19,-5.75+.25*i))
  base=o+Z*1.02
  tip=base-Y*side*.83+Z*1.09
  tube(G,[base-Y*side*(.83*t)+Z*(1.09*t+.43*sin(pi*t)) for t in [k/15 for k in range(16)]],.036)
  lathe(L,tip,[(-.37,.135),(-.25,.205),(-.07,.11),(0,.04)],8)
  for j in range(6):
   v=D(j*pi/3);leaf(tip,v*.33-Z*.45,v.cross(Z),.109,P)
  bead(H,tip-Z*.43,.087)
  line(M,base-Z*.04,base+Z*.31,.05)
  for j in range(2):
   leaf(base+Z*(.19*j),X*(.6-j*1.1)+Z*.67,Y,.145,G)
 # Entrance, inner tracery and droplet chain
 for j in range(7):
  a=.17+j*.199
  v=Y*cos(a)*side+Z*sin(a);t=Y*sin(a)*side-Z*cos(a)
  b=-1.14*X+Y*8.39*cos(a)*side+Z*(8.34+6.7*(1-abs(cos(a))**1.42)**.6)
  line(G,b-v*.67-X*.16,b-v*.45+X*.52,.104)
  line(M,b+X*.37,b-X*.54,.082)
  for sign in [1,-1]:
   leaf(b+t*.044*sign-v*.63-X*.16,v*1.35+t*.53*sign-X*.1,t*.79-X*.22,.21,'Ice')
  star(b-X*.52,.46,L,6,Y,Z)
  if j<3:continue
  q=b-Z*(1.46+.39*sin(a*7))
  line(G,b,q,.023)
  bead(H,q,.087,6,2.2)
 # Continuous creeping vine across the inside and outside of lid
 for depth in [.105,-1.24]:
  for j in range(2,80,2):
   a=V((*outline[j],0));b=V((*outline[j+2],0));t=(b-a).normalized();v=Z.cross(t)
   o=a.lerp(b,.5)+v*.51;o.z=roof(o.x,o.y)+depth
   v.z=-v.y*.361-v.x*.023;t.z=-t.y*.361-t.x*.023
   if side==-1:
    lyre(o,t,v,min(1.17,(a-b).length*.48),2.27,G,.053)
   else:
    star(o+v*.74,.47,M,6,v,t)
 # Chased leaves on the front enamel fascia
 for j in range(7):
  p=V((-.138,side*(9.8+j*3.18),-3.28))
  line(G,p+X*.155,p+Z*1.05-X*.03,.106)
  for k in [1,-1]:
   leaf(p+Y*.048*k+X*.128,Y*k*1.31+Z*1.96,Y*.75+Z*.15+X*.48,.329,M)
  bead('Ice',p+Z*.9,.172,7,1.92)
for i in range(28):
 x,y=U(5,27),U(-28,-21)
 if hypot(x-17,y+1)<17.3:continue
 o=V((x,y,roof(x,y)-1.27))
 star(o,U(.34,.49),L,4,X-Z*.023,Y-Z*.361)
# tapered star pendants and second-tier arcades
for i in range(-10,10):
 v=D((i+.5)*.252);t=v.cross(Z)
 p=X*16+v*15.18
 lyre(p+Z*7.97,t,Z,1.55,1.29,M,.036)
 star(p+Z*7.49,.46,L,6,t,Z)
 for j in range(-2,3):
  q=p+t*(j*.55)
  line(G,q+Z*.15,q+Z*1.16,.034)
  bead(M,q+Z*.41,.112,6,1.58)
end()
# Dark fingerboards, carved tailpieces, inset purfling and fluted horn
start('Inlay')
for y,m,s in [(-9,'Fiddle',.79),(-3,'Bass',1.37)]:
 o=V((15,y,5.75))
 def at(x,y,z):return o+V((x,y,z))*s
 for w in [.775,.81]:
  edge=[at(-.299,a*w,b*w) for a,b in profile]
  tube(m+'Ink',edge+[edge[0]],s*.014,5)
 for z,t,z1,t1 in [(.38,.166,2.7,.112),(-1.48,.089,-.93,.183)]:
  skin(m+'Ink',[[at(x,w*a,h) for x,a in [(-.324,-1),(-.19,-1),(-.19,1),(-.324,1)]] for h,w in [(z,t),(z1,t1)]])
 for sign in [1,-1]:
  for j in [0,12]:
   bead(m+'Ink',at(-.33,sign*(.48+.11*sin(j*.55)),j*.091-.8),.076*s)
  for z in [2.61,2.94]:bead(m+'Ink',at(0,.39*sign,z),s*.112,7,1.4)
  tube(m+'Rim',[at(-.32,sign*(.23+.035*sin(tau*t)),.48+1.93*t) for t in [k/11 for k in range(12)]],s*.013,4)
 for j in range(4):
  bead(m+'Rim',at(-.39,j*.07-.105,-1.17),.031*s)
for i in range(3):
 p=V((15,3+(i-1)*.26,6.86))
 bead('HornRim',p,.124,8,.57)
end()
# Drooping purple wisteria, bell clusters and tall blooms
frame((0,0,0))
start('Bowers')
def drop(m,point,r,k):
 # Each calyx inclines in its local radial direction.
 ax=D(k*2.4)
 up=(Z+ax*.31).normalized()
 y=Z.cross(ax)
 x=y.cross(up)
 def row(a):
  return [point+up*(r*1.44*sin(a))+(x*cos(t)+y*sin(t))*r*cos(a) for t in (tau*i/6+k*.31 for i in range(6))]
 skin(m,[row(a) for a in (-1.45,-.71,0,.72,1.45)])
i,d,r=isles[9];p=V(sample(i,d))+V((-r*.3,-1.36,6.64))
rows=[]
for i in range(29):
 t=i/28
 v=-X*.46-Y*.89
 q=p+v*t*3.66+Z*(.28*sin(tau*t)-.71*t)+X*.33*sin(pi*t)
 w=Z*(.66*(1-t)**.65+.018);n=(X*.89-Y*.46)*.06
 rows.append([q-n-w,q+n-w,q+n+w,q-n+w])
skin(N,rows)
for j in (0,3):tube(G,[row[j] for row in rows],.046,6)
for i,row in enumerate(rows[3::6]):
 star((row[0]+row[3])*.5-X*.043,.31-.055*i,G,4,v,Z)

for idx,lo,hi,n in [(-1,2.74,5.4,14),(9,1.04,5.04,12),(0,.2,2.38,7),(4,.5,2.92,6),(7,3.14,5.74,5),(11,1.75,3.83,6)]:
 i,off,r=isles[idx] if idx>=0 else (0,0,13)
 p=V(sample(i,off))
 for j in range(n):
  a=lo+(hi-lo)*(j+U(.05,.93))/n
  v=D(a);w=v.cross(Z);o=p+v*(r-.64)
  if idx==9 and abs(a-pi)<.36:continue
  for k in range(3):
   st=o+w*((k-1)*.51+U(-.068,.068))-v*U(-.22,.34)
   h=U(.48,.78)+[.67,0,.33][k]
   line('Leaf',st-Z*(.022+.009*k+.042*(j%2)),st+Z*h,.022,4)
   lily(st+Z*h,U(.29,.58),choice(['Petal','Pink','Petal','Orchid']),k==0)
  tip=o+v*1.14
  tube('Leaf',[o,o+Z*.46,tip+Z*.15,tip-Z*.6],.036)
  for count in range(2):
   root=tip+Z*(.138-.074*count)+w*(count-.5)*.079
   step=U(.142,.178)+count*.066
   trail=[root+w*(count-.5)*(.84*sin(.21*k)+k*.033)+v*sin((.285+count*.092)*k)*.18-Z*step*k for k in range(15)]
   tube('Leaf',trail,.026,4)
   for k,q in enumerate(trail):
    b=D(k*2.39+count*1.21)
    leaf(q,b*.33-Z*.36,b.cross(Z),.11,'Leaf' if k%3 else 'Jade')
    if k>10:continue
    drop(choice(['Bell','Orchid','Pink']),q+b*.143,.18*(1-k*.068),k+count*7+j*.17)
  if j%2==0:
   stem=[o+w*.193-Z*.018+Z*(2.43*t+.65*sin(pi*t))-v*.94*t*t for t in [k/16 for k in range(17)]]
   tube('Jade',stem,.028)
   for q in stem[10::2]:
    lathe('Bell',q,[(-.31,.16),(-.19,.105),(-.07,.13),(0,.036)],7)
    bead(L,q-Z*.32,.057)
end()



