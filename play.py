import sys,os
from pathlib import Path
sys.path.insert(0,str(Path.cwd().parents[1]/'.agents/skills/live-scene-ue5/scripts'))
from ue5_capture_and_perf import *
from time import sleep,perf_counter as now
exe=Path(sys.argv[1]+'/Astral.exe').resolve()
d=(Path('Review')/sys.argv[2]).resolve();d.mkdir(exist_ok=True)
mode=sys.argv[3]
W=int(os.getenv('WIDTH','1280'));Ht=W*9//16
cmd=[str(exe),'-windowed','-ForceRes',f'-ResX={W}',f'-ResY={Ht}','-WinX=0','-WinY=0','-nosound','-notrace','-NoVerifyGC','-abslog='+str(d/'session.log')]+sys.argv[4:]
t=now()
p=subprocess.Popen(cmd,cwd=exe.parent)
parent=psutil.Process(p.pid)
trace=open(d/'input.txt','w')
def log(*s):print(round(now()-t,3),*s,file=trace,flush=True)
log(cmd)
def focus():
 if user32.GetForegroundWindow()!=hw:
  user32.keybd_event(18,0,0,0)
  user32.ShowWindow(hw,9)
  user32.SetForegroundWindow(hw)
  user32.keybd_event(18,0,2,0)
  sleep(.25)
 if user32.GetForegroundWindow()!=hw:raise RuntimeError('lost foreground')
def key(k,dur=.085):
 focus();log(k,dur);send_key(ord(k) if type(k)==str else k,dur)
def shot(s,delay=.7):
 sleep(delay);focus();log('capture',s);assert grab_window_png(hw,d/(s+'.png'))
def mouse(x,y):
 focus();log('mouse',x,y);send_mouse_move(x,y,4)
try:
 win=None
 while not win and now()-t<46:
  for target in parent.children(recursive=True)+[parent]:
   win=find_process_window(target.pid,int(.7*W),int(.7*Ht),.25)
   if win:break
 assert win
 hw,rect=win;log(hw,rect,target.pid)
 sleep(float(os.getenv('WARM','5')))
 if os.getenv('POST'):
  from inputlib import bind,grab
  key,hold=bind(user32,hw,log,now,sleep)
  def shot(name,delay=.7):
   sleep(delay);log('printwindow',name);grab(hw,str(d/(name+'.png')))
  def mouse(x,y):log('skipped mouse while background')
 else:focus()
 key(36);shot('00help');key('H')
 if mode in ['views','draft']:
  for i in range(18 if mode=='views' else 3):
   key(ord('1234567890'[i]) if i<10 else 112+i-10);shot('%02d'%(i+1))
  key('W',.6);shot('19move');mouse(240,16);shot('20mouse')
  key(36);shot('21home');key('H');shot('22guide')
 else:exec(Path(mode+'.py').read_text(encoding='utf8'))
 try:key(27)
 except AssertionError:
  if user32.IsWindow(hw):raise
 p.wait(20);log('exit',p.returncode,target.is_running())
finally:
 if p.poll() is None:
  for sub in parent.children(recursive=True):
   if sub.name().startswith(('Astral','UnrealGame')):sub.terminate()
  p.terminate()

