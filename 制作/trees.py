"""Branching, pruning and summer shade. Volumes made only of sprigs and folded leaf blades."""
from mathutils import Vector as V
from math import cos,sin,pi
import random
import numpy as np
up=V((0,0,1));tau=math.tau
bark=['362B3C','432F40','4D3342','593F48','724B50','865358','9B6357','BD8065','DA9867','E9AF74']
fol=['0B3040','103B46','104846','0B504C','105E50','177152','19834E','228F53','379E51','52AB50','68B84C','89C547','A9CB48','B9DA50','D6E365','F9ED8F','FFF2AA']
def tone(k):return fol[min(16,max(0,int(k)))]
def wood(k):return bark[min(9,max(0,int(k)))]
def flat(a):return V((cos(a),sin(a),0.))
def side(a):return V((-sin(a),cos(a),0.))
def curve(a,b,c,d,u):
    v=1-u
    return a*(v*v*v)+b*(3*u*v*v)+c*(3*v*u*u)+d*(u*u*u)
def limb(path,r0,r1,N=8,steps=6,scars=0):
    rings=[]
    roll=R(-.17,.17)
    p0=V((0,1,0));palette=[];verts=[];faces=[]
    for j in range(steps+1):
        t=j/steps;pt=path(t)
        direct=(path(t+.002)-path(t-.002)).normalized()
        if j==0 and abs(p0.dot(direct))>.897:p0=V((1,0,0))
        u=(p0-direct*p0.dot(direct)).normalized()
        v=direct.cross(u).normalized()
        p0=u
        radius=(1-t)*r0+t*r1
        ring=[]
        for i in range(N):
            a=i*tau/N+roll*t
            q=u*cos(a)+v*sin(a)
            rr=radius*(1+.051*sin(3*a+t*4)+.04*sin(7*a-t*2)+.032*cos(5*a+2*t))
            pt1=pt+q*rr
            ring.append(pt1)
            shade=3.57+2.116*q.x+1.23*q.y+1.62*q.z+.83*sin(i*9.731)+R(-.444,.496)
            palette.append(wood(shade))
            verts.append(pt1)
            if j:
                h=(j-1)*N;ix=(i+1)%N
                faces.append((h+i,h+ix,h+ix+N,h+i+N))
        rings.append(ring)
    painted(verts,faces,palette)
    # Curved bark fissures, flakes and occasional warm broken edges.
    for j in range(scars):
        row=r.randrange(steps)
        i=r.randrange(N);n=(i+1)%N
        a=rings[row][i];b=rings[row][n]
        c=rings[row+1][i];d=rings[row+1][n]
        x=R(.08,.78);w=R(.046,.166);s=R(.01,.392);e=R(.5,.96)
        def loc(x,y):
            return a.lerp(b,x).lerp(c.lerp(d,x),y)*1.039-path((row+y)/steps)*.039
        color=wood(bark.index(palette[row*N+i])+r.choice([-3,-2,2,3]))
        poly([loc(x,s),loc(x+w,s+.046),loc(x+w*.91+.1,e-.066),loc(x+.048,e)],color)
def fork(a,dest,w,drift,bias,nd=8,steps=6,n=0):
    v=dest-a
    p1=a+v*.343+drift
    p2=a+v*.738+bias
    delta=w[0]*.37
    bend=v.orthogonal().normalized()
    twist=v.cross(bend).normalized()
    seed=dest.y*.947+dest.x*1.32
    def branch(t):
        u=sin(t*pi)
        return curve(a,p1,p2,dest,t)+delta*u*(bend*sin(t*7.63+seed)+twist*cos(11.15*t+seed*3.1))
    limb(branch,*w,nd,steps,n)
    return branch
