for k,name in [('1','01home'),('2','02staff'),('3','03door'),(118,'04instruments'),(117,'05vault'),(114,'06lid'),(119,'07reverse'),(36,'08reset')]:
 key(k);shot(name,1)
for k in ['W','Q','E',39,37,'I','K','D','A','S']:
 key(k,.46)
 shot('key'+str(k),.21)
for vk,n in [(160,'fast'),(162,'slow')]:
 key('2');sleep(.2);hold(vk,True);sleep(.2);key('W',.62);hold(vk,False);shot(n,.25)
for n,v in [('up',120),('down',-120)]:
 key('2');sleep(.3);user32.PostMessageW(hw,522,(v&65535)<<16,0);sleep(.12);key('W',.62);shot(n,.28)
key(36);shot('reset');key('H');shot('toggle')
log(sample_gpu_vram_mb())
