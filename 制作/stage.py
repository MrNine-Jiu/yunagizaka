import bpy, sys, os, time, math, random, itertools, json
from math import pi, sin, cos, atan2, radians, sqrt, exp
from pathlib import Path
from mathutils import Vector,Euler,Matrix
from functools import lru_cache
from array import array
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name='夕凪坂  /  Afterglow'
s.render.engine='CYCLES'
pref=bpy.context.preferences.addons['cycles'].preferences
try:
    pref.compute_device_type='OPTIX'
    pref.refresh_devices()
    for d in pref.devices: d.use=(d.type=='OPTIX')
    s.cycles.device='GPU'
    s.cycles.denoiser='OPTIX'
except Exception: pass
s.cycles.samples=24
s.cycles.use_denoising=True
s.cycles.max_bounces=2
s.cycles.diffuse_bounces=1
s.cycles.glossy_bounces=1
s.cycles.transparent_max_bounces=8
s.cycles.sample_clamp_indirect=2.0
s.render.resolution_percentage=100
s.render.resolution_x,s.render.resolution_y=1920,1080
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.compression=20
s.render.fps=30
s.frame_end=1050
s.render.film_transparent=False
s.render.use_motion_blur=True
s.render.motion_blur_shutter=.354
s.render.dither_intensity=.86
s.camera=None
s.render.use_persistent_data=True
s.render.filepath='//渲染帧/YNG_'
s.view_settings.view_transform='Standard'
s.view_settings.exposure=-.28
s.world=bpy.data.worlds.new('海风 · 蓝调环境')
s.world.use_nodes=True
bg=next(x for x in s.world.node_tree.nodes if x.type=='BACKGROUND')
bg.inputs[0].default_value=(.48,.57,1.,1)
bg.inputs[1].default_value=.648
s.world.cycles.sampling_method='AUTOMATIC'
@lru_cache(None)
def linear(h):
    h=h.lstrip('#')
    if len(h)==3:h=''.join(c+c for c in h)
    return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in (0,2,4)))+(1.,)
