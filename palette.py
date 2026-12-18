# sRGB, metal, roughness, intrinsic radiance
pal={
'Gold':('f7b860',1,.23,.44),'Satin':('e6a354',1,.39,.24),'Bronze':('a75728',1,.4,.15),
'Blue':('282961',0,.19,.51),'Jet':('170f26',0,.14,.18),'Pearl':('e8d2c9',0,.29,.23),'Stone':('aaa3c7',0,.43,.21),'Tile':('78689c',0,.44,.27),
'Light':('ffb644',0,.3,3.4),'Lumen':('ffce74',0,.2,7),'Ice':('9cafff',0,.14,1.1),'Glass':('baa6ff',0,.17,.92),
'Ray':('ffae49',0,.18,1.35),'Moon':('cfbbff',0,.19,.86),'Veil':('ffce86',0,.15,1.8),
'Leaf':('54713b',0,.56,.32),'Jade':('92a853',0,.57,.35),'Fir':('254c38',0,.58,.31),
'Petal':('fff1f5',0,.48,.75),'Orchid':('ac70f0',0,.52,.7),'Pink':('fbacce',0,.42,.61),'Bell':('7961c7',0,.46,.5),
'Wood':('79412f',0,.4,.26),'Dust':('ffbf58',0,.36,6),'Star':('fff0ce',0,.1,8),'Comet':('b3dfff',0,.1,4),'Sky':('ffffff',0,1,1),
'Fiddle':('99451b',0,.31,.34),'Bass':('712913',0,.3,.36),'Harp':('ffc15d',1,.26,.72),'Horn':('ffb441',1,.2,.7),'Note':('ffd66c',1,.23,2.3)}
def rgb(k):return [(int(pal[k][0][i:i+2],16)/255)**2.2 for i in (0,2,4)]

for m in ['Fiddle','Bass','Harp','Horn']:
 pal[m+'Rim']=('ffda75',1,.24,1.27)
 pal[m+'Ink']=('250e16',0,.22,.075)

pal['Ripple']=('ffe6a1',0,.32,3)
