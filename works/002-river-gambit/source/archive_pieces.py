"""Split the saved 22-piece study into standalone Blender libraries. No source edits."""
from pathlib import Path
import bpy

base = Path(bpy.data.filepath).parent
folder = base/'pieces'
folder.mkdir(exist_ok=True)
study = bpy.context.scene
parents = [p for p in bpy.context.visible_objects if p.type=='EMPTY' and '纹样' in p]
assert len(parents)==22
for i,kind in enumerate(('帅将','马','炮','车','相象','仕士','兵卒'),1):
    name=f'{i:02d}-{kind}'
    path=folder/(name+'.blend')
    assert not path.exists(), path
    group=[p for p in parents if p.name.split(' |')[0][-1] in kind]
    assert len(group)==(10 if i==7 else 2)
    sc=bpy.data.scenes.new(name)
    sc.world=study.world
    sc.render.engine='CYCLES'
    sc.cycles.samples=16
    sc.cycles.use_denoising=True
    sc.render.resolution_x,sc.render.resolution_y=1680,1024
    sc.render.resolution_percentage=100
    sc.view_settings.look=study.view_settings.look
    sc.view_settings.exposure=study.view_settings.exposure
    for p in group:
        if i==7:p.location=((p['阵位']-3)*1.84,-.92 if p.name.startswith('朱') else .92,0)
        else:p.location=((-1 if p.name.startswith('朱') else 1)*(.84 if i==5 else .92),0,0)
        c=p.users_collection[0]
        assert set(c.objects)=={p,*p.children}
        sc.collection.children.link(c)
    for o in study.objects:
        if o.type=='LIGHT':sc.collection.objects.link(o)
    cam=study.camera.copy()
    cam.data=study.camera.data.copy()
    cam.name='定稿 · '+kind
    cam.location=(0,-6.68,10.03)
    if i==7:cam.data.lens=39
    sc.collection.objects.link(cam)
    sc.camera=cam
    sc.view_layers[0].update()
    bpy.data.libraries.write(str(path),{sc},compress=True)
    with bpy.data.libraries.load(str(path)) as (src,dst):
        assert len(src.scenes)==1 and len(src.collections)==len(group),name
        assert len(src.objects)==sum(1+len(p.children) for p in group)+5
        print('checked',name,len(src.objects))
    bpy.data.scenes.remove(sc)

# Save normal project files with a camera workspace for opening directly.
for path in sorted(folder.glob('0?-*.blend')):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    scene=bpy.context.scene
    assert scene.name==path.stem and scene.camera
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.camera=scene.camera
                space.overlay.show_overlays=False
                space.shading.color_type='MATERIAL'
                space.region_3d.view_perspective='CAMERA'
                space.region_3d.view_camera_zoom=12
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)

