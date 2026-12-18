from win import shot as grab
def bind(u,hw,log,now,sleep):
 def key(k,dur=.085):
  vk=ord(k) if type(k)==str else k
  log('WM_KEY',k,dur)
  hold(vk,True);sleep(dur);hold(vk,False)
 def hold(vk,down):
  assert u.IsWindow(hw)
  lp=u.MapVirtualKeyW(vk,0)<<16|1
  u.PostMessageW(hw,256 if down else 257,vk,lp if down else lp|0xc0000000)
 return key,hold
