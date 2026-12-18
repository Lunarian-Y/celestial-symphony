from PIL import Image,ImageDraw
import numpy as np,json,math
from pathlib import Path
boxes=[{'clef':[74,177,448,723],'temple':[1160,10,1650,354],'galaxy':[6,4,469,174],'isle':[855,429,1138,782],'bend':[1370,458,1592,656]}, {'garden':[728,0,1670,724],'temple':[162,51,512,256],'staff':[0,450,1130,940]}, {'door':[894,138,1418,569],'lid':[542,0,1584,365],'stairs':[451,535,1670,940],'galaxy':[137,1,555,171]}]
out=[]
sheet=Image.new('RGB',(640,1080))
for i,b in enumerate(boxes,1):
 im=Image.open(f'Review/ref{i}.png').convert('RGB')
 sheet.paste(im.resize((640,360)),(0,360*(i-1)))
 pal=im.quantize(12).convert('RGB').getcolors()
 row=dict(size=im.size,aspect=im.width/im.height,rgb=sorted(pal,reverse=True),luma=np.percentile(np.asarray(im.convert('L')),[5,50,90,99]).tolist(),bounds=b)
 print(im.size,row['luma'])
 d=ImageDraw.Draw(im)
 for key,xy in b.items():
  d.rectangle(xy,outline='cyan',width=2);d.text(xy[:2],key)
 im.save(f'Review/marks{i}.jpg',quality=95)
 out.append(row)
sheet.save('tmp/refs.jpg',quality=91)
json.dump(out,open('Review/analysis.json','w'),indent=2)

