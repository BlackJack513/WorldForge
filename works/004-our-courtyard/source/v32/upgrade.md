# 第 32 版几何建模摘录

这些函数和布局参数供研究尺寸与动画时参考。它们最初在前一版的 Blender 场景中执行。当前可编辑模型见 [scene.blend](../../scene.blend)。

```python
random.seed(32)
common=(src/'v13/upgrade.md').read_text('utf8')
exec(common[common.index('code=(src/'):common.index('# Retain')])
exec(common[common.index("pine='"):common.index('for fn in')])
def west(text,x,y,z,w,h,c):label(text,x,y,z,w,h,c,pi/2)
def mapmesh(o,func):
    inv=o.matrix_world.inverted()
    for v in o.data.vertices:v.co=inv@Vector(func(*(o.matrix_world@v.co)))
def shift(o,d):
    o.location+=Vector(d)
    if o.animation_data:
        for fc in o.animation_data.action.fcurves:
            if fc.data_path=='location':
                for k in fc.keyframe_points:
                    for p in (k.co,k.handle_left,k.handle_right):p.y+=d[fc.array_index]
                fc.update()
def panel(x,y,z,w,d,h,c):box(x,y,z,w,d,h,c,.008)
# 0.91 m clear passage at the west of the entry. Umbrellas fit below the parcel locker.
o=get('门厅 · 平接')
assert len(o.data.vertices)==496
remove_vertices(o,464,472)
for o in sc.objects:
    if o.name.startswith(('E15rain','E15dry','雨具 ·')):
        mapmesh(o,lambda x,y,z:(x,13.654+.63*(y-13.654),z))
        shift(o,(0,.112,0))
o=get('E15hatch')
mapmesh(o,lambda x,y,z:(x,12.90+.62*(y-12.9),z))
shift(o,(0,.866,.689))
bpy.data.objects.remove(get('门旁 · 通风鞋柜'),do_unlink=True)
group('门旁 · 上层取件下层沥水','32  玄关 / 雨伞与客卫')
for y in (13.544,13.988):panel(-.102,y,1.799,.431,.028,.938,cedar)
for z in (1.365,1.908,2.274):panel(-.102,13.766,z,.431,.423,.038,oak)
panel(-.078,13.766,1.564,.316,.338,.341,'c18a58')
box(-.076,13.766,1.738,.319,.058,.008,'efc987')
box(.083,13.766,1.565,.008,.055,.339,'efc987')
box(.085,13.679,1.62,.007,.093,.08,milk)
for j in range(9):box(.091,13.646+.008*j,1.626,.006,.002+.002*(j%2),.041,ink)
panel(.07,13.766,2.087,.066,.415,.32,pine)
west('快递暂存',.105,13.766,2.09,.317,.072,white)
pot(-.12,13.766,2.293,.44)
# Shared walls of the pantry and kitchen stay put.
group('客卫 · 北墙与磨砂高窗')
box(-1.65,13.8,-.244,2.5,2.6,.452,wood)
box(-1.65,13.8,-.012,2.5,2.6,.012,'ac9274')
for j in range(6):
    for i in range(6):box(-2.633+i*.393,12.775+j*.41,-.003,.39,.407,.006,pick(['e0c6a5','e4caaa','e7ceb1']))
box(-.4,14.31,1.5,.14,1.58,3,wall)
box(-.4,13.045,2.657,.14,.95,.686,wall)
box(-1.65,15.1,.995,2.5,.14,1.99,wall)
box(-1.65,15.1,2.872,2.5,.14,.256,wall)
for x in (-2.72,-.58):box(x,15.1,2.367,.36,.14,.754,wall)
box(-1.65,15.09,2.367,1.78,.038,.754,'Eaccfca')
for x in (-2.515,-1.65,-.785):box(x,15.086,2.367,.044,.149,.754,pine)
for z in (2.007,2.726):box(-1.65,15.086,z,1.78,.149,.041,pine)
box(-1.65,14.987,1.981,1.882,.24,.055,cedar)
for y in (12.59,13.5):box(-.393,y,1.147,.151,.04,2.294,oak)
box(-.395,13.048,2.302,.178,.951,.056,cedar)
box(-.4,13.042,.002,.175,.876,.003,brass)
box(-.531,13.534,2.313,.098,1.921,.061,wood)
panel(-.309,13.032,2.535,.056,.596,.228,pine)
west('客  卫',-.279,13.032,2.536,.37,.115,white)
group('G32door_客卫缓闭木移门')
panel(-.533,13.0465,1.144,.045,.939,2.268,oak)
for side in (-1,1):
    for j in range(17):
        box(-.533+.026*side,12.628+j*.052,1.146,.009,.033,2.156,cedar)
    panel(-.533+side*.034,12.716,1.085,.014,.074,.298,pine)
    rail(-.533+side*.043,12.716,1.205,.051,.007,brass)
    box(-.533+side*.043,12.716,1.082,.005,.022,.198,brass)
group('客卫 · 森绿釉砖与香杉半墙')
for i in range(17):
    for j in range(6):panel(-2.816,12.643+i*.144, .103+j*.205,.026,.139,.2,pick(['P46746a','P507f70','P49786e','P588677']))
box(-2.798,13.80,1.245,.065,2.445,.037,brass)
for i in range(20):box(-2.751+i*.116,14.987,.599,.094,.063,1.197,oak)
box(-1.65,14.967,1.213,2.347,.133,.042,cedar)
# A return wall conceals the WC from the entry and doubles as a paper niche.
panel(-1.011,14.475,.722,.096,1.023,1.444,wood)
for i in range(9):box(-1.011,14.013+.114*i,1.937,.074,.065,1,oak)
box(-1.011,14.47,2.446,.099,1.05,.055,cedar)
group('客卫 · 悬挂式坐便器与双档冲水')
x=-1.784
panel(x,14.875,.592,.879,.173,1.176,pine)
panel(x,14.783,.973,.262,.025,.157,brass)
for k in (-1,1):rod((x+.055*k,14.77,.973),(x+.055*k,14.752,.973),.043 if k<0 else .032,white,28)
box(x,14.684,.298,.364,.265,.284,milk,.061)
lathe(x,14.428,.116,[(.135,0),(.164,.035),(.19,.11),(.207,.243),(.2,.278),(.162,.28),(.117,.104)],milk,64,1.47)
lathe(x,14.428,.396,[(.193,0),(.202,.014),(.199,.039),(.184,.049),(.146,.049),(.144,.012)],white,64,1.47)
lathe(x,14.428,.445,[(.19,0),(.199,.011),(.194,.03),(.162,.035)],milk,64,1.47)
panel(x,14.723,.431,.269,.088,.061,linen)
rail(-1.177,14.149,.736,.235,.013,brass)
rail(-1.177,14.149,.736,.062*2,.061,milk)
box(-1.117,14.149,.648,.01,.121,.164,milk)
for y in (14.036,14.263):bar(-1.117,y,.736,.128,.012,brass)
pot(-2.533,14.658,0,.84)
# Fluted oak vanity, brass trap, vessel and lit oval.
group('客卫 · 弧镜与洗手池')
cx=-2.493;cy=13.261
panel(cx,cy,.542,.523,1.201,.436,wood)
for y in [12.967,13.555]:
    panel(-2.225,y,.542,.027,.569,.408,pine)
    for i in range(12):box(-2.206,y-.248+i*.045,.541,.016,.029,.38,fern)
    rail(-2.181,y,.66,.192,.011,brass)
    for s in [-1,1]:bar(-2.196,y+s*.09,.66,.033,.01,brass)
box(cx,cy,.792,.621,1.25,.073,'f4dfbd',.021)
box(cx,cy,.32,.49,1.128,.012,'Lffcc89')
lathe(-2.433,cy,.83,[(.108,0),(.145,.026),(.186,.119),(.188,.142),(.17,.14),(.147,.069),(.099,.029)],milk,52,1.31)
cyl(-2.433,cy,.862,.029,.006,brass)
cyl(-2.702,cy,.985,.025,.314,brass)
bar(-2.578,cy,1.129,.264,.015,brass)
cyl(-2.454,cy,1.109,.016,.045,brass)
for xx,r,d,c in [(-2.773,.48,.041,'Lffda99'),(-2.743,.464,.028,brass),(-2.721,.444,.019,'71939a')]:disk(xx,cy,1.731,r,d,c)
for z in [1.724,1.781]:rod((-2.708,cy-.201,z),(-2.708,cy+.08,z+.208),.007,'acc6c4')
pot(-2.57,13.712,.831,.46)
lathe(-2.395,12.87,.83,[(.044,0),(.056,.02),(.056,.14),(.023,.158)],fern,20)
cyl(-2.395,12.87,1.015,.017,.056,brass)
bar(-2.37,12.87,1.04,.081,.009,brass)
group('客卫 · 亚麻手巾与换气口')
bar(-1.629,12.698,1.317,.561,.014,brass)
for x in (-1.889,-1.369):rod((x,12.586,1.317),(x,12.698,1.317),.012,brass)
for i in (0,1):
    x=-1.741+i*.227
    panel(x,12.708,1.125,.214,.038,.431,jade if i else linen)
    for z in (.948,.976):box(x,12.728,z,.209,.004,.012,clay if not i else pine)
panel(-.495,14.655,2.635,.051,.444,.412,pine)
for i in range(10):box(-.526,14.654,2.473+i*.035,.022,.38,.01,steel)
group('ROOF32_客卫与筒灯')
box(-1.569,13.853,3.024,2.52,2.692,.048,linen)
box(-1.564,13.87,3.119,2.406,2.655,.14,cedar)
box(-1.561,13.91,3.221,2.358,2.602,.062,'304846')
for j in range(8):box(-2.589+.28*j,13.91,3.263,.018,2.602,.021,metal)
for y in (13.158,14.22):
    cyl(-1.676,y,2.979,.115,.039,brass,32)
    cyl(-1.676,y,2.953,.096,.016,'Lffe7ac',32)
    l=bpy.data.lights.new('客卫柔光','AREA');l.energy=39;l.color=(1,.84,.65);l.size=.67
    lamp32=bpy.data.objects.new(l.name,l);lamp32.location=(-1.676,y,2.84);col.objects.link(lamp32)
exec((folder/'linen.py').read_text('utf8'))
group('end')
bpy.data.fonts.remove(font)
from v21.story import shots
roof=get('ROOF32');frame=1
for _,duration,*rest,plan in shots:
    for k in ['hide_render','hide_viewport']:
        setattr(roof,k,bool(plan))
        roof.keyframe_insert(data_path=k,frame=frame)
    frame+=duration*30
sc.frame_set(1)
for key,axis,travel,frames in [('G32door',1,.969,[1,55,205,258]),('G32cart',0,-1.25,[1,111,202,268])]:
    o=get(key);p=o.location.copy()
    for f,v in zip(frames,[0,1,1,0]):
        o.location=p;o.location[axis]+=v*travel;o.keyframe_insert(data_path='location',frame=f)
sc.frame_set(1)

```
