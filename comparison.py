from pathlib import Path
from PIL import Image,ImageOps,ImageChops,ImageFilter,ImageDraw
import json,numpy as np
D=Path('Review');shots=D/'Screenshots'
data=json.load(open(D/'analysis.json'))
out=[]
for i in range(1,4):
 ref=Image.open(D/f'ref{i}.png').convert('RGB')
 actual=Image.open(shots/f'{i:02}.png').convert('RGB')
 pair=Image.new('RGB',(3344,941))
 pair.paste(ref,(0,0));pair.paste(actual.resize(ref.size,Image.Resampling.LANCZOS),(1672,0))
 pair.save(D/f'Compare{i}.jpg',quality=95)
 ImageOps.grayscale(pair).resize((2000,563)).save(D/f'Values{i}.png')
 # Silhouette and high-contrast detail overlays. Cyan = reference, orange = runtime.
 def edges(im):
  a=ImageOps.grayscale(im.resize((1000,563))).filter(ImageFilter.GaussianBlur(2)).filter(ImageFilter.FIND_EDGES)
  return a.point(lambda k:min(255,k*8))
 a,b=edges(ref),edges(actual)
 Image.merge('RGB',(b,ImageChops.add(a,b,1.52),a)).save(D/f'Edges{i}.png')
 v=np.asarray(actual.convert('L'))
 out.append({'size':actual.size,'ref':data[i-1]['luma'],'runtime':np.percentile(v,[5,50,90,99]).tolist(),'luma>=250':float((v>=250).mean())})
for name in ['01','21home']:
 im=Image.open(shots/(name+'.png')).convert('RGB')
 assert min(np.asarray(im.convert('L')).mean(0)[-8:])>2
 if name=='01':start=im
 else:print('home abs mean',np.abs(np.array(im,dtype=float)-np.asarray(start)).mean())
print(out)
(D/'visual.json').write_text(json.dumps(out,indent=2))
