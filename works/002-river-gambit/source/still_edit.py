"""A separate, editable VSE timeline. Never overwrite the 3D master."""
import bpy,json,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'renders/edit'
plan=json.loads((out/'timeline.json').read_text('utf8'))
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
r=s.render
r.resolution_x,r.resolution_y,r.resolution_percentage=1920,1080,100
r.fps=30
r.use_sequencer=True
r.use_stamp=False
r.use_file_extension=True
s.frame_start=1
s.frame_end=sum(x[1] for x in plan['times'])
s.view_settings.view_transform='Standard'
seq=s.sequence_editor_create().strips
def pic(path,c,a,n):
    strip=seq.new_image(path.stem,str(path),c,a)
    strip.frame_final_duration=n
    strip.blend_type='ALPHA_OVER'
    return strip
def animate(obj,key,frame,v):
    setattr(obj,key,v)
    obj.keyframe_insert(data_path=key,frame=frame)
for i,(a,n,path,moves) in enumerate(plan['times']):
    # Use staggered lanes so the next image can dissolve over the previous one.
    ch=i*2+1+(i>5)
    cross=10 if i in (4,7,10,13,15,18,21,26,27) else 5
    q=pic(root/path,ch,a,n+10)
    t=pic(out/f'title{i:02}.png',ch+1+(i==5),a,n)
    if i==5:
        claw=pic(root/'film/stills/claws.jpg',ch+1,a+69,n-69+10)
        size=claw.elements[0].orig_width
        for f,z,v in ((a+69,1.03,-.12),(a+n+9,1.15,.18)):
            for k in ('scale_x','scale_y'):animate(claw.transform,k,f,z*1920/size)
            animate(claw.transform,'offset_y',f,v*1000)
        animate(claw,'blend_alpha',a+69,0)
        animate(claw,'blend_alpha',a+79,1)
    q.transform.filter='BILINEAR'
    for f,(scale,x,y) in zip((a,a+n+9),moves):
        for k,v in [('scale_x',scale),('scale_y',scale),('offset_x',x),('offset_y',y)]:animate(q.transform,k,f,v)
    if i:
        animate(q,'blend_alpha',a,0)
        animate(q,'blend_alpha',a+cross,1)
    animate(t,'blend_alpha',a,0)
    animate(t,'blend_alpha',a+cross+3,1)
    animate(t,'blend_alpha',a+n-5,1)
    if i!=27:animate(t,'blend_alpha',a+n,0)
    s.timeline_markers.new(f'{i+1:02} · '+json.loads((root/'source/narration.json').read_text('utf8'))[i][0],frame=a)
for i,(a,b,msg) in enumerate(plan['captions']):
    o=pic(out/f'sub{i:02}.png',60,a,b-a)
    o.name=msg
    o.transform.offset_y=-449
sound=seq.new_sound('微软云希 · 解说',str(out/'yunxi.wav'),61,1)
sound.volume=1.0
s.frame_set(1)
r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4'
r.ffmpeg.codec='H264'
r.ffmpeg.constant_rate_factor='HIGH'
r.ffmpeg.ffmpeg_preset='GOOD'
r.ffmpeg.audio_codec='AAC'
r.ffmpeg.audio_bitrate=192
r.ffmpeg.audio_mixrate=48000
r.ffmpeg.use_autosplit=False
r.filepath='//showcase.pending.mp4'
r.use_file_extension=True
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.type='SEQUENCE_EDITOR'
        area.spaces.active.view_type='SEQUENCER_PREVIEW'
bpy.ops.wm.save_as_mainfile(filepath=str(root/'edit.blend'),compress=True,relative_remap=True)
if '--proof' in sys.argv:
    r.image_settings.file_format='PNG'
    r.resolution_percentage=38
    for i,(a,n,*_) in enumerate(plan['times']):
        s.frame_set(a+n//2)
        r.filepath=str(out/f'proof{i:02}.png')
        bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
    (root/'renders/film.json').write_text(json.dumps(dict(width=1920,height=1080,frames=s.frame_end,fps=30)))

