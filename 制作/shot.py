"""35s • One walk, through the listener's eyes. Time values are seconds from frame one."""
def object3(name,data=None):
    ob=bpy.data.objects.new(name,data);coll.objects.link(ob)
    return ob
def light(name,typ,loc,energy,col,aim=(0,0,0),width=1,angle=2.35):
    data=bpy.data.lights.new(name,typ)
    data.energy=energy;data.color=col
    ob=object3(name,data);ob.location=loc
    ob.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if typ=='SUN':data.angle=radians(angle)
    elif typ=='AREA':data.shape='DISK';data.size=width
    elif typ=='POINT':data.shadow_soft_size=width
    return ob
def key(ob,name,frame,vals):
    setattr(ob,name,vals);ob.keyframe_insert(data_path=name,frame=frame)
def origin(name,point):
    obs=parts.get(name,[])
    for ob in obs:ob.data.transform(Matrix.Translation(-Vector(point)));ob.location=point
    return obs
# Film lighting
phi=.557;alt=.267
sun=light('落日  |  17:26','SUN',(sin(phi)*71,cos(phi)*71,alt*71),8.44,(1.,.536,.224),angle=.76)
fill=light('海面反射 | Blue hour','SUN',(-7,-12,14),.693,(.616,.73,1.),angle=22)
light('栈台 | 北窗','AREA',(4.45,8.5,6.),268,(1,.845,.789),(-2,8,1),8.6)
light('三毛 | 软箱','AREA',(-.15,5.41,2.8),16,(1.,.911,.86),(-2.,6.2,1.4),1.83)
light('橙色候车席 | 反光板','AREA',(-.85,12.,2.92),18,(1.,.82,.64),(-2.,12.45,.55),2.5)
# Independent motion channels
rig=object3('旅人  •  行走路径')
head=object3('視線  •  转头与俯仰');head.parent=rig
step=object3('呼吸  •  重心与步幅');step.parent=head
cam=object3('35 秒  •  夕凪坂',bpy.data.cameras.new('20 mm  |  Walk'))
cam.parent=step
cam.rotation_euler=(pi/2,0,0)
s.camera=cam
cam.data.sensor_width=36.;cam.data.sensor_fit='HORIZONTAL';cam.data.lens=20.
cam.data.clip_start=.036;cam.data.clip_end=750
cam.data.dof.use_dof=True
cam.data.dof.aperture_blades=8
cam.data.dof.aperture_fstop=3.3
cam.data.dof.aperture_ratio=1.0
# Cubic Hermite; zero velocity at changes of direction; no overshoot.
def path(keys):
    t=[a[0] for a in keys]
    y=[a[1] for a in keys]
    ds=[(y[i+1]-y[i])/(t[i+1]-t[i]) for i in range(len(t)-1)]
    m=[0]+[2*a*b/(a+b) if a*b>0 else 0 for a,b in zip(ds,ds[1:])]+[0]
    def sample(v):
        if v<=t[0]:return y[0]
        for i in range(len(ds)):
            if v<t[i+1]:
                dt=t[i+1]-t[i]
                w=(v-t[i])/dt
                return y[i]*(1-3*w*w+2*w**3)+y[i+1]*(3*w*w-2*w**3)+dt*w*(1-w)*((1-w)*m[i]-w*m[i+1])
        return y[-1]
    return sample
