import sys,time,subprocess,psutil
from pathlib import Path
from win import shot,u
sys.path.insert(0,str(Path.cwd().parents[1]/'.agents/skills/live-scene-ue5/scripts'))
from ue5_capture_and_perf import find_process_window,send_key,send_mouse_move
exe=Path('Windows/Astral.exe').resolve()
d=Path('Review/Launch');d.mkdir(exist_ok=True)
p=subprocess.Popen([str(exe)],cwd=exe.parent)
parent=psutil.Process(p.pid);win=None
for i in range(80):
 for s in parent.children(recursive=True)+[parent]:
  win=find_process_window(s.pid,650,390,.25)
  if win:break
 if win:break
assert win
h=win[0];time.sleep(5)
print('initial',h,u.GetForegroundWindow(),s.pid)
shot(h,str(d/'startup.png'))
if h==u.GetForegroundWindow():
 send_mouse_move(210,-30);time.sleep(.55)
 shot(h,str(d/'mouse.png'))
 send_key(27)
else:
 u.PostMessageW(h,256,27,0x10001);time.sleep(.12);u.PostMessageW(h,257,27,0xc0010001)
p.wait(18)
print('escape',p.returncode,s.is_running())
