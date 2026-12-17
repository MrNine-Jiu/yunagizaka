"""潮音レコード / 純喫茶なぎ · hillside storefronts"""
import random
rnd=random.Random(418)
art=ROOT/'shops'
ink='#192438'; line='#313043'; metal='#57657D'; alu='#B7B7BD'; ivory='#FFEBD4'
red='#EF4025'; candy='#DA263D'; mango='#FFC127'; tile='#1D917F'; cedar='#894349'
mint='#41C9AA'; marine='#224C5D'; glass='#26374D'; clean='#BDC6DA'
warm=glow('#FFE276',2.2); bulb=glow('#FFC176',1.8); soft=glow('#FFE3B5',1.05)
teal=glow('#70FFE3',1.65); cherry=glow('#FF5D35',1.25)
def plaque(x,y,z,w,h,id,light=.35,bg=ink,border=.055):
    box((x+.074,y,z),(.142,w+border*2,h+border*2),bg,min(.038,border*.7))
    decal((x,y,z),w,h,'-X',art/(id+'.png'),light)
def balustrade(x,y,z,w,h,mat=ink):
    steps=math.ceil(w/1.3)
    for i in range(steps+1): box((x,y-w/2+i*w/steps,z+h/2),(.055,.055,h+.06),mat)
    for f in [.26,.93]: box((x,y,z+h*f),(.048,w+.045,.048),mat)
def condenser(x,y,z):
    box((x,y,z),(.48,1.08,.71),alu,.025)
    cyl((x-.25,y+.14,z),.295,.035,metal,'X',24)
    cyl((x-.27,y+.14,z),.265,.015,ink,'X',24)
    cyl((x-.30,y+.14,z),.061,.019,alu,'X')
    for i in range(4):
        box((x-.29,y+.14,z),(.01,.515,.02),alu,rot=(i*.7854,0,0))
    for k in range(7):box((x-.248,y-.356,z+.21-k*.066),(.02,.195,.028),line)
    for dy in [-.38,.38]:box((x,y+dy,z-.384),(.54,.077,.07),metal)
def awning(y,z,w,steps,c,edge_x=13.35):
    length=14.5-edge_x
    dz=length*.26
    for i in range(steps):
        cc=c if i%2==0 else ivory
        yy=y+(i-(steps-1)*.5)*w/steps
        box(((14.5+edge_x)/2,yy,z+dz*.5),(length*1.035,w/steps,.071),cc,rot=(-0.,-.254,0))
        box((edge_x,yy,z-.10),(.075,w/steps,.25),cc,.021)
    box((edge_x+.12,y,z-.075),(.081,w+.03,.09),ink)
    for dy in [-w*.47,0,w*.47]:rod((edge_x+.12,y+dy,z-.08),(14.46,y+dy,z-.37),.034,ink)
def festoon(x,y,z,w,k=24):
    for i in range(k+1):
        t=i/k
        p=(x,y-w*.5+w*t,z-.18*math.sin(math.pi*t))
        if i:rod(last,p,.013,ink,6)
        last=p
        ball((x,p[1],p[2]-.047),(.031,.031,.041),[warm,cherry,teal,bulb][i%4],8)
def shop_windows(y,z,w,h,count,f):
    box((14.452,y,z),(.18,w+.22,h+.19),line)
    box((14.285,y,z-h*.5),(.37,w+.35,.105),metal,.015)
    for j in range(count):
        a=w/count; ym=y-w*.5+a*(j+.5)
        box((14.33,ym,z),(.083,a-.077,h-.035),f[j%len(f)])
        box((14.25,ym,z+h*.29),(.112,a,.06),ink)
        box((14.27,ym,z+h*.41),(.052,a-.095,.042),bulb if j%3==0 else metal)
        box((14.24,ym-a*.5,z),(.14,.052,h),ink)
        # reflections high above the street
        l=a*.16
        poly([(14.277,ym+l,z+h*.18),(14.277,ym+l*.15,z+h*.18),(14.277,ym-l,z-h*.16),(14.277,ym-l*.1,z-h*.16)],'#425370')
        box((14.292,ym,z-h*.421),(.063,a-.06,h*.11),marine)
