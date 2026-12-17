"""Flight, updraft and seed particles, in actual 3D. No run-time Python drivers."""
R=random.Random(231)
def empty(label):
    o=bpy.data.objects.new(label,None);coll.objects.link(o)
    o.empty_display_size=.17
    return o
def pose(ob,attr,f,val):
    setattr(ob,attr,val);ob.keyframe_insert(data_path=attr,frame=f)
def ease(t):return max(0,min(1,t))
def phase(t):
    f=t-math.floor(t)
    return math.sin(2*pi*f)
def bird(num,start,sign,y,z,speed,scale,off):
    label='燕 %02d'%num
    pg=empty(label+' ｜ 翱翔')
    color=glow('4C3A55' if y<46 else '71536A',-.912)
    ws=[]
    group(label+' · 尾羽')
    ball((.021,0,0),(.15,.053,.048),color,10)
    ball((.018,0,-.014),(.113,.047,.043),glow('C57D65',-.73),10)
    ball((.121,0,.029),(.056,.043,.048),color,10)
    poly([(.124,-.024,.023),(.207,0,.012),(.126,.024,.018),(.142,.0,.044)],color)
    for side in [-1,1]:
        poly([(-.051,0,.006),(-.114,.061*side,.004),(-.322,.122*side,.022),(-.167,0,-.016)],color)
    flush()
    for ob in parts[label+' · 尾羽']:ob.parent=pg
    for side in [-1,1]:
        # Elbow, wrist and tapered flight feathers. The outer edge flexes on recovery.
        tag=label+' · 翼'+str(side)
        group(tag)
        rows=[(.014,.082,-.08,.011),(.126,.093,-.105,.044),(.211,.067,-.126,.049),
              (.303,.004,-.141,.05),(.406,-.066,-.156,.048),(.495,-.124,-.162,.036),(.565,-.153,-.163,.019)]
        def p(i,t):
            yy,be,back,h=rows[i]
            return (back+(be-back)*t,yy*side,h+sin(t*pi)*.015)
        for i in range(6):
            for a,b in ((0,.46),(.46,1.)):
                poly([p(i,a),p(i,b),p(i+1,b),p(i+1,a)],color if a==0 or i<2 else glow('60495D',-.96))
            if i>=2:
                poly([p(i,0),p(i,.5),p(i+1,0),Vector(p(i+1,0))+Vector((-.013,side*.018,.004))],color)
        flush()
        for wing in parts[tag]:
            wing.parent=pg
            wing.shape_key_add(name='平翼')
            bend=wing.shape_key_add(name='收翅')
            for v in bend.data:
                q=max(0,v.co.y*side-.196)/.368
                v.co.z-=.232*q*q
                v.co.x-=.084*q
                v.co.y-=.076*q*q*side
            ws.append((side,wing,bend))
    pg.scale=(scale,)*3
    # Only key the visible part of each flight. No Python drivers or active scripts.
    for f in range(max(-10,int((start-10)*30)),min(1060,int((start+10)*30)),2):
        t=(f-1)/30-start
        pos=(sign*speed*t+.5*y,y+t*.912*sign+off+.862*sin(.774*t),z+.623*sin(t*1.56+off*.84)+.322*t)
        pose(pg,'location',f,pos)
        pose(pg,'rotation_euler',f,(.37*sin(1.53*t+off),-.081-.095*cos(1.56*t+off*.84),(.0 if sign>0 else pi)+.159+.26*sin(.893*t)))
        beat=(24.2+1.97*sin(num))*t+num*1.46
        amp=.387+.373*cos(t*3.2+num)
        flap=sin(beat)*amp+.182+.079*sin(t*2+off)
        for side,wing,bend in ws:
            pose(wing,'rotation_euler',f,(flap*side,0,.033*side))
            pose(bend,'value',f,(.52+.448*cos(beat-.873))*amp*1.18)
