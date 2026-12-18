from PIL import Image,ImageDraw,ImageFont
im=Image.new('RGBA',(1024,64));d=ImageDraw.Draw(im)
d.rounded_rectangle((1,1,1022,62),13,fill=(13,12,37,215),outline=(227,184,119,180))
f=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',18)
x=18
for i,t in enumerate(['星空乐谱回廊   ','WASD ','飞行   ','鼠标 ','转向   ','Q/E ','降升   ','Shift/Ctrl ','快慢   ','滚轮 ','调速   ','1–3 ','机位   ','Home ','复位   ','H ','隐藏   ','Esc ','退出']):
 d.text((x,30),t,anchor='lm',fill='#ffdb94' if i==0 or i%2 else '#f1eeff',font=f)
 x+=d.textlength(t,font=f)
print(x)
im.save('Art/Guide.png')
