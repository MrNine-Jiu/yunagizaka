"""An elevated railway recedes into a small river district, deep city and foothills.
No single plane sits at the end of the street. The blocks share a continuous surface.
"""
from math import pi,cos,sin
r=random.Random(490807)
R=r.uniform;pick=r.choice
navy='25304A';blue='3F536C';muted='736782';metal='7A8299';mist='BAC6C9';warm='F4B473';brick='B86658'
def rail(a,b,d,c):
    rod(a,b,d,c,7)
def ladder(x,y,z,h,n=13):
    for dx in (-.223,.223):cyl((x+dx,y,z+h/2),.033,h,metal,'Z',6)
    for j in range(n):
        box((x,y,z+h*j/(n-1)),(.442,.06,.04),mist)
def rim(x,y,z,w,n=7,h=.718,c=blue):
    for i in range(n+1):
        box((x-w/2+w*i/n,y,z+h*.5),(.052,.059,h),c)
    for u in (.23,1.):
        box((x,y,z+h*u),(w+.055,.065,.065),c)
def line(a,b,w,col,sag=.33):
    p=Vector(a);q=Vector(b)
    def at(u):return p.lerp(q,u)-Vector((0,0,4*sag*u*(1-u)))
    for j in range(10):rail(at(j*.1),at((j+1)*.1),w,col)
group('奥行 | 月台の先 • 尽端门与检修小屋')
# End-of-platform staff gate and equipment. There is open track beyond it.
for x1,x2 in [(-6.25,-1.22),(-1.218,-.21),(-.208,2.246)]:
    d=x2-x1;x=(x1+x2)/2
    for dz,h,c in [(.095,.19,blue),(1.198,.072,mist),(1.11,.107,'DCA95B'),(.588,.047,blue)]:
        box((x,62.11,dz),(d,.086,h),c)
    for i in range(round(d/.215)+1):
        xx=x1+i*d/round(d/.215)
        box((xx,62.11,.615),(.038,.052,1.149),muted)
    for xx in (x1,x2):
        box((xx,62.11,.632),(.081,.119,1.269),blue)
box((-.696,62.026,.817),(.726,.065,.364),mist,.02)
box((-.696,61.987,.858),(.498,.018,.111),'D34532')
box((.892,62.024,.769),(.713,.082,.576),navy)
for s0 in (-1,1):
    box((.892,61.978,.769),(.613,.022,.082),warm,rot=(0,s0*.61,0))
for x,y,w,h in [(-4.748,59.64,2.506,2.68),(-2.736,60.48,1.147,1.966)]:
    box((x,y,h/2),(w,2.217,h),'ABA8A0',.041)
    box((x,y,h-.089),(w+.288,2.614,.158),navy)
    box((x,y,h+.037),(w+.381,2.653,.102),metal)
    for i in [-1,1]:
        box((x+i*w*.242,y-1.125,h*.66),(w*.422,.09,h*.41),blue)
        box((x+i*w*.242,y-1.178,h*.66),(w*.38,.024,h*.354),'516786')
        box((x+i*w*.242,y-1.195,h*.704),(w*.415,.03,.053),mist)
    box((x,y-1.12,h*.4),(w-.092,.074,.127),'E58342')
    box((x,y-1.124,h*.32),(w-.092,.075,.087),'159C86')
    for i in range(9):
        box((x+w*.511,y,h*.72+i*.04),(.038,.737,.031),blue)
for q in [1.322,1.797]:
    box((q,60.531,.803),(.428,.667,1.61),metal,.018)
    box((q,60.165,.826),(.378,.079,1.436),mist)
    box((q,60.111,1.219),(.286,.057,.095),blue)
    for z in (.47,.536,.602):
        box((q,60.121,z),(.315,.018,.024),blue)
# Viaduct and two lines of track. The service walkway continues under a second gantry.
group('奥行 | 高架線 • 車線と桁')
for x in [-8.32,4.31]:
    box((x,187,-1.674),(3.919,109,.82),metal)
    for a in (-.788,.788):
        box((x+a,187,-1.114),(.106,109,.167),mist)
    for j in range(117,329):
        box((x,j*.74,-1.236),(2.611,.218,.074),blue)
    for y in range(64,242,14):
        box((x,y,-3.145),(1.264,1.957,2.399),metal)
        box((x,y,-2.293),(3.827,2.18,.659),blue)
        box((x+1.794,y,-.876),(.214,13.994,1.852),metal)
        for dz in (-.235,.103):
            box((x+1.809,y,dz),(.31,13.969,.107),mist)
