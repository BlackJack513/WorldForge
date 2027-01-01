import camera
# Each track is solved in world space, then converted into the parent's reference frame.
parents={'waist':'hip','chest':'waist','neck':'chest','head':'neck','shut':'head','lids':'head','eyes':'head','fringe':'head','wings':'chest'}
for k in ['L','R']:
 for a,b in [('thigh','hip'),('cloth','hip'),('calf','thigh'),('foot','calf'),('upper','chest'),('lower','upper'),('hand','lower'),('thumb','hand')]:
    parents[a+k]=b if b in ('hip','chest') else b+k
 for n in '0123':
    parents['finger'+n+k]='hand'+k;parents['tip'+n+k]='finger'+n+k
for j in range(8):parents['tail'+str(j)]='tail'+str(j-1) if j else 'hip'
for k in 'LR':
 for j in range(4):parents['locks'+k+str(j)]='head'
 for j in range(3):parents['hem'+k+str(j)]='calf'+k
 parents['temple'+k]='head'
 parents['silk'+k]='upper'+k
arm=bpy.data.armatures.new('知秋 / 关节')
rig=bpy.data.objects.new('知秋 / 起身与取物',arm);col.objects.link(rig)
bpy.context.view_layer.objects.active=rig;rig.select_set(True)
bpy.ops.object.mode_set(mode='EDIT')
for k,x in rest.items():
 if k=='scene':continue
 b=arm.edit_bones.new(k);b.head=x;b.tail=x+V((0,.044 if len(k)<6 else .019,0))
for a,b in parents.items():arm.edit_bones[a].parent=arm.edit_bones[b]
bpy.ops.object.mode_set(mode='OBJECT');arm.display_type='STICK'
for mesh,ws in bindings.items():
 mesh.parent=rig
 mod=mesh.modifiers.new('知秋 · 关节','ARMATURE');mod.object=rig
 for i,k in enumerate(keys[:-1]):
    w=np.where(ws[:,:5]==i,ws[:,5:],0).sum(axis=1)
    if not (w>0).any():continue
    g=mesh.vertex_groups.new(name=k)
    a=np.flatnonzero(w==1)
    if len(a):g.add(a.tolist(),1,'REPLACE')
    for j in np.flatnonzero((w>0)&(w<1)):g.add([int(j)],float(w[j]),'REPLACE')
sc.frame_start=1;sc.frame_end=len(poses);sc.render.fps=30
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sceneC=bpy.data.collections.new('27   镜头与柔光');sc.collection.children.link(sceneC)
cam=bpy.data.objects.new('知秋 · 眼神与动作',bpy.data.cameras.new('全画幅'));sceneC.objects.link(cam);sc.camera=cam
cam.data.clip_start=.042
prev={};cams=[]
for j,pose in enumerate(poses):
 frame=j+1
 for k,(p,r,s) in pose.items():
    pb=rig.pose.bones[k]
    if k in parents:
        key=parents[k];old,rot,scal=pose[key]
        xyz=rot.inverted()@(p-old)-rest[k]+rest[key];q=rot.inverted()@r
    else:xyz=p-rest[k];q=r.copy()
    if k in prev and prev[k].dot(q)<0:q.negate()
    prev[k]=q.copy()
    pb.rotation_mode='QUATERNION';pb.location=xyz;pb.rotation_quaternion=q;pb.scale=s
    for prop in ['location','rotation_quaternion']+(['scale'] if k in ['lids','eyes','clothL','clothR','silkL','silkR','wings'] else []):
        pb.keyframe_insert(data_path=prop,frame=frame,group=k)
 p,a,f=camera.camera(j,pose)
 cams.append([list(p),list(a),float(f)])
 cam.location=p;cam.rotation_euler=(V(a)-V(p)).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=cam.data.sensor_width*.5625*.5/tan(radians(f)*.5)
 for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=frame)
 cam.data.keyframe_insert(data_path='lens',frame=frame)
(folder/'cameras.json').write_text(json.dumps(cams),'utf8')
for obj in (cam,cam.data,rig):
 for fc in obj.animation_data.action.fcurves:
    for k in fc.keyframe_points:k.interpolation='LINEAR'
rig.animation_data.action.name='知秋 · 家务房与回眸'
sc.timeline_markers.new("三视图站姿",frame=451)
sc.timeline_markers.new("抬手引路",frame=531)
for n,j in zip(['休息角','起身','走向折衣台','俯身','两手取物','抬眼'],camera.cuts):sc.timeline_markers.new(n,frame=j+1)
for pos,size,power,tint in [((1.76,-1.79,2.74),2.7,85,(1.,.93,.88)),((-1,-.8,2.3),2.4,53,(.87,.88,1.)),((.7,1.78,2.7),1.45,56,(1,.84,.65))]:
 l=bpy.data.lights.new('窗边柔光','AREA');l.energy=power;l.size=size;l.color=tint
 obj=bpy.data.objects.new('窗边柔光',l);sceneC.objects.link(obj);obj.location=pos
 obj.rotation_euler=(V((0,0,.89))-V(pos)).to_track_quat('-Z','Y').to_euler()
sc.world=bpy.data.worlds.new('暖白');sc.world.color=(.52,.49,.52)
sc.frame_set(1);bpy.context.view_layer.update()
# Match both the baked animation and the GPU render at pose boundaries and in between.
for j in (0,20,64,78,96,112,161,180,221,287,317,329,377,415,449,450,521,555,599):
 sc.frame_set(j+1)
 for k,(p,q,s) in poses[j].items():
    m=rig.pose.bones[k].matrix
    assert (m.translation-p).length<.00005,(k,j,m.translation,p)
    assert abs(m.to_quaternion().dot(q))>.99996,(j,k)
print(len(arm.bones),'bones x 19 frames match',flush=True)
sc.frame_set(1)
window=sc.objects['右窗与纱帘']
for frame,hide in [(1,False),(66,True),(227,False)]:
 for prop in ['hide_render','hide_viewport']:setattr(window,prop,hide);window.keyframe_insert(data_path=prop,frame=frame)
sc.frame_set(1)
sc.render.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True
bpy.context.preferences.filepaths.save_version=0
bpy.ops.object.select_all(action='DESELECT')
sc.frame_set(535)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
    region=area.spaces.active.region_3d
    region.view_perspective='CAMERA'
    area.spaces.active.overlay.show_overlays=False
    area.spaces.active.shading.color_type='MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True)
for o in sc.objects:
 if o.type in ('MESH','ARMATURE'):o.select_set(True)
bpy.ops.export_scene.gltf(filepath=str(out/'model.glb'),export_format='GLB',use_selection=True,export_animations=True,export_frame_range=True,export_animation_mode='ACTIVE_ACTIONS',export_force_sampling=True,export_skins=True,export_all_influences=True,export_optimize_animation_size=True)
print('Blender and GLB saved')

