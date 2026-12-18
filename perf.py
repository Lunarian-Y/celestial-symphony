log('ram',target.memory_info().rss,sample_gpu_vram_mb())
def stop(k,n):
 key(k);shot(n,.97)
stop(36,'01home')
hold(160,True);key('W',.65);hold(160,False);shot('02fast',.36)
key(39,.48);shot('03turn',.41)
stop('9','04flowers')
stop('2','05track')
key('W',.62);shot('06rail',.32)
stop('3','07entry')
key(39,.241)
key('W',1.28);shot('08stairs',.31)
key('W',1.83);shot('09hall',.52)
key(73,.213);shot('10front',.39)
key(39,1.6);shot('11rear',.78)
stop(36,'12return')
log('endrun',target.memory_info().rss,sample_gpu_vram_mb())
deadline=now()+80
while now()<deadline:
 if 'Capture Ended' in (d/'session.log').read_text(encoding='utf8',errors='ignore'):break
 sleep(.7)
sleep(1)