def wing(y,w,c,accent,h,frame):
    box((17.56,y,(h-4.16)/2),(6.12,w,h+4.16),c,.05)
    for f,th,a,col in [(h-.14,.35,.36,frame),(h+.021,.13,.44,clean),(h-1.52,.15,.12,accent),(h-1.34,.05,.12,ivory),(-3.91,.24,.22,frame)]:
        box((17.53,y,f),(6.26+a,w+.06,th),col,.02)
    for s in [-1,1]:
        r=y+s*(w/2-.15)
        box((14.4,r,h*.5-2),(.34,.29,h+3.98),frame,.022)
        cyl((14.183,r,h*.5-2.08),.058,h+3.78,alu)
        for z in [h-.55,1,-1.6,-3.1]:cyl((14.183,r,z),.078,.045,metal)
    for j in range(3):
        box((15.65+1.74*j,y-w/2-.015,h-1.84),(1.25,.07,1.86),line)
        for k in range(3):box((15.65+1.74*j+.392*(k-1),y-w/2-.052,h-1.84),(.33,.046,1.72),glass)
    balustrade(14.89,y,h+.08,w-.46,.65)
    for s in [-1,1]:
        for f in [.26,.91]:box((17.14,y+s*(w*.5-.23),h+.08+.65*f),(4.56,.043,.043),ink)
        for j in range(1,5):box((14.89+j*1.12,y+s*(w*.5-.23),h+.41),(.045,.045,.66),ink)
def sign_lamps(y,z,span,x):
    for dy in [-span,0,span]:
        a=y+dy
        rod((x+.28,a,z-.24),(x-.10,a,z+.145),.039,ink)
        box((x-.165,a,z+.12),(.23,.48,.105),ink,.017,rot=(0,-.32,0))
        box((x-.19,a,z+.06),(.228,.43,.034),warm,.009,rot=(0,-.32,0))

group('潮音唱片 | 红砖小楼')
wing(21,7.2,cedar,candy,4.8,'#612D36')
condenser(15.58,23.32,5.29)
condenser(15.58,23.32,6.075)
shop_windows(21,2.16,6.23,1.93,7,[glass,'#2A3042','#3F4458',line])
shop_windows(21,-.44,6.28,1.98,8,[glass,line,'#47566D'])
shop_windows(21,-2.85,6.07,2.15,6,[glass,'#945446','#D08B63',glass])
for j in range(2):
    box((14.035,21,-1.45+j*2.38),(.84,6.82,.162),candy,.019)
    box((13.62,21,-1.39+j*2.38),(.058,6.89,.041),red)
balustrade(13.68,21,1.058,6.52,.665)
for j,dy in enumerate([-2.53,-1.71,.72,1.6,2.49]):
    plaque(14.169,21+dy,2.009,.52,.81,['festival','jazz','jazz','sale','festival'][j],.23,border=.03)
for j,dy in enumerate([-2.45,-1.575,.92,1.64,2.5]):
    plaque(14.169,21+dy,-.479,.55,.856,['sale','jazz','festival','sale','festival'][j],.22,border=.023)
for dy in [-2.96,-1.06,1.06,2.96]:
    box((13.56,21+dy,1.106),(.072,.61,.074),warm,.012)
awning(21,-1.587,6.81,21,candy)
for y in [17.92,24.08]:
    for z in [2.5,.3,-2.37]: box((14.08,y,z),(.11,.093,1.04),red)

group('潮音唱片 | 手绘灯箱和袖看板')
plaque(13.84,21,3.77,6.39,1.576,'shione',.56,ink,.091)
for dy in [-2.56,0,2.56]:box((14.24,21+dy,3.79),(.5,.23,1.53),metal)
sign_lamps(21,4.565,2.39,13.84)
festoon(13.975,21,2.895,6.67,36)
festoon(13.952,21,.766,6.23,32)
plaque(13.89,21.377,.214,4.18,1.085,'bands',.47,ink,.042)
box((13.93,17.728,1.935),(1.316,.4,4.765),ink,.059)
box((13.273,17.72,1.95),(.11,.328,4.61),red,.025)
decal((13.925,17.519,1.935),1.196,4.584,'-Y',art/'blade.png',.415)
for z in [.44,3.49]:
    box((13.21,17.72,z),(.038,.336,.175),mango)
    box((14.31,17.93,z),(.38,.129,.136),metal)
for y in [18.585,23.48]:
    for z in [-.35,-1.84]:rod((14.25,y,z),(12.97,y,z),.037,line)
    cyl((12.931,y,-1.098),.039,1.837,ink)
    plaque(12.886,y+.407,-1.08,.778,1.399,'sale' if y>22 else 'festival',.276,border=.026)

group('潮音唱片 | 分类唱片箱')
for j in range(4):
    y=19.095+j*1.29
    box((13.894,y,-1.128),(.682,1.113,.55),marine,.026)
    box((13.542,y,-1.122),(.03,1.015,.408),tile,.012)
    box((13.527,y,-.872),(.061,1.136,.071),metal,.009)
    box((13.55,y,-1.39),(.074,1.13,.064),line)
    poly([(13.52,y+.427,-1.291),(13.52,y+.427,-.97),(13.52,y-.382,-.97)],mango)
    for k in range(14):
        col=rnd.choice([ink,line,mango,red,candy,ivory,clean,marine,mint,cedar,tile])
        box((13.86,y-.45+k*.066,-.753+rnd.random()*.098),(.512,.049,.524),col,.006,rot=(.107+.122*j,0,0))

