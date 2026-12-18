from pathlib import Path
import json,re,numpy as np,sys
from metrics import stats
data={}
def summary(x):
 f,gpu,game,render=x.T
 return dict(samples=len(f),fps=1000/f.mean(),mean=f.mean(),p95=np.percentile(f,95),p99=np.percentile(f,99),gpu=gpu.mean(),game=game.mean(),render=render.mean(),over16=int((f>1000/60).sum()),over33=int((f>100/3).sum()),over50=int((f>50).sum()),worst=max(f))
def add(folder,tag):
 d=Path('Review')/tag
 log=(d/'session.log').read_text(encoding='utf8',errors='replace')
 text=(d/'input.txt').read_text()
 doc=json.loads((d/'perf.json').read_text())
 csv=Path(doc['source'])
 assert csv.is_file() and csv.name in log and folder in str(csv)
 assert abs(csv.stat().st_mtime-(d/'session.log').stat().st_mtime)<30
 assert 'LoadMap: /Game/Maps/L_Astral' in log
 captures=[(float(t),n) for t,n in re.findall(r'([0-9.]+) printwindow (\w+)',text)]
 rows=np.loadtxt(d/'frames.csv',delimiter=',')
 assert len(rows)==doc['frames'] and captures[-1][0]<rows[-1,0]
 settings={k:re.findall(re.escape(k)+r' = "([^"]+)"\s+LastSetBy:',log)[-1] for k in ['r.ScreenPercentage','r.Shadow.Virtual.NonNanite.IncludeInCoarsePages','r.Shadow.Virtual.Enable','r.AntiAliasingMethod','sg.GlobalIlluminationQuality','sg.ShadowQuality','sg.ReflectionQuality','r.ReflectionMethod']}
 def sub(a,b):return rows[(rows[:,0]>a)&(rows[:,0]<b),1:]
 x=sub(captures[0][0]-.35,captures[-1][0])
 assert len(x)==doc['steady']['count']
 record=dict(source=str(csv),settings=settings,metrics=summary(x),rss_mib=[round(int(n)/2**20) for n in re.findall(r'(?:ram|endrun) (\d+)',text)],vram_mib=list(map(int,re.findall(r"vram_used_mib': (\d+)",text))),overflow=log.count('Non-Nanite Marking Job Queue overflow'),stops=doc['stops'])
 data[tag]=record
 return x
folder=sys.argv[1]
trials=sys.argv[2:]
groups={}
for tag in trials:
 x=add(folder,tag)
 group=data[tag]['settings']['r.Shadow.Virtual.NonNanite.IncludeInCoarsePages']
 groups.setdefault(group,[]).append(x)
for k,xs in groups.items():data['VSM'+k]=summary(np.concatenate(xs))
D=Path('Review/Performance')
(D/(folder+'.json')).write_text(json.dumps(data,indent=2))
def fmt(v):return round(v,2) if type(v)!=int else v
rows=['| 轮次 | 帧 | FPS | 平均 ms | P95 | P99 | GPU | 游戏线程 | 渲染线程 | 超 16.67 / 33.33 / 50 ms 帧数 | 最慢 ms |','|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
for tag,rec in data.items():
 r=rec.get('metrics',rec)
 cells=[tag]+[fmt(r[k]) for k in list(r)[:8]]+[f"{r['over16']} / {r['over33']} / {r['over50']}",fmt(r['worst'])]
 rows+=['| '+' | '.join(map(str,cells))+' |']
print('\n'.join(rows))
(D/(folder+'.md')).write_text('\n'.join(rows)+'\n',encoding='utf8')
