"""Author the same cuts in Blender, preserving individual shot markers."""
from route import shots
from mathutils import Vector
from math import tan,radians
def author(sc,cam):
    fps=sc.render.fps
    start=1
    cam.data.sensor_fit='HORIZONTAL'
    cam.rotation_mode='QUATERNION'
    for i,(name,seconds,fov,a,b,c,d,plan) in enumerate(shots):
        count=fps*seconds
        sc.timeline_markers.new(f'{i+1:02}   {name}',frame=start)
        cam.data.lens=cam.data.sensor_width*9/(32*tan(radians(fov*.5)))
        for k in [0,count-1]:cam.data.keyframe_insert(data_path='lens',frame=start+k)
        for ob in sc.objects:
            if ob.name.startswith('ROOF'):
                for key in ['hide_render','hide_viewport']:
                    setattr(ob,key,bool(plan))
                    ob.keyframe_insert(data_path=key,frame=start)
        for k in list(range(0,count-1,6))+[count-1]:
            t=k/(count-1);u=t*.62+.38*t*t*(3-2*t)
            cam.location=Vector(a).lerp(Vector(c),u)
            cam.rotation_quaternion=(Vector(b).lerp(Vector(d),u)-cam.location).to_track_quat('-Z','Y')
            for key in ['location','rotation_quaternion']:cam.keyframe_insert(data_path=key,frame=start+k)
        start+=count
    for obj in [cam,cam.data]:
        for curve in obj.animation_data.action.fcurves:
            for point in curve.keyframe_points:point.interpolation='LINEAR'
    sc.frame_end=start-1
    sc.frame_set(1)
