"""Additional set dressing, light shaping and kinetic details."""
r=random.Random(233)
jade='16BE9A';blue='303B5B';steel='535E7B';light='919BB2';ink='152039';cream='FFEFCC';orange='F65320';warm=glow('FFE489',1.56)
def chain(points,w,c,n=8):
    for a,b in zip(points,points[1:]):rod(a,b,w,c,n)
def wreath(x,y,z,rad,w,col,n=32):
    chain([(x+rad*cos(math.tau*i/n),y+rad*sin(math.tau*i/n),z) for i in range(n+1)],w,col)
# The pedestrian crossing closes the vanishing point above the far end.
group('海風 | 月台连廊')
for side in [-1,1]:
    x=-2.+side*9.07
    for j in [0,5.27]:
        box((x,51.63+j,1.05),(.867,.94,9.84),steel,.064)
        box((x,51.63+j,4.965),(1.02,1.03,.661),light)
box((-1.41,54.19,4.76),(29.33,6.91,1.079),steel,.034)
box((-1.41,54.19,6.37),(29.33,6.883,2.63),'B8B9BF',.01)
box((-1.41,54.19,7.78),(29.602,7.104,.257),blue)
for i in range(23):
    x=-1.41+(i-11)*1.25
    box((x,50.668,6.481),(1.152,.193,1.86),blue)
    box((x,50.56,6.485),(1.093,.066,1.746),'7E8AA8')
    box((x,50.51,6.895),(1.097,.071,.066),light)
    box((x,50.509,7.166),(.883,.073,.064),warm)
for z,h,c in [(5.053,.13,jade),(4.895,.085,orange),(4.457,.134,light)]:box((-1.41,50.655,z),(29.5,.115,h),c)
flush()
# Small station overpass recedes beyond the trees. Its beam stops inside the rail parapet.
for ob in parts['海風 | 月台连廊']:
    ob.data.transform(Matrix.Translation((-4.167,31.34,-.22))@Matrix.Diagonal((.71,1.,1.,1.)))
# Terminal cab follows the trailing end of the train
group('東浜号 | 尾灯、后窗')
x=-8.32;y=-9.56
def face(xp,z,w,h,c,depth=.12,offset=0.,b=.017):
    box((x+xp,y-offset,z),(w,depth,h),c,b)
face(0,1.385,2.798,3.03,light,.39,-.034,.105)
face(0,2.804,2.659,.45,'ADB8CB',.313,-.04,.076)
face(0,1.791,2.648,1.93,ink,.163,.123,.06)
for f in [-1,1]:
    face(f*.822,1.858,.852,1.227,'31415F',.051,.21)
    decal((x+f*.814,y-.244,1.881),.779,1.11,'-Y',ROOT/'rail'/'glass1.png',.043)
    face(f*.901,.84,.673,.37,blue,.113,.221,.038)
    for j in [-1,1]:
        cyl((x+.895*f+.131*j,y-.297,.834),.091,.048,ink,'Y',12)
        cyl((x+.895*f+.131*j,y-.323,.834),.067,.022,glow('FF3526',2.09) if f==j else light,'Y',12)
    face(f*.915,.307,.843,.27,'C9C9C9',.096,.216)
    face(f*.952,2.605,.564,.064,cream,.036,.214)
    rod((x+f*.944,y-.279,1.263),(x+f*.551,y-.283,1.71),.017,ink,6)
face(0,1.351,.847,2.566,steel,.102,.232)
face(0,1.837,.763,1.218,ink,.063,.307)
decal((x,y-.343,1.86),.657,1.137,'-Y',ROOT/'rail'/'glass1.png')
face(0,.534,2.811,.162,orange,.094,.303)
face(0,.248,.73,.233,blue,.087,.336)
face(0,-.055,2.58,.209,ink,.299,.145)
face(0,-.259,.823,.243,blue,.326,.146)
decal((x,y-.293,2.625),1.003,.193,'-Y',ROOT/'rail'/'led.png',.59)
# Hand-blown fuurin under the outer edge of the canopy
X=1.969;Y=21.127;Z=2.563
group('風鈴・ガラス | 薄荷')
def globe(a,h):
    rv=math.sqrt(max(.001,1-h*h))
    return (X+cos(a)*.181*rv,Y+sin(a)*.181*rv,Z+h*.169)
for j in range(44):
    a=math.tau*j/44;b=a+math.tau/44
    for i in range(22):
        h=sin(-.926+2.424*i/22);hh=sin(-.926+2.424*(i+1)/22)
        poly((globe(a,h),globe(b,h),globe(b,hh),globe(a,hh)),'B8E3D8')
group('風鈴・磁器 | 青磁')
for h,rr,col in [(.163,.043,orange),(.133,.111,blue),(.129,.12,jade),(.12,.127,'6AE2DC'),(.052,.173,cream),(-.045,.176,cream),(-.102,.148,'199F89'),(-.134,.116,blue),(-.136,.118,'46D4C9')]:
    wreath(X,Y,Z+h,rr,.006,col,40)
for i in range(14):
    a=i*math.tau/14
    p=Vector(globe(a,.061 if i%2 else -.04))
    p+=(p-Vector((X,Y,Z)))*.013
    ball(p,(.014,.014,.02),orange if i%2 else 'BB3443',9)
    ball(p+Vector((0.,0.,.017)),(.008,)*3,glow(cream,1.17),8)
for a,v1,v2 in [(4.7,.12,.39),(4.9,.446,.53),(3.404,-.288,.389)]:
    chain([Vector((X,Y,Z))+1.012*(Vector(globe(a+v*.096,v))-Vector((X,Y,Z))) for v in [v1+(v2-v1)*i/12 for i in range(13)]],.0051,glow('FFFDDA',1.51))