bird(1,2.46,-1,39.22,11.169,6.83,1.076,-.47)
bird(2,3.04,-1,38.71,10.47,6.99,.947,.38)
bird(3,30.66,1,43.4,10.562,6.81,1.124,-.9)
bird(4,30.24,1,44.37,11.071,6.76,.919,.52)
bird(5,31.36,1,42.46,12.731,7.09,1.017,.19)
bird(6,19.73,-1,38.29,9.034,6.146,.872,1.11)
bird(7,20.27,-1,36.46,10.38,6.56,.963,.53)
bird(8,20.71,-1,39.77,10.197,6.18,.916,-.71)
bird(9,22.63,-1,39.9,11.42,6.91,.784,-2.37)
bird(10,23.42,-1,42.11,12.657,6.54,.829,1.78)
bird(11,28.49,1,50.31,12.372,6.31,.739,-1.273)
bird(12,28.91,1,50.93,12.85,6.57,.647,.736)
bird(13,29.37,1,52.36,14.179,6.67,.689,1.308)
bird(14,33.353,-1,45.74,15.036,7.31,1.126,-1.577)
bird(15,34.067,-1,47.36,15.312,7.18,1.052,.916)
bird(16,34.589,-1,48.37,15.647,6.726,.926,1.443)
# Falling petals with rolling motion and a small random phase offset.
for i in range(33):
    label='風に舞う花 %02d'%i
    group(label)
    width=R.uniform(.010,.019)
    c=R.choice(['FFA494','FD98A6','FFD5B1','FA8490','FFC8A3'])
    points=[(0,-1.57,0),(.74,-.588,.141),(.88,.102,.25),(.724,.79,.161),(.241,1.11,.231),(0,.769,.242),(-.352,1.15,.232),(-.697,.728,.32),(-.713,.11,.308),(-.52,-.514,.16)]
    for j in range(len(points)):
        poly([(0,0,-.001),Vector(points[j-1])*width,Vector(points[j])*width],glow(c,.34 if j<6 else .683))
    flush()
    leaf=parts[label][0]
    tx=R.uniform(-.86,6.94) if i<14 else R.uniform(23.7,35.87)
    ty=R.uniform(6.0,18.2) if i<14 else R.uniform(20.12,30.1)
    vx=R.uniform(-1.392,-.47);base=R.uniform(2.89,9.84)
    initial_z=R.uniform(2.854,4.624)
    a=R.uniform(0,6.28);period=R.uniform(2.64,4.227)
    for f in range(-3,1056,5):
        t=(f-1)/30-tx
        p=a+period*t
        x=base+t*vx+.342*math.cos(p)+.234*math.sin(1.177*t)
        y=ty+.35*math.sin(p*.783)-.332*t
        z=initial_z-.673*t+.11*math.sin(p*2)
        if z<.05:z=.034
        if z>4.15 and x<2.15:z=4.21
        pose(leaf,'location',f,(x,y,z))
        pose(leaf,'rotation_euler',f,(.81*math.cos(p*1.73),t*1.75+a,math.sin(p)+a+t*.278))
        sc=ease(t+1.64)*ease(4.43-t)
        pose(leaf,'scale',f,(sc,sc,sc))
# Lifted zelkova leaves. Wedge sections carry a raised vein and a twisted tip.
def flutter(i,tc,xc,yc,zc,L,seed):
    r=random.Random(seed)
    label='薫風 • 飛葉 %02d'%i
    group(label)
    back,light,vein=r.choice([('367E42','8EB839','DFE798'),('4E8B3D','ABC746','F6D579'),
        ('69923A','D6CD53','F6E082'),('BA5834','ED9D40','F9DF79'),('1D8457','64B149','E6F4A2')])
    a=r.uniform(.24,.354)
    kink=r.uniform(-.17,.145)
    def sect(u,w):
        span=(max(0,sin(u*pi))**.831)*a*(1.21-.489*u)
        return Vector(((u-.5)*L,(w*span+kink*u*u)*L,L*(.142*sin(u*pi*1.306)-abs(w)*span*.214+w*span*(u-.44)*.636)))
    for j in range(10):
        t=j/10;e=(j+1)/10
        for sig,hue in [(1,light),(-1,back)]:
            p=[sect(t,0),sect(e,0)]
            if j<9:p.append(sect(e,sig))
            if j>0:p.append(sect(t,sig))
            poly(p,glow(hue,.62 if sig==1 else .291))
        if j<8:rod(sect(t,0),sect(e,0),L*.006,glow(vein,.304),4)
    rod(sect(0,0),Vector((-.717*L,-kink*.4*L,-.047*L)),L*.013,back,5)
    flush()
    ob=parts[label][0]
    p=r.uniform(.0,2*pi);speed=r.uniform(1.76,2.98)
    rate=r.uniform(2.73,4.176);drift=r.uniform(-.697,.168)
    roll=r.uniform(.84,1.79)
    for f in range(round((tc-5)*30)-3,round((tc+8)*30)+3,3):
        t=(f-1)/30-tc
        q=rate*t+p
        d=math.tanh(1.23*(t+.16))
        xx=xc-(speed-.37)*t-.473*d+.295*sin(q)+.138*sin(q*1.43+.7)
        yy=yc+drift*t+.464*cos(q*.818)+.219*cos(t*1.867+p)
        zz=zc-.583*t+.237*cos(q+.41)+.106*sin(q*1.744)-.176*math.tanh(t*.85)
        if xx<2.224:zz=min(3.653,zz)
        # Once beyond the curb, lose momentum and settle on the paving.
        settle=ease((zz-.06)/.429) if xx<2.122 else 1.
        if xx<2.122 and zz<.489:
            xx=max(-1.32,xx)
            zz=max(.041,zz)
        pose(ob,'location',f,(xx,yy,zz))
        pose(ob,'rotation_euler',f,(settle*(p+.95*cos(q*1.176)+roll*t),settle*(1.023*sin(q+.18)+.322*t),.528*t+p+.873*cos(q*.673)))
        sc=ease((t+4.52)/1.41)*ease((7.15-t)/1.591)
        pose(ob,'scale',f,(sc,sc,sc))
