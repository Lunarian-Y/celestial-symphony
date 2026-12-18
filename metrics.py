"""Validate one packaged UE run, then derive timing files from the original CSV."""
import ast
import csv
import json
import re
import sys
from pathlib import Path
from operator import itemgetter

import numpy as np
from PIL import Image

csv.field_size_limit(10_000_000)
FIELDS = ('FrameTime', 'GPUTime', 'GameThreadTime', 'RenderThreadTime')
ROUTE = '00help 01home 02fast 03turn 04flowers 05track 06rail 07entry 08stairs 09hall 10front 11rear 12return'.split()
PROBE = '00help bend motion keys bloom'.split()
BATCH = 'r.Shadow.Virtual.NonNanite.SinglePassBatched'
COARSE = 'r.Shadow.Virtual.NonNanite.IncludeInCoarsePages'
QUALITY = ('r.ScreenPercentage', COARSE, 'r.Shadow.Virtual.Enable', 'r.AntiAliasingMethod',
           'sg.GlobalIlluminationQuality', 'sg.ShadowQuality', 'sg.ReflectionQuality', 'r.ReflectionMethod')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def frames(path, expected, case):
    # UE adds counters during capture. Only the final header includes all of them.
    with path.open(encoding='utf8') as stream:
        rows = csv.reader(stream)
        header = next(rows, [])
        require(all(header.count(k) == 1 for k in FIELDS), 'Missing or duplicate time counter')
        select = itemgetter(*(header.index(k) for k in FIELDS))
        data = np.empty((expected, len(FIELDS)))
        for i in range(expected):
            row = next(rows, [])
            require(len(row) >= len(header) and row[0] != header[0], f'Incomplete frame {i}')
            data[i] = select(row)
        last = next(rows, [])
        meta = next(rows, [])
        require(last[:len(header)] == header and meta[:2] == ['[HasHeaderRowAtEnd]', '1']
                and next(rows, None) is None, 'Frame count or CSV footer mismatch')
        require('[commandline]' in meta and '[config]' in meta
                and meta[meta.index('[config]')+1] == 'Development', 'Wrong CSV configuration')
        command = ','.join(meta[meta.index('[commandline]')+1:]).replace('\\', '/')
        require(f'/Review/{case}/session.log' in command and f'-csvCaptureFrames={expected}' in command,
                'CSV belongs to another capture')
    require(np.isfinite(data).all() and (data[:, 0] > 0).all() and (data[:, 1:] >= 0).all(),
            'Invalid frame time')
    return data


def read_run(folder, case):
    d = Path('Review') / case
    session = d / 'session.log'
    log = session.read_text(encoding='utf8', errors='replace')
    raw = (d/'input.txt').read_text(encoding='utf8')
    args = ast.literal_eval(raw.splitlines()[0].split(' ', 1)[1])
    require(Path(args[0]).parts[-2:] == (Path(folder).name, 'Astral.exe'), 'Wrong build')
    require(any(a.startswith('-abslog=') and Path(a[8:]).parts[-3:] == d.parts + ('session.log',)
                for a in args) and f'/Review/{case}/session.log' in log.replace('\\', '/'), 'Wrong log')
    require('LoadMap: /Game/Maps/L_Astral' in log and 'Set new viewmode:' not in log, 'Wrong map or debug view')
    require('LogExit: Exiting.' in log and re.search(r'exit (0|777003) False\s*\Z', raw), 'Missing exit')
    counts = re.findall(r'LogCsvProfiler: Display:\s+Frames : (\d+)', log)
    names = re.findall(r'Capture Ended\. Writing CSV to file : .*?([^/\\]+\.csv)', log)
    require(len(names) == len(counts) == 1 and f'-csvCaptureFrames={counts[0]}' in args, 'Bad capture log')
    paths = list((Path(folder)/'Engine/Saved/Profiling/CSV').glob(names[0]))
    require(len(paths) == 1, 'Missing CSV')
    path = paths[0]
    require(abs(path.stat().st_mtime-session.stat().st_mtime) < 30, 'Stale CSV')
    count = int(counts[0])
    require(0 < count <= path.stat().st_size // len(FIELDS), 'Invalid frame count')
    shots = [(float(v), n) for v, n in re.findall(r'([\d.]+) (?:printwindow|capture) (\w+)', raw)]
    probe = Path(folder).name in ('TestA','TestB','TestC') and '-NoHighDPI' in args
    require([n for _, n in shots] == (PROBE if probe else ROUTE), 'Incomplete route')
    require(all(a[0] < b[0] for a, b in zip(shots, shots[1:])), 'Capture order')
    settings = {}
    for key in (*QUALITY, BATCH):
        values = re.findall(re.escape(key) + r' = "([^"]+)"\s+LastSetBy:', log)
        if values:
            settings[key] = values[-1]
    if not probe:
        require(settings.get('r.ScreenPercentage') == '100', 'Unverified rendering resolution')
        require(all(k in settings for k in QUALITY), 'Missing quality settings')
        require(BATCH not in args[-1] or BATCH in settings, 'Missing batch setting')
    for _, name in shots:
        with Image.open(d/(name+'.png')) as im:
            require(im.size == ((1600,900) if probe else (1920,1080)), 'Wrong client size')
            im.verify()
    data = frames(path, count, case)
    t = data[:,0].cumsum()/1000
    require(t[-1] >= shots[-1][0]+.1, 'CSV ended before last capture')
    steady = data[(t > shots[0][0]-.35) & (t < shots[-1][0])]
    require(len(steady) >= 5 and (steady[:,1:] > 0).any(axis=0).all(), 'Missing steady data')

    def measure(sub):
        require(len(sub) >= 5, 'Insufficient samples at stop')
        f = sub[:,0]
        return dict(count=len(f), ms=f.mean(), fps=1000/f.mean(), p95=np.percentile(f,95),
                    p99=np.percentile(f,99), gpu=sub[:,1].mean(), game=sub[:,2].mean(),
                    render=sub[:,3].mean(), gt33=int((f>33.33).sum()), gt50=int((f>50).sum()))

    stops = {n:measure(data[(t>end-.68)&(t<end-.08)]) for end,n in shots}
    doc = dict(source=str(path), frames=len(data), seconds=t[-1], steady=measure(steady), stops=stops)
    return doc, np.c_[t,data], steady, settings, raw, log


def stats(folder, case):
    d = Path('Review') / case
    doc, rows, *_ = read_run(folder, case)
    np.savetxt(d/'frames.csv', rows, delimiter=',', header='elapsed,ms,gpu,game,render')
    (d/'perf.json').write_text(json.dumps(doc, indent=2))
    print(case, round(doc['seconds'],2), doc['steady'], [(n,round(s['gpu'],2)) for n,s in doc['stops'].items()])


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        stats(*arg.split('/'))