X=path([(-1,-.133),(0,-.054),(2,.107),(5.37,.226),(8.15,.257),(10.3,.087),(12.75,-.043),(14,.006),(16.42,.177),(19.15,.32),(20.97,.39),(23.59,.114),(25.43,.144),(28.3,.36),(31,.449),(35,.598)])
Y=path([(-2,-3.366),(0,-1.821),(1.96,-.281),(3.25,.403),(4.85,1.013),(6.34,1.58),(7.84,2.532),(9.44,3.584),(11.12,4.986),(12.71,5.861),(13.704,6.403),(15.43,8.152),(16.72,9.507),(18.05,10.921),(20.48,12.53),(21.97,13.452),(23.27,14.185),(25,14.868),(27.45,15.825),(29.92,16.648),(32.4,17.013),(35,17.653),(36,17.946)])
Z=path([(0,1.627),(2.84,1.623),(5.13,1.611),(7.49,1.638),(10.86,1.603),(13.3,1.664),(15.94,1.588),(16.77,1.571),(19.11,1.622),(21.53,1.649),(24.67,1.6),(27.1,1.614),(30.32,1.651),(35,1.642)])
yaw=path([(-1,4.9),(0,3.33),(1.69,-1.243),(2.37,-8.22),(4.56,-72.19),(5.09,-74.63),(5.8,-68.63),(7.95,-12.15),(8.65,-9.47),(9.84,-14.01),(11.06,-36.76),(12.71,-67.97),(13.26,-70.86),(14.24,-60.6),(15.77,-27.74),(16.54,-25.55),(17.25,-21.94),(18.81,5.27),(20.56,28.68),(21.25,26.18),(23.73,-4.725),(24.42,-3.91),(25.14,2.693),(27.27,32.92),(28.89,43.53),(30.53,46.71),(31.22,46.14),(33.37,39.32),(35,32.79),(36,31.04)])
pitch=path([(0,-2.32),(1.98,-1.02),(3.58,-3.1),(4.93,-2.417),(7.47,5.71),(8.45,3.29),(9.76,-2.19),(10.79,4.32),(12.1,8.068),(12.77,5.981),(14.4,-6.65),(15.7,-6.39),(16.67,-10.51),(17.42,-8.53),(19.87,-1.01),(20.81,.19),(22.42,1.21),(23.77,2.21),(24.86,1.41),(26.02,1.89),(28.2,4.21),(30.74,4.475),(32.83,4.32),(35,3.172)])
focus=path([(0,5.93),(2.21,4.993),(4.91,7.9),(7.8,3.61),(9.,4.44),(10.9,2.41),(12.3,1.977),(13.55,1.586),(14.42,1.638),(16.6,3.812),(17.78,4.317),(20.89,16.48),(23.99,5.868),(25,6.219),(27.41,14.7),(30.54,18.578),(35,20.08)])
lens=path([(0,19.86),(2.5,20.1),(5.36,21.12),(7.72,20.53),(10.51,20.073),(12.58,20.816),(14.77,19.593),(16.54,19.372),(20.55,18.969),(23.71,19.79),(26.51,19.38),(30.55,19.78),(35,18.86)])
for f in range(0,1053,2):
    sec=(f-1)/30
    y=Y(sec)
    speed=min(1,(Y(sec+.02)-Y(sec-.02))/.044)
    amp=speed**1.3
    a=pi*y/.651
    key(rig,'location',f,(X(sec),y,Z(sec)))
    key(head,'rotation_euler',f,(radians(pitch(sec)),0,-radians(yaw(sec))))
    key(step,'location',f,(amp*.014*sin(a+.2),amp*.002*sin(2*a),amp*.009*sin(2*a-.28)+.0031*sin(sec*1.69)))
    key(step,'rotation_euler',f,(radians(amp*.106*sin(2*a-1.24)+.036*sin(2.12*sec)),radians(amp*.248*cos(a)+.105*sin(1.21*sec)),radians(amp*.081*cos(a)+.039*sin(.79*sec))))
    key(cam.data,'lens',f,lens(sec))
    key(cam.data.dof,'focus_distance',f,focus(sec))
for name,sec in [('序 • 站台',0),('东滨列车',4.92),('站名牌',8.35),('三花汽水',12.75),('经过候车席',16.69),('望向街口',20.58),('17:26',25),('潮音唱片',30.31)]:
    s.timeline_markers.new(name,frame=1+round(sec*30))
