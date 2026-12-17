"""夕凪坂  |  Modular railway platform. metres, look +Y, Z up."""
from math import sin,cos,pi
r=random.Random(6024)
A=ROOT/'signs'
paper='E9EBE9';mid='414C66';soft='687897';cold='92A2BB';milk='D4D8D7';indigo='24304A';deep='151F37'
ruby='D33225';hot='F15925';lemon='FFC63B';jade='0AC397';green='126665';teal='167D7B'
cg=glow('FFF7D8',1.23)
cw=glow('E9F3FF',1.72)
def beam(p,q,r,c,n=8):rod(p,q,r,c,n)
def pipe(points,r,c,n=8):
    for a,b in zip(points,points[1:]):rod(a,b,r,c,n)
def rivets(x,y,z,off,c,axis='Z'):
    for a in [-1,1]:
        for b in [-1,1]:
            p=[x+a*off[0],y+b*off[1],z] if axis=='Z' else ([x,y+a*off[0],z+b*off[1]] if axis=='X' else [x+a*off[0],y,z+b*off[1]])
            cyl(p,.014,.011,c,axis,8)
# Modular paving, the bevel catches slivers of sunlight.
group('01 川風 | 月台基础')
for x,w in [(-5.1,3),(.95,3.1)]:
    box((x,26.4,-.284),(w,72,.51),mid)
for y,l in [(4.8,28.8),(45.6,33.6)]:box((-2.1,y,-.284),(3,l,.51),mid)
for x in [-6.36,2.36]:
    box((x,26.4,-.747),(.307,72,.455),indigo)
    box((x,26.4,-.386),(.378,72,.088),cold)
group('02 石目 | 铺路釉砖')
for iy in range(-16,104):
    y=.6*(iy+.5)
    for ix in range(-11,4):
        x=.6*(ix+.5)
        if (-3.6<x<-.6 and 19.2<y<28.8):continue
        c=r.choice(['848CA5','848CA5','888EA6','80879F','8992A9','878CA7','838DA3'])
        box((x,y,-.019),(.595,.595,.038),c,.0045)
group('03 点字ブロック | 安全线与导盲带')
for side,x in [(1,2.35),(-1,-6.35)]:
    xi=lambda v:x-side*v
    def line(u,w,z,c):box((xi(u),26.4,z-.003),(w,71.99,.006),c)
    line(.251,.101,.009,indigo)
    line(.323,.067,.010,mid)
    line(.582,.469,.011,'986235')
    line(.811,.031,.015,'FCE881')
    line(.876,.022,.009,'E9EBE9')
    line(.931,.064,.009,hot)
    for iy in range(-16,104):
        y=.6*(iy+.5)
        box((xi(.58),y,.015),(.431,.593,.013),r.choice(['FFC22B','FFC433','FFCB39']),.004)
        for j in [-1,0,1]:box((xi(.433+j*.034),y,.024),(.018,.575,.01),'FFDB5A')
        if iy<54 and iy>=-5:
            for k in range(7):
                yy=y+(.6/7)*(k-3)
                box((xi(.273),yy,.011),(.122,.038,.013),soft)
                for i in range(4):
                    px=xi(.523+i*.072)
                    cyl((px,yy,.024),.018,.007,'FFD344','Z',8)
        if iy%2==0:box((xi(.926),y,.012),(.085,.178,.005),mid)
    for i in range(13):
        y=i*4.8
        for zz in (-1,1):
            box((xi(1.527),y+zz*.958,.005),(1.074,.028,.007),paper)
            box((xi(1.063),y+zz*.861,.005),(.026,.193,.007),paper)
            box((xi(1.74),y+zz*.78,.005),(.044,.236,.007),paper)
        # Boarding mats, printed on the horizontal surface.
        box((xi(1.28),y,.0045),(.55,.977,.008),deep)
        v=(0,side,0)
        for j in [-1,1]:
            for k in range(4):
                box((xi(1.28+k*.007),y+j*(.515+.065*k),.005),(.542-.07*k,.029,.008),milk)
        decal((xi(1.28),y,.009),.529,.94,'+Z',A/('mat%d-%02d.png'%(4 if side==1 else 3,1+i)),.01)
        decal((xi(1.736),y,.008),.311,.156,'+Z',A/('queuing%d.png'%(4 if side==1 else 3)),.01)
        for offset in [-1.28,1.28]:
            for j in [0,.138]:
                for a in (-1,1):
                    box((xi(1.926+j),y+offset+a*.06,.006),(.045,.161,.008),'F2EFEB',0,(0,0,side*a*.78))
        if i<10:
            for j in range(6):
                box((xi(2.47),y+j*.8,.006),(.029,.279,.008),'D4DBD9')
