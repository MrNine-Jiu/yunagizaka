"""Seaward side of Yūnagizaka | the August cloud bank, towers, rail electrification and main street."""
rng=random.Random(81339)
uni=rng.uniform;pick=rng.choice
ink='24233C';blue='393E60';iron='505477';stone='8185A4';glint='C1BBC3';warm='E5CED0'
lake='138270';leaf='26B38D';smoke='64596C';plum='70425B';wine='933743';clay='B24E42'
gold='FDC427';hot='E5422C'
cable='352739'
windows=['64557A','524B69','636380','675875','797F9B','514F70','626480','9E8895','7D738C','696784']
tops=['D8C5BB','D5BED1','948EA8','9D95AC','D9B4AB','978DA8','C7B7B4','B3989A','B8B0BA']
def chain(pts,r,c,n=8):
    for a,b in zip(pts,pts[1:]):rod(a,b,r,c,n)
def wire(start,end,sag=.58,r=.023,col=cable,n=14):
    p=Vector(start);q=Vector(end)
    chain([p.lerp(q,i/n)-Vector((0,0,4*sag*(i/n)*(1-i/n))) for i in range(n+1)],r,col,6)
def rim(center,r,z,color,thick=.02,n=12):
    x,y=center
    chain([(x+r*cos(2*pi*i/n),y+r*sin(2*pi*i/n),z) for i in range(n+1)],thick,color)
group('天幕 | 八月の入道雲')
radius=418.
def sky(t,z):
    ang=-2.7+5.2*t
    return (radius*sin(ang),8+radius*cos(ang),1.61+radius*z)
for j in range(264):
    u=j/264;v=(j+1)/264
    uvquad([sky(u,-.395),sky(v,-.395),sky(v,1.065),sky(u,1.065)],ROOT/'sky'/'August.png',((u,0),(v,0),(v,1),(u,1)),-1.224)