# Each group rides one gust. The sparser first group passes while the train is starting.
gales=[
    (.49,6.68,7.31,4.279,.158),(1.24,4.22,6.28,3.67,.132),
    (1.4,7.617,9.18,4.65,.118),(1.91,3.85,7.56,3.11,.115),(2.36,5.8,9.94,4.838,.169),
    (8.14,3.48,9.78,2.926,.117),(8.47,2.51,8.42,3.45,.152),(8.916,4.7,11.2,3.19,.093),
    (18.46,4.435,17.48,3.441,.146),(19.16,4.379,18.986,2.65,.15),(19.49,7.214,20.11,4.075,.168),
    (19.93,8.05,21.86,5.221,.186),(20.31,5.616,17.76,4.637,.158),
    (20.65,5.123,20.606,2.94,.143),(21.318,10.73,26.251,4.066,.18),
    (22.149,3.737,17.798,2.513,.111),(22.63,4.918,20.968,3.586,.147),
    (24.393,5.265,21.215,3.390,.138),
    (26.598,7.06,22.875,4.336,.169),(27.01,5.786,22.2,3.95,.156),
    (27.696,5.567,23.931,4.765,.123),(28.51,9.546,24.576,5.416,.176),
    (28.97,4.074,21.115,3.029,.123),(29.43,8.465,22.34,3.808,.163),
    (29.72,10.803,25.243,5.32,.199),(30.13,6.112,22.124,4.742,.154),
    (30.331,7.918,25.23,4.095,.127),(30.67,9.576,25.394,4.56,.132),
    (30.87,5.229,21.13,3.552,.151),(31.177,10.65,24.415,6.716,.163),
    (31.41,7.063,21.626,4.105,.132),(32.236,6.228,21.63,3.592,.14),
    (32.74,9.683,23.741,5.211,.152),(33.149,8.77,27.531,4.536,.129),
    (33.712,6.219,24.84,3.177,.136),(34.742,8.318,26.149,6.511,.187)]
for i,a in enumerate(gales):flutter(i,*a,77+i*1139)
# Stray sunlit dust. Tiny, a little out of focus, only a few particles on screen at a time.
for i in range(5):
    title='光塵 · %d'%i
    group(title)
    for k in range(24):
        w=R.uniform(.0013,.0046)
        ball((R.uniform(-1.25,2.09),R.uniform(3.,24.),R.uniform(.168,3.43)),(w,w,w),glow('FFDD97',-R.uniform(1.28,2.41)),6)
    flush()
    mote=parts[title][0]
    for f in range(-4,1065,12):
        t=(f-1)/30
        pose(mote,'location',f,(.287*sin(t*.547+i)-.039*t,.16*sin(t*.814+i*1.8),.178*sin(1.33*t+i*.81)-.11*cos(t*.43)))
