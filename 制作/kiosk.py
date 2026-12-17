"""夕凪坂・三毛ソーダ / 原创道具组。坐标单位为米，正面朝 +X。"""
from math import pi,sin,cos,sqrt
art = ROOT / 'kiosk'
night='#161A31'
rubber='#232944'
blue='#354263'
silver='#A5B7CA'
milk='#FFF0D4'
verm='#EE4825'
gold='#FFBD29'
turq='#19DDB2'
mint=glow('#57FFF4',1.64)
lemon=glow('#FFF191',1.54)
def trace(pts,r,c,n=8):
    for p,q in zip(pts,pts[1:]):
        rod(p,q,r,c,n)
def rivet(x,y,z):
    cyl((x,y,z),.012,.007,silver,'X',8)
    box((x+.004,y,z),(.001,.013,.003),blue,0,(.5,0,0))
def part(tag):
    group('06 • '+tag)
def kiosk(k):
    suffix=str(k)
    y=6.365+k*1.47
    x=-1.48
    body=['#107D78','#C33124'][k]
    rim=['#15E3A7','#FF5728'][k]
    edge=[mint,lemon][k]
    part('三毛汽水｜'+['薄荷','橘子'][k])
    def B(u,v,h,l,w,t,c,b=0):
        box((x+u,y+v,h),(l,w,t),c,b)
    def F(u,v,z,w,h,file,power):
        decal((x+u,y+v,z),w,h,'+X',art/(file+'.png'),power)
    for a in [-1,1]:
        for v in (-.58,.58):
            B(-.452+a*.305,v,.035,.153,.103,.07,rubber,.008)
    B(-.46,0,.105,.78,1.36,.11,rubber,.015)
    B(-.468,0,1.075,.804,1.43,1.89,body,.036)
    B(-.067,0,1.06,.08,1.428,1.90,night,.019)
    B(-.143,0,1.276,.11,1.402,1.47,rubber,.022)
    B(-.103,0,1.267,.065,1.29,1.075,night,.009)
    for s in (-1,1):
        B(-.44,s*.704,1.05,.72,.054,1.82,rubber,.016)
        B(-.46,s*.735,1.23,.669,.027,1.294,silver,.009)
        B(-.46,s*.749,1.23,.634,.009,1.22,night)
        decal((x-.46,y+s*.754,1.23),.60,1.18,'-Y' if s<0 else '+Y',art/'concert.png',.145)
        B(-.795,s*.732,1.07,.055,.054,1.84,body,.014)
        B(-.12,s*.732,1.07,.055,.054,1.84,body,.014)
        for h in range(9):
            B(-.46,s*.731,.25+h*.023,.42,.015,.012,night,.003)
        B(.004,s*.675,1.294,.095,.067,1.413,rim,.016)
        B(.003,s*.636,1.254,.088,.011,1.009,body)
        B(.012,s*.623,1.248,.032,.021,1.015,edge,.004)
        for h in (.696,1.716):rivet(x+.053,y+s*.675,h)
        B(-.008,s*.677,.386,.08,.049,.435,body,.012)
        B(-.021,s*.686,.118,.08,.032,.117,silver,.008)
    B(.017,0,1.886,.051,1.324,.237,body,.015)
    B(.034,0,1.886,.023,1.308,.192,night,.008)
    F(.046,0,1.886,1.248,.152,'marque'+suffix,.585)
    # Extruded aluminium display frame and warm/cool tube reflectors.
    for s in [-1,1]:
        B(.036,s*.629,1.262,.042,.008,1.01,silver,.002)
        B(.047,s*.655,1.256,.013,.003,1.016,body,.001)
        B(.039,s*.624,1.884,.023,.009,.167,silver,.001)
        for z1 in [1.808,1.962]:
            rivet(x+.045,y+s*.642,z1)
    B(-.027,0,1.743,.097,1.232,.04,blue,.009)
    B(-.018,0,1.722,.038,1.107,.011,night,.003)
    B(-.018,0,1.716,.021,1.058,.01,glow('#FFEAC1' if k else '#BEF9F2',.87),.003)
    for z in (1.784,1.989):
        B(.036,0,z,.023,1.328,.024,rim,.007)
    for row in range(3):
        base=.778+row*.338
        B(.003,0,base-.06,.134,1.26,.12,blue,.011)
        B(.017,0,base-.01,.132,1.241,.02,silver,.005)
        B(.041,0,base-.043,.069,1.241,.048,body,.004)
        F(.076,0,base-.043,1.222,.043,'price'+str((k+row)%2),.421)
        for s in [-1,1]:
            B(.076,0,base-.043+s*.023,.006,1.229,.004,silver,.001)
            B(.074,s*.619,base-.045,.011,.009,.046,'#919CAC',.003)
            B(.068,s*.605,base-.096,.021,.014,.025,night,.005)
            cyl((x+.081,y+s*.605,base-.096),.005,.006,silver,'X',12)
        B(.047,0,base-.095,.056,1.248,.063,'#30364D',.01)
        for i in range(12):
            dy=(i-5.5)*.102
            ball((x+.077,y+dy,base-.095),(.011,.036,.018),'#687B89',12)
            ball((x+.081,y+dy,base-.095),(.011,.033,.016),night,12)
            ball((x+.087,y+dy,base-.095),(.009,.026,.0115),edge if row or not k else glow('#FF483C',1.74),12)
            ball((x+.093,y+dy,base-.095),(.004,.015,.0087),glow('#F7F7DA',1.75 if row or not k else .73),12)
            B(-.027,dy,base+.004,.085,.086,.006,'#758294',.002)
            B(.04,dy,base+.004,.007,.088,.007,ice:='#C9D2D9',.002)
            label=[(i*5+2)%12,(i*7+8)%12,i][row]
            if k:label=(label+4)%12
            drink(x-.005,y+dy,base+.002,label,row)
    tagz=[1.611,1.286][k]
    B(.067,-.542,tagz,.014,.155,.066,night,.005)
    B(.055,-.592,tagz-.043,.016,.013,.087,silver,.004)
    F(.075,-.542,tagz,.149,.059,'tag'+suffix,.33)
    B(.006,0,.422,.089,1.306,.437,rubber,.015)
    B(.033,-.181,.444,.056,.876,.398,rim,.011)
    F(.062,-.181,.444,.849,.37,'ad'+suffix,.76)
    B(.012,0,.151,.10,1.3,.148,rubber,.008)
    B(.071,-.18,.156,.048,.803,.153,blue,.015)
    B(.091,-.18,.15,.031,.726,.123,night,.009)
    B(.108,-.18,.182,.02,.683,.043,'#344664',.004)
    B(.116,-.18,.195,.008,.62,.007,silver)
    B(.052,.439,.358,.093,.352,.55,night,.016)
    B(.089,.439,.358,.055,.309,.506,blue,.016)
    B(.126,.378,.536,.026,.171,.078,night,.008)
    B(.14,.378,.536,.003,.139,.052,glow('#A5FDC4',1.3))
    F(.143,.378,.536,.14,.048,'lcd',.582)
    F(.121,.527,.348,.122,.044,'touch',.25)
    for v in (-.58,.275):
        for h in range(5):
            B(.057,v,.128+h*.009,.02,.035,.004,'#9BAFC4')
    for i in range(9):
        B(.059,-.509+.078*i,.063,.01,.041,.007,night,.002)
    for r,xc,c in ((.052,.118,night),(.041,.132,silver),(.036,.147,rubber)):
        cyl((x+xc,y+.54,.53),r,.019,c,'X',16)
    B(.163,.54,.531,.016,.007,.045,night)
    B(.146,.529,.414,.023,.128,.046,gold,.008)
    cyl((x+.129,y+.379,.388),.057,.023,night,'X',18)
    cyl((x+.144,y+.379,.388),.046,.014,mint,'X',18)
    cyl((x+.153,y+.379,.388),.037,.005,rubber,'X',18)
    B(.129,.439,.262,.034,.211,.071,rubber,.008)
    B(.147,.439,.26,.015,.182,.019,night,.004)
    B(.154,.439,.239,.009,.182,.005,mint)
    B(.128,.439,.156,.018,.195,.076,night,.007)
    B(.14,.439,.142,.006,.172,.018,silver)
    for h in (.15,.593):
        for v in (.304,.581):rivet(x+.117,y+v,h)



