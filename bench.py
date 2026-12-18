key('2');shot('bend',1)
key('W',.48);shot('motion',.1)
key('3');shot('keys',1)
key('9');shot('bloom',1)
log(sample_gpu_vram_mb())
deadline=now()+55
while now()<deadline and 'Capture Ended' not in (d/'session.log').read_text(encoding='utf8',errors='ignore'):sleep(.55)
sleep(1.2)