def glow(color,strength=1.5):return (color,strength)
exec(compile((ROOT/'surface.py').read_text(encoding='utf-8-sig'),'surface.py','exec'))
mats={}
def material(key):
    if key in mats:return mats[key]
    path,power,kind=key
    name=(Path(path).stem if path else '绘色 · 漫反射' if power==0 else '自发光')+' %g'%power
    m=mats[key]=bpy.data.materials.new(name+(' · '+kind if kind else ''))
    m.use_nodes=True
    try:m.cycles.emission_sampling='NONE'
    except TypeError:pass
    tree=m.node_tree
    tree.nodes.clear()
    def node(typ,x,y):
        a=tree.nodes.new('ShaderNode'+typ); a.location=(x,y)
        return a
    l=tree.links.new
    output=node('OutputMaterial',950,100)
    if path:
        a=node('TexImage',-750,180);a.image=bpy.data.images.load(str(path),check_existing=True)
        rgb=a.outputs[0]
        if power<0:a.interpolation='Linear'
    else:
        a=node('Attribute',-750,180);a.attribute_name='Pigment'
        rgb=a.outputs[0]
    if power<0:
        em=node('Emission',550,200);em.inputs[1].default_value=-power
        l(rgb,em.inputs[0]); l(em.outputs[0],output.inputs[0])
        return m
    if kind=='风铃':
        edge=node('LayerWeight',-500,0);edge.inputs[0].default_value=.33
        trans=node('BsdfTransparent',-30,155); trans.inputs[0].default_value=(.916,.992,.982,1)
        em=node('Emission',-30,0);em.inputs[0].default_value=(.797,.991,1.0,1);em.inputs[1].default_value=1.31
        mix=node('MixShader',176,156)
        ratio=node('Math',-253,-112);ratio.operation='MULTIPLY';ratio.inputs[1].default_value=.686
        l(edge.outputs[0],ratio.inputs[0]);l(ratio.outputs[0],mix.inputs[0])
        l(trans.outputs[0],mix.inputs[1]);l(em.outputs[0],mix.inputs[2])
        l(mix.outputs[0],output.inputs[0]);return m
    diffuse=node('BsdfDiffuse',-80,300)
    l(rgb,diffuse.inputs[0])
    diffuse.inputs['Roughness'].default_value=.45
    lit=node('Emission',-80,90)
    ambient=node('MixRGB',-355,40);ambient.blend_type='MULTIPLY'
    ambient.inputs[0].default_value=1.
    ambient.inputs[2].default_value=(.178+power*.59,.222+power*.59,.338+power*.59,1)
    if kind=='樹幹':ambient.inputs[2].default_value=(.421,.391,.418,1)
    if kind=='绿叶':ambient.inputs[2].default_value=(.986,1.039,.836,1)
    l(rgb,ambient.inputs[1])
    if kind in ['瓷砖','漆面'] or (kind=='' and power==0 and not path):
        ao=node('AmbientOcclusion',-374,-285);ao.inputs['Distance'].default_value=.182 if kind=='漆面' else .54
        ao.samples=2
        l(ambient.outputs[0],ao.inputs[0])
        l(ao.outputs[0],lit.inputs[0])
    else:l(ambient.outputs[0],lit.inputs[0])
    add=node('AddShader',170,230)
    l(diffuse.outputs[0],add.inputs[0]);l(lit.outputs[0],add.inputs[1])
    glass=bool(path and Path(path).name in ['glass0.png','glass1.png'])
    if kind in ['瓷砖','漆面'] or glass:
        glossy=node('BsdfAnisotropic',-65,640)
        tile=kind=='瓷砖'
        glossy.inputs[0].default_value=(.016,.015,.017,1) if tile else (.016,.014,.018,1)
        glossy.inputs[1].default_value=.42 if tile else .34
        if glass:
            glossy.inputs[0].default_value=(.121,.129,.148,1)
            glossy.inputs[1].default_value=.173
        if tile:
            noise=node('TexNoise',-1070,772);noise.inputs['Scale'].default_value=31;noise.inputs['Detail'].default_value=4.
            coord=node('TexCoord',-1270,808)
            l(coord.outputs['Object'],noise.inputs[0])
            bump=node('Bump',-388,805)
            bump.inputs['Strength'].default_value=.187;bump.inputs['Distance'].default_value=.0016
            l(noise.outputs['Fac'],bump.inputs['Height'])
            l(bump.outputs[0],glossy.inputs['Normal']);l(bump.outputs[0],diffuse.inputs['Normal'])
        secondary=node('AddShader',356,392);l(add.outputs[0],secondary.inputs[0]);l(glossy.outputs[0],secondary.inputs[1])
        add=secondary
    if kind=='瓷砖':
        rays=tree.nodes.new('ShaderNodeGroup');rays.node_tree=shaft_group;rays.location=(-881,-733)
        tint=node('MixRGB',-623,-768);tint.blend_type='MULTIPLY'
        tint.inputs[0].default_value=1.;tint.inputs[2].default_value=(1.412,.64,.152,1)
        l(rgb,tint.inputs[1])
        solar=node('Emission',-325,-812)
        l(tint.outputs[0],solar.inputs[0]);l(rays.outputs[0],solar.inputs[1])
        sumshine=node('AddShader',458,605);l(solar.outputs[0],sumshine.inputs[1]);l(add.outputs[0],sumshine.inputs[0]);add=sumshine
    cam=node('CameraData',-878,-366)
    fall=node('MapRange',-41,-487)
    fall.inputs[1].default_value=4;fall.inputs[2].default_value=113.
    fall.interpolation_type='SMOOTHSTEP'
    fall.inputs[3].default_value=0.;fall.inputs[4].default_value=.822
    # The low city haze and the upper sunlit air have different depths.
    if kind=='彼方の塔':
        fall.inputs[1].default_value=31.;fall.inputs[2].default_value=289.
        fall.inputs[4].default_value=.52
    if kind=='街の奥':
        fall.inputs[1].default_value=-12.;fall.inputs[2].default_value=163.
        fall.inputs[4].default_value=.724
    l(cam.outputs[2],fall.inputs[0])
    fog=node('Emission',130,-75);fog.inputs[0].default_value=(.614,.527,.744,1)
    if kind=='彼方の塔':fog.inputs[0].default_value=(.968,.593,.62,1)
    if kind=='街の奥':fog.inputs[0].default_value=(.63,.506,.685,1)
    comb=node('MixShader',560,145)
    l(fall.outputs[0],comb.inputs[0]);l(add.outputs[0],comb.inputs[1]);l(fog.outputs[0],comb.inputs[2]);l(comb.outputs[0],output.inputs[0])
    return m
