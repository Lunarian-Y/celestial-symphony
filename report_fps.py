"""Aggregate only verified, comparable raw captures. No derived files are trusted."""
from pathlib import Path
import argparse
import json
import re
import numpy as np
from metrics import BATCH, COARSE, read_run, require


def summary(x):
    f, gpu, game, render = x.T
    return dict(samples=len(f), fps=1000/f.mean(), mean=f.mean(), p95=np.percentile(f,95),
                p99=np.percentile(f,99), gpu=gpu.mean(), game=game.mean(), render=render.mean(),
                over16=int((f>1000/60).sum()), over33=int((f>100/3).sum()),
                over50=int((f>50).sum()), worst=max(f))


def aggregate(folder, trials, axis):
    require(trials and len(set(trials)) == len(trials), 'Empty or duplicate samples')
    data, groups, sources = {}, {}, set()
    baseline = None
    for tag in trials:
        doc, _, x, settings, text, log = read_run(folder, tag)
        require(axis in settings, 'Missing experiment setting')
        require(doc['source'] not in sources, 'Duplicate CSV')
        sources.add(doc['source'])
        fixed = {k:v for k,v in settings.items() if k != axis}
        if baseline is None:
            baseline = fixed
        require(fixed == baseline, 'Cannot combine different quality settings')
        data[tag] = dict(source=doc['source'], settings=settings, metrics=summary(x),
                         rss_mib=[round(int(n)/2**20) for n in re.findall(r'(?:ram|endrun) (\d+)',text)],
                         vram_mib=list(map(int,re.findall(r"vram_used_mib': (\d+)",text))),
                         overflow=log.count('Non-Nanite Marking Job Queue overflow'), stops=doc['stops'])
        groups.setdefault(settings[axis], []).append(x)
    prefix = 'VSM' if axis == COARSE else 'Batch'
    for k, xs in groups.items():
        require(prefix+k not in data, 'Reserved group name')
        data[prefix+k] = summary(np.concatenate(xs))
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('folder')
    parser.add_argument('trials', nargs='+')
    parser.add_argument('--batch', action='store_true')
    args = parser.parse_args()
    data = aggregate(args.folder, args.trials, BATCH if args.batch else COARSE)
    folder = Path(args.folder).name
    dest = Path('Review/Opt' if args.batch else 'Review/Performance')
    dest.mkdir(exist_ok=True)
    stem = dest/('batch' if args.batch else folder)
    rows = ['| 轮次 | 帧 | FPS | 平均 ms | P95 | P99 | GPU | 游戏线程 | 渲染线程 | 超 16.67 / 33.33 / 50 ms 帧数 | 最慢 ms |',
            '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for tag, rec in data.items():
        r = rec.get('metrics',rec)
        cells = [tag,r['samples']]+[round(r[k],2) for k in ('fps','mean','p95','p99','gpu','game','render')]
        cells += [f"{r['over16']} / {r['over33']} / {r['over50']}",round(r['worst'],2)]
        rows.append('| '+' | '.join(map(str,cells))+' |')
    stem.with_suffix('.json').write_text(json.dumps(data,indent=2))
    stem.with_suffix('.md').write_text('\n'.join(rows)+'\n',encoding='utf8')
    print('\n'.join(rows))


if __name__ == '__main__':
    main()