group('潮音唱片 | 天台唱盘与唱针')
yaw=math.radians(29)
cs,sn=math.cos(yaw),math.sin(yaw)
def rp(u,v,d=0):
    return (14.85+sn*u-cs*d,21-cs*u-sn*d,6.754+v)
def rr(rad,theta,d=0):
    return rp(rad*math.cos(theta),rad*math.sin(theta),d)
def ring(outer,inner,d,col,seg=96):
    for i in range(seg):
        a,b=math.tau*i/seg,math.tau*(i+1)/seg
        pts=[rr(outer,a,d),rr(outer,b,d),rr(inner,b,d)]
        if inner>0:pts.append(rr(inner,a,d))
        poly(pts,col)
def wall(r,d1,d2,col,seg=96):
    for i in range(seg):
        a,b=math.tau*i/seg,math.tau*(i+1)/seg
        poly([rr(r,a,d1),rr(r,b,d1),rr(r,b,d2),rr(r,a,d2)],col)
def drum(r,d,thick,col,seg=96):
    # A short, diagonally mounted cylinder with independent front and back.
    ring(r,0,d,col,seg)
    ring(r,0,d-thick,col,seg)
    wall(r,d-thick,d,col,seg)
for x in [-.895,.895]:
    rod(rp(x,-1.876,-.168),rp(x,-1.22,-.168),.079,ink)
    rod(rp(x,-1.876,-1.245),rp(x,-1.22,-.168),.058,line)
    rod(rp(x,-1.876,-.168),rp(x,-1.876,-1.245),.063,line)
rod(rp(-1.22,-1.829,-.17),rp(1.22,-1.829,-.17),.056,ink)
drum(1.848,.008,.21,ink)
ring(1.803,1.757,.018,warm)
ring(1.704,1.683,.015,marine)
ring(1.676,.774,.014,'#1C1E36')
for i in range(7):
    r=.841+i*.125
    ring(r,r-.013,.026,'#404359')
group('潮音 | 唱盘反光')
for a1,a2 in [(2.82,2.956),(2.973,3.004),(5.942,6.071),(6.094,6.167)]:
    poly([rr(1.698,a1,.029),rr(1.698,a2,.029),rr(.767,a2,.029),rr(.767,a1,.029)],'#707791')
group('潮音 | 针头与灯泡')
for i in range(16):
    p=rr(1.78,i*math.tau/16,.046)
    ball(p,(.044,.044,.044),warm,8)
drum(.776,.052,.034,'#BC2D37',64)
ring(.738,.449,.056,glow('#CA2834',.31),64)
ring(.447,.201,.058,glow('#F64A27',.47),64)
ring(.204,.127,.064,warm,48)
ring(.129,0,.071,ink,48)
ring(.054,0,.073,metal,32)
# off-axis spindle assembly and counterweight
def disk_axle(u,v,a,b,r,c):
    rod(rp(u,v,a),rp(u,v,b),r,c,32)
rod(rp(1.14,1.08,-.116),rp(1.478,1.378,-.116),.109,ink,12)
disk_axle(1.478,1.378,-.212,.324,.176,candy)
disk_axle(1.478,1.378,.324,.355,.154,ink)
disk_axle(1.478,1.378,.356,.392,.123,warm)
rod(rp(1.478,1.378,.231),rp(1.258,.104,.231),.084,line)
rod(rp(1.478,1.378,.26),rp(1.258,.104,.26),.059,alu)
rod(rp(1.258,.104,.232),rp(.862,-.352,.232),.076,ink)
rod(rp(1.258,.104,.268),rp(.862,-.352,.268),.051,alu)
disk_axle(1.258,.104,.218,.331,.077,metal)
disk_axle(.86,-.352,.079,.16,.143,line)
def stylus(halfwidth,d,c):
    a,b=.87,-.362
    h,w=.176,halfwidth
    poly([rp(a+(u+v)*.707,b+(u-v)*.707,d) for u,v in [(-h,w),(-h,-w),(h,-w),(h,w)]],c)
stylus(.132,.294,ink)
stylus(.101,.316,warm)

group('纯喫茶なぎ | 绿瓦与窗台')
wing(14.1,6.592,'#5B8281','#406B62',4.59,marine)
condenser(15.53,16.35,5.087)
box((17.904,13.7,5.178),(3.932,4.237,1.152),marine,.027)
box((17.904,13.7,5.797),(4.135,4.532,.129),metal,.031)
box((15.9,13.7,5.255),(.153,3.681,.66),ink)
for j in range(5):box((15.799,13.7+(j-2)*.712,5.258),(.082,.66,.48),glass)
shop_windows(14.1,2.181,5.835,1.614,6,[glass,'#634342','#AB6848',glass])
shop_windows(14.1,-.233,5.91,2.051,5,['#492F32',glass,marine,glass])
shop_windows(14.1,-2.824,5.976,2.102,5,['#914B31','#D0763E',glass,'#593632'])
for z in [1.313,-1.302]:
    box((14.061,14.1,z),(.907,6.423,.153),marine,.026)
    box((13.613,14.1,z+.012),(.122,6.448,.073),mint)
    balustrade(13.816,14.1,z+.14,5.922,.699,'#412D32')