# Central ridge and side panels share normals but vary in colour.
shapes=((0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),(4,7,5),(5,7,6))
simple=((0,1,2),(0,2,3),(1,4,2),(2,4,3))
# Keep only indices, no per-leaf objects or live drivers.
ribs=[]
def blade(p,a,h,D,k,fine):
    ribs.append((vertex_count(),8 if fine else 5,a))
    dir=flat(a);axis=side(a)
    rib=(dir+up*h)*D
    wide=axis*R(.182,.301)*D+up*D*R(-.141,.136)
    bow=up*D*R(.078,.224)
    tip=p+rib+axis*(D*R(-.093,.093))
    if fine:
        mid=p+rib*.308+bow*.747
        late=p+rib*.701+bow
        v=[p,mid+wide,mid+up*(D*.069),mid-wide,late+wide*.79,late+up*(D*.048),late-wide*.73,tip]
        painted(v,shapes,[tone(k+u) for u in (-1.8,-.184,.954,-.87,.86,1.479,-.31,.72)])
    else:
        mid=p+rib*.452+bow
        painted([p,mid+wide,mid+up*(D*.071),mid-wide,tip],simple,[tone(k+u) for u in (-1.41,-.119,1.,-.52,.858)])
def spray(center,rad,index,count,detail,orient):
    # A branch carries several staggered leaves, with the longest tips just outside the crown.
    base=center-up*(rad*.153)
    for j in range(count):
        a=orient+j*2.39996+R(-.38,.38)
        d=flat(a)
        h=(j+.5)/count
        spread=math.sqrt(max(.01,1-(1.789*h-.811)**2))*R(.698,1.13)
        v=d*(spread*rad)+up*rad*(h*1.374-.573+.191*cos(a-orient))
        curl=side(a)*R(-.17,.17)*rad
        def sprig(u):
            return base+v*u+curl*(u*(1-u)*4)+up*(rad*.153*math.sin(u*pi))
        if detail and j%2==0:
            p=sprig(.64)
            rod(base,p,.0064,'675044',4)
            rod(p,sprig(.959),.0037,'5E5047',4)
        hue=index+(h-.498)*6.297+1.208*(d.x+d.y)+R(-1.193,1.067)
        size=R(.147,.229)*min(1.08,.743+rad*.517)*(1. if detail else (1.16 if count>=9 else 1.27))
        for z in range(10 if detail else 7):
            t=.169+.822*(z/(9 if detail else 6))+R(-.029,.029)
            q=1 if z%2==0 else -1
            direction=a+q*R(.31,1.224)
            shade=hue+R(-1.55,1.404)+t*1.48
            blade(sprig(t),direction,R(-.527,.337)+.39*(h-.36),size*R(.683,1.16),shade,detail and z>4 and j%2==1)
def breeze(ob,phase,idx):
    # Two quadrature deformations let a travelling gust flex a leaf
    # from the petiole to its tip. Mesh stems and blade bases stay fixed.
    verts=np.empty((len(ob.data.vertices),3),np.float32)
    ob.data.vertices.foreach_get('co',verts.ravel())
    ob.shape_key_add(name='静葉')
    modes=[]
    for j in range(2):
        flex=ob.shape_key_add(name=['叶尖 · 起伏','叶尖 · 侧翻'][j],from_mix=False)
        flex.slider_min=-1.
        coords=verts.copy()
        for cnt in [5,8]:
            rows=np.asarray([(s,a) for s,k,a in ribs if k==cnt])
            if rows.size==0:continue
            ix=rows[:,0].astype(int)
            ang=rows[:,1]
            p=verts[ix]
            axis=np.stack([-np.sin(ang),np.cos(ang),np.zeros_like(ang)],axis=1)
            ph=phase+2.61*p[:,0]-.83*p[:,1]+.523*p[:,2]+.649*np.sin(7.67*ang)+j*1.571
            turn=np.sin(ph)*(.099+.091*(np.cos(ang)**2))
            roll=np.cos(ph-1.118)*.241
            fold=turn[:,None]*axis+roll[:,None]*np.stack([np.cos(ang),np.sin(ang),np.zeros_like(ang)],axis=1)
            indices=ix[:,None]+np.arange(cnt)[None,:]
            local=verts[indices]-p[:,None,:]
            rot=np.cross(fold[:,None,:],local)
            gain=np.array([.0,.41,.41,.41,1.] if cnt==5 else [.0,.361,.361,.361,.749,.749,.749,1.])
            coords[indices]+=rot*gain[None,:,None]
        flex.data.foreach_set('co',coords.ravel())
        modes.append(flex)
    for f in range(-6,1060,3):
        t=(f-1)/30
        peak=exp(-((t-30.898-.061*idx)/1.27)**2)
        amp=.438+.137*sin(1.817*t-.461*idx)+.093*sin(t*3.109)+.332*peak
        beat=7.716*t+.411*sin(t*2.684+phase)-idx*.348
        for j,m in enumerate(modes):
            m.value=amp*sin(beat+1.571*j)
            m.keyframe_insert(data_path='value',frame=f)
