"""Run in Blender with the open film. Exports native evaluated camera data for all output frames."""
import bpy,math,csv,json,sys
from mathutils import Vector
from pathlib import Path
here=Path(__file__).resolve().parent
if "proof" in sys.argv:here=here.parent/"试映"
s=bpy.context.scene
cam=s.camera
initial=s.frame_current
rows=[]
fps=s.render.fps/s.render.fps_base
travel=0.
previous=None
for frame in range(s.frame_start,s.frame_end+1):
    s.frame_set(frame)
    m=cam.matrix_world
    p=m.translation.copy()
    d=(m.to_3x3()@Vector((0,0,-1))).normalized()
    yaw=math.degrees(math.atan2(d.x,d.y))
    pitch=math.degrees(math.asin(d.z))
    if previous is not None:travel+=(p-previous).length
    previous=p
    values=[p.x,p.y,p.z,yaw,pitch,cam.data.lens,cam.data.dof.focus_distance,travel]
    rows.append([round(x,5) for x in values])
s.frame_set(initial)
for i,row in enumerate(rows):
    a,b=max(0,i-1),min(len(rows)-1,i+1)
    row.append(round((rows[b][7]-rows[a][7])*fps/(b-a),5))
with (here/'逐帧机位.csv').open('w',encoding='utf-8-sig',newline='') as dest:
    w=csv.writer(dest)
    w.writerow(['帧号','时间(秒)','X(米)','Y(米)','高度(米)','朝向(度,向右为正)','俯仰(度,向上为正)','焦距(毫米)','对焦距离(米)','累计路程(米)','机位移速(米每秒)'])
    for i,row in enumerate(rows):w.writerow([i+s.frame_start,round(i/fps,6),*row])
data={'fps':fps,'frames':rows,'markers':sorted([[m.frame,m.name] for m in s.timeline_markers])}
(here/'camera.js').write_text('// Blender evaluated world coordinates • x, y, z, yaw, pitch, focal length, focus, distance, speed\nconst YUNAGI='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
print('Camera',len(rows),rows[501],rows[-1],flush=True)
