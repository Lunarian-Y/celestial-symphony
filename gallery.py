from pathlib import Path
import json,hashlib
from PIL import Image, ImageFont, ImageDraw
import numpy as np
D=Path('Review')
names='全景 回廊近景 神殿入口 高音谱号正面 高音谱号背面 起始花园 谱线弯道 谱线底面 水晶花园 浮岛底部 神殿侧面 神殿背面 琴盖上方 琴键阶梯 演奏厅 琴盖内侧 悬浮乐器 回望起点'.split()
sheet=Image.new('RGB',(1952,6*411+12),'#0b0c24')
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',20)
d=ImageDraw.Draw(sheet)
record={}
for n,name in enumerate(names):
 p=D/'Screenshots'/f'{n+1:02}.png'
 assert p.stat().st_mtime>Path('Windows/Astral/Content/Paks/Astral-Windows.pak').stat().st_mtime
 im=Image.open(p).convert('RGB')
 assert im.size==(1920,1080)
 l=np.array(im.convert('L'))
 record[p.name]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'mean':l.mean(),'minColumn':l.mean(axis=0).min(),'minRow':l.mean(axis=1).min()}
 x=12+646*(n%3);y=12+411*(n//3)
 sheet.paste(im.resize((636,358),Image.Resampling.LANCZOS),(x,y))
 d.text((x+6,y+366),f'{n+1:02}   {name}',font=font,fill='#f6d6a0')
sheet.save(D/'Views.jpg',quality=94,subsampling=0)
(D/'views.json').write_text(json.dumps(record,indent=2))
print(min(r['minColumn'] for r in record.values()),min(r['minRow'] for r in record.values()))
a=Image.new('RGB',(1500,3*422))
for i in range(3):a.paste(Image.open(D/f'Compare{i+1}.jpg').resize((1500,422),Image.Resampling.LANCZOS),(0,i*422))
a.save(D/'Comparisons.jpg',quality=96,subsampling=0)

