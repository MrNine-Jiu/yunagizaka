"""夕凪坂 17:26 | Cut and spatialise CC0 field recordings against shot.py.
No score, station jingle, samples of music, or synthesized events. Offline.
The three printed stems sum to the master. See 现场录音来源.md for credits.
"""
from pathlib import Path
from functools import lru_cache
import numpy as np,random,math,subprocess,os,ast,re,csv
from scipy import signal,ndimage
from scipy.io import wavfile
import imageio_ffmpeg
base=Path(__file__).resolve().parent
sources=base/'现场录音'
dst=Path(os.getenv('YN_MIX',base/'音轨'));dst.mkdir(exist_ok=True,parents=True)
ff=os.getenv('FFMPEG',imageio_ffmpeg.get_ffmpeg_exe())
rand=random.Random(1735);prng=np.random.default_rng(3530)
sr=48000;sec=35;N=sr*sec;T=np.arange(N,dtype=np.float64)/sr
def times(n):return np.arange(n,dtype=np.float64)/sr
def gain(db):return 10**(db/20.)
def rms(x):return float(np.sqrt(np.mean(np.square(x))))
def db(x):return 20*np.log10(np.maximum(1e-8,x))
def silence():return np.zeros((N,2),np.float64)
def smooth(x):
    x=np.clip(x,0.,1.)
    return x*x*(3.-2.*x)
def env(t,keys):
    ti,k=zip(*keys)
    return np.interp(t,ti,k)
def filter2(x,lo,hi,n=3):
    return signal.sosfilt(signal.butter(n,[lo,hi],btype='bandpass',fs=sr,output='sos'),x,axis=0)
# Only parse numeric shot curves and their interpolation function.
module=ast.parse((base/'shot.py').read_text(encoding='utf-8-sig'))
func=next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name=='path')
ctx={}
exec(compile(ast.Module(body=[func],type_ignores=[]),'shot.py','exec'),ctx)
paths={n.targets[0].id:ctx['path'](ast.literal_eval(n.value.args[0])) for n in module.body
    if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
    and n.targets[0].id in ['X','Y','yaw'] and isinstance(n.value,ast.Call)}
low_t=np.arange(-1.,36.,.005)
distance=np.array([paths['Y'](t) for t in low_t])
turn=np.radians(np.array([paths['yaw'](t) for t in low_t]))
def facing(t,bearing):
    return np.sin(np.radians(bearing)-np.interp(t,low_t,turn))
@lru_cache(4)
def read(key):
    p=sources/(str(key)+'.mp3')
    y=subprocess.check_output([ff,'-v','error','-nostdin','-i',str(p),'-vn','-ac','2','-ar',str(sr),'-f','f32le','pipe:1'])
    return np.frombuffer(y,'<f4').reshape(-1,2)
def take(key,begin,end,lo=41,hi=16400,rate=1,stereo=True):
    v=read(key)[round(begin*sr):round(end*sr)].astype(np.float64)
    assert len(v)>2400
    if not stereo:v=v.mean(1)
    if rate!=1.:
        v=signal.resample_poly(v,200,round(200*rate),axis=0)
    return filter2(v,lo,hi)
def inject(dest,sound,when,level,pan=0,width=1.,att=.13,release=.33,curve=1.,by_peak=False):
    n=len(sound);t=times(n)
    fade=smooth(t/att)*smooth((t[-1]-t)/release)
    scale=gain(level)*curve*fade/(np.max(np.abs(sound)) if by_peak else max(1e-5,rms(sound)))
    if sound.ndim==1:
        mid=sound;side=0.
    else:
        mid=(sound[:,0]+sound[:,1])*.5;side=(sound[:,0]-sound[:,1])*(.5*width)
    q=(np.clip(pan,-1,1)+1)*np.pi/4
    v=np.stack([(mid+side)*np.cos(q),(mid-side)*np.sin(q)],axis=1)*(scale*1.41421356)[:,None]
    a=round(when*sr);k=max(0,-a);m=max(a,0);n=min(n-k,N-m)
    if n>0:dest[m:m+n]+=v[k:k+n]
def reflections(dry,length,rt60,early,level):
    # An impulse response for a covered open-air platform, leaving the street drier.
    t=times(int(sr*length));ret=silence()
    for ch in (0,1):
        ir=prng.standard_normal(len(t))*np.exp(-6.9*t/rt60)*smooth((t-.019)/.035)
        ir=filter2(ir,231,6330)
        ir=ir/np.linalg.norm(ir)
        for d,l in early:
            ir[int(sr*(d+.00063*ch+rand.uniform(-.0009,.0009)))]+=l
        ret[:,ch]=signal.oaconvolve(ir,dry[:,ch]+.174*dry[:,1-ch],mode='full')[:N]
    return ret*gain(level)
