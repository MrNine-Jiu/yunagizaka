"""Read-only verification of the Blender scene. Does not resave the open file."""
import bpy,math,sys,json,wave,tempfile,hashlib
from pathlib import Path
import numpy as np
s=bpy.context.scene
root=Path(__file__).resolve().parent.parent
assert s.render.fps==30 and s.render.fps_base==1.
assert (s.frame_start,s.frame_end)==(1,1050)
assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(3840,2160,100)
assert s.render.engine=='CYCLES' and s.render.use_motion_blur and s.render.use_compositing
assert s.view_settings.view_transform=='Standard' and abs(s.view_settings.exposure+.28)<1e-4
assert not s.render.use_sequencer and s.use_audio
assert len(s.compositor_effects)>0 and not bpy.data.libraries
assert s.camera and s.camera.data.dof.use_dof and s.camera.parent
assert s.render.filepath.startswith('//')
imgs=[im for im in bpy.data.images if im.source=='FILE']
assert len(imgs)>=90 and all(x.packed_file and x.packed_file.size>0 for x in imgs)
assert all(x.filepath.startswith('//') for x in imgs)
assert sum(1 for m in bpy.data.meshes if 'Pigment' in m.color_attributes and not len(m.uv_layers))==0
# Adjacent corners of the same leaf facet must pick the same Workbench swatch.
for mesh in bpy.data.meshes:
    if '色板' not in mesh.uv_layers:continue
    coords=np.empty((len(mesh.loops),2),np.float32)
    mesh.uv_layers['色板'].data.foreach_get('uv',coords.ravel())
    first=np.empty(len(mesh.polygons),np.int32)
    mesh.polygons.foreach_get('loop_start',first)
    assert np.isfinite(coords).all()
    assert (np.minimum.reduceat(coords,first,axis=0)==np.maximum.reduceat(coords,first,axis=0)).all()
print('WORKBENCH flat UV per facet',flush=True)
assert len(bpy.data.sounds)==1 and bpy.data.sounds[0].packed_file
assert len(s.sequence_editor.strips)==1
assert len(s.timeline_markers)==8
assert sorted(m.frame for m in s.timeline_markers)==[1,149,251,383,502,618,751,910]
assert len(bpy.data.texts)>0 and not any(t.use_module for t in bpy.data.texts)
sound=root/'制作'/'音轨'/'04_混音.wav'
def getraw(p):
    with wave.open(str(p),'rb') as f:
        assert f.getnchannels()==2 and f.getframerate()==48000 and f.getsampwidth()==2
        raw=f.readframes(1680000)
        assert len(raw)==6720000
        return raw
with tempfile.TemporaryDirectory(prefix='yn26_') as tmp:
    p=Path(tmp)/'mix.wav'
    bpy.ops.sound.mixdown(filepath=str(p),accuracy=1600,check_existing=False,container='WAV',codec='PCM',channels='STEREO',format='S16',mixrate=48000)
    embedded=getraw(p)
    assert embedded==getraw(sound)
print('SOUND PCM SHA256',hashlib.sha256(embedded).hexdigest(),flush=True)
# Check full-height foliage distribution in local coordinates for all trees.
# The origin is at z=-.33 m on trees which sway, and at world zero in the distance.
crowns=[o for o in s.objects if o.name.startswith('樹冠 • ')]
assert len(crowns)==4*17
wind=[o for o in crowns if o.data.shape_keys]
assert len(wind)==20
nfol=0
for i in range(17):
    lev=[]
    for o in [ob for ob in crowns if ob.name.startswith('樹冠 • %02d · '%i)]:
        a=np.empty(3*len(o.data.vertices),np.float32)
        o.data.vertices.foreach_get('co',a)
        lev.append(a[2::3]+o.location.z)
    z=np.concatenate(lev)
    nfol+=len(z)
    assert np.isfinite(z).all()
    if 1<=i<=5:
        print('TREE',i,'middle and lower fraction %.4f, z 1-99%% %.3f .. %.3f'%(np.mean(z<1.2),*np.percentile(z,[1,99])))
        assert np.mean(z<1.2)>.18
