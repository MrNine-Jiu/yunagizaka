"""In-Blender frame rendering from a saved scene. No persistent preferences are changed."""
import bpy,os,time,sys,math
from pathlib import Path
from datetime import datetime
ROOT=Path(__file__).resolve().parent.parent
s=bpy.context.scene
opt=sys.argv[sys.argv.index('--')+1:]
mode=opt[0]
assert mode in ['walk','proof','shot','film','sample','study']
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX'
p.refresh_devices()
for d in p.devices:d.use=d.type=='OPTIX'
if not any(d.use for d in p.devices):raise RuntimeError('未找到 OptiX 设备')
s.cycles.device='GPU'
s.render.use_persistent_data=True;s.render.use_sequencer=False
s.render.engine='CYCLES'
s.render.use_placeholder=False
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.color_depth='8'
s.render.image_settings.compression=13
s.render.resolution_percentage=100
s.render.fps=30
s.render.use_motion_blur=True
s.cycles.use_denoising=True
s.cycles.denoiser=os.environ.get('DENOISE','OPTIX')
s.cycles.denoising_use_gpu=True
s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
s.cycles.denoising_quality='HIGH'
s.cycles.use_adaptive_sampling=True
s.cycles.use_animated_seed=False
s.cycles.adaptive_threshold=float(os.getenv('THR','.016'))
s.cycles.adaptive_min_samples=int(os.getenv('MINSPP','16'))
root=ROOT/'.tests'/os.environ.get('OUTPUT',mode)
def size(x,n):
    s.render.resolution_x=int(os.getenv('RES',str(x)))
    s.render.resolution_y=round(s.render.resolution_x*9/16)
    s.cycles.samples=int(os.getenv('SAMPLES',str(n)))
if mode in ['walk','proof']:
    size(768 if mode=='walk' else 1280,4 if mode=='walk' else 12)
    s.cycles.use_adaptive_sampling=False
    if mode=='walk':
        s.render.use_motion_blur=False
        s.render.use_compositing=False
        s.cycles.max_bounces=1
        s.cycles.diffuse_bounces=0;s.cycles.glossy_bounces=0
elif mode in ['study','sample','film','shot']:
    size(3840 if mode!='study' else 1920,64)
    s.render.image_settings.color_depth='16'
    if mode=='film':
        root=ROOT/'渲染帧'/'EXR'
    if mode in ['film','sample']:
        s.render.image_settings.file_format='OPEN_EXR'
        s.render.image_settings.exr_codec='ZIP'
        s.render.image_settings.color_depth='16'
if mode=='shot':root=ROOT/'成片'/'剧照'
root.mkdir(exist_ok=True,parents=True)
ext=s.render.file_extension
print('MODE',mode,root,s.render.resolution_x,s.cycles.samples,s.cycles.denoiser,s.cycles.adaptive_threshold,s.render.image_settings.file_format,flush=True)
def perform(frame,skip=True):
    fn=root/('YNG_%04d'%frame+ext)
    if skip and fn.exists() and fn.stat().st_size>1024:return
    tick=time.time()
    s.frame_set(frame)
    draft=fn.with_name('partial_'+fn.name)
    s.render.filepath=str(draft)
    bpy.ops.render.render(write_still=True)
    if not draft.is_file() or draft.stat().st_size<1024:raise RuntimeError('Incomplete render '+str(frame))
    draft.replace(fn)
    if mode=='sample':
        s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16'
        bpy.data.images['Render Result'].save_render(filepath=str(root/('YNG_%04d.png'%frame)),scene=s)
        s.render.image_settings.file_format='OPEN_EXR'
        s.render.image_settings.color_depth='16';s.render.image_settings.exr_codec='ZIP'
    time_taken=time.time()-tick
    print('FRAME %04d %.3fs %.3f MB'%(frame,time_taken,fn.stat().st_size/1e6),datetime.now().isoformat(timespec='seconds'),flush=True)
# On AC, mark this render process as busy while rendering the shot. The display
# may power down normally and manual suspend remains in control of the user.
if mode=='film' and os.name=='nt':
    import ctypes,atexit
    kernel=ctypes.windll.kernel32
    power=ctypes.create_string_buffer(16)
    if kernel.GetSystemPowerStatus(power) and power.raw[0]==1:
        flags=0x80000000
        if kernel.SetThreadExecutionState(ctypes.c_ulong(flags|1)):
            atexit.register(kernel.SetThreadExecutionState,ctypes.c_ulong(flags))
if len(opt)>1 and opt[1]=='range':
    first=int(opt[2]);last=int(opt[3]);step=int(opt[4])
    if mode=='film' and (first,last,step)==(1,1050,1):
        # Check all eight stills and the station sign before the full sequence.
        for f in (1,149,251,383,502,618,751,910,1002):perform(f)
    for f in range(first,last+1,step):perform(f)
else:
    for f in opt[1:]:perform(int(f),False)
print('FINALIZED',mode,flush=True)
