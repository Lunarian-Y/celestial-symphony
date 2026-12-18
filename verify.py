from PIL import Image
def postmouse(x,y):
 user32.PostMessageW(hw,512,0,(y<<16)|x)
log('focus',user32.GetForegroundWindow(),hw)
key(36);shot('a01')
if user32.GetForegroundWindow()==hw:send_mouse_move(240,-96)
else:
 for j in range(24):
  postmouse(640+j*11,360+j*4);sleep(.017)
shot('a02mouse')
for i,k in enumerate(['W','A','S','D','Q','E',37,39,'I','K']):
 key('2');sleep(.2);key(k,.45);shot('b'+str(i),.23)
for modifier,name in [(0,'base'),(160,'fast'),(162,'slow')]:
 key('2');sleep(.33)
 if modifier:hold(modifier,True)
 sleep(.22);shot(name+'idle',.01)
 key('W',.63)
 if modifier:hold(modifier,False)
 shot(name+'move',.28)
for name,v in [('up',120),('down',-120)]:
 key('2');sleep(.3);user32.PostMessageW(hw,522,(v&65535)<<16,0);sleep(.12);key('W',.63);shot(name,.28)
key('3');sleep(.45)
for j in range(6):shot('motion'+str(j),2)
key('H');shot('help');key('H');shot('hidden');key(36);shot('home')
key('W',.44);key(36);shot('repeat')
log(sample_gpu_vram_mb())