print('CROWNS',len(crowns),nfol,'vertices and',len(wind),'mesh layers with leaf animation',flush=True)
wkey=[o.data.shape_keys.key_blocks[1] for o in wind]
leafbeat=[]
frames=[];lens=[];focus=[];turn=[];current=None
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
prop=next(o for o in s.objects if o.type=='MESH' and '忘记拿的随身听' in o.name and not o.name.endswith('印刷'))
bb=[prop.matrix_world@Vector(p) for p in prop.bound_box]
coverage=[]
cam=s.camera
marks={m.frame:m.name for m in s.timeline_markers}
for f in range(1,1051):
    s.frame_set(f)
    mat=cam.matrix_world
    if 888<=f<=984:leafbeat.append([k.value for k in wkey])
    here=mat.translation.copy()
    if 420<=f<=602:
        pts=[world_to_camera_view(s,cam,p) for p in bb]
        if min(p.z for p in pts)>0:
            def span(idx):return max(0,min(1,max(p[idx] for p in pts))-max(0,min(p[idx] for p in pts)))
            coverage.append((span(0)*span(1),f))
    r=mat.to_quaternion()
    lens.append(cam.data.lens);focus.append(cam.data.dof.focus_distance)
    if current is not None:
        q=current.rotation_difference(r)
        turn.append(30*math.degrees(min(q.angle,abs(2*math.pi-q.angle))))
    current=r
    frames.append(tuple(here))
    if f in marks:print(f,marks[f],tuple(round(x,3) for x in here),round(lens[-1],2),round(focus[-1],2),flush=True)
assert np.all(np.ptp(leafbeat,axis=0)>.45)
v=np.linalg.norm(np.diff(np.asarray(frames),axis=0),axis=1)*30
assert min(v[:60])>.60 and frames[60][1]-frames[0][1]>1.43
assert min(v[459:543])>.64 and min(p[2] for p in frames[459:543])>1.54
# Time 16 to 18 seconds, starting at frame 481. Test the image, too.
assert min(focus[480:541])>3.
print('BENCH upper bound from projected box (including book)',max(coverage))
assert max(coverage)[0]<.04
print('START first second %.3f m, 2 s %.3f m, slowest %.3f m/s'%(sum(v[:30])/30,sum(v[:60])/30,min(v[:60])))
print('BENCH lowest camera %.3f m, min speed %.3f m/s, nearest focus %.3f m'%(min(p[2] for p in frames[459:543]),min(v[459:543]),min(focus[480:541])))
assert np.isfinite(frames).all() and max(v)<2 and max(turn)<60
assert min(lens)>15 and max(lens)<30 and min(focus)>1.
print('PATH',len(frames),'frames, arc %.3f m, max %.3f m/s, max %.3f deg/s, height %.3f–%.3f m'%(sum(v)/30,max(v),max(turn),np.min(frames,axis=0)[2],np.max(frames,axis=0)[2]))
print('OPTICS %.3f–%.3f mm / focus %.3f–%.3f m'%(min(lens),max(lens),min(focus),max(focus)))
print('SCENE',len(s.objects),'objects,',len(bpy.data.meshes),'meshes,',sum(len(m.vertices) for m in bpy.data.meshes),'vertices,',sum(len(m.polygons) for m in bpy.data.meshes),'polygons,',len(bpy.data.materials),'materials,',len(imgs),'packed images')
print('OUTPUT',s.render.filepath,s.render.image_settings.file_format,s.render.image_settings.color_depth,s.render.image_settings.exr_codec,s.cycles.samples,s.cycles.adaptive_min_samples,round(s.cycles.adaptive_threshold,4),s.cycles.denoiser)
print('PASS',bpy.data.filepath,flush=True)
