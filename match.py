from layout import *
import numpy as np
def project(q,P):
 x,y,z,pitch,yaw=q
 p,a=map(radians,[pitch,yaw])
 X,Y,Z=np.array(P).T-np.array([[x],[y],[z]])
 f=cos(a)*X+sin(a)*Y;w=-sin(a)*X+cos(a)*Y
 depth=f*cos(p)+sin(p)*Z
 return np.stack([.5+.375*w/depth,.5-2/3*(cos(p)*Z-sin(p)*f)/depth],axis=1)
def match(camera,pairs,scale):
 base=np.array([*camera[0],*camera[1:]],dtype=float)
 P,goal=zip(*pairs)
 def loss(x):return np.r_[(project(x,P)-goal).flatten(),(x-base)/scale*.032]
 x=base.copy()
 for i in range(15):
  J=np.stack([(loss(x+dx)-loss(x))/.0001 for dx in np.eye(5)*.0001],axis=1)
  x-=np.linalg.lstsq(J,loss(x),rcond=None)[0]
 print(x.round(2));print(np.c_[goal,project(base,P),project(x,P)].round(3))
match(cams[0],[((0,-27,25),(.168,.19)),(gate,(.175,.76)),(T(0),(.83,.207)),(T(5,-25,30),(.864,.065)),(sample(154,0),(.911,.563)),(sample(385),(.26,.35)),(sample(80,-9),(.576,.698)),(sample(265,8),(.56,.44))],[6,5,6,4,5])
match(cams[1],[(sample(487,10.6),(.718,.47)),(sample(487,10.6)[:2]+(14.6,),(.821,.03)),(T(0),(.216,.198)),(sample(487),(.391,.51)),(sample(525),(.29,.39))],[1.5,6,2,5,8])
match(cams[2],[(T(0),(.69,.58)),(T(0,0,15),(.684,.234)),(T(0,-7.8),(.556,.582)),(T(15,-3,6),(.668,.452)),(T(-15,0,-5),(.65,.98))],[5,3,.75,6,6])

