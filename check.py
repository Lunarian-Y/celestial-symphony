from pathlib import Path
p=Path.home()/'.agents/skills/blender-asset-qa/scripts/qa_check.py'
ns={'__file__':str(p),'__name__':'audit'}
exec(p.read_text(encoding='utf8').replace('    zf = _describe(zf_pairs)','    for i,j in sorted(zf_pairs):print("hit",i,j,tuple(round(k,3) for k in verts[tris[i][0]]))\n    zf = _describe(zf_pairs)'),ns)
print(ns['run'](objects=[__import__('os').environ['CHECK']],profile='game'))