# Across the platform, path to stairs.
for side,x in [(-1,-4.71),(1,.534)]:
    for i in range(7):
        xx=x+(i-3)*.297
        box((xx,18.72,.014),(.292,.3,.026),lemon,.003)
        for j in range(4):box((xx,18.62+j*.066,.03),(.271,.031,.012),'FFDA65')
group('04 夕凪坂 | 承重柱与标牌')
pos=[-4.6,2.48,9.56,16.64,30.8,37.88,44.96,52.04,59.12]
for y in pos:
    x=-2.
    box((x,y,2.015),(.536,.58,4.03),'4D5871',.026)
    for u,v,z,h,col in [(.748,.73,.05,.1,deep),(.676,.67,.126,.065,soft),(.65,.655,.192,.065,hot),(.612,.63,.37,.304,indigo),(.678,.674,.548,.082,teal),(.675,.674,.623,.072,jade),(.61,.628,.711,.115,mid),(.595,.625,2.718,.073,teal),(.62,.635,2.79,.075,jade),(.596,.624,2.927,.199,indigo),(.69,.714,3.063,.066,deep),(.685,.719,3.72,.125,mid),(.759,.736,3.826,.089,indigo),(.76,.783,3.897,.067,hot)]:
        box((x,y,z),(u,v,h),col,.012)
    for f in [-1,1]:
        for j in range(8):
            box((x+f*.301,y+(j-3.5)*.069,2.927),(.012,.037,.193),lemon,0,(-.35,0,0))
            box((x+(j-3.5)*.067,y+f*.314,2.927),(.036,.01,.193),lemon,0,(0,.35,0))
        for k in range(3):
            box((x+.314*f,y,.319+.053*k),(.037,.462,.022),cold)
            box((x,y+.325*f,.319+.053*k),(.413,.032,.021),mid)
        box((x+.269*f,y,1.742),(.024,.503,1.865),indigo,.011)
        box((x+.292*f,y,1.742),(.023,.426,1.799),teal,.009)
        decal((x+.305*f,y,1.742),.364,1.744,'+X' if f==1 else '-X',A/'post.png',.39)
        box((x,y+f*.3,1.623),(.474,.041,1.546),milk,.016)
        box((x,y+f*.322,1.62),(.448,.017,1.514),soft,.008)
        box((x,y+f*.333,1.62),(.438,.019,1.492),'D7D2C8',.009)
        decal((x,y+f*.344,1.698),.414,.827,'+Y' if f==1 else '-Y',A/'postfront.png',.088)
        decal((x,y+f*.296,2.511),.34,.086,'+Y' if f==1 else '-Y',ROOT/'rail'/'yn.png',.24)
        rivets(x,y+f*.347,1.62,(.19,.715),mid,'Y')
        for dx in (-.247,.247):
            box((x+dx,y+f*.281,1.76),(.023,.023,1.889),mid)
        # Diagonal steel knee braces on each side of the column.
        box((x+f*.943,y,3.551),(1.57,.109,.113),indigo,.009,(0,-f*.405,0))
        box((x+f*.943,y,3.56),(1.57,.123,.062),mid,.009,(0,-f*.405,0))
        box((x+f*.334,y,3.266),(.177,.197,.199),indigo,.02)
        cyl((x+f*.335,y-.105,3.231),.058,.043,hot,'Y',12)
# Forgotten folded blue umbrella leaning against the first post.
group('05 置き傘 | 蓝色折伞')
p0=Vector((-1.475,2.1,.013));p1=Vector((-1.759,2.166,.801));dv=p1-p0
A1=dv.normalized();A2=Vector((A1.z,0,-A1.x)).normalized();A3=A1.cross(A2)
rod(p0,p1,.009,mid,10)
for j in range(24):
    def edge(ix,k):
        q,h=[(.011,.064),(.039,.282),(.054,.453),(.052,.572),(.049,.65),(.065,.79-.043*(ix%2))][k]
        t=math.tau*ix/24+.089*k
        q*=1.0-.29*(ix%2)
        return p0+h*dv+q*(cos(t)*A2+sin(t)*A3)
    for k in range(5):
        poly([edge(j,k),edge(j+1,k),edge(j+1,k+1),edge(j,k+1)],('095A89','147DA0','175A88','30849F')[j%4])
        if j%2==0:rod(edge(j,k),edge(j,k+1),.00097,'43A6C0',4)
    rod(edge(j,5),edge(j+1,5),.0025,'64BDD6',6)
    if not j%2:ball(edge(j,5),.00291,'D5D9D1',6)
