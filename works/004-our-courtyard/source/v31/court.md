# 第 31 版几何建模摘录

这些函数和布局参数供研究尺寸与动画时参考。它们最初在前一版的 Blender 场景中执行。当前可编辑模型见 [scene.blend](../../scene.blend)。

```python
random.seed(31)
common=(src/'v13/upgrade.md').read_text('utf8')
exec(common[common.index('code=(src/'):common.index('# Retain')])
exec(common[common.index("pine='"):common.index('for fn in')])
def remap(o,fn):
    inv=o.matrix_world.inverted()
    for i,v in enumerate(o.data.vertices):
        v.co=inv@Vector(fn(*(o.matrix_world@v.co),i))
def replace(o):
    group('buffer')
    a=col.objects[-1]
    a.data.transform(Matrix.Translation(a.location-o.location))
    o.data=a.data
    bpy.data.objects.remove(a,do_unlink=True)
room='31  东晒院 / 过门与洗护'
group('东门 · 嵌轨与门套',room)
# Leave the high window intact, cut only the lower east panel.
o=get('北廊 · 家务')
assert len(o.data.vertices)==576
remap(o,lambda x,y,z,i:(x,9.82 if 480<=i<488 and y<9 else y,z))
for y in (8.736,9.80):box(5.408,y,1.107,.155,.04,2.214,cedar,.006)
box(5.51,9.82,2.183,.096,2.2,.062,pine,.012)
box(5.409,9.264,-.012,.205,1.058,.025,brass)
group('SunDoor_外挂移门')
x=5.516
box(x,10.39,1.073,.014,1.063,2.066,glass)
for y in (9.858,10.922):box(x,y,1.075,.054,.056,2.126,pine,.006)
for z in (.051,.358,2.112):box(x,10.39,z,.054,1.103,.062,pine,.004)
for j in range(16):box(x,9.91+.064*j,.203,.031,.047,.247,oak)
for s in [-1,1]:box(x+s*.029,9.858,1.087,.008,.043,.285,brass,.004)
# Keep the drawer rigs and pivot origins. Move the entire pair 280 mm north.
for o in sc.objects:
    if o.name.startswith(('东墙 · 洗','东墙 · 烘','L13door','L13spin_W','L13spin_D')):
        o.location.y+=.28
        if o.animation_data:
            for fc in o.animation_data.action.fcurves:
                if fc.data_path=='location' and fc.array_index==1:
                    for k in fc.keyframe_points:k.co.y+=.28
                    fc.update()
    if o.name.startswith(('洗护柜 ·','L13stock','七种洗护')):
        remap(o,lambda x,y,z,i:(x,10.613+(y-10.03)*.744,z))
    if o.name.startswith(('晾晒 ·','L13mid','L13rail')):
        o.location.y+=.256
group('釉砖')
for i in range(20):
    for j in range(5):box(5.31,9.901+.129*i,1.091+j*.218,.028,.124,.214,pick(['P90b2a3','P85a79d','P9bb7a3','Pabc3b2']),.006)
box(4.95,11.145,.061,.62,2.60,.12,wood)
for y in (9.83,10.61,11.39,12.435):box(4.944,y,.509,.73,.036,.92,cedar,.008)
for y in [10.22,11]:box(4.95,y,.963,.772,.78,.056,milk,.012)
box(4.95,11.92,.963,.772,1.056,.056,oak,.012)
for y in (11.662,12.166):
    for z,h in [(.305,.388),(.714,.40)]:
        box(4.923,y,z,.653,.48,h,pine,.014)
        rail(4.57,y,z+h*.28,.221,.009,brass)
replace(get('湿区 · 绿'))
# Steam iron and towel stack flanking the working pad.
o=get('烫衣 ·')
def pad(x,y,z,i):
    if z>1.033 and y<11.55:return (4.772+(x-4.961)*.634,y+.854,z)
    return (x,12.309-(12.309-y)*.777 if z<=1.034 or y<11.30 else y,z)
remap(o,pad)
o=get('南墙 · 机器人')
remap(o,lambda x,y,z,i:(8.37-(y-8.7),9.29+x-3.91,z))
pivot(o,(8.115,9.29,.86))
o.name='东墙 · 机器人保养台与补水'
group('檐下 · 补水柜顶')
box(8.183,9.29,1.795,.574,1.144,.052,cedar,.014)
box(8.371,9.29,.885,.045,1.144,1.77,wood)
for y in (8.741,9.839):box(8.21,y,.894,.366,.041,1.75,cedar)
group('南墙 · 预洗池与滴水线')
room13=(src/'v13/room.py').read_text('utf8')
exec(room13[room13.index('# Recessed'):room13.index("group('南墙")])
vs[:]=[(3.899+y-9.16,9.018-(x-4.936)*.798,z-.141 if z>1.12 and y>9.085 else z-.198 if .74<z<.94 and x>4.63 and abs(y-9.16)>.005 and abs(z-.917)<.001 else z) for x,y,z in vs]
box(3.899,8.987,.054,.821,.508,.108,wood)
for x in (3.493,4.305):box(x,9.014,.477,.031,.59,.924,oak)
for i in range(6):
    for j in range(3):box(3.568+i*.132,8.718,1.095+j*.204,.128,.028,.199,pick(['P90b2a3','P85a79d','P9bb7a3']),.006)
group('院坪 · 防滑陶板与线性排水','31  东晒院 / 阳光与风')
box(6.95,10.615,-.24,3.10,3.83,.402,wood)
for i in range(6):
    for j in range(8):
        box(5.6515+.503*i,8.94+.479*j,-.02,.499,.475,.039,pick(['e1c29d','e9ceae','ebd3b6','e4c7a4']),.004)
box(8.352,10.615,-.019,.258,3.824,.036,'635447')
for i in range(6):box(8.245+.042*i,10.615,-.006,.031,3.82,.01,'M988371')
# The low fins screen the bath while keeping the courtyard open to the sky.
group('香杉 · 借光格扇')
for i in range(41):box(8.445,8.768+i*.092,1.012,.099,.048,2.024,cedar,.006,.22)
for z in (.14,1.835,2.051):box(8.437,10.619,z,.142,3.845,.065,pine,.009)
for i in range(23):box(5.552+.125*i,12.49,.774,.087,.059,1.548,oak,.005)
for z in (.124,1.547):box(6.966,12.478,z,2.958,.082,.061,wood)
group('北墙 · 一架蔓绿')
for z in (1.85,2.16,2.47,2.78):
    bar(6.992,12.477,z,2.781,.016,cedar)
for i in range(16):
    x=5.74+.166*i
    rod((x,12.482,1.557),(x,12.482,2.814),.011,wood)
    if 3<i<12:
        h=R(.54,1.29)
        for j in range(18):
            z=1.54+j*h/18;u=x+.06*sin(j*.56+i)
            rod((u,12.412,z),(x+.06*sin((j+1)*.56+i),12.412,z+h/18),.006,green)
            k=(-1)**j
            ball(u+k*.036,12.384,z,.044,.021,.081,pick(['628850','a1b950','42745a','819945']),9,(k*.077,-.02,.06))
            if R(0,1)<.08:ball(u,12.351,z,.035,.029,.032,pick(['fff9db','f1b64d']))
group('窗下 · 花箱与亚麻夹')
box(6.909,12.287,.228,1.121,.304,.456,pine,.032)
box(6.909,12.287,.463,1.147,.322,.052,oak,.012)
for i in range(5):pot(6.47+.218*i,12.279,.489,R(.34,.57))
for y in (11.35,11.76,12.15):pot(5.693,y,0,R(.49,.85))
box(6.046,8.797,1.309,.928,.15,.039,cedar,.008)
box(6.046,8.742,1.569,.928,.066,.468,pine,.015)
label('风  吹  过  的  夏  天',6.046,8.781,1.677,.69,.068,white,pi)
for i in range(7):
    x=5.776+.091*i
    box(x,8.833,1.445,.042,.041,.173,oak if i%2 else clay,.006)
    rod((x-.027,8.835,1.416),(x+.027,8.835,1.416),.014,brass)
bar(6.046,8.83,1.419,.811,.012,brass)
for x in (5.64,6.451):rod((x,8.765,1.419),(x,8.83,1.419),.017,brass)
# Telescoping posts leave the middle of the sky completely unobstructed.
for key,x,h in [('A',6.09,2.8),('B',7.674,2.65)]:
    group('地脚与升降套筒 '+key)
    for y in [9.812,12.372]:
        box(x,y,.024,.192,.19,.048,pine,.014)
        cyl(x,y,.094,.073,.125,brass)
        cyl(x,y,.643,.049,1.193,pine,24)
        cyl(x,y,1.236,.056,.078,brass)
        for a in [-1,1]:
            for b in [-1,1]:cyl(x+a*.069,y+b*.069,.052,.009,.008,brass,8)
    box(x,9.76,1.098,.072,.041,.186,wood,.009)
    for j in [-1,1]:rod((x,9.733,1.098+.041*j),(x,9.744,1.098+.041*j),.021,white if j>0 else clay,12)
    group('Stage'+key+'_中段套管')
    for y in [9.812,12.372]:cyl(x,y,1.383,.041,1.1,steel,20)
    group('Lift'+key+'_三节升降长杆')
    for y in [9.812,12.372]:
        cyl(x,y,h-.575,.033,1.15,steel,20)
        cyl(x,y,h-.068,.042,.082,brass)
        ball(x,y,h,.05,.05,.05,pine,20)
    rail(x,11.092,h,2.56,.028,brass)
exec((folder/'textiles.py').read_text('utf8'))
group('end')
bpy.data.fonts.remove(font)
sc.frame_set(1)
bpy.context.view_layer.update()
for o in sc.objects:
    if o.name.startswith(('Stage','LiftA','Quilt','LiftB','Shirt','SunDoor')):
        p=o.location.copy()
        for f,d in [(1,0),(27,1),(66,1),(119,0)]:
            o.location=p+Vector((0,-1.122*d,0) if o.name.startswith('SunDoor') else (0,0,-d*(1.43 if o.name.startswith(('LiftA','Quilt')) else 1.28)))
            if o.name.startswith("Stage"):o.location=p+Vector((0,0,-.676*d))
            o.keyframe_insert(data_path='location',frame=f)
sc.frame_set(1)

```
