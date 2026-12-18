import numpy as np
from PIL import Image,ImageDraw
from math import *
rng=np.random.default_rng(325)
w=6144;h=w//2
def noise(s):
 n=rng.normal(0,1,(s,2*s)).astype('f')
 n[:,-1]=n[:,0]
 return np.asarray(Image.fromarray(n).resize((w,h),Image.Resampling.BICUBIC))
def fb(i,n):return sum(noise(i*2**j)*(.68**j) for j in range(n))
def unit(a):return np.maximum(0,a)
def cloud():
 out=np.empty((h,w,3),'uint8')
 a=fb(7,8);b=fb(17,8);detail=fb(75,5);d=fb(4,5)
 c=unit(1.2-abs(a*.44+d+.11*b))**2
 t=unit(.24+.23*a+.13*b+.085*detail+.08*d)
 lum=(c+.15)*t
 for k,(floor,x,y,z) in enumerate([(18,73,22,8),(21,39,14,5),(55,97,34,19)]):
  out[:,:,k]=np.clip(floor+z*.55*(a+b*.36)+lum*x+lum**2*y+np.abs(detail)*2,2,255)
 return out
rgb=cloud()
for cx,cy,rad in [(2527,1504,331),(4690,1700,275),(890,870,210),(3820,1250,158)]:
 y,x=np.mgrid[-rad:rad,-rad:rad]/rad
 v=rgb[cy-rad:cy+rad,cx-rad:cx+rad]
 warp=(v[:,:,0].astype(float)-25)/520
 b=(y+.21*x)*1.82
 r=np.hypot(x,b);a=np.arctan2(b,x)
 u=np.sin(3*a+10*np.log(.085+r)+warp*13+rng.normal(0,.35,r.shape))
 t=np.clip(1-r,0,1)**1.35
 intensity=t*(.24+np.maximum(u,0)**2*.76+warp*2.5)+np.exp(-r*11)*1.3
 v[:]=np.clip(v.astype(float)+intensity[:,:,None]*[106,64,123]+np.exp(-r*8)[:,:,None]*[78,78,35],0,255)
for i in range(105000):
 x=int(rng.integers(12,w-12));y=int(rng.integers(12,h-12));s=rng.random()**7
 radius=1+int(s*1.6)
 if i<760:radius=10
 t=radius
 yy,xx=np.mgrid[-t:t+1,-t:t+1]
 m=np.exp(-(xx*xx+yy*yy)/(.38+1.18*s))
 if t==10:m+=.27*np.exp(-np.hypot(xx,yy)*.39)+.48*np.exp(-abs(xx*yy)-np.hypot(xx,yy)*.29)
 v=rgb[y-t:y+t+1,x-t:x+t+1]
 v[:]=np.minimum(255,v+m[:,:,None]*(rng.uniform(.2,.96)+s)*([175,170,244] if i%4 else [255,207,147]))
im=Image.fromarray(rgb)
im.save('Art/Cosmos.png',compress_level=2)
im.crop((2304,1120,3840,1970)).resize((800,450)).save('tmp/sky.jpg',quality=93)
