"""Check both MP4 streams, frame numbering, fades, continuity, cut length and AAC playback.
Run with Python in the same environment as finish.py.
"""
from pathlib import Path
import sys,os,re,subprocess as sp,wave
import numpy as np
from finish import FF,COUNT,FPS,PROOF,MASTER,SHARE,ROOT,SOUND
def ask(args):
    out=sp.run([FF,'-v','error','-hide_banner','-xerror','-nostdin',*map(str,args)],stdout=sp.PIPE,stderr=sp.PIPE)
    if out.returncode!=0 or out.stderr:raise RuntimeError(out.stderr.decode('utf8','replace')[-1200:])
    return out.stdout
def waveform(p):
    with wave.open(str(p),'rb')as w:
        assert (w.getsampwidth(),w.getnchannels(),w.getframerate(),w.getnframes())==(2,2,48000,1680000)
        return np.frombuffer(w.readframes(1680000),dtype='<i2').astype(np.int32).reshape(-1,2)
def check(src):
    size={MASTER:'3840x2160',SHARE:'1920x1080',PROOF:'1280x720'}[src]
    name={MASTER:'4K',SHARE:'1080p',PROOF:'proof'}[src]
    codec='hevc (Main 10)' if src==MASTER else 'h264 (High)'
    pix_fmt='yuv420p10le' if src==MASTER else 'yuv420p'
    print(src.name,round(src.stat().st_size/1e6,2),'MB',flush=True)
    stats=sp.run([FF,'-nostdin','-hide_banner','-nostats','-xerror','-i',str(src),'-map','0:v:0','-map','0:a:0','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],stdout=sp.DEVNULL,stderr=sp.PIPE)
    r=stats.stderr.decode('utf8','replace')
    if stats.returncode:raise RuntimeError(r[-2048:])
    for line in r.splitlines():
        if 'Duration:' in line or 'Stream #0:' in line and ('Video:' in line or 'Audio:' in line) and ' wrapped_avframe' not in line or 'frame=' in line:
            print(line.strip())
    assert 'Duration: 00:00:35.00' in r and size in r and '30 fps' in r
    assert codec in r and (pix_fmt+'(tv, bt709') in r
    assert 'aac (LC)' in r and '48000 Hz, stereo' in r
    assert re.search(r'frame=\s*1050\b',r)
    loud=float(re.findall(r'I:\s+([-.0-9]+) LUFS',r)[-1])
    peak=float(re.findall(r'Peak:\s+([-.0-9]+) dBFS',r)[-1])
    print('LUFS-I',loud,'True peak dBTP',peak,flush=True)
    assert -20<loud<-14 and peak<-.6
    wav=ask(['-i',src,'-map','0:a:0','-f','f32le','-acodec','pcm_f32le','pipe:1'])
    samples=np.frombuffer(wav,dtype='<f4').reshape(-1,2)
    assert 1680000<=len(samples)<=1681024 and np.isfinite(samples).all()
    ref=waveform(SOUND)
    assert np.array_equal(ref,sum(waveform(SOUND.with_name(k+'.wav')) for k in ['01_列车','02_风与城市','03_脚步与风铃']))
    # Test stereo channels separately so a channel swap or a silent offset cannot pass.
    alignment=[round(float(np.corrcoef(ref[:,ch],samples[:len(ref),ch])[0,1]),6) for ch in (0,1)]
    print('STEMS exact sample sum, AAC correlations L/R',alignment,flush=True)
    assert min(alignment)>.975
    voice=samples[:1680000].reshape(35,-1,2)
    levels=20*np.log10(np.maximum(.000001,np.mean(voice**2,axis=(1,2))**.5))
    print('AUDIO',len(samples),'samples/channel, 1s rms dBFS',round(float(levels.min()),2),round(float(levels.max()),2))
    assert float(levels.min())>-60
    # Decode in native timeline order. No synthetic duplicate frames.
    raw=ask(['-i',src,'-an','-vf','scale=176:99:flags=area:in_color_matrix=bt709:out_range=full,format=gray','-fps_mode','passthrough','-f','rawvideo','pipe:1'])
    im=np.frombuffer(raw,dtype=np.uint8).reshape(-1,99,176)
    assert len(im)==COUNT
    v=im.mean((1,2));d=np.abs(np.diff(im.astype(np.int16),axis=0)).mean((1,2))
    mi=np.argmin(d[16:1014])+16;mx=np.argmax(d[16:1014])+16
    print('DECODE',len(im),'frames, full range mean luma',v[16:1014].min().round(3),v[16:1014].max().round(3))
    print('FADE',v[[0,6,12,1018,1034,1049]].round(3))
    print('MOTION adjacent mean abs min',mi+2,d[mi].round(3),'max',mx+2,d[mx].round(3))
    assert v[0]<2 and v[-1]<2 and v[15:1018].min()>36 and v[15:1018].max()<228
    # Fast parallax past rows of tiny alternating price labels raises the absolute
    # difference for a whole second. A skip or a cut instead makes an isolated spike.
    edges=np.lib.stride_tricks.sliding_window_view(d,11)
    ratios=(d[5:-5]/np.maximum(np.median(edges,axis=1),.5))[7:-28]
    print('LOCAL max single-frame delta vs 11-frame median',round(float(ratios.max()),4))
    assert (d[6:1018]>0).all() and ratios.max()<1.55 and d[mx]<54
    assert v[6]>40. and float(np.mean(np.abs(im[6].astype(float)-im[60])))>8.
    print('FIRST TWO SECONDS change after fade',round(float(np.mean(np.abs(im[6].astype(float)-im[60]))),2))
    # Compare distant views against the proof to catch an accidentally resumed older render.
    if src!=PROOF and PROOF.exists():
        pv=ask(['-i',PROOF,'-an','-vf','scale=176:99:flags=area:in_color_matrix=bt709:out_range=full,format=gray','-fps_mode','passthrough','-f','rawvideo','pipe:1'])
        pv=np.frombuffer(pv,np.uint8).reshape(-1,99,176)
        assert pv.shape==im.shape
        delta=np.abs(im.astype(np.int16)-pv).mean((1,2))
        print('VS PROOF mean luminance difference',round(float(delta.mean()),3),'worst frame',int(delta.argmax())+1,round(float(delta.max()),3))
        assert np.max(delta)<10.
    print('PASS',name,flush=True)
if __name__=='__main__':
    for arg in sys.argv[1:]:check({'4K':MASTER,'1080p':SHARE,'proof':PROOF}[arg])
