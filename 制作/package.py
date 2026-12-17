"""Bind the viewport, edit workspaces, the field mix and the master settings to a portable .blend.
Runs in Blender only, after stage.py has built the geometry and animation.
"""
import bpy,sys,os,numpy as np, zlib, struct, math
from pathlib import Path
WORK=Path(__file__).resolve().parent
PROJECT=WORK.parent
s=bpy.context.scene
test='draft' in sys.argv
def native_palette():
    # Give each polygon one palette entry in Workbench. Interpolating atlas
    # coordinates across a folded leaf would pick unrelated colours in between.
    # Cycles still uses the original linear point colours and their gradients.
    def colors(mesh):
        values=np.empty((len(mesh.vertices),4),dtype=np.float32)
        mesh.color_attributes['Pigment'].data.foreach_get('color',values.ravel())
        idx=np.empty(len(mesh.loops),np.int32)
        mesh.loops.foreach_get('vertex_index',idx)
        start=np.empty(len(mesh.polygons),np.int32)
        mesh.polygons.foreach_get('loop_start',start)
        count=np.diff(np.append(start,len(idx)))
        v=(np.add.reduceat(values[idx,:3],start,axis=0)/count[:,None]).clip(0,1)
        rgb=np.rint(255*np.where(v<=.0031308,12.92*v,1.055*v**(1/2.4)-.055)).astype(np.uint32)
        return (rgb[:,0]<<16)+(rgb[:,1]<<8)+rgb[:,2]
    table={m:colors(m) for m in bpy.data.meshes if m.color_attributes.get('Pigment')}
    keys=np.unique(np.concatenate(tuple(table.values())))
    print('LOOKDEV',len(table),len(keys),flush=True)
    size=2**math.ceil(math.log2(math.sqrt(len(keys))))
    rgb=np.zeros((size**2,3),np.uint8)
    rgb[:len(keys)]=np.stack([(keys>>i)&255 for i in [16,8,0]],axis=1)
    rgb=rgb.reshape(size,size,3)[::-1].repeat(8,0).repeat(8,1)
    edge=size*8
    def part(tag,contents):
        return struct.pack('>I',len(contents))+tag+contents+struct.pack('>I',zlib.crc32(tag+contents)&0xffffffff)
    binary=b'\x89PNG\r\n\x1a\n'+part(b'IHDR',struct.pack('>2I5B',edge,edge,8,2,0,0,0))
    binary+=part(b'IDAT',zlib.compress(b''.join(b'\0'+row.tobytes() for row in rgb)))+part(b'IEND',b'')
    dst=WORK/'signs'/'workbench.png'
    dst.write_bytes(binary)
    palette=bpy.data.images.load(str(dst),check_existing=True)
    palette.name='色板 ｜ 实体视图'
    for mesh,values in table.items():
        ind=np.searchsorted(keys,values)
        start=np.empty(len(mesh.polygons),np.int32)
        mesh.polygons.foreach_get('loop_start',start)
        i=np.repeat(ind,np.diff(np.append(start,len(mesh.loops))))
        uv=np.stack([(i%size+.5)/size,(i//size+.5)/size],axis=1).astype(np.float32)
        layer=mesh.uv_layers.get('色板') or mesh.uv_layers.new(name='色板',do_init=False)
        layer.data.foreach_set('uv',uv.ravel())
        mesh.update()
    for mat in bpy.data.materials:
        if not mat.node_tree:continue
        nodes=mat.node_tree.nodes
        candidate=next((a for a in nodes if a.type=='TEX_IMAGE'),None)
        if not candidate:
            candidate=nodes.new('ShaderNodeTexImage')
            candidate.image=palette;candidate.interpolation='Closest'
            candidate.name='工作视口 · 色板'
            candidate.label='仅用于实体视图 / Workbench'
            candidate.location=(-1246,-565);candidate.hide=True
        nodes.active=candidate
def shading(sh):
    sh.light='STUDIO'
    sh.studio_light='paint.sl'
    sh.color_type='TEXTURE'
    sh.show_specular_highlight=False
    sh.show_cavity=True
    sh.cavity_type='WORLD'
    sh.cavity_valley_factor=1.18
    sh.cavity_ridge_factor=.46
    sh.show_shadows=False
    sh.show_object_outline=False
def arrange():
    shading(s.display.shading)
    for w in bpy.data.workspaces:
        for screen in w.screens:
            for area in screen.areas:
                if area.type=='VIEW_3D':
                    view=area.spaces.active
                    if w.name in ['Layout','Modeling','Animation','Shading']:
                        view.camera=s.camera;view.clip_start=.035;view.clip_end=750
                        view.region_3d.view_perspective='CAMERA'
                        view.region_3d.view_camera_zoom=23.
                        view.shading.type='SOLID'
                        shading(view.shading)
                        view.overlay.show_overlays=False
                        view.show_gizmo=False
                    if w.name=='Modeling':
                        view.show_gizmo=True;view.overlay.show_overlays=True
                        view.overlay.show_extras=False;view.overlay.show_relationship_lines=False
                        view.overlay.show_floor=False;view.overlay.show_axis_x=False;view.overlay.show_axis_y=False
    for j,c in enumerate(s.collection.children):
        c.color_tag='COLOR_%02d'%[4,5,2,1,6,4,3,7,2][j%9]
    s.frame_set(1)
    bpy.context.view_layer.objects.active=s.camera
    s.camera.select_set(True)
    s.camera.data.passepartout_alpha=1.
def mix():
    if not s.sequence_editor:s.sequence_editor_create()
    strips=s.sequence_editor.strips
    wav=WORK/'音轨'/'04_混音.wav'
    a=strips.new_sound('月台实录 ｜ 环境混音 · 48 kHz',str(wav),channel=1,frame_start=1)
    a.sound.name='夕凪坂  |  35 s · Stereo'
    a.show_waveform=True
    print('MIX',a.frame_final_start,a.frame_final_end,flush=True)
    s.render.use_sequencer=False
    s.use_audio=True;s.use_audio_scrub=False;s.sync_mode='AUDIO_SYNC'
    s.audio_volume=1.
def notes():
    memo=bpy.data.texts.new('00 · 从这里开始')
    memo.write("""夕凪坂  /  17:26
YŪNAGIZAKA   •   35 秒   •   30 fps   •   1–1050 帧

按空格播放，数字键盘 0 切进或退出相机。时间轴上有八处标记。
实体视图使用独立色板预览构图。按 F12 看 Cycles 灯光和合成结果。
快速试图时可临时把输出分辨率改成 25%，采样上限改成 12。

001   站台起步        149   列车驶离        251   经过站名牌
383   三花汽水        502   掠过候车席      618   第一眼街景
751   17:26 正点      910   唱片店与风铃
后半程可停在 1002 帧观察街道纵深、远处的通信塔和月台尽头。

要改镜头，展开 07 取景。其中旅人控制路径，視線控制转头，
呼吸负责步幅和呼吸。摄影机数据里可调焦距和对焦距离。
焦距、视线或构图大改时，合成节点里跟随太阳的光晕也要复核。
05B 是远处的城市和山脊，06A 为行道树，06C 为燕子和飘叶。
在 910 帧看唱片店左边的榉树。06A 里选「樹冠 • 02 · A」，
物体旋转控制整簇枝叶的起伏，形态键控制叶尖的摆动和侧翻。
把时间轴拖到 925 帧附近，看这阵风吹过街道。
06B 微風里是风铃的模型。07 取景里有它的主摆、次摆与短册控制。

材质中未接线的色板图供实体视图读取。成片由 Pigment 顶点色、
原绘贴图、灯光和合成节点共同生成。修改几何颜色后以 F12 为准。
所有贴图与 35 秒现场声混音都已打包。这一版没有背景音乐。
三组分轨、脚步时码和九段外部录音的来源清单放在制作目录中。
重新渲染时按 Ctrl+F12，半精度 EXR 写入项目旁的渲染帧/手动输出。
成片两端的淡入淡出和声音在编码时合成。另存一份工程再做实验。
""")
    memo.use_fake_user=True
    memo.current_line_index=0
    for area in bpy.data.screens['Scripting'].areas:
        if area.type=='TEXT_EDITOR':
            area.spaces.active.text=memo
            area.spaces.active.show_line_numbers=False
            area.spaces.active.show_syntax_highlight=False
            area.spaces.active.show_word_wrap=True
    s['片名']='夕凪坂 · 17时26分'
    s['摄影']='35 秒连续视点  •  30 fps'
    s['说明']='切到 Scripting 阅读「00 · 从这里开始」'
    s['声音']='环境实录剪辑  •  48 kHz / Stereo  •  无配乐'
def master():
    s.cycles.use_denoising=True
    s.cycles.denoiser='OPTIX'
    s.cycles.denoising_use_gpu=True;s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
    s.cycles.denoising_quality='HIGH'
    s.cycles.samples=64
    s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_min_samples=16
    s.cycles.adaptive_threshold=.016
    s.cycles.use_animated_seed=False
    s.render.filepath='//渲染帧/手动输出/YNG_'
    s.render.resolution_percentage=100
    s.render.image_settings.file_format='OPEN_EXR'
    s.render.image_settings.color_depth='16'
    s.render.image_settings.exr_codec='ZIP'
    s.render.image_settings.color_mode='RGB'
def save():
    bpy.ops.file.pack_all()
    missing=[a.name for a in bpy.data.images if a.source=='FILE' and not a.packed_file]+[a.name for a in bpy.data.sounds if not a.packed_file]
    if missing:raise ValueError('Not packed '+str(missing))
    bpy.context.preferences.filepaths.save_version=0
    dest=PROJECT/'.tests'/'portable.blend' if test else PROJECT/'夕凪坂 · 17时26分.blend'
    if not bpy.data.filepath:
        # First save establishes the base directory for relative packed file paths.
        bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
    s.render.filepath=str(dest.parent/'渲染帧'/'手动输出'/'YNG_')
    bpy.ops.file.make_paths_relative()
    s.render.filepath=bpy.path.relpath(str(dest.parent/'渲染帧'/'手动输出'/'YNG_'))
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=True)
    print('PORTABLE',dest,flush=True)
native_palette()
arrange()
notes()
mix()
master()
save()
