"""Create short inspection clips from the draft PNG renders. See 制作手记.md."""
import os,subprocess as sp,sys,re
from finish import ROOT,FF,FPS,SOUND,part,metadata,audio_opts
review=ROOT/'试映'/'修改对照'
review.mkdir(parents=True,exist_ok=True)
def excerpt(which):
    rough=os.environ.get('OUTPUT','proof')
    group,first,seconds,title={
        'start':(rough,1,6,'开场6秒'),
        'turn':(rough,382,9,'从售货机到街口'),
        'wind':('wind',871,4,'榉树风动 · 固定机位4秒'),
    }[which]
    frame_dir=ROOT/'.tests'/group
    files=[frame_dir/('YNG_%04d.png'%i) for i in range(first,first+FPS*seconds)]
    if not all(p.is_file() and p.stat().st_size>1024 for p in files):raise ValueError('Missing frame in '+str(frame_dir))
    target=review/(title+'.mp4')
    fade='fade=in:start_frame=0:nb_frames=6,' if which=='start' else ''
    filt='scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p,'+fade+'setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
    # Use sample-exact positions in the same 48k PCM master and apply short edge fades.
    k=(first-1)*1600
    af=f'atrim=start_sample={k}:end_sample={k+seconds*48000},asetpts=PTS-STARTPTS,afade=t=in:d=0.06,afade=t=out:st={seconds-.11}:d=0.11'
    opts=[FF,'-v','error','-y','-nostdin','-framerate','30','-start_number',str(first),'-i',str(frame_dir/'YNG_%04d.png'),'-i',str(SOUND),'-map','0:v:0','-vf',filt,'-c:v','libx264','-preset','medium','-crf','14','-threads','7',*audio_opts(),'-af',af,*metadata(),'-t',str(seconds),str(part(target))]
    sp.run(opts,check=True)
    check=sp.run([FF,'-hide_banner','-nostdin','-nostats','-xerror','-i',str(part(target)),'-f','null','-'],stdout=sp.DEVNULL,stderr=sp.PIPE,check=True)
    stats=check.stderr.decode('utf8','replace')
    assert re.search(r'frame=\s*%d\b'%(seconds*FPS),stats) and '1280x720' in stats and '48000 Hz, stereo' in stats and ('Duration: 00:00:%02d.00'%seconds) in stats
    part(target).replace(target)
    print(target.name,seconds*FPS,'frames',target.stat().st_size,flush=True)
if __name__=='__main__':
    for which in sys.argv[1:]:excerpt(which)