def drink(x,y,z,j,row):
    c=['#FFC11D','#95BD47','#8D4426','#D52631','#BDEDF5','#F5861C','#388954','#00868F','#2257AA','#252433','#F9DDB0','#FF8C97'][j]
    is_pet=(j in (0,1,4,5,6,7,11) and row>=1)
    r=.038 if is_pet else .0395
    h=.146 if is_pet else (.136 if j in (2,9,10) else .151)
    cyl((x,y,z+.006),r*.94,.012,silver,'Z',24)
    cyl((x,y,z+.008+h/2),r*.94,h,c,'Z',24)
    cyl((x,y,z+.0036),r*.929,.0024,blue,'Z',24)
    if is_pet:
        # PET shoulders, white ribbed safety cap
        for i in range(24):
            a=i*pi/12;b=a+pi/12
            cap=lambda a,t,w:(x+w*cos(a),y+w*sin(a),z+h+t)
            poly((cap(a,.008,r*.961),cap(b,.008,r*.961),cap(b,.042,.017),cap(a,.042,.017)),c)
        cyl((x,y,z+h+.052),.019,.022,milk,'Z',24)
        cyl((x,y,z+h+.043),.02,.005,silver,'Z',24)
        cyl((x,y,z+h+.046),.0197,.002,blue,'Z',24)
        cyl((x,y,z+h+.0627),.018,.0016,'#FFF3DF','Z',24)
        for n in range(-7,5):
            a=pi*n/12
            cyl((x+.0189*cos(a),y+.0189*sin(a),z+h+.055),.00091,.012,'#DCCFB7','Z',5)
        # A pair of broken specular streaks on the moulded shoulder.
        for ang,w in [(-.986,.00127),(.478,.00085)]:
            rod(cap(ang,.012,r*.942),cap(ang,.033,.0247),w,glow(milk,.95),6)
    else:
        cyl((x,y,z+h+.012),r*.924,.009,silver,'Z',24)
        cyl((x,y,z+h+.0155),r*.951,.0036,'#CDD2C9','Z',24)
        cyl((x,y,z+h+.0176),r*.87,.00146,blue,'Z',24)
        cyl((x,y,z+h+.0186),r*.81,.0009,silver,'Z',24)
        ball((x+.014,y,z+h+.019),(.01,.008,.00091),blue,8)
        box((x-.002,y,z+h+.020),(.019,.012,.0015),'#F0DDC7',.0005)
    v=1-(j//4+1)/3
    for i in range(24):
        a=(i-8)*pi/12;b=a+pi/12
        def pp(t,w):return x+r*cos(t),y+r*sin(t),z+.008+w
        p=(pp(a,0),pp(b,0),pp(b,h),pp(a,h))
        # Full-height artwork on the visible half of each curved wrap.
        if i<12:
            u=(j%4+.008+i*.082)/4;u2=u+.082/4
            uvquad(p,art/'drinks.png',((u,v+.001),(u2,v+.001),(u2,v+.332),(u,v+.332)),.475)
        else:poly(p,c)
    cyl((x,y,z+.008),r,.004,c,'Z',24)
    cyl((x,y,z+h+.006),r,.005,c,'Z',24)
    # Condensation on the side of the wrapper. Highlights stay below 3 mm.
    for i in (1,3,6,7,12):
        a=(-1.27 if i%2 else .54)+.077*sin(j*5+i*.71)
        z0=z+.018+h*(.431+.398*sin(i*6.383+j*4.2+row))
        rr=.00137+.00069*cos(i*4.417+j)
        ball((x+r*cos(a),y+r*sin(a),z0),(rr,rr,rr*1.26),glow('#F3EBD9',.486),6)
for k in range(2):
    kiosk(k)

def mascot():
    part('三毛｜站台的听众')
    # A slightly turned head for the approach from the stairwell.
    cx,cy,cz=-1.922,6.145,2.236
    twist=-.708
    ex,ey=cos(twist),sin(twist)
    def P(x,y,z):
        return (cx+x*ex-y*ey,cy+x*ey+y*ex,cz+z)
    def S(a,b):
        return P(.231*cos(a)*cos(b),.256*sin(a)*cos(b),.207*sin(b))
    orange='#FD7426'
    onyx='#29304A'
    ink='#311C33'
    ear='#FF9993'
    cream='#FFF0D9'
    # Two sweeping asymmetric patches meet the edge of the ears.
    def patch(a):
        if a<0:return .955-.86*sin(min(1.,max(0.,(-a-.16)*.87))*pi)**.63
        return 1.007-.72*sin(min(1.,max(0.,(a-.24)*.91))*pi)**.66
    for i in range(64):
        a0=(i-32)*pi/32
        a1=(i-31)*pi/32
        def arc(a,j):
            b=patch(a)
            return S(a,(-pi/2+(b+pi/2)*j/19) if j<=19 else (b+(pi/2-b)*(j-19)/12))
        for j in range(31):
            cc=cream if j<19 else (orange if i<32 else onyx)
            v=(arc(a0,j),arc(a1,j),arc(a1,j+1),arc(a0,j+1))
            if j==0:v=v[1:]
            if j==30:v=v[:3]
            poly(v,cc)
    for z,r,c in [(-.201,.254,rubber),(-.184,.246,gold),(-.173,.23,body_col)]:
        cyl(P(0,0,z),r,.021,c,'Z',32)
    for s in (-1,1):
        ec=orange if s<0 else onyx
        # 3D rounded triangular ears, inset pink lining.
        rings=[]
        for z,u,r,x in [(.088,.132,.09,.023),(.15,.149,.071,.024),(.257,.193,.019,.031),(.267,.193,.008,.029)]:
            rings.append([P(x+r*.78*cos(i*pi/8),s*u+r*sin(i*pi/8),z) for i in range(16)])
        for a,b in zip(rings,rings[1:]):
            for i in range(16):poly((a[i-1],a[i],b[i],b[i-1]),ec)
        poly(rings[-1],ec)
        poly((P(.083,.142*s,.168),P(.068,.204*s,.17),P(.051,.193*s,.236)),ear)
        # Smile, raised eyes and embossed whiskers follow the ellipsoid.
        def F(y,z,d=.003):
            return P(.231*sqrt(max(.001,1-(y/.256)**2-(z/.207)**2))+d,s*y,z)
        eye=[F(.081-.038*cos(i*pi/12),.016+.023*sin(i*pi/12))for i in range(13)]
        trace(eye,.01,ink)
        for p in (eye[0],eye[-1]):ball(p,(.01,)*3,ink,8)
        trace([F(.043*i/12,-.022-.014*sin(i*pi/12)-.002*i/12)for i in range(13)],.006,ink)
        bl=F(.131,-.026,.001)
        ball(bl,(.021,.020,.015),'#FF928A',12)
        for a in (-1,1):
            trace([F(.165+.064*i/7,-.019+a*(.013+.016*i/7),.004)for i in range(8)],.005,ink)
        # Thick cushions, anodized metal, narrow illuminated rim and LED.
        for y,r,c,h in [(.233,.099,night,.047),(.261,.109,onyx,.029),(.284,.097,body_col,.022),(.301,.077,turq,.018),(.313,.069,night,.015),(.325,.05,lemon,.009)]:
            rod(P(.001,s*(y-h/2),.005),P(.001,s*(y+h/2),.005),r,c,24)
        # Translucent headphone mark and screws at the joint.
        rod(P(.001,s*.329,.005),P(.001,s*.331,.005),.034,body_col,28)
        for j in range(5):
            t=1-abs(j-2)/3
            trace([P((j-2)*.01,s*.332,.005+t*h)for h in (-.021,.021)],.0028,lemon,8)
        for j in range(9):
            a=j*2*pi/9
            rod(P(.001+.061*cos(a),s*.32,.005+.061*sin(a)),P(.001+.061*cos(a),s*.323,.005+.061*sin(a)),.0029,silver,8)
    ball(P(.237,0,-.011),(.017,.017,.012),ink,12)
    ball(P(.249,-.006,-.007),(.003,.004,.003),'#F1BEB7',9)
    for r,k,c,d in [(.269,.221,night,.024),(.286,.242,turq,.006)]:
        trace([P(-.053,r*cos(i*pi/32),.03+k*sin(i*pi/32))for i in range(33)],d,c,10)
    for s in (-1,1):
        rod(P(-.054,.266*s,.03),P(0,.26*s,0),.034,rubber,12)

body_col='#136669'
mascot()

def recycle():
    part('双孔回收站｜瓶 · 罐')
    x=-1.948;y=5.247
    box((x,y,.066),(.619,.634,.132),night,.026)
    box((x,y,.548),(.612,.628,.933),'#18585D',.043)
    box((x+.3,y,.534),(.039,.57,.73),blue,.016)
    box((x+.322,y,.54),(.022,.518,.658),rubber,.012)
    box((x+.34,y,.796),(.016,.5,.037),silver,.004)
    box((x+.342,y,.809),(.017,.483,.008),night)
    box((x+.336,y,.66),(.009,.216,.047),silver,.005)
    box((x+.341,y,.636),(.01,.182,.021),night)
    box((x+.337,y,.46),(.011,.356,.153),milk,.004)
    for s,c in [(-1,turq),(1,verm)]:
        cyl((x+.346,y+s*.09,.46),.053,.009,c,'X',18)
        box((x+.353,y+s*.09,.46),(.01,.064,.017),milk)
    box((x,y,.993),(.639,.681,.183),gold,.026)
    box((x,y,1.088),(.664,.698,.049),blue,.016)
    box((x+.308,y,.971),(.046,.618,.209),rubber,.018)
    for s,c in [(-1,turq),(1,gold)]:
        cyl((x+.341,y+s*.154,.976),.118,.05,c,'X',24)
        cyl((x+.362,y+s*.154,.976),.094,.016,night,'X',24)
    box((x,y-.321,.561),(.50,.041,.461),rubber,.026)
    box((x,y-.349,.561),(.445,.023,.406),'#257374',.013)
    decal((x,y-.363,.561),.392,.392,'-Y',art/'recycle.png',.19)
recycle()



def molded_seat(x,y,c):
    # Thermoformed shell follows the cross section and cups gently across the seat.
    profile=[(-.307,.885,.211),(-.299,.904,.237),(-.275,.902,.248),(-.254,.881,.261),(-.245,.844,.272),(-.202,.661,.276),(-.177,.532,.276),(-.161,.485,.276),(-.137,.459,.276),(-.095,.445,.276),(-.036,.441,.276),(.112,.444,.276),(.219,.448,.276),(.26,.438,.274),(.278,.417,.266),(.278,.386,.241),(.269,.368,.214)]
    top=[]; bottom=[]
    for j,(u,z,width) in enumerate(profile):
        a,b=profile[max(0,j-1)],profile[min(len(profile)-1,j+1)]
        du,dz=b[0]-a[0],b[1]-a[1]
        norm=sqrt(du*du+dz*dz)
        nx,nz=-dz/norm,du/norm
        A=[];B=[]
        fold=min(1.,j/4,(len(profile)-1-j)/4)
        for f in [-1,-.976,-.89,-.64,-.38,0,.38,.64,.89,.976,1]:
            off=.011*fold*f*f-(.006 if abs(f)==1 else 0)
            A.append((x+u+nx*off,y+f*width,z+nz*off))
            off-=.022 if abs(f)==1 else .036
            B.append((x+u+nx*off,y+f*width,z+nz*off))
        top.append(A);bottom.append(B)
    def connect(A,B,c):
        for i in range(1,len(A)):
            poly((A[i-1],B[i-1],B[i],A[i]),c)
    for i in range(1,len(top)):
        connect(top[i-1],top[i],c)
        connect(bottom[i],bottom[i-1],c)
    connect(bottom[0],top[0],c)
    connect(top[-1],bottom[-1],c)
    connect([q[0] for q in top],[q[0] for q in bottom],c)
    connect([q[-1] for q in bottom],[q[-1] for q in top],c)
    for side in [-1,1]:
        cyl((x-.071,y+side*.198,.454),.009,.005,silver,'Z',10)
        box((x-.069,y+side*.164,.36),(.296,.059,.094),blue,.008)
def bench():
    part('候车席｜落日橙')
    x=-1.95;y=10.49;pitch=.604
    for h in [-.113,.082]:
        box((x+h,y+pitch*3,.298),(.094,3.58,.095),rubber,.009)
    for i in (0,2,4,6):
        t=y+i*pitch
        if not i:t+=.029
        if i==6:t-=.029
        box((x-.043,t,.034),(.538,.109,.066),blue,.016)
        box((x-.114,t,.167),(.124,.089,.262),rubber,.012,(0,-.12,0))
        box((x-.104,t,.345),(.279,.068,.082),rubber,.008)
        for xi in [-.25,.158]:
            cyl((x+xi,t,.069),.018,.012,silver,'Z',6)
        box((x+.126,t,.474),(.051,.041,.301),rubber,.006)
        box((x+.126,t,.549),(.057,.047,.02),silver,.005)
        box((x+.021,t,.629),(.394,.074,.062),night,.013)
        box((x+.021,t,.652),(.376,.076,.03),blue,.01)
    for i in range(6):
        molded_seat(x,y+(i+.5)*pitch,[verm,gold,verm,verm,gold,verm][i])
    part('候车席｜忘记拿的随身听')
    t=y+3.5*pitch
    Z=.456
    u=x+.082;v=t-.101
    box((u,v,Z+.011),(.095,.156,.027),night,.007)
    box((u,v,Z+.025),(.092,.147,.008),body_col,.003)
    box((u-.001,v-.016,Z+.03),(.078,.101,.004),turq,.002)
    box((u-.001,v-.019,Z+.033),(.064,.081,.003),rubber)
    for s in (-1,1):
        cyl((u-.008,v-.016+s*.019,Z+.036),.014,.004,milk,'Z',12)
        cyl((u-.008,v-.016+s*.019,Z+.039),.005,.004,rubber,'Z',8)
    for i in range(4):
        box((u+(i-1.5)*.021,v+.052,Z+.032),(.015,.026,.009),verm if i==0 else silver,.003)
    cyl((u+.01,v+.082,Z+.019),.006,.022,gold,'Y',8)
    for s in [-1,1]:
        U=x-.001;V=t+.089+s*.072
        for n,h,c in [(.049,.012,night),(.045,.03,verm),(.043,.034,rubber),(.028,.039,turq),(.018,.042,body_col),(.01,.046,gold)]:
            cyl((U,V,Z+h),n,.013,c,'Z',24)
    arch=[(x-.01-.112*sin(i*pi/24),t+.089+.103*cos(i*pi/24),Z+.038+.017*sin(i*pi/24))for i in range(25)]
    trace(arch,.013,night,10)
    trace([(a,b,c+.011) for a,b,c in arch],.003,turq,6)
    def curve(a,b,c,d):
        return [tuple((1-i/20)**3*u + 3*i/20*(1-i/20)**2*v + 3*(i/20)**2*(1-i/20)*w + (i/20)**3*z for u,v,w,z in zip(a,b,c,d))for i in range(21)]
    jack=(u+.01,v+.09,Z+.019)
    mid=(u+.101,t+.043,Z+.005)
    end=(x+.039,t+.162,Z+.025)
    trace(curve(jack,(u+.021,t+.103,Z+.014),(u+.129,t-.065,Z+.009),mid),.0023,night)
    trace(curve(mid,(u+.067,t+.18,Z+.003),(u+.12,t+.209,Z+.018),end),.0023,night)
    # Paper sleeve on the adjacent yellow seat.
    t+=pitch
    box((x+.056,t,.463),(.169,.123,.028),body_col,.003)
    box((x+.056,t,.464),(.17,.118,.022),milk,.001)
    box((x+.056,t,.481),(.169,.123,.005),body_col,.001)
    decal((x+.056,t,.484),.155,.108,'+Z',art/'ad0.png',.07)
bench()
