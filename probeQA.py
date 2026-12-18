from pathlib import Path
p=Path.home()/'.agents/skills/blender-asset-qa/scripts/qa_check.py'
ns={'__file__':str(p),'__name__':'audit'}
s=p.read_text(encoding='utf8')
s=s.replace('    zf = _describe(zf_pairs)','    for i,j in sorted(zf_pairs):print("hit",i,j,tuple(round(k,3) for k in verts[tris[i][0]]))\n    zf = _describe(zf_pairs)')
s=s.replace('        bm_t.free()', '        for g in range(n_isl):\n            if vol[g] < -1e-9:print("inv",vol[g],tuple(round(v,4) for v in ref[g]),isl.count(g))\n        bm_t.free()')
exec(s,ns)
for name in ['SM_Filigree','SM_Bowers']:
 ns['run'](objects=[name],profile='game')