for y in [11.92,13.288,14.689,16.151]:
    plaque(14.17,y,2.107,.64,.798,'jazz' if y<13.7 else 'festival',.29,border=.021)
plaque(13.893,14.1,3.653,5.99,1.444,'cafe',.5,marine,.076)
sign_lamps(14.1,4.443,2.238,13.86)
awning(14.1,1.148,6.312,17,tile,13.233)
awning(14.1,-1.445,6.312,17,tile,13.233)
festoon(13.711,14.1,2.739,5.922,23)
for j in range(5):
    y=11.689+j*1.196
    for h in [.519,-2.069]:
        rod((13.535,y,h+.482),(13.535,y,h+.192),.017,ink)
        ball((13.535,y,h),(.174,.186,.242),bulb,12)
        for dz in [-.213,.213]: cyl((13.535,y,h+dz),.118,.045,ink)
for j in range(8):
    y=11.458+j*.756
    box((13.365,y,.096),(.042,.732,.637),marine)
    decal((13.336,y,.096),.728,.633,'-X',art/'noren.png',.273)
rod((13.369,11.046,.438),(13.369,17.133,.438),.037,cedar)
for y in [11.407,16.819]:
    plaque(13.448,y,-2.881,.676,1.043,'festival',.23,border=.054)
    box((13.931,y,-3.842),(.756,.793,.316),cedar,.043)
    for k in range(11):
        ball((13.929+rnd.uniform(-.24,.24),y+rnd.uniform(-.254,.254),-3.647+rnd.random()*.251),(.163,.167,.212),rnd.choice(['#208B63','#67BA4E','#A2CB61']),8)

# Final frontage pass. Display rails and the little album sleeves are actual geometry.
group('潮音唱片 | 试听窗、展架与封套')
for j,yy in enumerate((19.193,20.12,21,21.85,22.786)):
    if j not in (1,2):continue
    for z in (1.36,1.935,2.533):
        box((14.161,yy,z),(.164,.758,.045),cedar,.008)
        box((14.072,yy,z+.035),(.024,.747,.024),gold2:='#F7B362')
        box((14.178,yy,z-.046),(.112,.691,.018),soft)
    for dz in [0,.584]:
        for du in [-.181,.181]:
            cc=rnd.choice(['#CC5941','#24968B','#DB9930','#C196A5','#826190'])
            yc=yy+du;zc=1.63+dz
            box((14.162,yc,zc),(.043,.329,.348),cc,.008)
            cyl((14.138,yc,zc),.109,.019,ink,'X',28)
            cyl((14.125,yc,zc),.047,.013,mango,'X',18)
            box((14.133,yc,zc+.139),(.027,.227,.021),ivory)
for y in [17.55,24.45]:
    for h in (.18,2.44,4.427):
        box((14.031,y,h),(.226,.107,.134),line,.012)
        cyl((13.874,y,h),.044,.131,metal,'X',12)
    for z in [1.35,3.69]:
        box((13.9,y,z),(.207,.23,.23),red,.015)
        box((13.797,y,z),(.023,.155,.112),warm,.007)
for x,y,z in [(15.58,23.32,5.29),(15.58,23.32,6.075),(15.53,16.35,5.087)]:
    for radius in (.094,.15,.205,.259):
        for i in range(28):
            def point(a):return x-.307,y+.14+radius*cos(a),z+radius*sin(a)
            rod(point(math.tau*i/28),point(math.tau*(i+1)/28),.0052,alu,5)
    for q in (-.21,.208):
        cyl((x+.06,y-.571,z+q),.042,.21,clean,'Y',8)
        rod((x+.06,y-.644,z+q),(x+.353,y-.647,z+q-.104),.03,line)
for x in [14.965,15.565]:
    rod((x,20.095,4.939),(x,21.763,5.269),.052,line)
    rod((x,21.763,4.939),(x,20.095,5.269),.052,line)
# Leave an open avenue and pavement between the rail viaduct and shopfronts.
flush()
store_transform=Matrix.Translation((19.24,24.71,7.193))@Matrix.Scale(1.085,4)@Matrix.Translation((-14.85,-21.,-6.754))
for obj in list(coll.objects):
    if obj.type=='MESH':obj.data.transform(store_transform)
