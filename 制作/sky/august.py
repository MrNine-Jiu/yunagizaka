"""A procedural gouache panorama built from layered, broken cumulus silhouettes.
Coordinates are azimuth and the tangent of elevation. No photographic source.
Usage: python august.py [texels per radian]
"""
from pathlib import Path
import sys, os, random, math
import numpy as np
from PIL import Image
S=int(sys.argv[1]) if len(sys.argv)>1 else 1910
W,H=int(5.2*S),int(1.46*S)
root=Path(__file__).resolve().parent
def arr(a):return np.array(a,np.float32)
def clamp(t):return np.clip(t,0,1)
def smooth(t):
    q=clamp(t)
    return q*q*(3-2*q)
def grade(stops,t):
    col=np.zeros(t.shape+(3,),np.float32)
    for j in range(3):
        col[:,:,j]=np.interp(t, [a for a,_ in stops], [b[j] for _,b in stops]).astype(np.float32)
    return col
def paint(dst,new,f):
    dst+=(new-dst)*f[...,None]
def lattice(w,h,sx,sy,rng):
    m=rng.standard_normal((max(2,int(h/sy)+1),max(2,int(w/sx)+1)),dtype=np.float32)
    return np.asarray(Image.fromarray(m).resize((w,h),Image.Resampling.BICUBIC))
def fbm(w,h,l,f,octaves,seed,yscale=1):
    r=np.random.default_rng(seed)
    b=np.zeros((h,w),np.float32)
    amp=1
    for i in range(octaves):
        b+=amp*lattice(w,h,l,l*yscale,r)
        l/=2.07;amp*=f
    return b
# Moody horizon, cyan upper atmosphere. Long thin colour washes, then high cirrus.
X=np.linspace(-2.7,2.5,W,dtype=np.float32)[None,:]
Y=np.linspace(1.065,-.395,H,dtype=np.float32)[:,None]
color=np.tile(grade([(-.37,(159,151,193)),(-.05,(237,167,169)),(.11,(255,189,150)),(.25,(255,223,173)),(.38,(220,211,191)),(.54,(122,179,215)),(.73,(82,136,203)),(1.03,(53,87,166))],Y),(1,W,1))
wash=fbm(W,H,S*.234,.55,6,681,.142)
color+=wash[:,:,None]*arr([4,3,3])
ribbons=fbm(W,H,S*.28,.64,7,113,.051)
t=smooth((ribbons-1.04)*.87)*.37*smooth((Y-.09)*2.6)
paint(color,arr([255,234,210]),t)
del wash,t,ribbons
# Each cluster is a stack of differently lit lobes. Distort sample space with
# two independent multi-octave brush fields to keep edges painterly.
def cloud(cx,cy,rx,ry,seed,layer=0,tilt=.0,opacity=1.):
    rng=random.Random(seed)
    left=max(0,int((cx+2.7-rx*1.46)*S));right=min(W,int((cx+2.7+rx*1.46)*S))
    top=max(0,int((1.065-cy-ry*1.62)*S));bottom=min(H,int((1.065-cy+ry*1.28)*S))
    w=right-left;h=bottom-top
    if w<=1 or h<=1:return
    target=color[top:bottom,left:right]
    nx=fbm(w,h,S*rx*.215,.584,7,seed)
    ny=fbm(w,h,S*rx*.214,.584,7,seed+47)
    rough=fbm(w,h,S*rx*.104,.64,6,seed+79,.868)
    u=(X[:,left:right]-cx)/rx;v=(Y[top:bottom]-cy)/ry
    x=u+nx*.042
    y=v-tilt*u+ny*.053
    edge=np.full((h,w),-99.,np.float32)
    depth=np.full((h,w),-99.,np.float32)
    light=np.zeros((h,w),np.float32)
    direction=1 if cx<.51 else -1
    lobes=[(-.25,-.16,.63,.53),(.27,-.15,.64,.45),(-.06,.204,.468,.757)]
    for j in range(20):
        angle=math.tau*j/20
        px=math.sin(angle)*.85;py=math.cos(angle)*.464-.083
        if py>-.08:py+=.37*(1-abs(px))**2
        rad=rng.uniform(.11,.269)
        lobes.append((px,py+rng.uniform(-.087,.1),rad,rad*rng.uniform(.89,1.74)))
    for j in range(24):
        px=rng.uniform(-1.,1.)
        py=rng.uniform(.1,.64)*(1-abs(px))**.7-.035
        rad=rng.uniform(.05,.179)
        lobes.append((px,py,rad,rad*1.23))
    for j,(px,py,r,size) in enumerate(lobes):
        # Bound the work for smaller puffs.
        aa=max(0,int((px-r-.278)*rx*S+(cx+2.7)*S-left))
        bb=min(w,int((px+r+.278)*rx*S+(cx+2.7)*S-left))
        cc=max(0,int((-py-size-.52)*ry*S+(1.065-cy)*S-top))
        dd=min(h,int((-py+size+.52)*ry*S+(1.065-cy)*S-top))
        if aa>=bb or cc>=dd:continue
        patch=np.s_[cc:dd,aa:bb]
        a=(x[patch]-px)/r;b=(y[patch]-py)/size
        z=1-a*a-b*b
        edge[patch]=np.maximum(edge[patch],z*r)
        front=np.sqrt(clamp(z))
        dp=front*r*.27+(.51 if j>22 else .28 if j>2 else .23)+rng.random()*.135
        l=a*(.55*direction)+b*.716-front*.29+py*.52+rough[patch]*.133
        light[patch]=np.where((z>=-.039)&(dp>depth[patch]),l,light[patch])
        depth[patch]=np.maximum(depth[patch],np.where(z>=-.039,dp,-99))
    edge+=rough*.0115
    cover=smooth((edge+.007)*S*rx*.93)
    c=light*.296+v*.326+.434+rough*.02
    if layer==0:
        stops=[(-.4,(176,139,187)),(.19,(222,156,177)),(.48,(251,182,162)),(.81,(255,207,166)),(1.,(255,234,180))]
        rim=arr([255,236,179])
    elif layer==1:
        stops=[(-.4,(114,112,164)),(.09,(161,137,185)),(.32,(193,151,189)),(.54,(241,167,176)),(.8,(255,190,164)),(1.2,(255,216,171))]
        rim=arr([255,224,165])
    else:
        stops=[(-.4,(98,96,151)),(.12,(127,119,171)),(.356,(151,139,194)),(.6,(198,158,199)),(.86,(245,180,184)),(1.18,(255,205,183))]
        rim=arr([255,211,164])
    c=.78*c+.22*np.round(c*6)/6
    surface=grade(stops,c)
    f=smooth((.056-edge)*19)*smooth(light*2+.19+v*.87)
    paint(surface,rim,f)
    surface+=rough[...,None]*2.77
    # fog at root of the cloud
    cover*=smooth((v+.79)*4.3)
    paint(target,surface,cover*opacity)
    print('Layer',cx,cy,flush=True)
