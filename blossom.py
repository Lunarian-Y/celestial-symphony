from pathlib import Path
p=Path("filigree.py")
s=p.read_text().replace("start('Bowers')","""start('Bowers')
def drop(m,point,r,k):
 # Each calyx inclines in its local radial direction.
 ax=D(k*2.4)
 up=(Z+ax*.31).normalized()
 y=Z.cross(ax)
 x=y.cross(up)
 def row(a):
  return [point+up*(r*1.44*sin(a))+(x*cos(t)+y*sin(t))*r*cos(a) for t in (tau*i/6+k*.31 for i in range(6))]
 skin(m,[row(a) for a in (-1.45,-.71,0,.72,1.45)])""")
s=s.replace("bead(choice(['Bell','Orchid','Pink']),q+b*.17,.192*(1-k*.068),6,1.57)","drop(choice(['Bell','Orchid','Pink']),q+b*.143,.18*(1-k*.068),k+count*7+j*.17)")
s=s.replace("  for j in range(2):\n   leaf(base","  line(M,base-Z*.04,base+Z*.31,.05)\n  for j in range(2):\n   leaf(base")
s=s.replace("  for k in [1,-1]:\n   leaf(p","  line(G,p+X*.155,p+Z*1.05-X*.03,.106)\n  for k in [1,-1]:\n   leaf(p")
s=s.replace("leaf(b+t*.044","leaf(b+t*.044")
p.write_text(s)
