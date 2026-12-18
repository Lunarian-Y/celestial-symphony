import ctypes as c,sys,psutil,time
from PIL import Image
u=c.windll.user32;u.SetProcessDpiAwarenessContext(c.c_void_p(-4))
g=c.windll.gdi32
def shot(h,name):
 r=(c.c_int*4)();u.GetClientRect(h,r);w,b=r[2:]
 dc=u.GetDC(h);mem=g.CreateCompatibleDC(dc);bm=g.CreateCompatibleBitmap(dc,w,b)
 old=g.SelectObject(mem,bm)
 print(w,b,u.PrintWindow(h,mem,3))
 data=c.create_string_buffer(w*b*4);g.GetBitmapBits(bm,len(data),data)
 Image.frombuffer('RGB',(w,b),data,'raw','BGRX',0,1).save(name)
 g.SelectObject(mem,old);g.DeleteObject(bm);g.DeleteDC(mem);u.ReleaseDC(h,dc)
if __name__=='__main__':
 h=int(sys.argv[1]);pid=c.c_long();u.GetWindowThreadProcessId(h,c.byref(pid))
 assert psutil.Process(pid.value).name().startswith(('UnrealGame','Astral'))
 print(u.GetForegroundWindow(),u.IsIconic(h))
 shot(h,'tmp/window.png')
