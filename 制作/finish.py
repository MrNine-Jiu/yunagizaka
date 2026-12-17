"""夕凪坂 • 17:26 — finish native linear Blender renders without clipping highlights.
From the project folder, run with Python 3.12 + numpy + OpenEXR + imageio-ffmpeg.
    python 制作/finish.py stills
    python 制作/finish.py movie
    python 制作/finish.py proof
See the production notes for the settings used for delivery.
"""
import os,sys,subprocess as sp,shutil,time
from pathlib import Path
import numpy as np
import OpenEXR
ROOT=Path(__file__).resolve().parent.parent
RAW=ROOT/'渲染帧'/'EXR'
OUT=ROOT/'成片'
SOUND=ROOT/'制作'/'音轨'/'04_混音.wav'
PROOF=ROOT/'试映'/'夕凪坂 · 35秒环境声试映.mp4'
MASTER=OUT/'夕凪坂 · 17时26分 4K.mp4'
SHARE=OUT/'夕凪坂 · 17时26分 1080p.mp4'
FHD=1920
COUNT=1050
FPS=30
WIDTH=3840
HEIGHT=2160
NAMES={1:'夕凪坂',149:'开往东滨',383:'三花汽水',502:'掠过候车席',618:'望向街口',751:'十七时二十六分',910:'潮音唱片',1002:'远塔与风铃'}
def executable():
    if 'FFMPEG' in os.environ:return os.environ['FFMPEG']
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()
FF=executable()
OpenEXR.set_global_thread_count(6)
def transform():
    # Convert each possible half float to Blender's Standard sRGB view at -0.28 EV.
    with np.errstate(invalid='ignore'):
        v=np.arange(65536,dtype='<u2').view('<f2').astype(np.float64)
        x=np.nan_to_num(v*2**(-.28),nan=0.,neginf=0.,posinf=1.).clip(0.,1.)
        code=np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)
    return np.rint(code*65535.).clip(0,65535).astype('<u2')
LUT=transform()
def read(src):
    with OpenEXR.File(str(src)) as fx:
        pix=fx.channels()['RGB'].pixels
        if pix.shape!=(HEIGHT,WIDTH,3) or pix.dtype!=np.float16:raise ValueError(src)
        bits=pix.view('<u2')
        if (bits&0x7fff).max()>=0x7c00:raise FloatingPointError('Non-finite pixel in '+str(src))
        return LUT[bits]
def source(n,root=RAW):return root/('YNG_%04d.exr'%n)
def rgb_pipe():
    return ['-f','rawvideo','-pix_fmt','rgb48le','-video_size','3840x2160','-framerate','30','-i','pipe:0']
def still(src,dst):
    data=read(src)
    dst=Path(dst)
    dst.parent.mkdir(exist_ok=True,parents=True)
    sp.run([FF,'-v','error','-y',*rgb_pipe(),'-frames:v','1','-pix_fmt','rgb48le','-compression_level','5','-color_primaries','bt709','-color_trc','iec61966-2-1','-update','1',str(dst)],input=memoryview(data).cast('B'),check=True)
    print(dst.name, dst.stat().st_size,flush=True)
def stills():
    for i,(frame,label) in enumerate(NAMES.items(),1):still(source(frame),OUT/'剧照'/('%02d · %s.png'%(i,label)))
    poster=OUT/'封面.jpg'
    opening=OUT/'剧照'/('01 · '+NAMES[1]+'.png')
    sp.run([FF,'-v','error','-y','-i',str(opening),'-vf','scale=w=1920:h=1080:flags=lanczos:out_range=full','-pix_fmt','yuvj444p','-q:v','2','-frames:v','1','-update','1',str(poster)],check=True)

def audio_opts():
    return ['-map','1:a:0','-c:a','aac','-b:a','320k','-ar','48000','-ac','2']
def metadata():
    return ['-color_range','tv','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-metadata','title=夕凪坂 · 17时26分','-metadata','comment=Yunagizaka / 17:26','-movflags','+faststart']
