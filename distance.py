import re,math,json
pilot='Performance' in str(exe)
def measure():
 sleep(.36)
 if not pilot:return None
 with (d/'session.log').open('rb') as f:
  f.seek(max(f.seek(0,2)-32768,0))
  raw=f.read().decode('utf8',errors='replace')
 return [float(m)/100 for m in re.findall(r'X=([-\d.]+) Y=([-\d.]+) Z=([-\d.]+)',raw)[-1]]
def mod(vk,on):
 if not vk:return
 if on:focus()
 log('input',vk,on)
 ev=INPUT(type=INPUT_KEYBOARD,union=INPUT_UNION(ki=KEYBDINPUT(vk,user32.MapVirtualKeyW(vk,0),0 if on else KEYEVENTF_KEYUP,0,None)))
 assert user32.SendInput(1,ctypes.byref(ev),ctypes.sizeof(INPUT))
results={}
for test,m,wheel,reset in [('normal',0,0,True),('slow',162,0,True),('fast',160,0,True),('down',0,-120,True),('up',0,120,True),('reset',0,0,False)]:
 key(36);sleep(.15)
 if wheel:
  user32.PostMessageW(hw,522,(wheel&65535)<<16,0);log('wheel',wheel)
 if test=='reset':
  user32.PostMessageW(hw,522,(120&65535)<<16,0);sleep(.3);key(36)
 pos=measure()
 mod(m,True)
 try:
  if m==162:shot('ctrlOnly',.85)
  sleep(.23);key('W',.81)
 finally:mod(m,False)
 dest=measure()
 if pilot:
  results[test]=dict(start=pos,stop=dest,metres=math.dist(pos,dest))
  log(test,results[test])
 shot(test,.06)
if pilot:(d/'travel.json').write_text(json.dumps(results,indent=2))
key(36);shot('home')

