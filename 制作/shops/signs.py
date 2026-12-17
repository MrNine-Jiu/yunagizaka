"""Rebuild the original signs for the hillside shops. Requires Pillow and Yu Gothic Bold."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).parent
red='#F3482A'; tomato='#CC2738'; ink='#162034'; blue='#31314A'; gold='#FFD33C'; aqua='#20D1B5'; white='#FFF7E5';green='#16665B'
def paper(w,h,color):
    global im,d
    im=Image.new('RGB',(w,h),color)
    d=ImageDraw.Draw(im)
def caption(x,y,t,size,col=white,ja=False,bold=0):
    face='YuGothB.ttc' if ja else 'arialbd.ttf'
    font=ImageFont.truetype('C:/Windows/Fonts/'+face,size)
    x0,y0,x1,y1=d.textbbox((0,0),t,font=font)
    d.text((x-(x0+x1)/2,y-(y0+y1)/2),t,font=font,fill=col,stroke_width=bold)
def circle(x,y,r,c):
    d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def star(x,y,r,c):
    q=r*.26
    d.polygon([(x-r,y),(x-q,y-q),(x,y-r*1.3),(x+q,y-q),(x+r,y),(x+q,y+q),(x,y+r*1.3),(x-q,y+q)],c)
def disc(x,y,r):
    circle(x,y,r,ink)
    for k in [.96,.9,.83,.75,.65,.57]:
        a=int(r*k)
        d.ellipse((x-a,y-a,x+a,y+a),outline='#35364A',width=2)
    for a in [55,235]:d.pieslice((x-r+2,y-r+2,x+r-2,y+r-2),a,a+22,fill='#484960')
    circle(x,y,r*.4,red)
    circle(x,y,r*.16,gold)
    circle(x,y,r*.09,ink)
    star(x+r*.69,y-r*.68,r*.25,white)
def save(name):
    im.save(here/(name+'.png'),compress_level=4)
paper(1680,426,red)
d.polygon([(0,0),(412,0),(300,426),(0,426)],gold)
d.polygon([(365,316),(1680,316),(1680,392),(344,392)],ink)
disc(184,213,156)
caption(1027,179,'潮音レコード',186,ink,True,7)
caption(1015,166,'潮音レコード',186,white,True,5)
caption(1008,354,'S H I O N E    R E C O R D S    /    S I N C E   1 9 8 2',41,gold,False,1)
save('shione')
paper(1350,340,'#145851')
d.rectangle((18,18,1331,321),outline=gold,width=4)
d.ellipse((67,43,321,297),outline=white,width=9)
d.pieslice((106,111,251,242),0,180,white)
d.ellipse((222,174,267,212),outline=white,width=10)
d.rounded_rectangle((87,251,274,259),4,white)
for x in [150,180,210]: d.arc((x-10,91,x+7,151),70,280,fill=white,width=5)
caption(821,141,'純喫茶  なぎ',154,white,True,2)
caption(814,263,'H A N D   D R I P     +     H O T   C A K E S',35,gold)
save('cafe')
paper(1120,330,ink)
caption(560,74,'SHIONE   RECORDS',82,gold)
for i,(c,t) in enumerate([(aqua,'ROCK'),(red,'JAZZ'),(white,'POPS')]):
    d.rectangle((15+i*365,155,375+i*365,318),fill=c,outline=gold,width=11)
    caption(195+i*365,236,t,63,ink,False,1)
save('bands')
paper(352,1280,gold)
disc(176,178,147)
for i,c in enumerate('レコード'): caption(177,447+i*198,c,161,ink,True,4)
d.rectangle((0,1131,352,1280),red)
caption(176,1206,'LP + EP',70,white)
save('blade')
paper(360,590,red)
caption(180,74,'中古盤',87,white,True,3)
disc(180,274,136)
d.polygon([(0,465),(360,387),(360,527),(0,586)],gold)
caption(180,482,'SALE!',94,ink,False,2)
save('sale')
paper(360,590,aqua)
for i,c in enumerate([ink,red,gold,white,ink]):circle(180,199,150-i*28,c)
d.rectangle((0,204,360,397),aqua)
for i in range(7):
    p=25*i; d.line((0,262+p,107,228+p,230,292+p,360,245+p),fill=ink,width=10)
d.rectangle((0,427,360,590),ink)
caption(180,492,'NA GI',88,white)
caption(180,561,'SUMMER FESTIVAL',30,gold)
save('festival')
paper(360,590,ink)
d.rectangle((23,23,337,567),outline=gold,width=4)
for i in range(7):
    d.polygon([(69+i*36,350),(69+i*36,310-i*29),(94+i*36,285-i*29),(94+i*36,324)],(red,aqua,white,gold)[i%4])
caption(180,424,'JAZZ',90,white)
caption(180,511,'FEST  08/22',40,gold)
save('jazz')
paper(278,245,green)
circle(139,122,82,white);circle(139,122,77,green);circle(139,122,48,white);circle(139,122,15,gold)
save('noren')
