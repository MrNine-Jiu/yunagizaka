"""Original vectors for the station's house brand. Run on Windows with Pillow."""
from PIL import Image,ImageDraw,ImageFont
import math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
navy='#18223D'; jade='#10D8AE'; red='#EF442D'; gold='#FFDA50'; paper='#FFF9DA'
def start(w,h,c):
 global d,im
 im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im)
def save(k):
 im.save(k+'.png')
def txt(x,y,t,s,c=paper,en=False):
 f=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if en else 'YuGothB.ttc'),s)
 a,b,u,v=d.textbbox((0,0),t,font=f); d.text((x-(a+u)/2,y-(b+v)/2),t,font=f,fill=c)
def cat(x,y,s):
 def p(a,b):return (x+s*a,y+s*b)
 def oval(a,b,w,h,c):d.ellipse((*p(a-w,b-h),*p(a+w,b+h)),fill=c)
 def path(a,c):d.polygon([p(*q) for q in a],fill=c)
 def line(a,c,w):d.line([p(*q) for q in a],fill=c,width=max(1,int(s*w)),joint='curve')
 oval(0,0,115,115,navy)
 line([(100*math.cos(i/30*math.pi),100*math.sin(i/30*math.pi))for i in range(30,61)],jade,6)
 for k,c in [(-1,'#F56C2F'),(1,'#273453')]:
  path([(k*83,-18),(k*73,-95),(k*24,-65)],c)
  path([(k*69,-48),(k*67,-80),(k*43,-63)],'#FFA188')
 oval(0,0,86,68,paper)
 for k,c in [(-1,'#F56C2F'),(1,'#273453')]:
  path([(k*84,-8),(k*63,-52),(k*21,-69),(k*12,-65),(k*32,-27),(k*50,-17)],c)
  oval(k*46,17,11,7,'#FF9485')
  line([(k*(31+12*math.cos(i/15*math.pi)),-9*math.sin(i/15*math.pi))for i in range(16)],navy,6)
  line([(0,13),(k*5,19),(k*12,20),(k*17,16)],navy,5)
  for b in [-1,1]:line([(k*57,11+b*4),(k*78,11+b*9)],navy,4)
  oval(k*89,0,14,26,jade)
 oval(0,11,5,4,navy)
for n,col in enumerate([jade,red]):
 start(1440,176,navy)
 d.polygon([(0,0),(475,0),(345,176),(0,176)],col); d.polygon([(320,0),(380,0),(250,176),(190,176)],gold)
 cat(120,90,.75)
 txt(702,88,'MIKE',156,paper,True);txt(1090,90,'ソーダ',80,gold)
 d.rectangle((1260,15,1420,161),fill=col)
 txt(1340,59,'24h',66,navy,True);txt(1340,124,'冷たい',40,navy)
 save('marque'+str(n))
 start(800,400,col);d.polygon([(0,0),(440,0),(200,400),(0,400)],gold)
 d.polygon([(0,145),(800,30),(800,195),(0,310)],navy)
 txt(228,212,'しゅわっ！',72);txt(240,326,'MIKE   •   SODA',36,navy,True)
 cat(610,205,1.55)
 save('ad'+str(n))
 start(1344,48,paper)
 for i in range(12):
  txt(i*112+56,24,'¥ '+str(120+10*((i*3+n)%5)),32,navy,True);d.rectangle((i*112,0,i*112+3,48),fill='#E89069')
 save('price'+str(n))
start(768,1260,'#E8342B')
for i in range(0,766,15):d.line((i,0,i,1260),fill='#EF422D',width=3)
txt(384,95,'夕 凪 坂   ×   潮 音 レ コ ー ド',42)
d.ellipse((50,200,718,868),fill=gold)
cat(384,534,2.62)
for x,y in [(80,360),(675,720),(586,242)]:
 d.polygon([(x,y-65),(x+10,y-10),(x+42,y),(x+10,y+10),(x,y+65),(x-10,y+10),(x-42,y),(x-10,y-10)],fill=paper)
d.rectangle((0,906,768,1178),fill=navy)
txt(384,1000,'ネコと音楽',124,gold)
txt(384,1125,'YŪNAGIZAKA   /   SUMMER   08.22',34,paper,True)
txt(384,1218,'SHIONE RECORDS       +       MIKE SODA',26,paper,True)
save('concert')
start(512,512,'#11545B');txt(256,75,'リサイクル',50)
for i in range(3):
 a=i*math.pi*2/3
 d.polygon([(256+x*math.cos(a)-y*math.sin(a),290+x*math.sin(a)+y*math.cos(a))for x,y in [(-132,-36),(-65,-148),(-22,-148),(29,-60),(57,-78),(35,-2),(-43,-20),(-15,-36),(-44,-86),(-88,-10)]],fill=paper)
