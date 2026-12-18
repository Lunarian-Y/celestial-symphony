from pathlib import Path
import csv,numpy as np,json,re,sys
csv.field_size_limit(10000000)
def stats(folder,case):
 d=Path('Review')/case
 log=(d/'session.log').read_text(encoding='utf8',errors='replace')
 loc=re.findall(r'Writing CSV to file : .*?([^/\\]+\.csv)',log)[-1].strip()
 path=next(Path(folder).rglob(loc))
 rows=list(csv.DictReader(path.open(encoding='utf8')))
 assert rows[-1]['EVENTS'].startswith('[HasHeaderRowAtEnd]')
 rows=rows[:-2]
 assert int(re.findall(r'Frames : (\d+)',log)[-1])==len(rows)
 assert 'LogExit: Exiting.' in log
 data=np.array([[float(r[h]) for h in ['FrameTime','GPUTime','GameThreadTime','RenderThreadTime']] for r in rows])
 t=data[:,0].cumsum()/1000
 raw=(d/'input.txt').read_text()
 shots=[(float(v),n) for v,n in re.findall(r'([\d.]+) (?:printwindow|capture) (\w+)',raw)]
 if 'Set new viewmode:' in log:raise ValueError('Rejected a change to debug rendering in '+case)
 if folder=='Development':
  from PIL import Image
  if len(shots)!=13 or shots[-1][1]!='12return':raise ValueError('Incomplete input sequence')
  if t[-1]<shots[-1][0]+.1:raise ValueError('CSV ended before last capture')
  if not re.search(r'exit (0|777003) False',raw):raise ValueError('Missing exit')
  if 'r.ScreenPercentage = "100"' not in log:raise ValueError('Unverified rendering resolution')
  for _,name in shots:
   with Image.open(d/(name+'.png')) as im:
    if im.size!=(1920,1080):raise ValueError('Wrong client size')
    im.verify()
 np.savetxt(d/'frames.csv',np.c_[t,data],delimiter=',',header='elapsed,ms,gpu,game,render')
 def measure(a,b):
  sub=data[(t>a)&(t<b)]
  if len(sub)<5:return None
  f=sub[:,0]
  return dict(count=len(f),ms=f.mean(),fps=1000/f.mean(),p95=np.percentile(f,95),p99=np.percentile(f,99),gpu=sub[:,1].mean(),game=sub[:,2].mean(),render=sub[:,3].mean(),gt33=int(sum(f>33.33)),gt50=int(sum(f>50)))
 out=dict(source=str(path),frames=len(data),seconds=t[-1],steady=measure(shots[0][0]-.35,min(shots[-1][0],t[-1])),stops={n:measure(end-.68,end-.08) if end<t[-1] else None for end,n in shots})
 (d/'perf.json').write_text(json.dumps(out,indent=2))
 print(case,round(t[-1],2),out['steady'],[ (n,round(s['gpu'],2) if s else None) for n,s in out['stops'].items()])
if __name__=='__main__':
 for arg in sys.argv[1:]:stats(*arg.split('/'))

