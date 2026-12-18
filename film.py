import threading,ctypes as c,subprocess,time
from win import u,g
class Recording:
 def __init__(self,h,path,fps=30):
  self.h=h;self.path=path;self.fps=fps;self.stop=False;self.times=[]
  self.task=threading.Thread(target=self.encode)
  self.task.start()
 def finish(self):
  self.stop=True;self.task.join()
  with open(self.path.with_suffix('.txt'),'w') as f:
   for t in self.times:print('%.5f'%t,file=f)
 def encode(self):
  h=self.h
  r=(c.c_int*4)();u.GetClientRect(h,r);w,b=r[2:]
  dc=u.GetDC(h);mem=g.CreateCompatibleDC(dc);bm=g.CreateCompatibleBitmap(dc,w,b)
  old=g.SelectObject(mem,bm)
  data=c.create_string_buffer(w*b*4)
  cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size',f'{w}x{b}','-framerate',str(self.fps),'-i','-','-an','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(self.path)]
  stream=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  base=time.perf_counter();n=0
  try:
   while not self.stop:
    time.sleep(max(0,base+n/self.fps-time.perf_counter()))
    if not u.PrintWindow(h,mem,3):break
    g.GetBitmapBits(bm,len(data),data)
    elapsed=time.perf_counter()-base
    self.times.append(elapsed)
    while n<=elapsed*self.fps:
     stream.stdin.write(data);n+=1
  finally:
   stream.stdin.close();stream.wait()
   g.SelectObject(mem,old);g.DeleteObject(bm);g.DeleteDC(mem);u.ReleaseDC(h,dc)
