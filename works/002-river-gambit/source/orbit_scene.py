"""Run on scene.blend to write a separate, editable camera study, never the master."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbit_path import *
s=bpy.context.scene
assert Path(bpy.data.filepath).name=='scene.blend'
actors={o['开局位置']:o for o in bpy.context.visible_objects if o.type=='EMPTY' and o.get('开局位置')}
assert set(actors)==set(opening)
cam=bpy.data.objects.new('60 · 绕枰 · 实拍轨迹',bpy.data.cameras.new('浮雕镜头'))
s.camera.users_collection[0].objects.link(cam)
s.camera=cam
cam.rotation_mode='QUATERNION'
cam.data.sensor_fit='HORIZONTAL'
cam.data.sensor_width=36
cam.data.clip_start=.025
cam.data.clip_end=150
cam.data.shift_y=-.062*9/32
cam.data.dof.use_dof=True
cam.data.dof.aperture_fstop=8
cam.data.dof.aperture_blades=9
s.frame_start=1
s.frame_end=END
s.render.fps=30
s.render.fps_base=1
s.render.resolution_x=1920
s.render.resolution_y=1080
s.render.filepath='//renders/camera-'
s.render.image_settings.file_format='PNG'
s.render.use_sequencer=False
s.render.use_motion_blur=False
s.sync_mode='FRAME_DROP'
s.timeline_markers.clear()
for i,(start,tag,_) in enumerate(shots):
    label=next((a+' '+b for f,a,b in chapters if start==f),None)
    if not label:label={1:'开局',131:'朱阵',212:'回纹',340:'江上归舟',3044:'五兵列阵',3173:'墨阵',3315:'收枰'}.get(start,'浮雕 · '+tag)
    s.timeline_markers.new(f'{i+1:02} {label}',frame=start)
    active=placements(tag)
    for code,p in actors.items():
        x,y,sign=active.get(code,opening[code])
        p.location=(x,y,0 if code in active else -10)
        p.rotation_euler.z=0 if sign==1 else math.pi
        p.keyframe_insert('location',frame=start)
        p.keyframe_insert('rotation_euler',frame=start)
for obj in actors.values():
    for fc in obj.animation_data.action.fcurves:
        for key in fc.keyframe_points:key.interpolation='CONSTANT'
prev=None
for f in range(1,END+1):
    tag,pos,tgt,w,d,dx=path(f)
    cam.location=pos
    q=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y')
    if prev and q.dot(prev)<0:q.negate()
    cam.rotation_quaternion=q
    prev=q
    cam.data.shift_x=-dx
    cam.data.lens=36*d/w
    cam.data.dof.focus_distance=d
    for key in ['location','rotation_quaternion']:cam.keyframe_insert(key,frame=f)
    for key in ['shift_x','lens','dof.focus_distance']:cam.data.keyframe_insert(key,frame=f)
for obj in [cam,cam.data]:
    for fc in obj.animation_data.action.fcurves:
        for key in fc.keyframe_points:key.interpolation='LINEAR'
s['镜头说明']='01 至 3519 帧，空格预演。转场以时间标记为准。正式成片以同轨迹的 GLB 光栅渲染合成字幕和云希旁白。'
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=='VIEW_3D':
            v=a.spaces.active
            v.camera=cam
            v.overlay.show_overlays=False
            v.region_3d.view_perspective='CAMERA'
            v.region_3d.view_camera_zoom=10
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'orbit.blend'),compress=True)
print('checked',len(shots),'shots and',END,'poses')