# A departing rapid service. Only shared carriage mesh buffers are instanced.
train=object3('東浜ゆき ｜ 发车曲线')
for ob in parts.get('東浜号 | 尾灯、后窗',[]):
    ob.parent=train;ob.location.y=2.4-2*19.2
for ob in parts.get('列车',[]):
    ob.parent=train;ob.location.y=2.4
    for j in [-2,-1,1,2,3,4,5]:
        dup=ob.copy()
        dup.location.y=2.4+j*19.2
        dup.name='快速 | Car %02d'%(j+3)+(' 印刷' if '印刷' in ob.name else '')
        ob.users_collection[0].objects.link(dup)
for f in range(0,1052,10):
    sec=max(0,(f-1)/30-1.056)
    y=.5*.704*min(13,sec)**2+max(0,sec-13)*.704*13
    key(train,'location',f,(0,y,0))
for j in [0,1]:
    for title,offset,cycle in [('秒針',.191,60),('分針',.171,3600),('時針',.151,43200)]:
        for clock in origin(title+' %d'%j,(-2.065,[19.08,41.59][j]-offset,3.088)):
            start=(17*3600+25*60+35)%cycle
            for f in range(0,1061,10):key(clock,'rotation_euler',f,(0,math.tau*(start+(f-1)/30)/cycle,0))
# A short response to the same summer gust in the glass and the paper tail.
F=Vector((1.969,21.127,2.563))
bell=object3('風鈴  |  主摆');bell.location=F+Vector((0,0,.231))
clap=object3('風鈴  |  次摆');clap.parent=bell;clap.location.z=-.103
slip=object3('風鈴  |  风向');slip.parent=clap;slip.location.z=-.362
for name,parent,piv in [('風鈴・ガラス | 薄荷',bell,.231),('風鈴・磁器 | 青磁',bell,.231),('風鈴・舌 | 铜铃',clap,.128),('風鈴・短冊 | 夕涼み',slip,-.234)]:
    for obj in parts.get(name,[]):
        obj.data.transform(Matrix.Translation(-F-Vector((0,0,piv))));obj.parent=parent
        if parent==slip:
            obj.shape_key_add(name='静止')
            paper=obj.shape_key_add(name='微風')
            for v in paper.data:
                h=(-v.co.z)/.697
                v.co.y+=.059*sin(h*6.11)*h
                v.co.x-=.153*h*h
                v.co.z+=.014*h*h
for f in range(-3,1058,3):
    t=(f-1)/30
    gust=(1+.371*sin(3.36*t)+1.71*exp(-((t-30.97)/.63)**2)+1.05*exp(-((t-33.24)/.39)**2))
    key(bell,'rotation_euler',f,(.027*sin(t*5.8)*gust,.019*cos(t*5.58)*gust,.021*sin(t*3)))
    key(clap,'rotation_euler',f,(.097*cos(t*7.717)*gust,.11*sin(t*6.127)*gust,.036*cos(4.64*t)))
    key(slip,'rotation_euler',f,(.043*sin(t*4.364)*gust,.097*cos(t*6.376)*gust,.257*sin(t*2.321)+.097*cos(3.71*t)))
    if 'paper' in globals():key(paper,'value',f,.5+.418*sin(t*7.08))
for obj in origin('潮音 | 唱盘反光',(19.24,24.71,7.193)):
    obj.rotation_mode='AXIS_ANGLE'
    for f in range(0,1056,6):
        key(obj,'rotation_axis_angle',f,(-(f-914)*math.tau/373,-cos(radians(29)),-sin(radians(29)),0))
# Slow advection of cloud banks, sun independent of the panorama
for obj in parts.get('天幕 | 八月の入道雲',[]):
    for f in range(0,1080,30):key(obj,'rotation_euler',f,(0,0,.0000191*(f-400)))
# Post: direct image plus highlights, compact node layout
s.render.use_compositing=True
tree=bpy.data.node_groups.new('夕凪線・光晕  |  Summer halation','CompositorNodeTree')
s.compositor_effects.new('17:26 | Film').node_group=tree
def fx(typ,x,y):
    n=tree.nodes.new(typ)
    n.location=x,y
    return n