# Initial view, mirrored bank behind train, then southern opening towards the sun.
for a in [(-2.32,.22,.62,.337,731,1),(-1.57,.22,.56,.2,377,0),(-1.04,.268,.54,.372,191,2),(-.378,.19,.52,.363,241,0),(.04,.27,.38,.26,277,1,-.48),(.33,.232,.171,.097,671,0,-.33),(.682,.202,.176,.129,791,0,.46),(.93,.25,.398,.169,187,0,.59),(1.33,.379,.41,.26,548,1,.4),(1.5,.34,.401,.219,558,2,.32),(1.94,.326,.4,.421,624,1,.3),(2.31,.28,.494,.23,644,1)]:
    cloud(*a)
for a in [(-1.782,.114,.418,.169,885,1),(-.88,.098,.411,.13,276,1),(-.134,.122,.342,.18,417,2),(.187,.157,.211,.135,259,1,-.33),(.42,.074,.29,.036,563,0),(.79,.117,.233,.119,467,1,.13),(.97,.146,.167,.158,641,1,.07),(1.109,.179,.271,.129,714,2,.3),(1.629,.182,.344,.208,105,2,.37)]:
    cloud(*a)
for a in [(-.19,.692,.093,.027,661,0),(.296,.554,.043,.019,981,0),(.227,.568,.102,.037,594,0),(.817,.326,.042,.017,691,0),(.749,.353,.061,.0117,698,0),(.684,.319,.018,.0083,481,0),(.593,.427,.045,.0086,931,0),(.642,.434,.028,.0125,392,0),(.404,.391,.046,.0098,494,0),(.947,.478,.126,.028,802,0,.33),(1.178,.624,.079,.042,304,0),(-1.432,.596,.193,.071,460,1)]:
    cloud(*a)
# Narrow bands of sunset colour and a warm aureole. A separate mesh is the visible solar disc.
for j in range(0,H,180):
    cut=np.s_[j:j+180,:];c=color[cut];y=Y[cut]
    dx=X-.51;dy=y-.2
    rr=dx*dx+dy*dy
    g=np.exp(-rr/.058)
    paint(c,arr([255.,223.,159.]),g*.52)
    paint(c,arr([255.,221.,139.]),np.exp(-rr/.0178)*.929)
    c+=np.exp(-rr/.012)[:,:,None]*arr([9,6,16])
    c+=np.exp(-rr/.0021)[:,:,None]*arr([6,2,7])
    q=smooth((.046-y)*9)
    paint(c,arr([200,176,205]),q*.762)
color+=np.random.default_rng(22).normal(0,1.07,(H,W,1)).astype(np.float32)
Image.fromarray(np.clip(color,0,255).astype(np.uint8)).save(root/'August.png',compress_level=3)
print('Sky',W,H,flush=True)