for j,y in enumerate([68.834,90.6,109.72,133.124,157.09,183.313,207.589]):
    for x in [-10.282,1.447,6.202]:
        cyl((x,y,2.845),.104,8.674,blue,'Z',9)
        for z in [2.,4.77,6.97]:
            cyl((x,y,z),.134,.129,muted,'Z',10)
    for h in [6.603,7.248]:
        box((-2.005,y,h),(16.726,.218,.109),blue)
    for i in range(20):
        rail((-10.11+i*.81,y,6.6+.639*(i%2)),(-10.11+(i+1)*.81,y,7.24-.639*(i%2)),.046,muted)
    for x in [-8.32,4.31]:
        for i in range(4):cyl((x,y,6.214+.095*i),.122,.071,mist,'Z',8)
        box((x,y,5.679),(.052,.083,1.067),blue)
        if j>=3:
            line((x,y,6.202),(x,y+24.99,6.202),.021,blue)
            line((x,y,5.164),(x,y+24.99,5.164),.022,blue,.034)
    if j in [0,2]:
        box((1.685,y,2.371),(.488,.23,1.146),navy,.043)
        for k in range(2):
            cyl((1.685,y-.171,2.196+k*.431),.163,.158,glow('FFD15C',-1.87) if k==j//2 else '30334E','Y',15)
# The service bridge reaches the opposite side of the avenue well beyond the station.
group('奥行 | 両岸 • 河川と横断橋')
box((5.,199.8,-5.132),(361.,143.5,2.117),'777388')
box((11.06,186,-4.143),(7.8,107,.18),'52556B')
for x in [7.161,14.82]:
    box((x,181,-3.971),(.22,88,.217),mist)
    line((x,138.,2.06),(x,210.,2.06),.034,blue,.783)
for x in [-13.73,-.51,7.539,16.1,32.07]:
    box((x,122.63,1.659),(1.016,2.159,11.37),metal,.073)
    box((x,122.63,6.985),(2.79,2.737,.824),blue)
box((9.,122.63,7.621),(52.,4.11,.732),metal)
for y in [120.53,124.735]:
    for h,c in [(7.39,blue),(7.84,'7DA395'),(8.109,mist),(9.728,muted)]:
        box((9.,y,h),(52.03,.19,.16),c)
    for i in range(32):
        x=-16.92+i*1.62
        rail((x,y,8.141+1.562*(i%2)),(x+1.62,y,9.709-1.562*(i%2)),.074,'837389')
    rim(9.,y,8.16,52.,42,.75,metal)
for x in [-8.,1.,10.,19.,28.]:
    cyl((x,120.674,9.833),.093,3.72,metal,'Z',8)
    rail((x,120.674,11.573),(x+.923,120.674,11.968),.067,blue)
    box((x+1.216,120.674,11.972),(.727,.209,.131),glow('FFF6D8',-.953))

# The far city lives behind the gap in the viaduct. Rooftop units, stairs and
# parapets catch the evening light. Preserve a staggered gap over the road axes.
group('奥行 | 商住街区 • 屋上の貯水塔')
sides=['BA847C','E2BF99','DFB288','DAB09C','70949B','A3919C','8792A5','B9A8AC','DEBCB8']
glassy=['45516B','535378','3D526B','675873','79596F','496484']
def urban(x,y,w,d,h,quality=1,kind=0):
    col=pick(sides);sill=pick([metal,blue,'A17780','C69681'])
    base=-4.19;ny=y-d/2
    box((x,y,(base+h)*.5),(w,d,h-base),col)
    box((x,y,h-.05),(w+.355,d+.381,.307),sill)
    box((x,y,h+.141),(w+.369,d+.402,.114),pick(['EDC2A5',mist,metal]))
    # Stairs and rooftop firebreaks
    px=x+R(-.24,.24)*w
    tr=R(.135,.346)*w
    ht=R(1.6,3.4)
    box((px,y,h+ht/2),(tr,2.901,ht),pick([col,metal,muted]))
    box((px,y,h+ht),(tr+.23,3.21,.184),sill)
    box((px,y-1.488,h+1.145),(.817,.121,1.984),blue)
    if kind in [0,1]:
        rim(x,ny+.382,h+.206,w-.55,max(3,int(w/1.43)),.959,metal)
    if kind==0:
        dx=x+w*.318
        for q in [-1.,1.]:
            for v in [-1.,1.]:
                rail((dx+q*1.18,y-.61+v,h),(dx+q*1.18,y-.61+v,h+2.267),.091,blue)
            rail((dx-q*1.18,y-1.61,h),(dx+q*1.18,y-1.61,h+2.267),.058,blue)
        box((dx,y-.61,h+2.191),(2.963,2.963,.178),blue)
        cyl((dx,y-.61,h+3.332),1.333,2.181,'C9B1A9','Z',14)
        for dz in [2.41,3.314,4.247,4.496]:
            cyl((dx,y-.61,h+dz),1.368,.102,sill,'Z',14)
        ladder(dx,y-2.077,h,4.583)
    else:
        ht0=R(1.8,4.012)
        xx=px+tr*.24
        cyl((xx,y,h+ht+ht0/2),.049,ht0,blue,'Z',6)
        for i in range(2):
            box((xx,y,h+ht+ht0-.148-.373*i),(1.983,.052,.052),blue)
        if kind==3:ball((xx,y,h+ht+ht0),.106,glow('FF854F',-1.8),6)
    for i in range(int((h-base)/2.946)):
        z=h-1.59-2.946*i
        c=pick(glassy);ct=max(2,round(w/1.972));gap=(w-.72)/ct
        for j in range(ct):
            a=x+(j-(ct-1)/2)*gap
            win=pick([c,c,'ECAE79' if (j+i*2)%6==2 else pick(glassy)])
            box((a,ny-.042,z),(gap*(.716 if kind!=3 else .948),.159,1.43 if kind%2 else 1.132),win)
            if quality and (i+j)%3==0:
                box((a,ny-.135,z+.319),(gap*.74,.038,.079),mist)
                box((a,ny-.135,z),(.053,.038,1.124),metal)
        if kind%2==0:
            box((x,ny-.312,z-1.04),(w-.324,.754,.159),sill)
            box((x,ny-.64,z-.818),(w-.291,.106,.51),col)
            box((x,ny-.668,z-.53),(w-.278,.139,.075),metal)
        if quality:
            side=-1 if x>0 else 1
            for u in range(max(2,int(d/2.03))):
                box((x+side*(w/2+.054),y-d*.5+1.321+u*2.,z),(.124,1.25 if u%3 else .91,1.152),pick(glassy))
            if i%2==0:
                box((x-.05,ny-.26,z+.988),(w+.315,.558,.077),mist)
    if quality:
        cyl((x-w*.457,ny-.124,(h+base)/2),.131,h-base,metal,'Z',8)
for j,t in enumerate([
   (-14.08,103.,7.4,7.12,9.131),(-19.9,112.6,6.24,8.95,13.78),(-15.447,124.71,8.122,8.877,14.778),
   (-2.112,148.924,5.797,9.16,10.523),(20.6,153.63,8.042,8.787,8.991),
   (19.236,138.77,7.468,8.971,13.418),(27.035,125.639,9.074,11.54,10.393),
   (34.17,103.45,9.897,8.188,10.718),(27.845,88.171,7.729,10.17,8.814),
   (33.83,68.394,9.217,8.864,7.845),(42.19,50.197,10.213,9.4,9.631),
   (47.93,61.152,8.956,8.977,8.127),(57.77,80.172,8.522,6.13,12.788),
   (78.106,176.65,12.021,11.348,17.452),(92.672,202.67,12.963,12.166,21.371)]):
    urban(*t,1,[1,3,2,1,2,0,3,1,3,1,2,1,0,1,2][j])
# Alternating setback prevents any one facade from sealing off the vista.
for j in range(17):
    x=-61.073+j*11.671
    if -17.<x<20:continue
    y=R(160.6,191.2)
    urban(x,y,R(7.82,11.43),R(8.17,13.06),R(10.999,23.54),0,j%4)
for j in range(24):
    x=-87.632+j*12.984
    if 83<x<117 or -17.<x<21:continue
    urban(x,R(230.,249.),R(8.4,12.93),R(9.06,15.),R(13.517,34.18),0,(j+2)%4)
# Terminate the street in a turning at the foot of the hills, well beyond the tracks.
for xx,ht in [(-10.,20.9),(2.86,15.1),(14.24,18.8),(27.14,23.8)]:
    urban(xx,258.86,10.,9.,ht,0,2)
# Behind the city, the northern foothills. Their sun-facing folded ridges lean
# into pink haze. Only silhouettes above the skyline, no sky below the road.
group('山の端 | 霞む北の丘')
for layer,(dist,alt,shift,colors) in enumerate([
    (279.,28.7,2.46,['9E92AB','B59CA8','B79FAF','AE99AD','C8A3AB']),
    (317.,36.2,3.74,['AC99B0','C0A6B4','CEACB3','BDA1B1','D9AEB7']),
    (358.,46.3,4.337,['C2A1B2','CDAAB5','DAB0B4','CAAABD','E3BAC1'])]):
    def peak(i):
        x=-211.+i*.371;u=x/dist
        z=alt*(.931+.186*cos(14.415*u+shift)+.068*sin(61*u+shift*12)+.031*sin(177*u+shift*21))
        z-=alt*.38*math.exp(-((u-.578)/.233)**2)
        z+=R(-.318,.367)+.633*sin(326*u+6*layer)+.248*sin(1017*u+layer*14.6)+.14*sin(1852*u+layer*9.3)
        return Vector((x,dist+.536*sin(x*.452)+R(-.09,.09),z))
    prev=None
    for i in range(1286):
        p=peak(i)
        base=Vector((p.x+1.88,dist-8.47,-8.23))
        q=Vector((p.x-2.92-layer,dist-7.682,p.z*.814+R(-.23,.26)))
        cold=colors[0];index=1+int(1.49+.46*sin(p.x*2.137+layer)+.518*cos(p.x*.915)+.456*sin(p.x*.288+layer*6))
        tint=colors[index]
        if prev:
            a,b,c,old=prev
            painted([a,p,q,b,base,c],[(0,1,2,3),(3,2,4,5)],[old,tint,cold,cold,colors[1],colors[1]],-1.222)
            if i%2:
                h=R(.272,.838)
                poly([p,a,a.lerp(p,.429)+Vector((0,-.023,h))],glow(tint,-1.218))
        prev=p,q,base,tint
