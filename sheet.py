from PIL import Image,ImageDraw
from pathlib import Path
import sys
d=Path('Review')/sys.argv[1]
files=sorted(d.glob('*.png'))
n=int(sys.argv[2]);w=int(sys.argv[3]);h=w*9//16
out=Image.new('RGB',(w*n,h*((len(files)+n-1)//n)))
for i,f in enumerate(files):
 im=Image.open(f).convert('RGB').resize((w,h))
 ImageDraw.Draw(im).text((0,h-13),f.stem,fill='yellow')
 out.paste(im,(w*(i%n),h*(i//n)))
out.save('tmp/'+sys.argv[1]+'.jpg',quality=93)