def part(dst):return dst.with_name('partial_'+dst.name)
def proof():
    PROOF.parent.mkdir(exist_ok=True,parents=True)
    sound=SOUND
    src=ROOT/'.tests'/os.environ.get('OUTPUT','proof')/'YNG_%04d.png'
    assert all((src.parent/('YNG_%04d.png'%j)).is_file() for j in range(1,COUNT+1))
    vf='scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p,fade=t=in:s=0:n=6,fade=t=out:s=1018:n=31,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709'
    sp.run([FF,'-y','-nostdin','-hide_banner','-nostats','-loglevel','warning','-framerate','30','-start_number','1','-i',str(src),'-i',str(sound),'-map','0:v:0','-vf',vf,'-c:v','libx264','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709','-preset','medium','-crf','14.5','-threads','10',*audio_opts(),*metadata(),str(part(PROOF))],check=True)
    part(PROOF).replace(PROOF)
    print(PROOF,PROOF.stat().st_size,flush=True)
def movie(test=False):
    if test:
        master=ROOT/'.tests'/'test4k.mp4';share=master.with_name('test1080p.mp4')
        seq=[1,149,383,502,1002]
        ids=[1,10,300,1019,1048]
    else:
        OUT.mkdir(exist_ok=True,parents=True)
        master=MASTER;share=SHARE
        seq=ids=range(1,COUNT+1)
        assert all(source(n).is_file() for n in seq)
    # Display-referred RGB is already adjusted by the view transform. Only convert
    # the matrix, range, chroma subsampling and bit depth at this point.
    z='zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered:filter=lanczos'
    graph='[0:v]format=gbrp16le,split=2[m][s];[m]'+z+',format=yuv420p10le,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709[v4];[s]'+z+':width=1920:height=1080,format=yuv420p,setparams=range=limited:color_primaries=bt709:color_trc=bt709:colorspace=bt709[v1]'
    cmd=[FF,'-hide_banner','-nostdin','-y','-nostats','-loglevel','warning',*rgb_pipe(),'-i',str(SOUND),'-filter_complex_threads','5','-filter_complex',graph,
         '-map','[v4]','-c:v','libx265','-crf','14.5','-preset','medium','-tag:v','hvc1',
         '-x265-params','pools=10:frame-threads=4:keyint=120:min-keyint=12:aq-mode=3:colorprim=bt709:transfer=bt709:colormatrix=bt709:log-level=warning',*audio_opts(),*metadata(),'-t',str(len(seq)/FPS),str(part(master)),
         '-map','[v1]','-c:v','libx264','-x264-params','colorprim=bt709:transfer=bt709:colormatrix=bt709','-crf','14.5','-threads','6','-preset','slow','-profile:v','high','-level:v','4.1','-g','120',*audio_opts(),*metadata(),'-t',str(len(seq)/FPS),str(part(share))]
    start=time.perf_counter()
    proc=sp.Popen(cmd,stdin=sp.PIPE)
    brightness=[];delta=[];prev=None
    try:
        for j,n in zip(ids,seq):
            frame=read(source(n))
            # Verify picture content at every frame before video fades and compression.
            sub=frame[::16,::16].astype(np.float32)/257
            brightness.append(float(sub.mean()))
            if prev is not None:
                delta.append(float(np.abs(sub-prev).mean()))
                if not test and delta[-1]<.00001:raise ValueError('Unexpected identical picture at '+str(n))
            prev=sub
            a=max(0.,min(1.,(j-1)/6,(1050-j)/31))
            if a<1:
                codes=np.rint(np.arange(65536,dtype=np.float32)*a).astype('<u2')
                frame=codes[frame]
            proc.stdin.write(memoryview(frame).cast('B'))
            if j%30==0 or j==1:print('ENCODE %04d %0.1fs'%(j,time.perf_counter()-start),flush=True)
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('Encode failed')
    except BaseException:
        if proc.poll() is None:proc.terminate();proc.wait()
        raise
    print('SOURCE',len(brightness),'frames checked, RGB range of means',round(min(brightness),3),round(max(brightness),3),'adjacent MAD',round(min(delta),3),round(max(delta),3),flush=True)
    for dst in [master,share]:
        part(dst).replace(dst);print(dst.name,dst.stat().st_size,flush=True)
if __name__=='__main__':
    {'proof':proof,'movie':movie,'test':lambda:movie(True),'stills':stills}[sys.argv[1]]()