save('recycle')
start(1200,1560,'#151E31')
brands=[('柚子','#FFC11D',navy),('緑茶','#95BD47',navy),('珈琲','#8D4426',paper),('Cola','#D52631',paper),('雪','#BDEDF5','#0F5771'),('みかん','#F5861C',paper),('茶','#388954',paper),('ラムネ','#00868F',paper),('SODA','#2257AA',paper),('Kuro','#252433',gold),('Latte','#F9DDB0','#5B311E'),('桃','#FF8C97',paper)]
for i,(t,b,c) in enumerate(brands):
 x=i%4*300;y=i//4*520
 d.rectangle((x,y,x+299,y+519),fill=b)
 # Different bodies for soda, fruit, tea and canned coffee. All illustration is original.
 def circ(u,v,r,col):d.ellipse((x+u-r,y+v-r,x+u+r,y+v+r),fill=col)
 def leaf(u,v,w,k,col):
  d.polygon([(x+u,y+v),(x+u-w*k*.82,y+v-3),(x+u-w*k,y+v-30),(x+u-w*1.08*k,y+v-51),(x+u-w*.52*k,y+v-40)],col)
 if i in (0,5,11):
  circ(150,344,59,'#FFF7BB')
  if i!=11:
   for j in range(7):
    a=360*j/7
    d.pieslice((x+100,y+294,x+200,y+394),start=a+2,end=a+48,fill=('#F9A40D' if i==0 else '#F87114'))
   circ(150,344,11,'#FFFCDC')
  else:
   circ(135,345,39,'#FF5574');circ(165,345,39,'#F76685')
  leaf(163,303,52,-1,'#1A7649');leaf(147,299,38,1,'#60BA3D')
 elif i in (1,6):
  leaf(150,361,87,-1,c);leaf(158,368,84,1,c)
  d.line([(x+151,y+358),(x+166,y+290),(x+149,y+258)],fill=c,width=9)
  d.ellipse((x+122,y+278,x+172,y+324),fill=c)
 elif i in (2,9,10):
  d.ellipse((x+148,y+292,x+228,y+348),outline=c,width=9)
  d.chord((x+85,y+248,x+198,y+364),start=0,end=180,fill=c)
  d.ellipse((x+78,y+288,x+202,y+311),outline=c,width=7)
  d.ellipse((x+72,y+362,x+227,y+375),fill=c)
  for n in (-1,0,1):
   d.line([(x+140+21*n+5*math.sin(j*.35),y+255+j)for j in range(28)],fill=c,width=5)
 else:
  for u,v,r in [(48,244,18),(128,311,11),(212,313,25),(224,78,17),(92,355,22),(53,72,12),(239,236,10),(161,369,14)]:
   d.ellipse((x+u-r,y+v-r,x+u+r,y+v+r),outline=c,width=4)
  for z in (369,386):
   d.line([(x+j,y+z+9*math.cos(.044*j))for j in range(299)],fill=c,width=5)
 for j in [12,29,440,484,500]:d.line((x,y+j,x+299,y+j),fill=c,width=(5 if j==484 else 3))
 d.ellipse((x+122,y+54,x+178,y+110),outline=c,width=5)
 txt(x+150,y+83,'M',30,c,True)
 txt(x+150,y+184,t,84 if len(t)<=3 else 72,c,t.isascii())
 txt(x+150,y+415,'M I K E',31,c,True)
 txt(x+150,y+463,'YUNAGIZAKA   /   350 ml',17,c,True)
 # Simulated silkscreen glint that follows the front of the printed wrap.
 film=Image.new('RGBA',(300,520));a=ImageDraw.Draw(film)
 for j in range(300):
  v=.26*math.exp(-((j-43)/12)**2)+.118*math.exp(-((j-66)/45)**2)+.104*math.exp(-((j-271)/8)**2)
  a.line((j,0,j,520),fill=(255,246,213,round(v*255)))
 im.paste(film,(x,y),film)
save('drinks')
for j,t in enumerate(['新発売','夏限定']):
 start(412,166,navy)
 d.rounded_rectangle((4,4,407,161),14,fill=gold if not j else jade)
 txt(206,64,t,86,navy)
 txt(206,132,'MIKE   /   NEW' if not j else 'SUMMER   ONLY',25,navy,True)
 save('tag'+str(j))
start(472,156,'#83D49F')
txt(387,71,'円',66,'#20404B');txt(96,68,'金額',52,'#20404B')
txt(265,73,'0',106,'#174844',True)
d.rectangle((26,119,442,131),fill='#21505B')
save('lcd')
start(333,118,navy)
txt(166,59,'IC  /  タッチ',49,paper)
save('touch')
