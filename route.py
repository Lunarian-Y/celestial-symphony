from layout import path,T,sample
from math import atan2,dist,hypot,degrees
import re
from film import Recording
# Closed-loop flight through ordinary game input. The diagnostic Pawn only prints telemetry.
def wrap(a):return (a+180)%360-180
def clamp(a,x,y):return min(max(a,x),y)
def pose():
 with (d/'session.log').open('rb') as f:
  f.seek(max(f.seek(0,2)-32768,0))
  raw=f.read().decode('utf8',errors='replace')
 def fields(a,b,c):
  return list(map(float,re.findall(a+r'=([-\d.]+)\s+'+b+r'=([-\d.]+)\s+'+c+r'=([-\d.]+)',raw)[-1]))
 x,y,z=fields('X','Y','Z');pitch,yaw,_=fields('P','Y','R')
 return x/100,y/100,z/100,wrap(pitch),wrap(yaw)
down=set()
def action(new):
 for k in down-new:hold(k,False)
 for k in new-down:hold(k,True)
 if down!=new:log('keys',sorted(new))
 down.clear();down.update(new)
def steer(yaw,pitch,dy,dp,go=False):
 a=wrap(dy-yaw);b=dp-pitch
 keys=set()
 if abs(a)>1.68:keys.add(39 if a>0 else 37)
 if abs(b)>1.55:keys.add(75 if b>0 else 73)
 if go and abs(a)<53:keys.add(87)
 action(keys)
seq=[(-19+i,-28,8-i*.32) for i in range(16)]+[(j,-28,3) for j in range(-3,3)]+[(x+max(0,2-(y+28)*.18) if j<45 else x,y,z+3.1) for j,(x,y,z) in enumerate(path[1:],1)]+[T(i,0,3+min(0,i/3)) for i in range(-17,13)]
length=[0]
for a1,b1 in zip(seq,seq[1:]):length.append(length[-1]+dist(a1,b1))
key('4');sleep(1.4);log('start',pose())
rec=Recording(hw,d/'Flight.mp4') if not os.getenv('NOFILM') else None
begin=now();index=0
try:
 sleep(1.1)
 while now()-begin<74:
  x,y,z,pitch,yaw=pose()
  index=min(range(index,min(len(seq),index+33)),key=lambda i:dist((x,y),seq[i][:2]))
  end=index
  while end<len(seq)-1 and length[end]-length[index]<6.5:end+=1
  if index>=len(seq)-3:break
  xx,yy,zz=seq[end]
  dy=degrees(atan2(yy-y,xx-x));dp=clamp(degrees(atan2(zz-z,hypot(yy-y,xx-x))),-23,24)
  if index<21:dy=0
  steer(yaw,pitch,dy,dp,True)
  log('pose',index,x,y,z,pitch,yaw,dy,dp)
  sleep(.011)
 action(set());log('arrive',index,pose())
 for ay,ap,wait in [(34,22,1.4),(87,38,1.75),(172,5,2.5),(212,-13,2)]:
  stop=now()+wait
  while now()<stop:
   x,y,z,pitch,yaw=pose();steer(yaw,pitch,ay,ap);sleep(.012)
  action(set())
 sleep(1.5)
finally:
 action(set())
 if rec:rec.finish()
log('final',pose(),index,len(seq))
shot('reverse')

