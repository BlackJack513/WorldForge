"""Render the saved camera to a staging MP4 without saving over the scene."""
import bpy
from pathlib import Path
from tempfile import TemporaryDirectory
import json

scene = bpy.context.scene
work = Path(bpy.data.filepath).parent
if not scene.camera:
    raise RuntimeError("Set an active camera.")
r = scene.render
r.image_settings.file_format = 'FFMPEG'
r.ffmpeg.format = 'MPEG4'
r.ffmpeg.codec = 'H264'
r.ffmpeg.audio_codec = 'NONE'
r.ffmpeg.constant_rate_factor = 'HIGH'
r.ffmpeg.ffmpeg_preset = 'GOOD'
r.ffmpeg.use_autosplit = False
r.use_file_extension = True
r.use_border = False
r.use_stamp = False
r.use_sequencer = False
r.resolution_percentage = 100
scene.frame_step = 1
target = work / 'showcase.pending.mp4'
info = dict(width=r.resolution_x, height=r.resolution_y,
            frames=scene.frame_end-scene.frame_start+1, fps=r.fps/r.fps_base)
if info['width']%2 or info['height']%2:
    raise RuntimeError('H.264 requires even dimensions.')
out = work / 'renders'
out.mkdir(exist_ok=True)
with TemporaryDirectory(dir=out) as stage:
    r.filepath = str(Path(stage) / 'shot_')
    if 'FINISHED' not in bpy.ops.render.render(animation=True):
        raise RuntimeError('Render cancelled.')
    files = list(Path(stage).glob('*.mp4'))
    if len(files)!=1 or not files[0].stat().st_size:
        raise RuntimeError('Expected a single non-empty MP4.')
    files[0].replace(target)
(out/'film.json').write_text(json.dumps(info), encoding='utf8')