train=silence();air=silence();steps=silence()
# Traffic at street height, filtered by the parapet. Keep the front clear for close Foley.
v=take(561387,.692,37.779,74,5360)
t=times(len(v))-.799
inject(air,v,-.799,-39.65,.47*facing(t,67),width=.841,
       curve=env(t,[(0,1.),(4,.72),(11,.75),(17,.99),(21,1.16),(24,.978),(29,1.15),(36,1.09)]))
# A second, closer set of calls from the treetops. The species here are not assigned
# to the flying flock — the sound is carried by the canopy on the right.
for a,b,at,level,p0,width in [
        (.057,6.467,-.258,-45.18,.17,.846),
        (29.11,37.253,11.919,-42.81,.122,.882),
        (20.896,25.512,19.161,-42.54,-.084,.815),
        (2.552,6.686,28.025,-46.56,.109,.789),
        (36.592,40.749,31.3,-45.195,-.37,.771)]:
    v=take(474290,a,b,634,10774)
    t=times(len(v))+at
    inject(air,v,at,level,.361*facing(t,51)+p0,width,.516,.782)
# Two uncorrelated stretches of wind move at slightly different speeds.
for a,b,lev,side in [(1.826,38.6,-46.85,-.54),(29.614,66.4,-49.36,.702)]:
    v=take(751473,a,b,136,7560)
    t=times(len(v))-.739
    gust=.812+.126*np.cos(t*.993+side)+.592*np.exp(-((t-19.72-.19*side)/1.59)**2)
    gust+=.834*np.exp(-((t-30.99+.23*side)/1.81)**2)+.517*np.exp(-((t-33.41)/.697)**2)
    inject(air,v,-.739,lev,side,width=.52,curve=gust)
# A single passing vehicle, hidden by the parapet below the station.
v=take(364842,13.161,20.872,82,4578)
t=times(len(v))
inject(air,v,23.961,-40.344,.321-.377*np.tanh((t-1.89)/1.22),.712,.811,1.24)
# The left train starts to roll at 1.056 s. Use the recording of the platform for
# its stereo wash and a departure recording for the motor, wheels and distant tail.
v=take(213894,6.31,17.478,68,3597,stereo=False)
t=times(len(v))-.65
inject(train,v,-.65,-36.84,.451*facing(t,-83),att=.19,release=2.073,
       curve=env(t,[(0,.85),(1.,.741),(2.787,1.234),(5.14,1.),(7.21,.78),(10.5,.33)]))
v=take(361864,6.283,21.785,60,11470)
t=times(len(v))+1.058
pan=.481*facing(t,env(t,[(0,-91),(7,-81),(11,-65),(13,-23),(17,-9)]))
inject(train,v,1.058,-31.927,pan,.754,1.468,1.964,
       curve=env(t,[(1.2,.73),(4.97,1.093),(7.42,1.0),(10.65,.84),(13.106,.689),(15,.45),(17,.12)]))
v=take(213894,28.921,36.49,71,6880)
t=times(len(v))+4.081
inject(train,v,4.081,-35.87,.49*facing(t,-81),.822,.653,1.36)
v=take(213894,43.035,52.45,63,5107)
t=times(len(v))+11.755
inject(train,v,11.755,-39.04,.381*facing(t,env(t,[(11.1,-67),(13.62,-23),(17,-11)])),.584,.677,2.32)
train+=reflections(train,.589,.603,[(.026,.53),(.044,.343),(.059,.18)],-23.531)

