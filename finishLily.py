from pathlib import Path
exec(Path('edition.py').read_text().split("patch('detail.py'")[0])
patch('layout.py',('-13.2,112','-11.9,105.5'),('17.34,4.39','21.3,8.25'))
patch('model.py',(' idx=len(verts);faces' if False else ' idx=len(verts);verts.extend',""" if obj in ('Filigree','Bowers','Inlay'):
  local=[V(p)-V(P[0]) for p in P]
  volume=sum(local[f[0]].dot(local[f[k]].cross(local[f[k+1]])) for f in F for k in range(1,len(f)-1))
  if volume<0:F=[f[::-1] for f in F]
 idx=len(verts);verts.extend"""))
patch('filigree.py',('leaf(b-v*.63-X*.16','leaf(b+t*.044*sign-v*.63-X*.16'),('leaf(p,Y*k*1.31','leaf(p+Y*.077*k,Y*k*1.31'),('root=tip+Z*.12','root=tip+Z*.12+w*(count-.5)*.104'),('b=D(k*2.39)','b=D(k*2.39+count*1.21)'),('U(2,34),U(-32,-14)','U(5,27),U(-28,-21)'),('star(o,U(.22,.69),L,8','star(o,U(.34,.49),L,4'),('start(\'Bowers\')',"""start('Bowers')
i,d,r=isles[9];p=V(sample(i,d))+V((-r*.3,-1.36,6.64))
rows=[]
for i in range(29):
 t=i/28
 v=-X*.46-Y*.89
 q=p+v*t*3.66+Z*(.28*sin(tau*t)-.71*t)+X*.33*sin(pi*t)
 w=Z*(.66*(1-t)**.65+.018);n=(X*.89-Y*.46)*.06
 rows.append([q-n-w,q+n-w,q+n+w,q-n+w])
skin(N,rows)
for j in (0,3):tube(G,[row[j] for row in rows],.046,6)
for i,row in enumerate(rows[3::6]):
 star((row[0]+row[3])*.5-X*.043,.31-.055*i,G,4,v,Z)
"""))
patch('perf.py',('39,.273','39,.241'))
patch('level.py',("title_dir='Lily'","title_dir='Cantabile'"))
patch('manifest.py',("('Lily' if","('Cantabile' if"))
patch('bp.py',("'Pilot','Dress'","'Pilot','Dress','ConcertTour'"))
patch('lily.py',("['Lily','Dress']","['Final','ConcertTour']"))
patch('rebuild.ps1',("AstralModeLily","AstralModeFinal"))