for h,sz,c in [(.155,.054,'326458'),(.169,.049,gold:='FFBC2B'),(.196,.027,orange),(.23,.016,blue)]:
    cyl((X,Y,Z+h),sz,.026,c,'Z',24)
# A crimped brass cap, glazed shoulder and wire eye.
for h1,rad,w1,c1 in [(.181,.039,.0032,cream),(.189,.027,.0024,'7A353F'),(.206,.022,.0032,gold),(.211,.019,.002,'852A3D')]:
    wreath(X,Y,Z+h1,rad,w1,c1,28)
for i in range(14):
    a=math.tau*i/14
    rod((X+.041*cos(a),Y+.041*sin(a),Z+.158),(X+.041*cos(a),Y+.041*sin(a),Z+.179),.0024,'EA7931',6)
def eye(h2,d=.017,tilt=-.43,c2='C79446'):
    chain([(X+d*cos(a*.2*pi/2)*cos(tilt),Y+d*cos(a*.2*pi/2)*sin(tilt),Z+h2+1.19*d*sin(a*.2*pi/2))for a in range(21)],.00274,c2,7)
eye(.239)
# Hand-painted small leaves and pearl dots follow the glass instead of floating in front.
for j in range(9):
    ang=math.tau*(j+.314)/9
    def enamel(u,v):
        q=Vector((X,Y,Z))
        return q+(Vector(globe(ang+u,v))-q)*1.014
    for side in (-1,1):
        poly([enamel(0,.405),enamel(side*.088,.405),enamel(side*.137,.515),enamel(side*.061,.49)],jade if side<0 else '1C767A')
    ball(enamel(0,.403),(.006,.006,.009),gold,8)
    ball(enamel(.169,-.413),(.0071,.0071,.0071),glow('FCEEC1',.657),9)
group('風鈴・吊り紐')
rod((X,Y,Z+.25),(X,Y,4.066),.0056,'68363B')
eye(.273,.013,1.147,'C04A20')
for n in range(2):
    chain([(X+.0041*cos(a*.56+n*pi),Y+.0041*sin(a*.56+n*pi),Z+.257+.014*a) for a in range(87)],.00239,['DE8638','995248'][n],5)
for z0 in (Z+.296,3.457,3.525,3.57,3.702,4.021):
    for i in [-1,0,1]:
        wreath(X,Y,z0+i*.0058,.009-.001*abs(i),.003,'95452E' if i else 'F49547',15)
for h,sz,c in [(3.478,.019,blue),(3.496,.018,'38B6AA'),(3.603,.027,orange),(3.657,.022,gold),(3.684,.014,ink),(4.064,.048,blue)]:
    cyl((X,Y,h),sz,.044,c,'Z',14)
group('風鈴・舌 | 铜铃')
rod((X,Y,Z+.128),(X,Y,Z-.246),.005,orange)
cyl((X,Y,Z-.1),.039,.063,smoke:='533643','Z',14)
cyl((X,Y,Z-.116),.046,.017,gold,'Z',16)
wreath(X,Y,Z-.12,.044,.003,cream,26)
ball((X,Y,Z-.203),(.014,.014,.017),'3C6368',12)
ball((X,Y,Z-.219),(.018,.018,.022),'E64127',12)
eye(-.242,.011,-.312,gold)
group('風鈴・短冊 | 夕涼み')
W=.173;L=.697
# A flexible, double-sided, finely segmented paper slip.
for k in range(16):
    def strip(h,d):
        t=h/16
        a=-.386+.134*sin(t*3.6)
        off=Vector((cos(a),sin(a),0))*d*W*.5
        p=Vector((X+.051*t*t,Y+.042*t*t+.011*sin(t*6.6),Z-.234-L*t))
        return p+off
    uvquad([strip(k+1,-1),strip(k+1,1),strip(k,1),strip(k,-1)],ROOT/'signs'/'breeze.png',[(0,1-(k+1)/16),(1,1-(k+1)/16),(1,1-k/16),(0,1-k/16)],.376)
# Small service boxes on vertical posts, deck hardware and yellow tactile studs
group('非常用 | 紧急按钮')
for y in [9.56,30.8,44.96]:
    box((-1.759,y-.368,1.186),(.258,.187,.482),orange,.016)
    box((-1.759,y-.461,1.185),(.224,.028,.406),ink,.008)
    box((-1.759,y-.478,1.244),(.178,.021,.215),gold,.017)
    cyl((-1.759,y-.505,1.258),.067,.046,'B81828','Y',14)
    cyl((-1.759,y-.531,1.258),.052,.011,glow('F5202C',.57),'Y',16)
    decal((-1.759,y-.483,1.068),.192,.069,'-Y',ROOT/'rail'/'lever.png',.2)
    box((-1.758,y-.347,1.996),(.072,.029,1.171),steel)
    for z in [1.58,2.36]:
        box((-1.758,y-.376,z),(.114,.018,.047),light)
# Shading break-up at the neighbouring platform
group('向こう側 | 候车小亭')
for j in range(-2,7):
    y=6.88*j+3.124
    for sign in [-1,1]:
        box((-13.393,y+sign*1.385,1.406),(.189,.128,2.812),blue,.009)
        box((-13.29,y+sign*1.385,1.325),(.033,.167,.342),orange)
    box((-13.392,y,1.94),(.1,2.677,1.839),steel)
    for n,name in enumerate(['festival','records']):
        decal((-13.328,y+.657*(2*n-1),1.877),1.146,1.694,'+X',ROOT/'signs'/(name+'.png'),.258)
    box((-12.93,y,.476),(.537,2.658,.129),r.choice([orange,jade]),.037)
    for d in [-1,1]:
        box((-12.95,y+d*.976,.228),(.244,.109,.456),blue,.028)