# The low point of the head-bob is .795 of the way through each .651 m step.
walk_calls=[(k,round(float(np.interp(.651*(k+.79),distance,low_t)),5)) for k in range(-5,30)]
soles=[4.51,5.28,6.04,6.85,7.61,8.30,9.10,9.81,10.49,11.17,11.91,12.60,13.26,14.07,14.75,15.54,16.21,16.95,17.67,18.43,19.09,19.79]
tiles=[.92,1.84,2.76,3.67,4.59,5.52]
events=[]
for k,t0 in walk_calls:
    if not .039<t0<34.62:continue
    speed=(paths['Y'](t0+.047)-paths['Y'](t0-.047))/.094
    if speed<.192:continue
    strength=1.36*min(speed,1.)-1.41-(max(.0,.49-speed)*8.8)
    p=-.096 if k%2 else .093
    aa=soles[(k*7+13)%len(soles)]
    bb=tiles[(k*5+int(k>13))%len(tiles)]
    # The two recordings carry different parts of the same step, not two walkers.
    rate=rand.uniform(.951,1.036)
    v=take(272259,aa-.131,aa+.397,105,9593,rate,False)
    attack=.131/rate
    inject(steps,v,t0-attack,-20.1+strength+rand.uniform(-1.78,1.13),p,.78,.053,.121,by_peak=True)
    rate=rand.uniform(.894,1.051)
    v=take(834027,bb-.094,bb+.421,52,2542,rate,False)
    inject(steps,v,t0-.094/rate-.007,-19.5+strength+rand.uniform(-1.33,1.19),p,.78,.022,.109,by_peak=True)
    events.append((t0,1+round(t0*30),'左脚' if p<0 else '右脚',aa,bb))
# The contact time is offset from the start of this particular field recording.
# Keep one timbre for all impacts of the same visible wind bell.
for at,level,tail in [(20.376,-34.69,2.471),(30.904,-27.23,3.863),(33.291,-30.724,2.213)]:
    v=take(501168,.319,tail,1180,13094)
    a=at-.113
    p=.641*facing(times(len(v))+a,math.degrees(math.atan2(1.969-paths['X'](at),21.127-paths['Y'](at))))
    inject(steps,v,a,level,p,.714,.033,.752,by_peak=True)
    events.append((at,1+round(at*30),'风铃',.432,''))
steps+=reflections(steps,.821,.659,[(.012,.816),(.031,.581),(.056,.393),(.071,.273)],-16.792)
with (dst/'脚步与风铃.csv').open('w',encoding='utf-8-sig',newline='') as f:
    out=csv.writer(f);out.writerow(['时间（秒）','帧','声音','录音落点（秒）','脚跟落点（秒）']);out.writerows(sorted(events))
print('FOOTFALLS',len(events)-3,'WIND BELL',3,'onsets',[e[0] for e in sorted(events)],flush=True)
# Gentle linked gain across all buses retains stereo position and makes the WAVs
# additive. FFmpeg measures the actual EBU integrated loudness of the output.
def meter(x):
    result=subprocess.run([ff,'-nostdin','-hide_banner','-nostats','-f','f32le','-ar',str(sr),'-ac','2','-i','pipe:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],input=x.astype('<f4').tobytes(),stderr=subprocess.PIPE,check=True)
    info=result.stderr.decode('utf8','replace')
    return float(re.findall(r'I:\s+([-.0-9]+) LUFS',info)[-1]),float(re.findall(r'Peak:\s+([-.0-9]+) dBFS',info)[-1])
fade=smooth(T/.192)*smooth((sec-T)/1.108)
sums=(train+air+steps)*fade[:,None]
loud,peak=meter(sums)
print('RAW',loud,peak,flush=True)
boost=gain(-18.74-loud)
master=sums*boost
v=np.max(np.abs(master),axis=1)
peak=ndimage.maximum_filter1d(v,round(.021*sr),mode='nearest')
g=np.minimum(1.,gain(-2.51)/np.maximum(peak,1e-6))
g=ndimage.uniform_filter1d(g,round(.015*sr),mode='nearest')
scale=(fade*g*boost)[:,None]
print('MIX LUFS/dBTP',meter(sums*(g*boost)[:,None]),'MAX ATTENUATION',round(float(db(g.min())),2),flush=True)
def write(name,x):
    assert x.shape==(N,2) and np.isfinite(x).all() and np.max(np.abs(x))<=.999
    y=np.rint(x*32767).astype(np.int16)
    print(name,'peak %0.2f rms %0.2f'%(db(np.max(np.abs(x))),db(rms(x))),flush=True)
    wavfile.write(str(dst/(name+'.wav')),sr,y)
    return y.astype(np.int32)
stems=write('01_列车',train*scale)+write('02_风与城市',air*scale)+write('03_脚步与风铃',steps*scale)
assert np.abs(stems).max()<32767
wavfile.write(str(dst/'04_混音.wav'),sr,stems.astype(np.int16))
print('MIX',meter(stems/32767.),'RMS/s',np.round(db(np.std(stems.reshape(sec,sr,2)/32767.,axis=(1,2))),1),flush=True)
