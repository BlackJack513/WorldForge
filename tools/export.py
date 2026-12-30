"""Sync the saved Blender scene to the offline viewer without modifying the .blend."""
import bpy
from pathlib import Path
root = Path(bpy.data.filepath).resolve().parent
if not (root / "work.json").is_file() or Path(bpy.data.filepath).name != "scene.blend":
    raise RuntimeError("Expected a saved scene.blend in a work directory.")
if bpy.context.object and bpy.context.object.mode != 'OBJECT':
    bpy.ops.object.mode_set(mode='OBJECT')
bpy.context.scene.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
for obj in bpy.context.visible_objects:
    if obj.type in {'MESH','CURVE','FONT','SURFACE'} and not obj.get('skip_web') and not obj.hide_render:
        obj.select_set(True)
if not bpy.context.selected_objects:
    raise RuntimeError('No visible geometry.')
result = bpy.ops.export_scene.gltf(filepath=str(root/'model.glb'),export_format='GLB',
                                   use_selection=True,export_animations=False,export_apply=True)
if 'FINISHED' not in result:
    raise RuntimeError('GLB export failed')
