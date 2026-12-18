from math import *
import json
# metres, X forward, Y right. Local piano origin = doorway
gate=(0,-28,0)
yaw=32
def T(x,y=0,z=0):
 a=radians(yaw)
 return 116+x*cos(a)-y*sin(a),110+x*sin(a)+y*cos(a),16+z
knots=[gate,(0,-10,0),(2,19,0.3),(9,45,1),(22,60,2),(38,53,3),(46,32,4),(49,0,5),(54,-28,5.5),(65,-48,6),(82,-49,6.6),(92,-31,7),(90,-8,7.2),(84,17,7.6),(88,42,8),(86,77,9),T(-18,0,-6)]
def spline(P,n=12):
 q=[P[0]]+P+[P[-1]]
 return [tuple((2*b+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)/2 for a,b,c,d in zip(*q[i:i+4])) for i in range(len(P)-1) for t in [j/n for j in range(n)]]+[P[-1]]
path=spline(knots,40)
def sample(i,d=0):
 x,y,z=path[i];p=path[max(0,i-1)];q=path[min(len(path)-1,i+1)]
 a=atan2(q[1]-p[1],q[0]-p[0])
 return x-d*sin(a),y+d*cos(a),z
isles=[(80,-9,4.5),(112,8,3.6),(151,-8,3.6),(188,8,3.2),(238,-9,4.6),(273,8,3.8),(313,-8,3.2),(368,9,4.5),(396,-8,3),(487,10.6,6.5),(509,-8,3.5),(547,8,3.7),(577,-8,3.4),(603,8,3.8)]
cams=[((-29,1.3,26.3),-23,-1.8), ((91.15,-14.5,10.1),-11.9,105.5),((97.76,99.42,12.77),21.3,8.25)]
def view(p,target):
 x,y,z=[a-b for a,b in zip(target,p)]
 return p,degrees(atan2(z,hypot(x,y))),degrees(atan2(y,x))
cams+= [view((-19,-28,8),(0,-28,10)),view((20,-27,10),(0,-28,11)),view((-6,-33,2),(-6,-22,1)),view((8,31,6),(25,50,1)),view((13,34,-5),(10,37,1)),view((84,-17,9.4),sample(480,10)),view((71,-7,-2),sample(480,10)),view(T(5,-55,8),T(14,0,7)),view(T(72,0,9),T(21,0,6)),view(T(12,-12,66),T(12)),view(T(-8,1,-.75),T(-4,2,-1)),view(T(3,0,2),T(15,0,5)),view(T(16,0,2),T(15,0,19)),view(T(11,0,6),T(16,0,6)),view(T(5,0,4),T(-23,0,-5))]
keys=['One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Zero']+['F'+str(i) for i in range(1,9)]
if __name__=='__main__':
 from PIL import Image,ImageDraw
 for test in [0,1]:
  im=Image.new('RGB',(960,940),'#16152c');d=ImageDraw.Draw(im)
  def xy(p):return (270+p[1]*4,780-p[0]*4)
  for j in range(-2,3):d.line([xy(sample(i,j*2)) for i in range(len(path))],'#ffd694',3)
  for i,o,r in isles+[(0,0,13)]:
   x,y=xy(sample(i,o));d.ellipse((x-r*4,y-r*4,x+r*4,y+r*4),'#8563aa','#ffeeaa')
  d.polygon([xy(T(x,y)) for x,y in [(-18,-7),(0,-7),(0,-34),(39,-23),(30,29),(0,28),(0,7),(-18,7)]],'#a17a53')
  for i,(p,a,b) in enumerate(cams[:3]):d.text(xy(p),f'C{i+1}',fill='white')
  im.save('Review/layout.png')
 m=json.load(open('ASSET_MANIFEST.json'))
 m['presets']=[dict(key=k,location=[round(100*x,2) for x in p],rotation=[a,b,0],fov_deg=106.2602047) for k,(p,a,b) in zip(keys,cams)]
 m['home_camera'].update(location_cm=m['presets'][0]['location'],rotation_deg=m['presets'][0]['rotation'],fov_deg=106.2602047)
 m['length_m']=sum(dist(p,q) for p,q in zip(path,path[1:]))
 m['path_m']=knots;m['tiers']=['Hero: Clef, Staff, Temple, Instruments, Gardens','Secondary: Balustrade, Flora, Lamps','Background: Galaxy, dust']
 json.dump(m,open('ASSET_MANIFEST.json','w'),indent=2)
 print(m['length_m'],cams[:3])