def sway(name,x,y,idx,phase,weight):
    pivot=V((x,y,-.33))
    for ob in parts[name]:
        ob.data.transform(Matrix.Translation(-pivot));ob.location=pivot
        if 1<=idx<=5:breeze(ob,phase,idx)
        for f in range(-6,1062,8):
            t=(f-1)/30
            gust=1+.43*sin(1.061*t-idx*.226)+.386*sin(1.66*t+.74*phase)+1.14*exp(-((t-30.89-.05*idx)/1.17)**2)
            amp=weight*gust*.751
            ob.rotation_euler=(amp*(.007*sin(2.337*t-idx*.283)+.003*cos(4.627*t+phase)),amp*.0081*sin(3.09*t+phase),amp*.0138*sin(1.393*t+phase))
            ob.keyframe_insert(data_path='rotation_euler',frame=f)
def street_tree(idx,y,top,scale,spread,quality):
    global r,R
    r=random.Random(8663+idx*259);R=r.uniform
    x=14.988+R(-.113,.156)
    fine=quality>11
    group('欅 | 街道樹 %02d · 枝干'%idx)
    base=V((x,y,-3.869))
    drift=flat(R(.45,2.37))*scale*R(.126,.318)
    hub=V((x,y,-.573+.269*math.cos(idx*4.)))+drift
    spread*=1.075
    rot=R(0,tau)
    trunk=fork(base,hub,(.178*scale,.102*scale),-drift*1.32+side(rot)*.127,side(rot)*.259,16 if fine else 10,12 if fine else 7,124 if fine else 0)
    for j in range(6):
        a=j*tau/6+R(-.28,.28)
        fork(base+flat(a)*R(.338,.53),trunk(.197),(.037,.071),up*.014-flat(a)*.067,-flat(a)*.071,7,4)
    # Major boughs have their own profile. Offset, depth, terminal height,
    # attachment on the trunk / leader and density are expressed separately.
    # The exposed down-street and shop-facing limbs deliberately differ.
    layers=[[],[],[],[]]
    near={
        1:[(.49,.16,2.37,1.,1.02),(-1.39,.32,1.79,.948,1.03),(.29,1.52,1.31,.904,.88),
           (1.66,-.41,.86,.764,1.11),(-.93,-1.31,.45,.775,1.),(-1.84,-.234,-.09,.661,.8),(.943,-.839,-.294,.603,.71)],
        2:[(-.385,.196,3.117,1.,1.07),(.96,.38,2.42,1.068,.96),(-1.34,-.38,1.887,.935,1.07),
           (.167,-1.174,1.437,.97,.826),(-.99,1.43,1.197,.873,.997),
           (1.602,-.416,.536,.723,1.028),(-1.792,-.16,.323,.686,.927),(-.598,-1.075,-.371,.615,.631)],
        3:[(.71,.33,2.02,1.,1.02),(-.9,-.57,1.553,.969,1.09),(-.79,1.23,.862,.85,.92),
           (1.64,-.32,1.181,.88,.90),(.51,-1.38,.018,.78,.986),(-1.53,-.28,-.46,.579,.829)],
        4:[(.286,.05,2.75,1.,1.07),(-1.23,.32,2.43,1.04,.93),(.39,1.15,1.483,.88,1.02),
           (-.42,-1.24,1.046,.939,.903),(1.68,.28,.84,.771,.998),(-1.88,.1,.579,.68,.918),(.842,-1.07,-.14,.609,.793)],
        5:[(-.583,.14,2.496,1.,.978),(.934,-.672,2.12,.971,1.06),(-.429,1.27,1.38,.932,.89),
           (-1.62,-.298,1.038,.719,1.14),(.18,-1.464,.53,.798,.958),(1.99,-.1,-.074,.665,.942)]
    }
    axis=math.atan2(y-16.68,x-.46)
    along=flat(axis); right=-side(axis)
    if idx in near:
        crown=near[idx]
    else:
        a0=rot+.3
        crown=[(.456*cos(a0),.529*sin(a0),top+R(-.18,.285),1.,R(.97,1.14))]
        for j in range(1,6):
            a=a0+2.39996*j+R(-.337,.345)
            d=1.26+.084*j+R(-.21,.259)
            crown.append((d*cos(a),d*sin(a),top*(1.-j*.214)+R(-.319,.288),1.062-.085*j,R(.749,1.063)))
    def leafmass(pos,rad,value,n,layer,ang,detail):
        layers[layer%4].append((pos,rad,value,n,detail,ang))
    for j,(horiz,depth,alt,join,density) in enumerate(crown):
        vec=right*horiz+along*depth
        a=math.atan2(vec.y,vec.x)
        d=flat(a);l=side(a)
        point=trunk(join) if join<=1 else leader(join-1.)
        goal=V((x,y,alt))+vec*spread
        # A stout ascending leader and arching low boughs that bend under their own weight.
        low=alt<.955
        centre=j==0
        dr=R(-.298,.335)
        start=d*R(-.311,.07)+l*dr+up*(.32 if low else .084)
        arch=d*R(-.111,.232)-l*dr*.679+up*(R(-.074,.239) if not low else R(.157,.403))
        main=fork(point,goal,(scale*(.108 if centre else (.067 if low else .084)),.013),start,arch,11 if fine else 7,10 if fine else 6,44 if fine else 0)
        if centre:leader=main
        if fine:
            u=R(.09,.278)
            m=main(u);e=m+l*R(.059,.117)+up*.043
            rod(m,e,.029,'624142',9);rod(e,e+(e-m)*.019,.021,'B57659',10)
        # Each bough holds a terminal tuft and smaller, irregular groups,
        # including an outward drooping tip. Never project the ends onto a level plane.
        sunlight=5.636+1.951*(alt/top)+.49*(d.x+d.y)+R(-.96,1.039)
        size=scale*density
        rad=size*R(.626,.805)
        leafmass(goal,rad,sunlight+.56,quality+3,j,a,fine)
        count=5 if fine else 3
        for k in range(count):
            t=([.33,.553,.743,.82,.937] if fine else [.455,.677,.874])[k]+R(-.046,.046)
            q=main(t)
            parity=1 if (k+j)%2 else -1
            ang=a+parity*R(.739,1.464) if k<count-1 else a+R(-.341,.274)
            reach=(R(.544,.819) if k!=0 else R(.378,.697))*size
            jump=R(.062,.454) if k%2==0 else R(-.163,.158)
            if k==count-1:
                jump=R(-.589,-.286) if not centre else R(-.461,.217)
                reach*=.776
            if centre:
                ang=a+j+k*2.4
                reach*=1.28
            tip=q+flat(ang)*reach+up*jump*scale
            branch=fork(q,tip,(.035*(1.-t*.537),.0045),l*parity*.056+up*R(.045,.173),flat(ang)*.064+up*R(-.06,.102),5 if fine else 4,5 if fine else 3)
            radius=rad*R(.621,.931)*(.84 if k==0 else 1.)
            value=sunlight+R(-1.496,1.136)+.83*jump-.41*(1.-t)
            if k==count-1:value+=.396
            leafmass(tip,radius,value,max(6,int(quality*R(.664,.92))),j+(k%2),ang,fine)
            if fine:
                # Lateral sprays break the shade edge and catch small patches of sun.
                q0=branch(R(.469,.788))
                a1=ang+parity*R(.965,1.49)
                end=q0+flat(a1)*R(.236,.464)*size+up*R(-.237,.286)
                fork(q0,end,(.012,.0033),up*.062,side(ang)*parity*.051,4,3)
                leafmass(end,radius*.67,value+R(-.87,1.618),max(6,quality//2),j+2,a1,False)
                if k==0 or k==3:
                    q1=branch(.826)
                    a2=ang-parity*.794
                    end=q1+flat(a2)*R(.289,.628)*size+up*R(-.286,.114)
                    fork(q1,end,(.008,.0027),up*.079,-l*parity*.039,4,3)
                    leafmass(end,rad*.394,value+R(-1.388,.5),7,j+3,a2,False)
            # The high leaders support side growth right up to the top.
        # Foliage drapes over the main bifurcations, leaving space
        # between the lit tips of adjacent limbs.
        if (centre or alt>1.58) and fine:
            for frac,theta,tint in [( .632,a-.81,4.73),(.813,a+1.04,5.27),(.913,a-.484,6.48)]:
                p=main(frac)
                e=p+flat(theta)*.357+up*.134
                fork(p,e,(.012,.0031),up*.081,side(a)*.065,4,4)
                leafmass(e,rad*.787,tint+R(-.13,.85),quality-2,j,theta,True)
    # Short shoots emerging from the shaded side of old cuts.
    if fine:
        for j in range(6):
            a=j*2.3991+rot
            v=trunk(.475+.0891*j)
            e=v+flat(a)*R(.22,.48)+up*R(.18,.356)
            if j%3==0:
                p=e.lerp(v,.63)
                rod(v,p,.04,'654346',9)
                rod(p,p+(e-v)*.03,.03,'A97454',10)
                rod(p+(e-v)*.03,p+(e-v)*.041,.016,'704143',8)
            else:
                twig=fork(v,e,(.016,.0038),flat(a)*.095,-up*.084,6,5)
                leafmass(e,R(.104,.191),R(3.6,5.164),4,j,a,False)
    # Protective trunk collar, root grate, tree ties.
    box((x,y,-3.912),(1.164,1.244,.067),'47474D',.014)
    for j in range(10):
        box((x,y+(j-4.5)*.116,-3.867),(1.051,.048,.036),'69574F')
    for sign in [-1,1]:
        cyl((x+sign*.327,y-.026,-2.85),.047,2.162,'866047','Z',9)
    box((x,y-.126,-2.176),(.84,.076,.099),'553940',.014)
    for j,items in enumerate(layers):
        name='樹冠 • %02d · %s'%(idx,'ABCD'[j])
        group(name)
        ribs.clear()
        for item in items:spray(*item)
        flush()
        if y<64:sway(name,x,y,idx,idx*.74+j*1.386,.817+j*.108)
for i,(y,z,k,w,N) in enumerate([
    (8.81,2.156,.918,.974,9),(17.61,2.218,.949,.968,19),
    (28.672,2.966,1.087,1.109,22),(33.928,1.96,.923,.933,17),
    (39.577,2.726,1.074,1.019,16),(44.271,2.361,1.,.819,14),
    (49.87,2.713,.99,1.005,10),(55.533,2.463,.987,.933,9),(61.171,2.711,1.01,1.018,8),
    (66.836,2.474,.989,1.057,8),(72.44,2.699,1.014,1.,7),(79.1,2.48,1.,1.01,7),
    (85.834,2.45,1.01,1.,6),(93.16,2.647,1.,1.,6),(99.52,2.56,.968,1.,5),
    (105.74,2.332,1.,.99,5),(112.14,2.489,1.041,1.002,5)]):
    street_tree(i,y,z,k,w,N)