rod(p0,p0+.023*dv,.013,indigo,12)
rod(p0+.028*dv,p0+.077*dv,.011,'919EB3',12)
rod(p0+.59*dv,p0+.635*dv,.053,deep,24)
for f in [.593,.632]:
    rod(p0+f*dv,p0+(f+.003)*dv,.054,'558CA9',24)
q=p0+.611*dv-A3*.054
rod(q,q-A3*.004,.0085,'C48A50',14)
rod(p0+.746*dv,p1,.008,soft,16)
rod(p0+.841*dv,p1,.015,'9A4834',16)
for f,c in [(.824,deep),(.836,'C99865'),(.848,'70422E')]:
    rod(p0+f*dv,p0+(f+.012)*dv,.0165,c,14)
pipe([p1+A1*.047*sin(i*pi/24)+A2*(1-cos(i*pi/24))*.047 for i in range(25)],.014,'884936',14)
for j in range(4):
    v=A3*(-.009-.0009*j)
    pipe([p1+v+A1*(.048+j*.002)*sin(i*pi/24)+A2*((1-cos(i*pi/24))*(.048+j*.002)-.002*j)for i in range(25)],.0011,'BF7953',4)
rod(p1+A2*.094,p1+A2*.094-A1*.041,.0141,'8A4F3F',14)
rod(p1+A2*.094-A1*.045,p1+A2*.094-A1*.037,.0145,'D19462',14)
group('06 ホーム屋根 | 压型钢板与电缆槽')
# Corrugated soffit and standing seams.
box((-2,26.4,4.37),(7.96,72,.167),'323A55')
for j in range(42):
    x=-5.87+j*.189
    box((x,26.4,4.26),(.121,72,.077),['454F69','545974','444C66','49526F'][j%4],.017)
for x in (-5.94,1.94,-4.77,-3.43,-1.19,.17,.94):
    box((x,26.4,4.212),(.034,72,.169),mid)
    box((x,26.4,4.11),(.123,72,.037),soft,.006)
for f in [-1,1]:
    x=-2+f*3.93
    for dx,z,w,h,c in [(0,4.283,.121,.307,mid),(-.072,4.084,.207,.053,teal),(.012,4.144,.165,.066,jade),(.079,4.411,.165,.055,milk)]:
        box((x+f*dx,26.4,z),(w,72,h),c,.008)
    cyl((x-f*.189,26.4,4.054),.053,72,soft,'Y',12)
for y in pos+[23.72]:
    for z,h,w,c in [(4.146,.05,.185,mid),(4.02,.218,.092,indigo),(3.903,.053,.192,deep),(3.893,.028,.202,mid)]:
        box((-2,y,z),(7.98,w,h),c,.006)
    for f in [-1,1]:
        x=-2+f*3.785
        box((x,y,4.032),(.209,.249,.217),indigo,.018)
        box((x,y-.13,4.032),(.149,.031,.078),hot,.006)
    for i in range(3):
        x=-2+(i-1)*.13
        cyl((x,y,4.02),.073,.246,hot,'Y',12)
for j in range(3):
    cyl((-2+(j-1)*.13,26.4,4.02),.044,72,'526078','Y',12)
for x in [-3.88,-1.4]:
    for dx in [-.197,.197]:
        box((x+dx,26.4,4.107),(.029,72,.14),soft)
    for iy in range(-25,166):
        box((x,iy*.374,4.06),(.407,.045,.037),mid)
group('07 蛍光灯 | 灯带与接线盒')
for x in [-5.37,-2.91,-.871,1.198]:
    for i in range(-5,35):
        y=2.48+1.77*(i+.5)
        for q in [-.622,.622]:
            box((x,y+q,4.081),(.078,.095,.293),mid)
            box((x,y+q,3.934),(.149,.074,.037),hot)
        box((x,y,3.91),(.253,1.64,.074),indigo,.013)
        box((x,y,3.869),(.212,1.585,.035),soft,.006)
        for f in [-1,1]:
            box((x,y+.812*f,3.892),(.228,.035,.043),lemon)
            box((x+f*.093,y,3.845),(.014,1.602,.064),mid)
            cyl((x+f*.049,y,3.839),.022,1.539,cw,'Y',10)
    for i in range(4):
        y=2.41+7.08*i
        box((x,y,3.8),(.241,.149,.145),mid,.012)
        box((x,y-.08,3.8),(.195,.018,.058),indigo)
        cyl((x+.053,y-.093,3.8),.014,.016,glow('70EF9A',1.04),'Y',8)