input=fx('CompositorNodeRLayers',-560,160)
tree.interface.new_socket(name='Image', in_out='OUTPUT',socket_type='NodeSocketColor')
out=fx('NodeGroupOutput',650,160)
gl=fx('CompositorNodeGlare',-263,160)
gl.inputs['Type'].default_value='Fog Glow'
gl.inputs['Quality'].default_value='High'
gl.inputs['Threshold'].default_value=.763
gl.inputs['Size'].default_value=.625
gl.inputs['Strength'].default_value=.471
tree.links.new(input.outputs['Image'],gl.inputs['Image']);tree.links.new(gl.outputs['Image'],out.inputs[0])
s.frame_set(1)

# Optical veiling glare tied to the sun's projected position, not to the frame.
# All coordinates are normalized, including non-square aspect correction.
link=tree.links.new
out.location=(1580,260)
coord=fx('CompositorNodeImageCoordinates',-1036,-198)
link(input.outputs['Image'],coord.inputs[0])
def mathnode(op,a,b,x,y):
    n=fx('ShaderNodeMath',x,y);n.operation=op
    if isinstance(a,(float,int)):n.inputs[0].default_value=a
    else:link(a,n.inputs[0])
    if isinstance(b,(float,int)):n.inputs[1].default_value=b
    elif b is not None:link(b,n.inputs[1])
    return n.outputs[0]
def radius(c,x,y):
    uv=fx('ShaderNodeVectorMath',x,y)
    uv.operation='SUBTRACT';link(coord.outputs['Normalized'],uv.inputs[0])
    uv.inputs[1].default_value=(*c,0.)
    ar=fx('ShaderNodeVectorMath',x+185,y);ar.operation='MULTIPLY'
    ar.inputs[1].default_value=(1,.5625,0);link(uv.outputs[0],ar.inputs[0])
    dst=fx('ShaderNodeVectorMath',x+372,y);dst.operation='DOT_PRODUCT'
    link(ar.outputs[0],dst.inputs[0]);link(ar.outputs[0],dst.inputs[1])
    return uv.inputs[1],dst.outputs[1]
def scatter(src,power,x,y):
    slope=mathnode('MULTIPLY',src,-power,x,y)
    return mathnode('EXPONENT',slope,None,x+191,y)
def overlay(src,amount,col,mode,x,y):
    n=fx('ShaderNodeMix',x,y)
    n.data_type='RGBA';n.blend_type=mode
    link(src,n.inputs[6]);n.inputs[7].default_value=(*col,1.)
    link(amount,n.inputs[0]);return n.outputs[2]
pos,dist=radius((.51,.67),-803,-203)
halo=scatter(dist,32.7,-132,-227)
core=scatter(dist,201.,-132,-493)
offset,r2=radius((.5,.5),-803,-887)
fade=mathnode('MULTIPLY',r2,.434,-124,-846)
base=overlay(gl.outputs['Image'],halo,(.066,.022,.018),'ADD',619,231)
base=overlay(base,core,(.159,.069,.014),'ADD',872,232)
result=overlay(base,fade,(.221,.28,.446),'MULTIPLY',1140,226)
link(result,out.inputs[0])
for f in range(-2,1056,3):
    t=(f-1)/30;az=radians(yaw(t));pit=radians(pitch(t))
    dx=sin(.51)*418-X(t);dy=cos(.51)*418+8-Y(t);dz=418*.2+1.61-Z(t)
    front=dx*sin(az)+dy*cos(az);side=dx*cos(az)-dy*sin(az)
    scale=lens(t)/36/max(53,front*cos(pit)+dz*sin(pit))
    u=.5+side*scale;v=.5+(dz*cos(pit)-front*sin(pit))*scale*16/9
    key(pos,'default_value',f,(max(-1,min(u,1.94)),v,0.))
s.frame_set(1)