class Batch:
    def __init__(self,name):
        self.name=name;self.v=[];self.f=[];self.c=array('f');self.mat={};self.ids=array('i');self.uv={}
    def add(self,v,f,color,uv=None):
        start=len(self.v)
        self.v.extend(v)
        if uv is not None:
            k=color
            self.uv[len(self.f)]=uv
        else:
            power=0
            if isinstance(color,tuple):color,power=color
            k=(None,power)
            self.c.extend(linear(color)*len(v))
        i=self.mat.setdefault(k,len(self.mat))
        self.ids.extend([i]*len(f))
        self.f.extend(tuple(start+j for j in face) for face in f)
    def build(self):
        if not self.v:return
        mesh=bpy.data.meshes.new(self.name)
        mesh.from_pydata(self.v,[],self.f)
        ob=bpy.data.objects.new(self.name,mesh);coll.objects.link(ob)
        kind=''
        if not self.uv:
            if self.name.startswith(('02 石目','03 点字')):kind='瓷砖'
            if self.name.startswith(('06 • 候车','06 • 三毛','06 • 双孔','安全柵','列车','04 夕凪坂','10 夏の音盤市')):kind='漆面'
            if self.name.startswith(('樹冠','樹梢','夏樹','薫風','窓辺')):kind='绿叶'
            if self.name.startswith(('欅 | ',)):kind='樹幹'
            if self.name.startswith(('遠景 | 岬',)):kind='彼方の塔'
            if self.name.startswith(('奥行 | ',)):kind='街の奥'
            if self.name.startswith(('風鈴・ガラス',)):kind='风铃'
        for key in self.mat:mesh.materials.append(material((*key,kind if key[1]==0 else '')))
        mesh.polygons.foreach_set('material_index',self.ids)
        if self.uv:
            uv=mesh.uv_layers.new(name='UVMap')
            for idx,coords in self.uv.items():
                for pos,pair in zip(mesh.polygons[idx].loop_indices,coords):uv.data[pos].uv=pair
        else:
            col=mesh.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT')
            col.data.foreach_set('color',self.c)
        if self.name.startswith(('天幕','風鈴・ガラス','光塵')):
            ob.visible_diffuse=ob.visible_shadow=ob.visible_glossy=False
        mesh.update()
        if self.name.startswith(("欅 | ","樹冠 • ","樹梢 • ")):
            mesh.polygons.foreach_set("use_smooth",array("b",[1])*len(mesh.polygons))
        polish(mesh,self.name)
        return ob
def collection(name):
    global coll
    coll=bpy.data.collections.new(name);s.collection.children.link(coll)
buf=None; cards=None; parts={}
def group(name):
    global buf,cards
    flush()
    buf=Batch(name);cards=Batch(name+' ｜印刷')
def flush():
    global buf,cards
    if buf:
        parts[buf.name]=[a for a in (buf.build(),cards.build()) if a]
        buf=cards=None
INDEX=list(itertools.product((-1,1),repeat=3))
CUBE=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
CHAMFER=[]
for f in CUBE:
    axis=next(k for k in range(3) if INDEX[f[0]][k]==INDEX[f[1]][k]==INDEX[f[2]][k])
    CHAMFER.append(tuple(j*3+axis for j in f))
for i,sgn in enumerate(INDEX):
    CHAMFER.append(tuple(i*3+a for a in ((0,1,2) if math.prod(sgn)>0 else (2,1,0))))
    for axis in range(3):
        if sgn[axis]<0:
            j=i+(4>>axis);a=(axis+1)%3;b=(axis+2)%3
            q=(i*3+a,i*3+b,j*3+b,j*3+a)
            CHAMFER.append(q if sgn[a]*sgn[b]>0 else q[::-1])
def box(center,size,color,bevel=0,rot=(0,0,0)):
    x,y,z=center;h=tuple(abs(i)*.5 for i in size)
    b=min(bevel,min(h)*.82)
    if b>0:
        v=[tuple(sgn[i]*(h[i]-(0 if i==a else b)) for i in range(3)) for sgn in INDEX for a in range(3)]
        f=CHAMFER
    else:v=[(a*h[0],b*h[1],c*h[2]) for a,b,c in INDEX];f=CUBE
    if any(rot):
        mat=Euler(rot).to_matrix();v=[mat@Vector(p) for p in v]
    buf.add([(x+a,y+b,z+c) for a,b,c in v],f,color)
def poly(points,color):buf.add(list(points),[tuple(range(len(points)))],color)
def vertex_count():return len(buf.v)
def painted(vertices,faces,tints,power=0):
    # Shared vertices carry hand-graded colours down a blade or along a stem.
    offset=len(buf.v)
    buf.v.extend(vertices)
    col=buf.c
    for tint in tints:col.extend(linear(tint))
    idx=buf.mat.setdefault((None,power),len(buf.mat))
    buf.ids.extend([idx]*len(faces))
    buf.f.extend(tuple(offset+j for j in face) for face in faces)
@lru_cache(None)
def circle(n): return [(cos(2*pi*i/n),sin(2*pi*i/n)) for i in range(n)]
@lru_cache(None)
def tubef(n):
    return [tuple(reversed(range(n))),tuple(range(n,2*n))]+[(a,(a+1)%n,(a+1)%n+n,a+n) for a in range(n)]