# Wayfinding, clock and mezzanine.
def suspended(name,x,y,z,w,h,power=.23,orange=False):
    box((x,y,z),(w+.098,.164,h+.094),deep,.032)
    box((x,y-.074,z),(w+.044,.048,h+.038),mid,.015)
    box((x,y-.092,z),(w+.017,.027,h+.017),indigo,.008)
    decal((x,y-.107,z),w,h,'-Y',A/(name+'.png'),power)
    for side in [-1,1]:
        u=x+side*w*.349
        box((x+side*(w*.5+.045),y,z),(.05,.106,h*.57),hot if orange else mid,.008)
        for zz,wid,col in [(z+h*.5+.07,.105,mid),(z+h*.5+.094,.082,hot),(3.752,.084,mid),(3.822,.137,indigo)]:
            box((u,y,zz),(wid,wid,.043),col,.006)
        top=z+h*.5+.1
        box((u,y,(4.088+top)*.5),(.037,.038,4.088-top),indigo)
    box((x,y,4.095),(w*.89,.076,.072),mid)
    rivets(x,y-.109,z,(w*.5+.018,h*.5-.007),cold,'Y')
group('08 ゆうなぎざか | 站名与乘车牌')
for y in [5.46,15.78,32.84,45.57,56.34]:
    suspended('yunagizaka',-1.317,y,2.843,2.016,.672,.42,True)
for j,y in enumerate([10.948,22.21,33.75,44.31,54.92]):
    for side in [3,4]:
        if j==0 and side==4:continue
        suspended('track%d'%side,-4.318 if side==3 else .366,y,2.685,1.378,.395,.38)
suspended('exit',-2.112,21.47,2.485,1.949,.515,.45)
for j,y in enumerate([19.08,41.59]):
    group('09 次の電車 | 发车信息 %d'%(j+1))
    for side in [3,4]:
        suspended('led%d'%side,-3.775 if side==3 else -.339,y,3.084,2.438,.875,.37)
    cx=-2.065;cz=3.088
    cyl((cx,y,cz),.422,.166,deep,'Y',48)
    cyl((cx,y-.089,cz),.4,.048,mid,'Y',48)
    cyl((cx,y-.11,cz),.385,.035,cold,'Y',64)
    cyl((cx,y-.131,cz),.365,.019,indigo,'Y',64)
    box((cx,y,3.728),(.064,.064,.565),mid)
    for i in range(64):
        def pt(i):
            v=math.tau*i/64
            return (cx+.36*cos(v),y-.143,cz+.36*sin(v)),(.5+.498*cos(v),.5+.498*sin(v))
        p1,uv1=pt(i);p2,uv2=pt(i+1)
        midpt=(cx,y-.143,cz)
        uvquad([midpt,p1,p2,midpt],A/'clock.png',[(.5,.5),uv1,uv2,(.5,.5)],.27)
    def hand(rad,len_,tail,wid,c,dy):
        d=Vector((sin(rad),0,cos(rad)))
        q=Vector((cx,dy,cz))
        rod(q-d*tail,q+len_*d,wid,c,8)
    group('時針 %d'%j)
    hand(0,.185,.028,.018,deep,y-.151)
    group('分針 %d'%j)
    hand(0,.29,.034,.012,deep,y-.171)
    group('秒針 %d'%j)
    hand(0,.307,.072,.0055,ruby,y-.191)
    cyl((cx,y-.204,cz),.021,.012,hot,'Y',16)
group('10 夏の音盤市 | 灯箱海报')
for y in [15.27,34.36]:
    for dy in [-.8,.8]:
        z=y+dy
        box((-1.998,z,.05),(.55,.187,.092),mid,.019)
        box((-1.998,z,.439),(.106,.108,.812),indigo,.009)
    box((-2.,y,1.36),(.198,2.054,1.608),deep,.019)
    for j in [-1,1]:
        x=-2.+j*.11
        box((x,y,1.36),(.027,1.974,1.555),cold,.01)
        for i,pic in enumerate(['festival','records']):
            yy=y+(i-.5)*.955*j
            box((x+.019*j,yy,1.36),(.046,.95,1.511),mid,.01)
            decal((x+j*.043,yy,1.36),.919,1.442,'+X' if j==1 else '-X',A/(pic+'.png'),.531)
    for sign in [-1,1]:
        box((-2,y+1.03*sign,1.356),(.204,.028,1.542),indigo,.009)
        box((-2,y+1.046*sign,1.356),(.069,.014,1.231),hot,.004)