group('天幕 | 陽炎')
sunpos=Vector(sky((.51+2.7)/5.2,.2))
v=sunpos-Vector((0,8,1.61))
rod(sunpos-.019*v,sunpos-.018*v,8.72,glow('FFF7D1',-4.7),128)
group('遠景 | 岬の電波塔')
def tower(x,y,z,scale):
    def pt(t):return (x+scale*t[0],y+scale*t[1],z+t[2]*scale)
    def bar(a,b,r,c):rod(pt(a),pt(b),scale*r,c)
    white='FFDECA';orange='E4553B'
    for j in range(4):
        def leg(j,f):
            wid=1.55*(1-f/21)**2+.107
            return (cos(j*pi*.5+.47)*wid,sin(j*pi*.5+.47)*wid,f)
        for i in range(18):
            c=[orange,white][(i//3)%2]
            bar(leg(j,i),leg(j,i+1),.089,c)
            bar(leg(j,i),leg(j+1,i),.045,c)
            bar(leg(j,i),leg(j+1,i+1),.03,c)
            bar(leg(j+1,i),leg(j,i+1),.03,c)
    for h,r in [(9.3,1.55),(14.67,.823),(16.12,.34)]:
        for rz,f,hz,col in [(-.294,.789,.34,orange),(-.058,1,.147,white),(.148,.87,.263,blue),(.27,1.05,.088,orange),(.345,.79,.084,white)]:
            cyl(pt((0,0,h+rz)),r*f*scale,hz*scale,col,'Z',18)
        rim((x,y),r*scale,h*scale+z,glow('FF9450',1.24),.045*scale,16)
    for j in range(8):
        cyl(pt((0,0,18+j*.63)),(.17-.02*j)*scale,.632*scale,[orange,white][j%2],'Z',8)
    # Lantern windows, aerial receivers and a mounted service gallery.
    for j in range(32):
        a=math.tau*j/32
        for zt,rd in [(9.3,1.55),(14.67,.823)]:
            rwall=rd*.87
            bar((rwall*cos(a),rwall*sin(a),zt-.064),(rwall*cos(a),rwall*sin(a),zt+.27),.015,orange if j%4==0 else 'C8ADB4')
            if j%4==0:
                a2=a+math.tau*.0625
                bar((rwall*cos(a),rwall*sin(a),zt+.29),(rwall*cos(a2),rwall*sin(a2),zt+.29),.011,'FFE3B2')
    for j in range(4):
        a=j*pi/2
        bar((.21*cos(a),.21*sin(a),16.2),(.21*cos(a),.21*sin(a),17.71),.045,'E4CFD1')
        bar((1.47*cos(a),1.47*sin(a),9.42),(1.47*cos(a),1.47*sin(a),9.784),.019,orange)
    ball(pt((0,0,22.745)),(.112*scale,)*3,glow('FF3523',-2.18),12)
    box((x,y,z-1.76),(18.4,18.4,3.52),'AD998D',.11)
    box((x,y,z-.25),(18.9,18.9,.69),stone,.1)
    for j in range(4):
        a=j*pi*.5+.47
        cyl((x+1.58*scale*cos(a),y+1.58*scale*sin(a),z+.557),1.868,1.41,'ACA5A1','Z',10)
# The broadcast site stands 230 m away on a separate municipal block.
tower(99.41,229.16,-.79,3.189)
group('遠景 | 塔のある街')
def fence(x,y,z,w,h,c,posts=6):
    for u in [z+.09,z+h]:
        box((x,y,u),(.061,w+.03,.063),c)
    for i in range(posts+1):
        box((x,y+(i/posts-.5)*w,z+h/2),(.05,.054,h),c)
def highrise(x,y,w,d,h,steps,detail=True):
    if -15.6<x<=1.5 and y>51.:
        x-=18.8
    if 1.5<x<22.45 and y>53:
        if x<14.:x+=24.7;y+=29.;h*=.76
        else:x+=12.3;y+=9.
    elif x>4.3:x+=8.4
    hue=pick(tops)
    low=-4.3
    top=pick([ink,iron,stone,glint])
    box((x,y,h*.5+low*.5),(w,d,h-low),hue,.079)
    box((x,y,h-.044),(w+.267,d+.267,.274),top,.034)
    if detail:
        box((x,y,h+.717),(w*.47,d*.74,1.56),stone)
        for j in range(rng.randint(1,4)):
            xx=x+uni(-w*.31,w*.31);yy=y+uni(-d*.31,d*.31)
            ht=uni(.55,2.441)
            cyl((xx,yy,h+1.487+ht*.5),.053,ht,blue,'Z',8)
            box((xx,yy,h+1.487+ht*.827),(.91,.023,.059),iron)
        fence(x-w*.49,y,h,d*.933,uni(.52,.785),iron,5)
    flr=uni(2.24,3.287)
    nx=max(3,int(w//1.395))
    ny=max(3,int(d//1.352))
    kind=rng.randint(0,3)
    light=pick(windows)
    side=-1 if x>1 else 1
    for j in range(steps):
        z=h-.954-flr*j
        if z<low+.84:break
        for f in range(nx):
            c=light if rng.random()>.21 else pick(windows+[warm])
            ww=w*.793/nx
            box((x+(f-(nx-1)*.5)*w*.89/nx,y-d*.5-.035,z),(ww,.09,1.31 if kind%2 else .92),c)
        for f in range(ny):
            c=light if rng.random()>.21 else pick(windows+[warm])
            px=x+side*(w*.5+.026);py=y+(f-(ny-1)*.5)*d*.91/ny
            ww=d*.682/ny;hh=1.238 if kind!=2 else .858
            box((px,py,z),(.074,ww,hh),c)
            if abs(x)<32 and abs(y)<40:
                box((px+.037*side,py,z-hh*.5),(.245,ww+.134,.067),stone,.008)
                box((px+.055*side,py,z+.169),(.052,ww+.033,.034),blue)
                box((px+.052*side,py-.092,z),(.046,.04,hh),iron)
                box((px+.048*side,py,z+.5*hh-.066),(.024,ww,.119),glint)
                if (j*5+f*3+int(x))%8==0:
                    box((px+.046*side,py-.152,z-.2),(.014,ww*.602,.538),glow('FFCD94',.42))
        if abs(x)<32 and abs(y)<40:
            box((x+side*(w*.5+.073),y+d*.469,z),(.139,.165,flr+.002),top)
            cyl((x+side*(w*.5+.165),y+d*.469,z),.068,flr+.002,stone,'Z',10)
            box((x+side*(w*.5+.151),y+d*.469,z-.15),(.192,.196,.094),blue)
            if kind%2==0:
                box((x+side*(w*.5+.061),y,z-.861),(.173,d-.163,.091),top)
        if kind==2 or kind==0:
            box((x,y-d*.5-.19,z-.74),(w-.42,.436,.17),glint)
            box((x,y-d*.5-.29,z-.516),(w-.54,.102,.376),hue)
        if kind==1:
            box((x+side*w*.5,y,z-.713),(.57,d-.46,.103),top)
            box((x+side*(w*.5+.26),y,z-.531),(.13,d-.62,.467),hue)
# Skyline silhouette with a window left in front of the sun.
for i in range(18):
    x=-76+i*8.84
    y=uni(70.,99.)
    h=uni(9.,26.)
    if 16<x<56:h*=.473
    highrise(x,y,uni(6.52,9.885),uni(7.62,11.34),h,7,True)
for i in range(14):
    y=-32+i*7.6
    h=uni(5.6,17.1)
    if y>34:h=uni(6.61,10.45)
    highrise(-25,y,uni(5.75,9.12),uni(6.37,8.15),h,6,False)
for i in range(11):
    y=-11+i*7.56
    h=uni(7.212,13.66) if y<24 else uni(3.422,6.37)
    highrise(32.6+uni(-2.,6.),y,uni(8.47,11.14),uni(6.48,8.27),h,6,True)
for x,y,w,d,h in [(14.,56.,9.6,7.,6.42),(9.4,67.,8.42,8.61,9.66),(-6.17,76.64,12.4,12.8,6.18),(-13.86,55.3,6.68,9.,12.012),(21.2,43.54,7.536,7.522,4.25),(24.6,26.41,6.286,8.9,4.15),(24.41,15.92,6.403,9.66,6.022),(28.17,5.175,6.789,7.,8.568),(20.39,32.76,8.565,7.926,5.456),(16.1,4.614,7.533,7.6,6.615),(15.6,-5.53,6.042,8.55,7.44)]:highrise(x,y,w,d,h,5,True)
group('商店街 | 日用品店、书局与公寓')
def shop(x,y,w,h,k):
    c=pick(['BF806E','E5BFA9','9AB4A5','DD9E8E','E7BC9E','669C9E','B9ABB2','D4CDC7'])
    trim=pick([plum,clay,lake,blue,'A97D62'])
    roof=pick([blue,iron,plum,smoke])
    front=-4
    box((x+3.6,y,(h+front)*.5),(7.2,w-.03,h-front),c,.04)
    box((x+3.55,y,h),(7.488,w+.05,.214),roof)
    for f in [-1,1]:
        box((x-.076,y+f*(w/2-.142),h/2-2),(.214,.163,h+3.93),trim,.012)
        cyl((x-.19,y+f*(w/2-.162),h/2-2),.053,h+3.887,iron,'Z',8)
    for z in [h-1.197,h-3.584,h-6.09]:
        if z<-3.76:continue
        ct=int(w//1.391)
        for j in range(ct):
            y2=y+(j-(ct-1)/2)*(w-.716)/ct
            span=(w-.716)/ct-.116
            box((x-.032,y2,z),(.14,span,1.48),roof)
            box((x-.112,y2,z),(.079,span-.112,1.351),pick(windows+[warm,blue]))
            box((x-.152,y2,z+.32),(.028,span-.06,.043),roof)
            box((x-.16,y2+.131,z),(.036,.049,1.37),roof)
        box((x-.184,y,z-.781),(.48,w-.56,.166),trim,.019)
        if k%2==0:fence(x-.424,y,z-.716,w-.62,.61,blue,ct*2)
    if k%3:
        fence(x+.32,y,h+.13,w-.57,.739,blue,6)
        for i in range(2):
            box((x+1.11,y+(i-.5)*1.386,h+.59),(.764,1.125,.941),glint,.024)
            cyl((x+.717,y+(i-.5)*1.386,h+.59),.36,.086,iron,'X')
            for q in range(3):box((x+.665,y+(i-.5)*1.386,h+.59),(.04,.71,.034),stone,0,(pi*q/3,0,0))
    if k%3==2:
        box((x+1.44,y+.127,h+.561),(2.83,w*.74,1.11),glint)
        box((x+1.44,y+.125,h+1.087),(2.975,w*.783,.171),roof)
    aw=pick([hot,lake,'8E3853','314A79'])
    for j in range(13):
        yy=y+(j-6)*(w-.27)/13
        col=aw if j%2 or k%2 else 'FCE7C6'
        box((x-.721,yy,-1.004),(1.515,(w-.27)/13,.081),col,.009,(0,-.236,0))
        box((x-1.45,yy,-1.283),(.089,(w-.27)/13,.244),col,.014)
    if k<6:
        box((x-.236,y,-.313),(.421,w-.67,.816),trim,.019)
        decal((x-.45,y,-.312),w-.796,.714,'-X',ROOT/'signs'/('store%d.png'%k),.146)
    for f in [-1,1]:
        box((x-.417,y+f*(w*.5-.287),-.878),(.72,.287,4.717),trim)
        box((x-.792,y+f*(w*.5-.287),1.271),(.05,.289,.065),glint)
    box((x-.819,y,-3.896),(1.722,w-.06,.199),stone)
for n,(xx,yy,ww,hh) in enumerate([(19.29,31.81,6.32,3.145),(18.992,38.26,6.58,3.639),(19.207,44.616,6.132,3.211),(19.462,50.68,6.,4.173),(19.08,57.05,6.74,3.466),(19.377,9.82,7.79,3.752)]):
    shop(xx,yy,ww,hh,n)
# A long, unbroken row of shops, behind a two-lane street and a generous pavement.
for j in range(10):
    xx=19.284+uni(-.346,.674);yy=63.797+j*6.76;hh=uni(3.217,5.1)
    shop(xx,yy,6.76,hh,(j+1)%6)
    if j%2==1:
        highrise(24.117,yy,6.833,6.412,hh+uni(1.1,4.2),4)
shop(19.189,2.871,6.06,3.398,4)
box((3,34,-4.542),(127,228,.918),'56536D')
box((11.06,43,-4.139),(7.8,179,.18),'5B5C72')
for x,w in [(6.663,1.02),(16.907,4.17)]:
    box((x,43,-4.077),(w,179,.287),'9D96A0')
    for t in range(-8,79):
        box((x,t*1.717,-3.928),(w-.052,1.705,.025),pick(['A6A1AF','A99EA8','A9A1A9','A8A3B0']))
for x in [7.16,14.82]:
    for j in range(-9,84):
        box((x,j*1.633,-3.989),(.193,1.623,.188),'CEBDB7',.017)
    box((x+.318*(1 if x<8 else -1),43,-4.042),(.079,179,.011),warm)
for j in range(-11,37):
    if 24<4*j<32:continue
    box((10.99,j*4,-4.041),(.091,2.223,.014),'E8B643')
for x in range(9):
    box((7.947+x*.764,28.99,-4.041),(.396,2.921,.015),warm)
group('商店街 | 路灯、招幟与自行车')
planters=[]
for j in range(15):
    y=19.3+j*6.39
    x=17.55
    y+=.721*sin(j*4.51)
    # A coloured banner on a cantilever rod.
    if j not in (0,1):
        cyl((x,y,-1.83),.029,4.213,iron,'Z',8)
        rod((x,y,.277),(x,y+.81,.277),.029,blue,8)
        box((x,y+.384,-.396),(.048,.657,1.311),pick([wine,leaf,lake,clay]))
        decal((x-.027,y+.384,-.396),.621,1.195,'-X',ROOT/'shops'/('sale.png' if j%2 else 'festival.png'),.236)
    # Patchwork of second-storey windows, window boxes and roof signs.
    if j>=2:
        xx=18.76
        for d in [-1,1]:
            wy=y+d*1.395
            box((xx,wy,.163),(.373,1.45,.325),'935345',.038)
            box((xx,wy,.264),(.438,1.493,.062),'C6794C',.022)
            box((xx,wy,.327),(.344,1.395,.03),'492F36')
            for z1 in [-.426,.426]:
                box((xx,wy+z1,.04),(.653,.049,.104),iron)
            for l in range(6):
                planters.append((j,xx-.02,wy+(l-2.5)*.228,uni(.332,.5),pick(['187354','279A56','7DA053'])))
        bx=18.986
        box((bx,y-2.37,1.49),(.24,.43,1.97),pick([plum,clay,lake]),.035)
        for h in [1.028,1.389,1.75,2.111]:
            box((bx-.124,y-2.37,h),(.05,.247,.212),glow('FFE3BB',.692))
        for h in [1.072,2.217]:
            box((bx+.35,y-2.37,h),(.772,.083,.093),iron)
for j,y in enumerate([10.883,26.199,41.632,53.379,69.104,82.436]):
    x=15.6
    cyl((x,y,-1.25),.064,5.398,iron,'Z',12)
    for z,rr,h,col in [(-3.578,.143,.618,blue),(-3.13,.111,.23,glint),(1.37,.13,.141,blue),(1.572,.213,.321,glow('FFDE9E',1.422)),(1.79,.294,.131,blue),(1.899,.109,.142,iron)]:
        cyl((x,y,z),rr,h,col,'Z',12)
    for sign in [-1,1]:
        rod((x,y+sign*.181,1.401),(x,y+sign*.192,1.747),.018,iron,6)
for y in (16.98,28.312,28.994,42.11,49.21,65.92):
    x=16.7
    for h in [-.534,.534]:
        for i in range(20):
            def point(j):return (x,y+h+.346*cos(j*math.tau/20),-3.561+.346*sin(j*math.tau/20))
            rod(point(i),point(i+1),.023,ink,6)
            if i%2:rod((x,y+h,-3.561),point(i),.0042,stone,4)
    for c,d in [((-.534,.0),(.06,0)),((-.534,.0),(-.133,.449)),((.06,0),(-.153,.533)),((.06,0),(.41,.473)),((-.153,.49),(.403,.56)),((.534,.0),(.377,.779))]:
        rod((x,y+c[0],-3.561+c[1]),(x,y+d[0],-3.561+d[1]),.022,clay,6)
    box((x,y-.153,-2.974),(.162,.221,.063),ink,.027)
    rod((x-.24,y+.392,-2.786),(x+.24,y+.392,-2.786),.018,steelblue:='708599')
# Overhead lines are separated by function and by depth.
group('架線 | 接触线与腕木')
positions=[-19.88,-2.71,13.03,37.69,57.23,78.98,100.71,122.23,144.587]
for i,(y,end) in enumerate(zip(positions,positions[1:])):
    x=5.96
    cyl((x,y,3.2),.117,6.94,iron,'Z',16)
    for z in [.09,.45,3.361,4.973,5.947,6.56]:
        cyl((x,y,z),.138,.087,blue,'Z',12)
    box((x-.911,y,5.933),(2.37,.09,.103),blue,.014)
    rod((x,y,4.99),(x-1.866,y,5.932),.031,blue)
    rod((x,y,6.48),(x-2.047,y,5.93),.017,blue)
    for k in range(4):
        cyl((x-1.764,y,5.997+k*.068),.079,.035,glint,'Z',10)
    cyl((x-1.764,y,6.086),.028,.37,iron,'Z',10)
    rod((x-.247,y,5.159),(x-1.664,y,5.159),.028,iron)
    rod((x-.247,y,5.159),(x,y,5.001),.028,iron)
    wire((x-1.764,y,6.237),(x-1.764,end,6.237),.371,.0178,'2D2940',24)
    wire((x-1.664,y,5.159),(x-1.664,end,5.159),.03,.0162,'302839',22)
    for f in (.33,.667):
        yy=y+(end-y)*f
        rod((x-1.764,yy,6.237-4*.371*f*(1-f)),(x-1.664,yy,5.159-4*.03*f*(1-f)),.0067,iron,6)
group('电力 | 街边变压器与配电线')
positions=[-18.12,12.61,36.159,63.79,89.31,122.56,149.12]
for i,(y,end) in enumerate(zip(positions,positions[1:])):
    x=15.589
    cyl((x,y,2.576),.121,13.181,'736371','Z',16)
    for h in (-1.2,1.144,3.417,5.126,7.873,8.867):cyl((x,y,h),.155,.072,iron,'Z',14)
    # A compact communications run on a separate cantilever above the curb.
    # Keep both the sag and the suspension hardware clear of the trees.
    arm=12.178
    h=1.477
    box(((x+arm)*.5,y,h),(x-arm+.106,.082,.084),iron)
    rod((x,y,h+.887),(arm+.218,y,h),.021,'504256',6)
    rod((x,y,h-.571),(x-1.058,y,h),.025,'564456',7)
    for q,dz,radius in [(arm,.128,.0215),(arm+.219,.059,.0137)]:
        cyl((q,y,h+.063),.041,.183,'49384B','Z',8)
        cyl((q,y,h+dz),.064,.057,'A5948F','Z',8)
        wire((q,y,h+dz),(q,end,h+dz),.376,radius,'403345',30)
    for h in (9.038,):
        box((x,y,h),(2.012,.091,.106),iron)
        for sgn in [-1,1]:
            rod((x,y,h-.426),(x+sgn*.799,y,h),.024,'614557',7)
            q=x+sgn*.881
            cyl((q,y,h+.12),.039,.246,'534057','Z',10)
            for dz in [.1,.149,.204]:cyl((q,y,h+dz),.074,.03,'A399A4','Z',10)
            wire((q,y,h+.238),(q,end,h+.238),.519,.0189,'403345',30)
    for sgn in (-1,1):
        xx=x+sgn*.413
        cyl((xx,y,4.951),.286,1.058,'705366','Z',18)
        for z in (4.449,4.523,5.324,5.446):cyl((xx,y,z),.307,.036,'523C51','Z',18)
        for z in [5.604,5.68]:cyl((xx,y,z),.087,.118,iron,'Z',10)
        box((xx,y,4.409),(.81,.166,.079),ink)
        wire((xx,y,5.711),(x+sgn*.87,y,9.239),.366,.014,iron)
        box((xx-.281,y,4.84),(.027,.143,.223),'A78D8B')
    for j in range(5):
        box((x-.131,y+.117*(-1)**j,2.024+j*.457),(.192,.144,.039),blue)
group('信号 | 绿灯')
for y in [32.74,56.67]:
    cyl((3.19,y,.948),.068,4.59,iron,'Z',12)
    box((3.191,y,2.425),(.485,.349,1.384),ink,.121)
    for j in range(3):
        z=1.99+.443*j
        cyl((3.191,y-.193,z),.188,.117,blue,'Y',16)
        cyl((3.191,y-.255,z),.146,.023,glow('3CFFCB',3.21) if j==0 else '29253C','Y',24)
        box((3.191,y-.29,z+.184),(.337,.327,.041),ink,.014)
    box((3.19,y,1.246),(.31,.091,.311),'E9E7D9',.01)
    box((3.19,y-.061,1.246),(.151,.046,.035),ink)

# Planters use separate sprays, trailing runners and star-shaped summer blooms.
group('窓辺 | 商店街の花')
r=random.Random(227)
for i,(j,x,y,z,c) in enumerate(planters):
    p=Vector((x,y,.341))
    high=j<=5
    for k in range(15 if high else 6):
        t=r.random()
        a=k*2.39996+r.uniform(-.23,.23)
        delta=Vector((cos(a),sin(a),0))
        q=p+delta*(.083+.133*(1-t))+Vector((0,0,(z-.208)*t+.039))
        def petal(q,a,L,col,up):
            d=Vector((cos(a),sin(a),up))
            side=Vector((-sin(a),cos(a),0))*L*.291
            e=q+d*L
            mid=q.lerp(e,.484)+Vector((0,0,L*.234))
            poly((q,mid+side,e,mid-side),col)
        if high:rod(p,q,.0041,c,4)
        for s0 in [-1,1]:
            petal(q,a+s0*.597,r.uniform(.073,.142),r.choice([c,'318451','4BA950','7BBB4A']),r.uniform(-.513,.617))
        if k%5==0 and high:
            tone=r.choice(['FF7E74','EC5A44','F4C062','FBEAB1'])
            for l in range(5):petal(q,a+l*math.tau/5,.036,tone,r.uniform(.1,.478))
            ball(q,.015,'FDC743',6)
    if high and i%3==0:
        for k in range(8):
            q=Vector((x-.217,y+.039*sin(k*.91),.325-.033*k))
            if k:rod(prev,q,.004,c,4)
            petal(q,pi+.917*(-1)**k,.082-k*.005,'4C9945' if k%2 else '1F8142',-.527)
            prev=q