def rod(p1,p2,radius,color,n=8):
    p=Vector(p1);q=Vector(p2);d=q-p
    if d.length<1e-7:return
    d.normalize();u=d.orthogonal().normalized()*radius;v=d.cross(u)
    w=[u*c+v*b for c,b in circle(n)]
    buf.add([tuple(pt+r) for pt in (p,q) for r in w],tubef(n),color)
def cyl(center,radius,depth,color,axis='Z',n=16):
    a=Vector(center);b=Vector((0,0,0));b['XYZ'.index(axis)]=depth/2
    rod(a-b,a+b,radius,color,n)
@lru_cache(None)
def sphere(n):
    k=max(3,n//2)
    v=[(x*sin(pi*j/k),y*sin(pi*j/k),-cos(pi*j/k)) for j in range(1,k) for x,y in circle(n)]
    v+=[(0,0,-1),(0,0,1)]
    f=[(j*n+a,j*n+(a+1)%n,j*n+(a+1)%n+n,j*n+a+n) for a in range(n) for j in range(k-2)]
    f+=[(len(v)-2,(a+1)%n,a) for a in range(n)]+[(len(v)-1,(k-2)*n+a,(k-2)*n+(a+1)%n) for a in range(n)]
    return v,f
def ball(center,radii,color,n=12):
    x,y,z=center
    a,b,c=radii if hasattr(radii,'__iter__') else (radii,)*3
    v,f=sphere(n)
    buf.add([(x+i*a,y+j*b,z+k*c) for i,j,k in v],f,color)
def uvquad(points,path,uv=((0,0),(1,0),(1,1),(0,1)),glow=0):
    cards.add(points,[(0,1,2,3)],(str(path),glow),uv)
def decal(center,width,height,face,path,glow=0):
    axes={'+X':(0,1,0),'-X':(0,-1,0),'+Y':(-1,0,0),'-Y':(1,0,0),'+Z':(1,0,0),'-Z':(-1,0,0)}
    right=Vector(axes[face])*width*.5;up=Vector((0,1,0) if face.endswith('Z') else (0,0,1))*height*.5
    p=Vector(center)
    uvquad([p-right-up,p+right-up,p+right+up,p-right+up],path,glow=glow)
def run(name,col):
    p=ROOT/(name+'.py')
    if not p.exists():return
    print('Build',name,flush=True); collection(col)
    exec(compile(p.read_text(encoding='utf-8-sig'),str(p),'exec'),globals().copy())
    flush()
run('station','01  夕凪坂 ｜ 站台与雨棚')
run('rail','02  开往东滨 ｜ 月台门与列车')
run('kiosk','03  三花汽水 ｜ 贩卖机与候车区')
run('shops','04  潮音唱片 ｜ 商店街')
run('city','05  残照 ｜ 街树与云海')
run('horizon','05B  彼方 ｜ 塔后山脊与车站尽头')
run('trees','06A  欅並木 ｜ 街道绿荫')
run('details','06B  微風 ｜ 夏日风物')
run('motion','06C  空気 ｜ 飞燕与落花')
run('shot','07  取景 ｜ 动画与照明')
print('Ready',len(bpy.data.objects),flush=True)
if 'save' in args or 'pilot' in args:
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                v=a.spaces.active
                v.overlay.show_overlays=False
                v.clip_end=750
                v.clip_start=.034
                v.camera=s.camera
                v.region_3d.view_perspective='CAMERA'
                v.region_3d.view_camera_zoom=9.
                v.shading.type='SOLID'
                v.shading.color_type='VERTEX'
                v.shading.light='FLAT'
                v.shading.show_cavity=True
                v.shading.cavity_type='WORLD'
    s.cycles.samples=96
    s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_min_samples=12
    s.cycles.adaptive_threshold=.012
    s.cycles.use_animated_seed=False
    s.render.resolution_x,s.render.resolution_y=3840,2160
    s.render.image_settings.file_format='OPEN_EXR'
    s.render.image_settings.color_depth='16'
    s.render.image_settings.exr_codec='ZIP'
    s.frame_set(1)
    s.render.filepath='//渲染帧/手动输出/YNG_'
    bpy.ops.file.pack_all()
    bpy.context.preferences.filepaths.save_version=0
    if 'pilot' in args:
        (BASE/'.tests').mkdir(exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(BASE/'.tests'/'pilot.blend'),compress=True)
    else:
        package=ROOT/'package.py'
        exec(compile(package.read_text(encoding='utf-8-sig'),str(package),'exec'),{'__file__':str(package),'__name__':'__main__'})
if 'test' in args:
    s.render.resolution_percentage=int(os.getenv('PCT','55'))
    s.cycles.samples=int(os.getenv('SPP','5'))
    for f in args[args.index('test')+1:]:
        s.frame_set(int(f));s.render.filepath=str(BASE/'.tests'/('f'+f+'.png'))
        bpy.ops.render.render(write_still=True)
