"""駅の可動柵・通勤電車. Run directly with Pillow to regenerate all illustrated labels.
Inside Blender the station builder supplies mesh primitives and ROOT.
"""
from pathlib import Path

def rail_paint(dest):
    from PIL import Image, ImageDraw, ImageFont
    from functools import lru_cache
    dest.mkdir(exist_ok=True, parents=True)
    ivory='#fff4df'; navy='#152039'; red='#e64022'; gold='#ffcb36'; aqua='#46efd4'
    @lru_cache(None)
    def face(n,en=False):
        return ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if en else 'YuGothB.ttc'), n)
    def blank(w,h,c):
        nonlocal im,p
        im=Image.new('RGB',(w,h),c); p=ImageDraw.Draw(im)
    im=p=None
    def cap(x,y,t,n,c,en=False):
        f=face(n,en); a,b,d,e=p.textbbox((0,0),t,font=f)
        p.text((round(x-(d+a)*.5),round(y-(e+b)*.5)),t,font=f,fill=c)
    def save(n):
        im.save(dest/(n+'.png'),compress_level=6)
    def caution(x,y,r):
        p.polygon([(x-r,y+r*.85),(x,y-r),(x+r,y+r*.85)],navy)
        p.polygon([(x-.83*r,y+r*.76),(x,y-.79*r),(x+.83*r,y+r*.76)],gold)
        cap(x,y+.22*r,'!',int(1.05*r),navy,True)
    blank(576,154,navy)
    caution(82,76,69); cap(355,54,'足もと注意',47,ivory); cap(355,111,'WATCH YOUR STEP',28,gold,True);save('step')
    blank(777,144,ivory)
    caution(88,70,68);cap(465,44,'手をはさまないよう',44,navy)
    cap(465,101,'ご注意ください',34,red);save('hand')
    blank(144,144,ivory)
    p.ellipse((8,8,136,136),outline=red,width=13)
    p.ellipse((65,32,84,51),fill=navy)
    p.rounded_rectangle((61,54,86,87),10,navy)
    p.line((42,63,75,60,98,82),navy,8);p.line((46,105,74,76,94,112),navy,9)
    p.line((29,26,114,117),red,13);save('stop')
    blank(710,206,'#faf6dd')
    p.rounded_rectangle((0,0,316,205),18,red);cap(155,92,'非常',104,ivory)
    cap(156,170,'EMERGENCY',27,ivory,True);cap(505,71,'開放レバー',59,navy)
    p.rectangle((359,127,649,165),fill=red);p.polygon([(630,103),(707,147),(630,188)],red);save('lever')
    for i in range(-2,13):
        j=1+i%4
        blank(680,122,ivory);cap(93,60,str(5+i//4),95,navy,True)
        cap(220,62,'号車',46,navy); cap(387,60,str(j),95,navy,True);cap(533,62,'番ドア',46,navy)
        save('door%d'%(i+3))
    blank(400,72,'#c43420')
    for x in [33,66,107,293,334,367]:
        d=-1 if x<200 else 1
        p.line([(x-10*d,13),(x+8*d,36),(x-10*d,59)],ivory,7)
    cap(200,36,'開 閉',32,ivory);save('slide')
    # The unit is named on the latch and its small blue anodised plate.
    blank(711,179,'#cdd4d6')
    p.rounded_rectangle((1,1,709,177),14,outline=navy,width=6)
    p.rectangle((16,15,164,164),fill=navy)
    cap(89,69,'YN',67,aqua,True)
    cap(89,126,'SERIES',28,ivory,True)
    cap(310,54,'YN-PG 20',53,navy,True)
    cap(308,119,'可動式ホーム柵',34,navy)
    j=466
    for c in [1,2,1,4,2,3,1,3,3,2,1,1,4,2,2,1,1,2,3,1,1,3,2,2,4]:
        p.rectangle((j,28,j+c*2,119),fill=navy)
        j+=c*2+4
    cap(568,138,'07 - 4A - 1983',27,navy,True)
    save('unit')
    blank(488,126,'#ffe798')
    p.rectangle((0,0,488,126),outline='#8d4323',width=6)
    caution(68,62,48)
    cap(289,44,'のりだし禁止',41,navy)
    cap(288,92,'DO NOT LEAN OVER',23,navy,True)
    save('top')
    blank(520,132,'#151928')
    p.rectangle((3,3,202,128),fill='#db4827');cap(102,64,'快速',73,ivory);cap(363,50,'東　浜',70,ivory)
    cap(362,105,'HIGASHIHAMA',21,gold,True)
    for x in range(4,520,6): p.line((x,0,x,132),'#59303c',1)
    save('led')
    blank(388,98,navy);cap(195,49,'YN   07',69,ivory,True);save('yn')
    blank(392,78,ivory)
    p.rectangle((1,1,105,77),fill=red)
    cap(53,40,'！',56,ivory)
    cap(247,39,'かけこみ禁止',39,navy)
    save('warning')
    blank(456,193,'#235771')
    p.rounded_rectangle((4,5,449,186),17,outline=ivory,width=7)
    cap(228,68,'優 先 席',82,ivory)
    cap(228,148,'PRIORITY  SEAT',37,aqua,True)
    save('priority')
    blank(278,130,'#f1eee6')
    p.ellipse((137,9,194,66),fill=red)
    p.polygon([(16,101),(95,39),(251,94),(122,70),(71,129),(77,90)],'#148f81')
    save('bird')
    for q in (0,1):
        w,h=(770,512) if not q else (330,574)
        blank(w,h,navy)
        for y in range(h):
            t=y/h; p.line((0,y,w,y),(round(70-32*t),round(108-49*t),round(138-44*t)))
        # Reflections and dark shapes in the cabin, seen through tinted glass.
        p.rectangle((0,24,w,46),'#386077');p.rectangle((0,25,w,29),'#a9d0ca')
        for x in range(80,w,320):
            p.rounded_rectangle((x,123,x+260,h-123),26,'#304362',outline='#344966',width=9)
            p.rounded_rectangle((x+8,133,x+252,h-135),16,'#3a556e')
            p.rectangle((x-17,24,x-13,h-34),'#7295a4')
            for j in [x+43,x+134,x+221]:
                p.line((j,44,j,78),'#394e64',4)
                p.polygon([(j,72),(j-17,98),(j+17,98)],outline='#4b6f80',width=5)
        p.rectangle((0,h-99,w,h-81),'#36516d')
        p.rectangle((0,h-69,w,h-30),'#2d465f')
        wash=Image.new('RGBA',(w,h));d=ImageDraw.Draw(wash)
        for x,ww,a in [(35,20,13),(65,110,12),(355,40,13),(400,70,18),(520,10,40)]:
            d.polygon([(x,0),(x+ww,0),(x+ww+200,h),(x+200,h)],fill=(211,227,254,int(a*1.81)))
        d.polygon([(0,0),(w,0),(w,h*.34),(0,h*.71)],fill=(175,211,252,11))
        im.paste(wash,mask=wash.getchannel('A'));save('glass%d'%q)
if 'group' not in globals():
    rail_paint(Path(__file__).resolve().parent/'rail')

def make_barriers():
    # Right / left edges use separate mirrored sill profiles. 'u' is viewer's right.
    path=ROOT/'rail'
    night='#22283e'; blue='#343c56'; faceblue='#535976'
    ice='#bdc7d3'; metal='#8c98b4'; orange='#e54b25'; ruby='#ab1e28'
    glass=glow('#2BE7CF',1.43); amber='#ffc330'
    for s,x,label in [(1,2.35,'04'),(-1,-6.35,'03')]:
        group('安全柵 · '+label)
        side='-X' if s==1 else '+X'
        def loc(u,z,f=0):
            return (x-f*s,y-u*s,z)
        def block(u,z,f,w,h,d,c,b=0):
            box(loc(u,z,f),(d,w,h),c,b)
        def stamp(u,z,f,w,h,n):
            decal(loc(u,z,f),w,h,side,path/(n+'.png'))
        # Flared octagonal profiles with a mechanical chamfer.
        def escutcheon(u,z,w,h,cut,f0,f1,edge,paint,bevel=.014):
            def profile(f,be):
                a=w/2-be;b=h/2-be;c=cut-be*.55
                return [loc(u+i,z+j,f) for i,j in [
                    (-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),
                    (a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c)]]
            back=profile(f0,0);rim=profile(f1-bevel,0);cover=profile(f1,bevel)
            for a,b,cl in [(back,rim,edge),(rim,cover,paint)]:
                for k in range(8):
                    poly([a[k-1],a[k],b[k],b[k-1]],cl)
            poly(cover,paint)
        # Shared continuous floor rail and grip tracks
        y=26.4
        for z,f,w,d,c in [(.036,0,.072,.26,night),(.094,0,.044,.234,metal),(.12,.106,.009,.016,ice)]:
            block(0,z,f,72,w,d,c)
        for k in range(-2,13):
            y=4.8*k+2.4
            block(0,.596,0,2.65,1.05,.248,blue)
            block(0,.236,.124,2.57,.236,.026,night)
            block(0,.179,.141,2.603,.037,.014,orange)
            block(0,.542,.123,2.615,.646,.032,faceblue)
            block(0,.923,.129,2.58,.137,.018,orange)
            block(0,1.017,.132,2.615,.028,.022,ruby)
            block(0,1.072,0,2.59,.077,.29,faceblue)
            block(0,1.107,.14,2.61,.03,.041,metal)
            block(0,1.146,0,2.639,.068,.305,ice,.008)
            block(0,1.136,.15,2.62,.012,.015,metal)
            # Rolled lip, continuous rubber seal and rounded frost-blue highlight.
            near=(s==1 and -1<=k<=6) or (s<0 and -1<=k<=2)
            block(0,1.117,.149,2.597,.008,.031,'#283754')
            block(0,1.152,.151,2.603,.007,.008,'#f7f4e8')
            for i in [-1,1]:
                block(0,1.18,i*.128,2.477,.003,.006,'#8798B3')
            if near:
                for i in [-1,1]:
                    block(.022*i,1.180,.0,.0027,.002,.297,'#919EAB')
                    block(.019*i,.561,.14,.003,.713,.003,'#BBC8D1')
                # Roller inspection tabs.
                for u0 in (-.816,-.352,.372,.824):
                    block(u0,.206,.143,.112,.023,.012,metal,.003)
                    cyl(loc(u0,.206,.151),.005,.006,night,'X',10)
            block(0,.61,.146,.017,.984,.016,blue)
            block(0,1.174,0,.018,.015,.316,blue)
            stamp(-.657,.919,.142,.61,.114,'hand')
            stamp(.67,.919,.142,.606,.113,'door%d'%(k+3))
            for flank in [-1,1]:
                u=.638*flank
                stamp(.202*flank,.919,.143,.114,.114,'stop')
                escutcheon(u,.516,1.071,.598,.065,.131,.16,night,'#6f7894',.01)
                escutcheon(u,.520,1.038,.568,.061,.158,.192,metal,'#edeee8')
                # Four steel quarter-turn fasteners
                for dx in (-.43,.43):
                    for dz in (-.204,.204):
                        cyl(loc(u+dx,.52+dz,.194),.019,.006,'#515F78','X',12)
                        cyl(loc(u+dx,.52+dz,.198),.0134,.005,'#ABBBC4','X',12)
                        box(loc(u+dx,.52+dz,.2013),(.002,.019,.0045),night,rot=(dx*2+dz,0,0))
                if near:
                    for r1 in [-.167,.167]:
                        block(u+flank*.517,.518+r1,.175,.038,.094,.021,'#687389',.004)
                        for i in range(3):
                            cyl(loc(u+flank*.522,.518+r1+(i-1)*.031,.189),.013,.027,ice if i!=1 else metal,'Z',10)
                    # Dished lock & quarter-turn keyway
                    a=u-flank*.379
                    for r1,z1,c1 in [(.032,.195,blue),(.028,.198,metal),(.022,.201,'#DADAD7'),(.018,.202,'#8491a5')]:
                        cyl(loc(a,.405,z1),r1,.004,c1,'X',18)
                    block(a,.405,.2046,.0046,.021,.002,night)
                    block(a-.003,.409,.2046,.008,.005,.002,night)
                if flank>0:
                    stamp(u-.172,.690,.197,.398,.105,'step')
                    stamp(u-.128,.317,.194,.253,.064,'unit')
                    for j in range(6):
                        block(u+.172,.381+.046*j,.193,.258,.022,.008,blue)
                        block(u+.172,.367+.046*j,.195,.248,.005,.005,ice)
                        if near:
                            block(u+.172,.388+.046*j,.198,.262,.008,.011,'#ADB8C4',.002)
                            block(u+.172,.383+.046*j,.204,.248,.003,.003,'#F5EFE1')
                else:
                    stamp(u-.127,.525,.196,.623,.169,'lever')
                    block(u+.297,.535,.202,.141,.167,.032,metal,.012)
                    block(u+.297,.541,.216,.106,.133,.031,night)
                    block(u+.297,.531,.236,.078,.089,.019,orange,.006)
                    if near:
                        block(u+.297,.563,.247,.102,.022,.027,'#FD6337',.006)
                        block(u+.297,.549,.246,.083,.005,.01,ruby)
                        for i in range(3):
                            block(u+.297,.515+i*.006,.246,.054,.002,.002,'#FFBF84')
                block(u,1.181,0,.958,.004,.246,'#667592',.0016)
                block(u,1.184,0,.947,.008,.24,metal,.003)
                block(u,1.191,0,.934,.008,.228,'#d2d9df',.003)
                if near:
                    # Flush pull to lift the lid, rain guard and piano hinge.
                    h=u+flank*.324
                    block(h,1.195,0,.063,.003,.149,'#8290A5',.001)
                    block(h,1.197,0,.048,.003,.131,'#394261',.001)
                    block(h+flank*.009,1.199,0,.021,.004,.129,'#E8ECCF',.0014)
                    for i in range(4):
                        cyl(loc(u-flank*.453,1.194,(i-1.5)*.041),.008,.038,metal if i%2 else ice,'X',10)
                    stamp(u,1.072,.146,.172,.043,'unit')
                for i in (-1,1):
                    for j in (-1,1):
                        cyl(loc(u+i*.407,1.196,j*.079),.012,.003,blue,'Z',12)
                        if near:
                            cyl(loc(u+i*.407,1.198,j*.079),.0087,.003,metal,'Z',10)
                            box(loc(u+i*.407,1.200,j*.079),(.013,.0027,.0014),night,rot=(0,0,.635*i*j))
                if flank<0:
                    block(u,1.196,0,.289,.002,.121,'#D5A039')
                    decal(loc(u,1.1978,0),.111,.281,'+Z',path/'top.png',.15)
                    for i in (-1,1):
                        block(u+i*.198,1.197,0,.056,.005,.135,amber)
                        for j in (-.015,.014):
                            box(loc(u+i*.198+j,1.2,0),(.135,.01,.002),night,rot=(0,0,.201))
                else:
                    decal(loc(u,1.197,0),.095,.319,'+Z',path/'step.png')
                # Gate side posts / diagonal amber marker and 3-part interlock LED
                t=flank*1.316
                block(t,.612,0,.142,1.16,.309,night,.009)
                block(t,.663,.149,.119,.99,.031,blue)
                escutcheon(t,.90,.092,.383,.034,.162,.182,amber,'#f67822',.007)
                for j in range(3): block(t,.201+j*.027,.168,.117,.017,.012,amber)
                block(t,1.159,0,.228,.083,.345,night,.009)
                block(t,1.182,.165,.187,.038,.034,'#197A83',.006)
                block(t,1.202,.125,.188,.009,.094,'#316E78',.002)
                for i in range(3):
                    tt=t+(i-1)*.057
                    block(tt,1.182,.18,.053,.025,.009,glass,.003)
                    block(tt,1.207,.129,.053,.008,.076,glass,.002)
                    block(tt,1.182,.184,.046,.004,.002,glow('#CDFDEE',1.82))
                block(t,1.201,-.08,.155,.014,.051,glass,.005)
                if near:
                    block(t,1.201,.004,.154,.005,.034,'#49556D',.002)
                    for i in [-1,1]:
                        cyl(loc(t+i*.048,1.205,0),.007,.005,metal,'Z',10)
                    for j in range(9):
                        block(t,.765+.033*j,.183,.058,.003,.002,'#FFC257')
                    block(t,.468,.168,.074,.261,.012,'#172339',.004)
                    for j in [0,1]:
                        cyl(loc(t,.409+.115*j,.177),.024,.009,blue,'X',14)
                        cyl(loc(t,.409+.115*j,.183),.016,.006,'#15283C','X',14)
                        cyl(loc(t-.004,.415+.115*j,.187),.005,.003,'#8CC8CF','X',8)
            # Two sliding wings, 18 full-depth slats and a double centre mullion.
            y+=2.4
            for flank in [-1,1]:
                u=flank*.54
                block(u,.202,0,1.032,.128,.10,metal)
                block(u,.259,.002,1.032,.026,.119,ice)
                block(u,.979,0,1.04,.148,.105,blue)
                block(u,1.001,.056,1.006,.082,.018,'#bf3822')
                stamp(u,1.001,.068,.365,.068,'slide')
                block(u,1.073,.002,1.04,.078,.144,night)
                block(u,1.104,0,1.039,.032,.146,metal)
                block(.024*flank,.625,0,.043,.984,.129,blue)
                block(.007*flank,.613,.06,.012,.944,.026,'#161F35')
                block(.045*flank,.674,.062,.008,.797,.015,metal)
                block(u,1.115,.067,1.031,.008,.015,'#DCE2E4')
                if near:
                    for q in [.108,.955]:
                        for z in [1.001,.207]:
                            cyl(loc(q*flank,z,.067),.009,.008,'#A4AFC0','X',10)
                    block(u,.259,.063,.951,.007,.009,'#74859D')
                    for z in [.308,.866]:
                        block(flank*.026,z,.071,.051,.037,.018,night,.003)
                for j in range(9):
                    r=(j+.91)*.109*flank
                    block(r,.593,0,.035,.686,.061,blue)
                    block(r,.594,.032,.014,.675,.008,'#636c87')

def make_carriage():
    group('列车')
    path=ROOT/'rail'
    x=-8.32
    steel='#9daac4';light='#d4dce0';shadow='#53617e';ink='#191f35'; blue='#344460'
    aluminium='#b4c2d1'; orange='#ff5926'; yellow='#ffce4d'
    # 19.20 m pitch. Brake gear and articulated wheelsets underneath.
    def b(dx,y,z,w,l,h,c,v=0):
        box((x+dx,y,z),(w,l,h),c,v)
    b(0,0,-.19,2.669,18.88,.28,ink,.06)
    for y in (-4.1,-1.56,1.05,3.8):
        b(0,y,-.48,1.986,2.32,.525,blue,.08)
        for side in (-1,1):
            b(side*.997,y,-.423,.026,2.19,.244,shadow)
            for j in range(7):
                b(side*1.016,y-.98+j*.316,-.423,.019,.027,.236,blue)
    for end in (-1,1):
        y=6.61*end
        b(0,y,-.453,1.986,3.26,.31,blue,.059)
        for j in (-1,1):
            z=-.694
            axle=y+j*1.029
            cyl((x,axle,z),.109,2.175,ink,'X',12)
            for side in (-1,1):
                cyl((x+.788*side,axle,z),.398,.163,ink,'X',24)
                cyl((x+.886*side,axle,z),.312,.046,shadow,'X',24)
                cyl((x+.926*side,axle,z),.228,.061,blue,'X',18)
                b(side*.96,axle,z,.215,.266,.237,shadow,.051)
                rod((x+.99*side,axle,z),(x+.99*side,y,-.512),.045,steel)
    # Rounded roof built up from extruded facets.
    b(0,0,1.252,2.772,18.935,2.948,steel,.106)
    outline=[(-1.382,2.51),(-1.382,2.777),(-1.347,2.89),(-1.254,3.008),(-1.086,3.104),
             (-.89,3.158),(-.489,3.212),(0,3.222),(.489,3.212),(.89,3.158),
             (1.086,3.104),(1.254,3.008),(1.347,2.89),(1.382,2.777),(1.382,2.51)]
    def roof(y):
        return [(x+dx,y,z) for dx,z in outline]
    a=roof(-9.418);c=roof(9.418)
    for j in range(1,len(a)):
        poly([a[j-1],a[j],c[j],c[j-1]],['#aab4c8','#d1dce2','#e5e9eb','#dce5eb','#c5cfdd','#b7c3d5','#a2b2c6'][min(j-1,len(a)-1-j)])
    poly(a[::-1],aluminium);poly(c,aluminium)
    for end in (-1,1):
        # Bellows, central passage and raised rain seal
        b(0,end*9.465,1.303,1.20,.068,2.5,blue,.02)
        b(0,end*9.54,1.238,1.147,.12,2.361,ink)
        for j in range(3):
            b(0,end*(9.493+j*.039),1.254,1.198,.019,2.398,shadow,.008)
        b(0,end*9.544,-.139,.797,.101,.265,shadow)
        for v in (-1,1): b(v*1.298,end*9.374,1.298,.147,.082,2.645,shadow,.015)
        # Recessed roof chiller with paired fan shrouds
        r=end*4.56
        b(0,r,3.202,1.75,5.0,.158,shadow,.053)
        b(0,r,3.241,1.67,4.944,.135,aluminium,.051)
        for q in (-1,1):
            cyl((x,r+q*1.067,3.306),.691,.027,blue,'Z',28)
            cyl((x,r+q*1.067,3.322),.142,.025,steel,'Z',14)
            for j in range(9):
                b(0,r+q*1.067+(j-4)*.128,3.325,2*math.sqrt(.67**2-((j-4)*.128)**2),.023,.014,steel)
    # Orange side livery, half-height opening windows, sill mouldings,
    # amber door seals and destination boards.
    for side in (-1,1):
        normal='+X' if side>0 else '-X'
        def plate(y,z,d,w,h,thick,col,v=0):
            b(side*d,y,z,thick,w,h,col,v)
        def print_at(y,z,d,w,h,name,e=0):
            decal((x+side*d,y,z),w,h,normal,path/(name+'.png'),e)
        for z,h,c in [(-.114,.091,shadow),(.314,.13,aluminium),(.456,.11,orange),(.608,.165,light),
                      (1.465,1.53,shadow),(2.316,.169,steel),(2.463,.107,orange),(2.624,.21,light)]:
            plate(0,z,1.385,18.758,h,.016,c)
        for z,h,c in [(.359,.019,light),(.530,.021,'#cc3326'),(.763,.039,blue),(2.298,.016,aluminium),
                      (2.529,.014,'#f4c480'),(2.745,.038,aluminium),(2.800,.022,shadow)]:
            plate(0,z,1.398,18.759,h,.022,c)
        for y in [-7.2,-2.4,2.4,7.2]:
            plate(y,1.176,1.405,1.713,2.436,.044,ink,.016)
            plate(y,2.347,1.429,1.649,.061,.016,blue)
            plate(y,2.319,1.449,.362,.063,.023,'#403542',.006)
            for b1 in range(5):
                plate(y+(b1-2)*.057,2.316,1.466,.052,.032,.016,glow('#F8AC46',1.27),.004)
            plate(y,2.372,1.452,1.777,.031,.099,aluminium,.008)
            plate(y,2.418,1.445,1.819,.028,.053,'#6B7793',.006)
            for t in [-1,1]:
                v=y+t*.374
                plate(y+t*.831,1.138,1.435,.089,2.357,.056,light,.012)
                plate(y+t*.767,1.138,1.452,.031,2.326,.027,yellow)
                plate(v,1.156,1.429,.718,2.287,.021,'#5e6b84')
                plate(v,1.484,1.451,.588,1.277,.025,blue,.012)
                print_at(v,1.484,1.467,.526,1.197,'glass1',.232)
                for vv in [-.269,.269]:
                    plate(v+vv,1.484,1.469,.014,1.203,.019,'#8598A8',.003)
                for z1 in [.862,2.097]:
                    plate(v,z1,1.469,.538,.012,.018,'#8DA5AE',.003)
                print_at(v,1.176,1.47,.429,.082,'warning',.155)
                for h1 in [1.294,1.327]:
                    plate(v,h1,1.47,.528,.012 if h1<1.3 else .016,.009,'#89B2AA')
                plate(y+t*.698,1.195,1.447,.02,2.164,.028,steel)
                plate(v,.694,1.444,.696,.031,.018,'#8997b0')
                plate(v,.398,1.443,.694,.123,.024,orange)
                plate(v,.079,1.445,.697,.058,.017,steel)
                plate(y+t*.213,.732,1.456,.185,.06,.03,ink)
                plate(y+t*.213,.751,1.475,.153,.019,.017,steel)
                for dz in [1.542,2.041]:
                    plate(y+t*.848,dz,1.468,.052,.164,.031,steel,.003)
                    for h1 in (-.056,.056):
                        cyl((x+side*1.488,y+t*.848,dz+h1),.009,.009,ink,'X',10)
            plate(y,1.133,1.434,.032,2.294,.029,blue)
            print_at(y-1.079*side,2.213,1.416,.369,.14,'yn')
            plate(y+1.361*side,2.199,1.402,1.058,.262,.029,ink,.008)
            print_at(y+1.361*side,2.199,1.421,.973,.209,'led',.512)
            for z1 in [2.269,2.302,2.335]:
                plate(y-1.091*side,z1,1.411,.621,.009,.013,'#586379')
        for y in [-9.02,-4.8,0,4.8,9.02]:
            # The quarter windows nearest the gangway have unequal pitch.
            if abs(y)>8:
                place=[(math.copysign(8.687,y),1.082)]
            else:
                place=[(y+q*.739,1.449) for q in (-1,1)]
            for v,w in place:
                plate(v,1.426,1.414,w,1.237,.046,blue,.016)
                plate(v,1.426,1.433,w-.049,1.201,.037,ink,.015)
                print_at(v,1.424,1.456,w-.102,1.102,'glass0',.235)
                # Blue enamelled window frame, reflected lamps and strap silhouettes.
                for ss in [-1,1]:
                    plate(v+ss*(w*.5-.035),1.432,1.454,.015,1.182,.017,'#8EA0AA')
                plate(v,1.924,1.459,w-.157,.023,.004,glow('#E9CAA2',.273))
                for ii in range(3 if w>1.13 else 2):
                    q=v+.413*(ii-(1 if w>1.13 else .5))
                    plate(q,1.826,1.463,.019,.178,.006,'#889395')
                    def ph(x1,z1):return (x+side*1.473,q+x1,z1)
                    for a,b1 in [((0,1.757),(.078,1.638)),((.078,1.638),(-.078,1.638)),((-.078,1.638),(0,1.757))]:
                        rod(ph(*a),ph(*b1),.011,'#A3A3A4',6)
                if abs(y)>8:
                    print_at(v,1.27,1.477,.528,.224,'priority',.218)
                else:
                    plate(v,1.133,1.456,w-.162,.017,.008,'#608A99')
                    plate(v-.186*side,1.462,1.462,.017,.559,.011,'#59738D')
                plate(v,1.792,1.461,w-.076,.031,.028,blue)
                plate(v,1.818,1.464,w-.103,.009,.012,steel)
                plate(v,.854,1.464,w,.042,.043,aluminium,.008)
                plate(v,.893,1.468,w-.056,.02,.018,shadow)
                print_at(v+side*(w*.5-.202),1.041,1.462,.245,.097,'bird')
        for y in (-9.319,9.319):
            plate(y,1.272,1.412,.082,2.781,.059,light,.011)

if 'group' in globals():
    make_barriers()
    make_carriage()