group('11 北口 | 下行楼梯')
for i in range(20):
    y=19.2+i*.32
    z=-.163*(i+1)
    box((-2.1,y+.16,z-.101),(3,.32,.202),mid)
    box((-2.1,y+.151,z+.003),(2.98,.287,.012),cold)
    box((-2.1,y+.026,z+.009),(2.98,.041,.012),lemon)
box((-2.1,27.188,-3.394),(3,3.224,.25),soft)
box((-2.1,28.749,-1.63),(3,.13,3.42),mid)
for x in [-.592,-3.608]:
    sign=1 if x> -2 else -1
    box((x,24.018,-1.27),(.178,9.59,4.49),mid,.027)
    box((x,24.013,.892),(.197,9.616,.081),indigo,.019)
    box((x,24.013,.979),(.179,9.643,.076),cold,.012)
    for f in [-1,1]:
        for z,h,c in [(.742,.156,indigo),(.64,.103,cg),(.518,.102,teal),(.338,.202,'83879C'),(.153,.117,mid),(.021,.066,deep)]:
            box((x+.091*f,24.016,z),(.054,9.583,h),c)
        for j in range(6):
            y=20.137+j*1.531
            box((x+.118*f,y,.357),(.017,1.421,.466),indigo,.014)
            decal((x+.129*f,y,.357),1.398,.433,'-X' if f<0 else '+X',A/('exitlight.png' if j%2==0 else 'steps.png'),.67)
    box((x,19.217,.523),(.202,.164,1.055),deep,.048)
    box((x,19.132,.69),(.112,.023,.539),lemon,.008)
    u=x-.218*sign
    pipe([(u,18.891,.083),(u,18.891,.792),(u,19.007,.902),(u,19.262,.902),(u,25.696,-2.336),(u,26.13,-2.336)],.04,milk,12)
    for dy in range(6):
        y=19.247+dy*1.194
        z=.871-dy*.596
        rod((x,y,z-.092),(u,y,z),.024,indigo)
        box((x-.097*sign,y+.609,-1.696),(.028,1.143,3.321),'8994A7')
        box((x-.116*sign,y+.609,-.331),(.022,1.159,.191),teal)
for i in range(6):
    box((-2.1+(i-2.5)*.491,28.711,.455),(.49,.178,.925),cold,.025)
box((-2.1,28.598,.928),(3.216,.201,.131),indigo,.028)
decal((-2.1,28.613,.457),1.59,.408,'-Y',A/'exitlight.png',.64)
group('12 軌道 | 钢轨、轨枕与月台对岸')
for x in [-8.32,4.31]:
    box((x,7,-1.674),(3.923,251,.822),mid)
    for dx in [-.788,.788]:
        for z,w,h,col in [(-1.188,.201,.026,indigo),(-1.14,.052,.092,soft),(-1.084,.091,.04,cold)]:
            box((x+dx,7,z),(w,251,h),col)
    for i in range(-30,143):
        box((x,i*.602,-1.238),(2.618,.212,.074),steel:='384156')
for x in [-10.126,6.264]:
    box((x,22.,-1.077),(.323,199,2.14),soft)
    for j in range(-16,41):
        box((x,j*2,-.47),(.35,1.985,.83),cold)
    for z in [-.821,-.147,.094]:
        box((x,22.,z),(.378,199,.104),mid)
# Partial roof and lights on the neighbouring platform.
x=-12.994
box((x,26.4,-.31),(5.179,82,.598),mid)
box((x,26.4,4.066),(5.876,82,.269),mid)
for z,h,c in [(4.05,.235,cold),(3.825,.169,jade),(3.645,.177,indigo),(3.54,.039,milk)]:
    box((-10.125,26.4,z),(.312,82,h),c)
for j in range(-3,13):
    y=j*6+1.26
    box((-12.387,y,1.998),(.441,.431,3.996),mid)
    for z in [.83,2.876]:box((-12.387,y,z),(.478,.479,.168),jade)
    for k in range(3):
        cyl((-10.728,y+k*2,3.707),.037,1.83,cg,'Y',10)
    suspended('yunagizaka',-11.727,y+2.093,2.709,1.932,.644,.333,True)
    box((-12.387,y,3.798),(5.741,.204,.179),indigo)
