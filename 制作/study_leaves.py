"""Lock a copy of the camera at frame 909, and show the wind through a native 1280 x 720 region.
Usage (in a background Blender instance with the packed movie scene already open):
    --python 制作/study_leaves.py -- 909
    --python 制作/study_leaves.py -- 871 990
Nothing is saved back to the .blend file.
"""
import bpy,sys,os
from pathlib import Path
scene=bpy.context.scene
source=Path(__file__).resolve().parent
scene.frame_set(909)
still=scene.camera
mat=still.matrix_world.copy()
data=still.data.copy()
data.animation_data_clear()
view=bpy.data.objects.new('第 909 帧 · 榉树观察',data)
scene.collection.objects.link(view)
view.matrix_world=mat
scene.camera=view
# A 1:1 excerpt of a native UHD frame. Pixel coordinates count from the top left.
x,y=1270,947
w,h=1280,720
data.sensor_width=still.data.sensor_width*w/3840
data.shift_x=(x+w/2-1920)/w
data.shift_y=(1080-y-h/2)/w
tree=scene.compositor_effects[0].node_group
tree.animation_data_clear()
# Evaluation at frame 909 fixes the centre of the optical bloom and vignette.
# Transform both circles into the calibrated coordinates of the small sensor.
for n in tree.nodes:
    if n.bl_idname!='ShaderNodeVectorMath':continue
    if n.operation=='SUBTRACT':
        u,v,_=n.inputs[1].default_value
        n.inputs[1].default_value=((u*3840-x)/w,(v*2160-2160+y+h)/h,0.)
    if n.operation=='MULTIPLY':
        n.inputs[1].default_value=(w/3840,h/3840,0.)
a=sys.argv[sys.argv.index('--')+1:]
lo,hi=int(a[0]),int(a[-1])
assert 1<=lo<=hi<=1050
os.environ['SAMPLES']=os.getenv('SAMPLES','24')
os.environ['OUTPUT']=os.getenv('OUTPUT','wind')
os.environ['RES']=str(w)
sys.argv=sys.argv[:sys.argv.index('--')]+['--','proof','range',str(lo),str(hi),'1']
script=source/'render.py'
exec(compile(script.read_text(encoding='utf-8-sig'),str(script),'exec'),{'__file__':str(script),'__name__':'__main__'})
