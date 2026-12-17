# -*- coding:utf-8 -*-
"""夕凪線・サインシステム | All lettering and vector artwork is rendered locally."""
import os,math,random
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
here=Path(__file__).resolve().parent
navy='#152037';red='#E9442C';jade='#008D79';gold='#FFC432';paper='#FFF6E9';light='#CCE8DB';ink='#151D34';steel='#465471'
def page(w,h,c=paper):
    global im,d
    im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im)
def save(name):
    im.save(here/(name+'.png'),compress_level=5)
@lru_cache(None)
def ff(n,f='jp'):
    p={'jp':'YuGothB.ttc','en':'arialbd.ttf','thin':'YuGothM.ttc','book':'arial.ttf','block':'ARIALNB.TTF','serif':'msmincho.ttc'}[f]
    return ImageFont.truetype('C:/Windows/Fonts/'+p,n)
def label(x,y,t,size,c=navy,stroke=0,font='jp'):
    f=ff(size,font);a,b,u,v=d.textbbox((0,0),t,font=f)
    d.text((round(x-(u+a)/2),round(y-(v+b)/2)),t,font=f,fill=c,stroke_width=stroke)
def en(x,y,t,size,c=navy,stroke=0):label(x,y,t,size,c,stroke,'en')
def disc(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def rect(x1,y1,x2,y2,c,r=0):d.rounded_rectangle((x1,y1,x2,y2),r,fill=c)
def path(points,c):d.polygon(points,c)
def vtext(x,y,txt,pitch,size,c=navy,stroke=0):
    for i,k in enumerate(txt):label(x,y+pitch*i,k,size,c,stroke)
def badge(x,y,sz,num):
    rad=sz/2
    rect(x-rad,y-rad,x+rad,y+rad,red,int(sz*.1))
    q=rad*.86
    rect(x-q,y-q,x+q,y+q,paper,int(sz*.05))
    en(x,y-.21*sz,'YN',int(sz*.218),navy,1)
    en(x,y+.16*sz,num,int(sz*.455),navy,int(sz*.008))
def bird(x,y,k):
    disc(x+51*k,y-49*k,28*k,red)
    path([(x+a*k,y+b*k) for a,b in [(-144,37),(-44,-43),(135,30),(-21,4),(-96,85),(-55,-4)]],jade)
def mark(x,y,k):
    for j in range(6):
        u=x+j*32*k
        path([(u,y),(u+23*k,y),(u+41*k,y-43*k),(u+18*k,y-43*k)],red if j<4 else jade)
# Primary 3.04:1 sign
page(1800,600)
path([(0,0),(277,0),(201,310),(0,310)],navy)
badge(122,131,194,'07')
for x,t in zip([575,866,1157],'夕凪坂'):label(x,119,t,205,navy,8)
label(867,263,'ゆうなぎざか',62,navy,2)
label(1582,104,'夕凪線',45,navy,2);en(1582,164,'YUNAGI  LINE',29)
mark(1474,249,1.07)
path([(0,306),(1563,306),(1677,365),(1563,425),(0,425)],jade)
path([(1600,306),(1680,306),(1795,365),(1680,425),(1600,425),(1715,365)],jade)
path([(817,306),(1058,306),(1005,425),(764,425)],red)
rect(0,425,1800,600,navy)
badge(92,509,125,'06');badge(1708,509,125,'08')
for x,jp,eng in [(315,'ちぐさ','Chigusa'),(1480,'みずはら','Mizuhara')]:
    label(x,477,jp,39,paper,1);en(x,542,eng,48,paper)
en(892,513,'Yūnagizaka',101,paper,1)
save('yunagizaka')
page(310,1470,navy)
badge(155,141,226,'07');rect(0,277,310,1470,paper)
vtext(155,385,'ゆうなぎざか',159,128,ink,4)
rect(0,1284,310,1470,jade);en(155,1371,'Yūnagizaka',40,paper)
save('post')
page(540,1050)
rect(0,0,540,138,navy);label(270,74,'夕 凪 線',65,paper)
bird(270,536,1.53)
rect(0,818,540,842,jade);rect(0,842,540,1050,navy)
label(270,910,'安全第一',58,paper);en(270,998,'YUNAGI    RAILWAY',30,gold)
save('postfront')
for j in [3,4]:
    page(1024,294)
    rect(0,0,243,294,navy)
    en(125,150,str(j),228,paper)
    label(588,86,('千草・東浜方面' if j==3 else '水原・白峰方面'),78,navy,2)
    en(600,193,('Chigusa  /  Higashihama' if j==3 else 'Mizuhara  /  Shiramine'),52,steel)
    rect(243,251,1024,294,red if j==3 else jade);mark(940,97,.34)
    save('track%d'%j)
page(1200,317,paper)
rect(20,25,200,194,navy,18)
rect(90,43,136,104,paper);path([(51,96),(173,96),(111,167)],paper)
label(413,109,'出口',147,navy,4)
label(837,114,'北口・南口',92,navy,2);mark(1078,143,.51)
rect(0,214,1200,317,navy);rect(0,211,1200,235,jade)
en(353,275,'Exit',49,paper);en(830,275,'North  &  South Gates',44,paper)
save('exit')
page(902,220,gold)
label(250,110,'出口',149,navy,3);en(646,110,'EXIT',135)
save('exitlight')
page(992,992,'#F2F4DD')
for i in range(60):
    a=math.tau*i/60
    r=392 if i%5==0 else 426
    d.line([(496+r*math.sin(a),496-r*math.cos(a)),(496+466*math.sin(a),496-466*math.cos(a))],navy,16 if i%5==0 else 6)
    if i%5==0:en(496+331*math.sin(a),496-331*math.cos(a),str(i//5 or 12),77,navy)
bird(496,356,.37)
en(496,661,'Y U N A G I',25,steel)
save('clock')
# LED modules
for tr in [3,4]:
    page(1616,580,'#111722')
    rect(0,0,28,137,red if tr==3 else jade);en(95,72,str(tr),91,paper)
    label(514,72,'千草・東浜方面' if tr==3 else '水原・白峰方面',75,paper)
    label(1170,72,'次の発車',44,light)
    en(1444,76,'NEXT TRAINS',40,light)
    for k in [142,352,572]:rect(0,k,1616,k+4,'#556076')
    for j in range(2):
        y=247+j*210
        rect(28,y-88,316,y+88,['#B74425','#1B655F'][j],9)
        label(171,y,['快速','普通'][j],92,paper,2)
        amber='#FFB23F'
        en(606,y,['17:26','17:32','17:29','17:36'][j+(4-tr)*2],142,amber)
        label(1051,y,[['青　葉','白　峰'],['東　浜','千　草']][4-tr][j],112,amber,2)
        label(1445,y,'12 両',93,'#C1ED97')
    for x in range(3,1616,6):d.line((x,147,x,572),'#26252D',1)
    for y in range(149,571,6):d.line((3,y,1615,y),'#292435',1)
    save('led%d'%tr)
# Passenger-facing stickers
for track in [3,4]:
  for i in range(1,14):
    page(656,388,'#F8F2E9')
    rect(0,0,655,112,red);en(130,59,'0'+str(track),84,paper)
    label(432,55,'乗車位置',53,paper)
    rect(0,112,655,388,navy)
    en(87,206,str(5+(i-1)//4),123,paper);label(214,210,'号車',52,paper)
    en(394,206,str(1+(i-1)%4),123,paper);label(542,209,'番ドア',48,paper)
    for j in range(6):rect(44+j*99,313,85+j*99,325,paper)
    save('mat%d-%02d'%(track,i))
  page(464,230,navy);rect(0,0,119,230,jade)
  en(62,108,str(track),114,paper);label(294,80,'二列整列',64,paper,1)
  en(291,163,'PLEASE  LINE  UP',31,paper);save('queuing%d'%track)
page(324,1296,paper)
rect(0,0,324,17,red);bird(162,200,.84)
rect(0,326,324,362,jade);vtext(162,487,'夕涼み',208,145,navy,4)
rect(0,1099,324,1296,red)
label(162,1195,'夕凪坂',69,paper,2);save('breeze')
page(1100,400,navy)
rect(0,0,120,400,gold)
rect(42,70,78,223,ink);path([(9,210),(111,210),(60,298)],ink)
label(440,138,'北口・南口',113,paper)
en(433,293,'NORTH & SOUTH GATES',44,light)
for i in range(4):rect(733+i*75,290-i*62,818+i*75,315-i*62,paper)
save('steps')
page(812,1256,'#13294B')
# Poster for the late-summer night market, drawn as a four-color screenprint.
for z in range(1256):
    a=z/1256
    d.line((0,z,812,z),(int(18+113*a),int(29+49*a),int(67+49*a)))
rng=random.Random(362)
for i in range(90):
    x=rng.randrange(812);y=rng.randrange(860);r=rng.choice([2,2,3,5]);disc(x,y,r,paper)
for x,y,r,col in [(106,692,212,'#FF9868'),(635,442,280,'#FFCE64'),(593,809,143,'#55E6CF'),(344,348,161,'#FF777C')]:
    for j in range(109):
        a=rng.uniform(0,math.tau);l=r*rng.uniform(.45,1.04)
        pts=[]
        for k in range(6):
            v=(.39+.113*k)
            pts.append((x+math.cos(a)*l*v,y+math.sin(a)*l*v+.25*l*v**2))
        d.line(pts,fill=col,width=rng.randint(1,4));disc(*pts[-1],rng.choice([1,2,3,4]),paper)
label(406,127,'夕凪夏まつり',106,paper,2);en(406,246,'Y U N A G I    •    N I G H T    M A R K E T',28,'#FFCB4C')
for x in range(0,830,28):
    ht=rng.randint(782,905)
    rect(x,ht,x+33,1299,'#121D38')
    for t in range(ht+12,988,14):rect(x+5,t,x+15,t+4,rng.choice([red,gold,steel]))
rect(0,975,812,1256,'#E9412E')
en(248,1090,'8.22',168,paper,2);label(614,1051,'夕凪海岸',68,paper,1)
en(610,1148,'17:00 — 21:00',42,paper);en(407,1211,'YUNAGI RAILWAY      +      SHIONE RECORDS',29,paper)
save('festival')
page(812,1256,gold)
disc(407,466,361,ink)
for r in range(185,354,26):d.ellipse((407-r,466-r,407+r,466+r),outline=steel,width=5)
disc(407,466,161,red);disc(407,466,63,paper);disc(407,466,42,navy)
for i in [1,2]:
    a=math.pi*i+.55
    path([(407+r*math.cos(a+q),466+r*math.sin(a+q)) for r,q in [(182,0),(343,0),(343,.15),(182,.05)]],steel)
for x,y in [(671,231),(147,618),(702,316)]:
    k=58 if y!=316 else 27
    path([(x+k,y),(x+8,y+8),(x,y+k*1.6),(x-8,y+8),(x-k,y),(x-8,y-8),(x,y-k*1.6),(x+8,y-8)],paper)
label(405,937,'夏の音盤市',126,navy,4)
rect(0,1059,812,1256,jade)
en(407,1123,'SHIONE  RECORDS',67,paper);en(407,1201,'AUG. 22   —   SUMMER   PICKS',36,paper)
save('records')

for i,(color,name,eng) in enumerate([(jade,'海辺書房','UMIBE  BOOKS'),('#B94D35','夕浜写真館','YUHAMA  PHOTO'),('#326181','潮風堂','SHIOKAZE'),('#D75528','若葉薬局','WAKABA'),('#24353D','渡辺時計店','WATCH  REPAIR'),('#27866F','夕凪商店','YUNAGI')]):
    page(1224,164,color)
    rect(24,17,152,143,paper,64)
    disc(88,80,51,color);en(88,81,eng[0],74,paper)
    label(487,83,name,104,paper,2);en(997,81,eng,41,paper)
    save('store%d'%i)
