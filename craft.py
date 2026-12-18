from pathlib import Path
def edit(p,*changes):
 p=Path(p);s=p.read_text()
 for a,b in changes:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s)
edit('detail.py',('*.097*r','*.042*r'),('skin(N,rows)','skin(N,[list(reversed(row)) for row in rows])'),('X*.066','X*.102'),('7.46','7.363'),('r*.32,r*.59','max(r*.32,1.37),r*.59'),('r*.54,.22','max(r*.54,1.68),.22'),('r*.982-Z','r*.982-Z'))
edit('model.py',(' skin(m,rows)\ndef bead',''' if (P[0]-P[-1]).length<.0002:
  rows[-1]=rows[0]
  skin(m,rows,False)
 else:skin(m,rows)
def bead'''))

