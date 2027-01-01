"""The printed folio is embedded for Cycles and material preview.
The interactive WebGL and the film use their own live page meshes.
"""
import bpy,math,sys
from pathlib import Path
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder))
from motion import starts
def bind(sc):
    sc.frame_set(1)
    art=bpy.data.images.load(str(folder/'assets/folio.jpg'),check_existing=True)
    art.pack();art.filepath='//source/assets/folio.jpg'
    mat=bpy.data.materials.new('雨落书页 · 四件作品 / 双面印刷')
    mat.use_nodes=True;nodes=mat.node_tree.nodes
    tex=nodes.new('ShaderNodeTexImage');tex.image=art;tex.location=(-490,200)
    p=nodes.get('Principled BSDF')
    p.inputs['Roughness'].default_value=.86
    p.inputs['Emission Strength'].default_value=.21
    for key in ['Base Color','Emission Color']:mat.node_tree.links.new(tex.outputs[0],p.inputs[key])
    col=bpy.data.collections.new('07B   我们的家 / 珍藏册')
    sc.collection.children.link(col)
    def add(obj):
        obj['skip_web']=True;col.objects.link(obj);return obj
    for tag in 'LR':
        parent=next(o for o in sc.objects if o.name.startswith('LIBBOOK_'+tag))
        book=add(bpy.data.objects.new('珍藏册 · '+tag,None));book.parent=parent
        book.rotation_euler.y=.78;book.location=(.013,0,.013);book.empty_display_size=.021
        for layer in range(-1,6):
            verts=[];uvs=[];faces=[]
            for side in (1,-1):
                i=min(5,max(0,layer+(side<0)))
                for down,f in [(0,0),(1,0),(1,1),(0,1)]:
                    half=(1+side*f)*.5
                    z=.00076*(3-layer)+side*.000075
                    verts.append(((down-.5)*.344,.26*f,z))
                    uvs.append(((i%2+.002+half*.996)/2,1-(i//2+.002+down*.996)/4))
                faces.append((0,1,2,3) if side>0 else (7,6,5,4))
            name='我们的家 · '+tag+' · '+['扉页','北屿灯塔','楚河金错','十万人宿舍','两个人的家','雨夜温泉','封面'][layer]
            mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
            uv=mesh.uv_layers.new(name='印刷范围')
            for l in mesh.loops:uv.data[l.index].uv=uvs[l.vertex_index]
            mesh.materials.append(mat)
            obj=add(bpy.data.objects.new(name,mesh));obj.parent=book
            if layer==-1:
                obj.rotation_euler.x=math.pi
            elif layer<5:
                frame=starts['家书']+.86+2.38*layer
                for t,a in [(frame,0),(frame+.73,math.pi)]:
                    obj.rotation_euler.x=a
                    obj.keyframe_insert(data_path='rotation_euler',index=0,frame=round(t*30)+1)
    sc.frame_set(1)
if __name__=='__main__':
    assert not any(o.name.startswith('珍藏册 ·') for o in bpy.context.scene.objects)
    bind(bpy.context.scene)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath,compress=True)
