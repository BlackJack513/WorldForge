"""楚河金错  ·  六子基础场景与双龙帅将修订。Blender 4.5, 1 单位 = 20 mm。"""
import bpy, math, random, numpy as np
from pathlib import Path
from math import pi, tau, sin, cos, sqrt, atan2, exp
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = .02
scene.unit_settings.length_unit = 'MILLIMETERS'
random.seed(721)
rng = np.random.default_rng(360)
STEP = 1.84

def group(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

def place(name, data, xyz=(0,0,0), parent=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    o.location = xyz
    return o

def rgb(code):
    s = np.array(list(bytes.fromhex(code))) / 255.
    return np.where(s <= .04045,s/12.92,((s+.055)/1.055)**2.4)

def material(name, code, rough=.35, metal=0, coat=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb(code), 1)
    m.roughness, m.metallic = rough, metal
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    for key, val in [('Base Color',m.diffuse_color),('Metallic',metal),('Roughness',rough),
                     ('Coat Weight',coat),('Coat Roughness',.2)]:
        b.inputs[key].default_value = val
    return m

# Packed UV images keep the fine grain visible in the offline viewer.
def mottling(mat, kind, low, high, n=512):
    v,u = np.mgrid[0:n,0:n].astype('float32') / n
    def noise(x,y):
        p,q = np.broadcast_arrays(x,y)
        a,b = np.floor(p).astype(int),np.floor(q).astype(int)
        f,g = p-a,q-b
        f,g = f*f*(3-2*f),g*g*(3-2*g)
        d = rng.standard_normal((256,256)).astype('float32')
        return ((1-g)*((1-f)*d[b%256,a%256]+f*d[b%256,(a+1)%256])
                +g*((1-f)*d[(b+1)%256,a%256]+f*d[(b+1)%256,(a+1)%256]))
    if kind == 'wood':
        t = v+.014*noise(3*u,6*v)+.003*noise(7*u,15*v)+.0008*noise(20*u,34*v)
        f = (.47+.117*noise(3*u,33*t)+.065*noise(8*u,110*t)+.067*noise(16*u,340*t)
             +.041*noise(50*u,850*t)+.028*rng.standard_normal(u.shape))
        f -= .13*np.maximum(0,np.cos(720*t+noise(3*u,12*t)*7))**6
        f -= .18*np.maximum(noise(u*65,t*740)-1.1,0)
    else:
        k = v+u*.53
        a = noise(5*u,6*k)+.5*noise(11*u,15*k)+.28*noise(23*u,31*k)+.18*noise(41*u,64*k)
        f = .52+.13*a+.042*noise(90*u,90*v)+.027*rng.standard_normal(u.shape)
        if kind == 'stone':
            f += .18*np.exp(-((a*.11+k-.95)*65)**2)
    f = np.clip(f,0,1)[:,:,None]
    pixels = np.ones((n,n,4),dtype='float32')
    # Byte image pixels use sRGB. Keep the GLB texture and the packed PNG identical.
    pixels[:,:,:3] = (np.array(list(bytes.fromhex(low)))*(1-f)+np.array(list(bytes.fromhex(high)))*f)/255.
    im = bpy.data.images.new(mat.name, width=n, height=n, alpha=False)
    im.pixels.foreach_set(pixels.ravel())
    im.update()
    im.pack()
    tree = mat.node_tree
    node = tree.nodes.new('ShaderNodeTexImage')
    node.image = im
    node.location = (-520,330)
    b = tree.nodes.get('Principled BSDF')
    tree.links.new(node.outputs['Color'], b.inputs['Base Color'])
    bump = tree.nodes.new('ShaderNodeBump')
    bump.location = (-220,-320)
    bump.inputs['Strength'].default_value = .18
    bump.inputs['Distance'].default_value = .012 if kind=='wood' else .002
    tree.links.new(node.outputs['Color'], bump.inputs['Height'])
    tree.links.new(bump.outputs[0], b.inputs['Normal'])

gold = material('花丝 | 赤金','F7BE64',.26,.80)
light = material('棋字 | 香槟金','FFDA86',.285,.68)
bronze = material('边口 | 旧金','B47133',.31,.77)
shadow = material('嵌槽 | 焦茶','27140F',.43,.21)
board = material('盘心 | 胡桃木','6F3922',.51,0,.055)
mottling(board,'wood','200E08','60311F',1536)
frame = material('盘框 | 紫檀色','381918',.31,0,.32)
brass = material('棋路 | 哑铜','BF8B51',.48,.42)
ink = material('远山 | 泥金','D3A668',.42,.46)
jade = material('莲心 | 暖玉','FFF1CB',.26,.04,.32)
mottling(jade,'stone','CBD1AC','FFF8E6')
red = material('朱方 | 剔红','B30F16',.25,.14,.4)
blue = material('墨方 | 孔雀青','07414B',.26,.18,.39)
mottling(red,'lacquer','710310','C81812')
mottling(blue,'lacquer','021221','0B4049')
red_dark = material('朱方 | 枣漆','5C060B',.3,.17,.3)
blue_dark = material('墨方 | 玄漆','031722',.29,.19,.3)
turq = material('点翠 | 松石','38DCCA',.16,.18,.65)
ruby = material('点红 | 石榴','FF4A23',.16,.23,.6)
patina = material('莲瓣 | 青瓷','94DDC7',.23,.24,.37)
apricot = material('莲瓣 | 杏黄','FFBE79',.23,.24,.37)
desk = material('衬底 | 墨绢','112126',.77)

import runpy
_geo = runpy.run_path(str(ROOT/'source'/'geometry.py'))
class Mesh(_geo['Mesh']):
    def finish(self,*args,**kw):
        o = super().finish(*args,**kw)
        if o.parent is None:
            scene.collection.objects.unlink(o)
            col.objects.link(o)
        return o
radial = _geo['radial']
def type_mesh(ch,parent,xyz,width,mat,depth,bevel):
    name = ('新魏 · ' if parent else '行楷 · ')+ch
    cu = bpy.data.curves.new(name,'FONT')
    cu.body,cu.font,cu.resolution_u = ch,font,5
    cu.align_x,cu.align_y = 'CENTER','CENTER'
    o = place(name,cu,xyz,parent)
    bpy.context.view_layer.update()
    scale = width/max(o.dimensions.x,o.dimensions.y)
    cu.size = scale
    cu.extrude = depth
    cu.bevel_depth,cu.bevel_resolution = bevel,2
    cu.materials.append(mat)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.convert(target='MESH')
    o.select_set(False)
    # Optical centering uses actual stroke bounds, independent of font metrics.
    verts = o.data.vertices
    x = (min(v.co.x for v in verts)+max(v.co.x for v in verts))/2
    y = (min(v.co.y for v in verts)+max(v.co.y for v in verts))/2
    o.location.x -= x
    o.location.y -= y
    return o

font = bpy.data.fonts.load('C:/Windows/Fonts/STXINWEI.TTF')


def bez(points,n=10):
    out = [points[0]]
    for i in range(0,len(points)-1,3):
        a,b,c,d = (Vector(v) for v in points[i:i+4])
        for j in range(1,n+1):
            t = j/n
            out.append(tuple(a*(1-t)**3+3*b*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3))
    return out

def fret(g,side=False):
    count = 18 if side else 20
    height = .154 if side else .104
    # Interlocked angular spirals on the girdle and the face.
    segment = [(0,0),(.82,0),(.82,.72),(.37,.72),(.37,.51),(.58,.51),
               (.58,.275),(.17,.275),(.17,1),(1,1),(1,0)]
    def pt(i,x,y):
        a = tau*(i+x)/count
        return radial(a,.806,.233+(y-.5)*height) if side else radial(a,.691+(y-.5)*height,.482)
    w = .0135 if side else .010
    for i in range(count):
        ps = [pt(i,x,y) for x,y in segment]
        g.line(ps,w,gold,side,6,.88)
        for p in ps[1:]:
            g.bead(p,w,w,gold,7,4)

def cloud(g,side=False):
    # Paired ruyi scrolls: tapered tendrils and a lobed head, in polar coordinates.
    count = 10 if side else 4
    def pt(i,x,y):
        a = tau*(i+x)/count
        return radial(a,.806,.233+y*.084) if side else radial(a,.691+.061*y,.482)
    wave = bez([(.0,-.15),(.12,-1.66),(.356,-.45),(.274,.405),
                (.21,1.045),(.089,.508),(.134,-.016),(.164,-.35),(.222,-.188),(.199,.089)],7)
    plume = bez([(.215,-.615),(.34,-.908),(.30,.775),(.439,.418),
                 (.46,.176),(.394,-.25),(.374,.058)],8)
    crown = bez([(0,.82),(.014,.82),(.063,.503),(.061,.355),
                 (.059,.24),(.045,.20),(.037,.18),(.03,.072),(.017,-.012),(0,-.25)],5)
    for i in range(count):
        for sign in (-1,1):
            for path,w,m in [(wave,.013,light),(plume,.0105,gold),(crown,.009,gold)]:
                g.line([pt(i,sign*x,y) for x,y in path],
                       lambda f:w*(.26+.91*sin(pi*f)**.62),m,side,7,.87)
            g.bead(pt(i,sign*.199,.089),.012,.012,light)
            if not side:
                leaf = bez([(.270,.72),(.334,-.02),(.339,-.76),(.42,-.53)],11)
                g.line([pt(i,sign*x,y) for x,y in leaf],lambda f:.002+.013*sin(pi*f),gold)
        g.bead(pt(i,0,.395),.014,.014,light)
        if side:
            g.bead(pt(i,.5,.02),.022,.022,gold)
        else:
            g.bead(pt(i,.5,.0),.057,.022,gold,24,8)
            x,y,z = pt(i,.5,.0)
            g.bead((x,y,z+.012),.042,.03,gem,20,8)

def lotus(g,side=False):
    count = 26 if side else 24
    def pt(i,x,y):
        a = (i+x)*tau/count
        return radial(a,.806,.146+y*.178) if side else radial(a,.627+.13*y,.482)
    arc = bez([(0,0),(-.65,.22),(-.49,.57),(0,1),(.49,.57),(.65,.22),(0,0)],10)
    for i in range(count):
        g.line([pt(i,x,y) for x,y in arc],.0084,gold,side,6,.91)
        g.line([pt(i,0,j/12) for j in range(1,12)],
               lambda f:.003+(.043 if side else .035)*(sin(pi*f)**.84)*(1.2-.48*f),
               enamel,side,10,.33)
        g.bead(pt(i,.5,.86),.014,.014,light,8,5)
        if not side:
            g.bead(pt(i,.5,.12),.009,.009,gold,8,5)

def piece(ch,idx,is_red):
    global col,gem,enamel
    style = ['回纹','卷云','莲瓣'][idx]
    tag = ('朱' if is_red else '墨')+' · '+ch+' | '+style
    col = group(tag)
    body,base,gem,enamel = (red,red_dark,turq,apricot) if is_red else (blue,blue_dark,ruby,patina)
    parent = place(tag,None,((idx-1)*STEP,(-.5 if is_red else .5)*STEP,0))
    parent.empty_display_type = 'CIRCLE'
    parent.empty_display_size = .82
    parent['纹样'] = style
    parent['直径_mm'] = 32.8
    g = Mesh()
    g.lathe([(.65,0,base),(.683,0,base),(.708,.008,bronze),(.748,.024,body),(.786,.051,body),
             (.811,.082,body),(.819,.103,body),(.819,.114,bronze),(.810,.127,bronze),
             (.806,.136,base),(.806,.333,base),(.812,.346,bronze),(.82,.36,bronze),(.82,.379,body),
             (.814,.406,body),(.794,.438,body),(.768,.468,body),(.758,.481,bronze),(.747,.482,base),
             (.635,.482,base),(.615,.482,bronze),(.604,.475,bronze),(.57,.462,base)])
    g.finish('漆胎 · 束腰',parent,uv=1.65)
    g = Mesh()
    face = jade if idx==2 else body
    g.lathe([(.568,.460,face),(.604,.471,face),(.593,.479,face),(.57,.482,face),(.55,.482,face)])
    g.finish('字心 · '+('玉' if idx==2 else '漆'),parent,uv=1.26)
    g = Mesh()
    for r,h,w,d,m in [(.807,.079,.008,.009,bronze),(.815,.114,.007,.007,light),
                      (.807,.131,.007,.006,gold),(.807,.335,.007,.006,gold),(.815,.352,.008,.009,light),
                      (.798,.431,.009,.008,bronze),(.76,.478,.013,.012,gold),
                      (.615,.482,.012,.012,light),(.585,.480,.004,.004,gold)]:
        g.band(r,h,w,d,m)
    if idx==0:
        for i in range(80):
            g.bead(radial(i*tau/80,.783,.451),.014,.014,gold)
    if idx==2:
        for i in range(108):
            g.bead(radial(i*tau/108,.781,.455),.013,.013,light)
    g.finish('滚边 · 金线',parent)
    for side,name in [(False,'面纹'),(True,'腰纹')]:
        g = Mesh()
        [fret,cloud,lotus][idx](g,side)
        g.finish(name+' · '+style,parent)
    size = {'车':.942,'帅':.942,'将':.911,'相':.897,'象':.965}[ch]
    # Low, gently bevelled calligraphy. Both rows face the study camera.
    pigment = light
    if idx==2:
        pigment = material('玉上朱砂','A00D0B',.28,.16,.28) if is_red else blue_dark
    type_mesh(ch,parent,(0,0,.494),size,pigment,.010,.004)

for is_red,chars in [(True,'车帅相'),(False,'车将象')]:
    for i,ch in enumerate(chars): piece(ch,i,is_red)
bpy.data.fonts.remove(font)
font = bpy.data.fonts.load('C:/Windows/Fonts/STXINGKA.TTF')


col = group('棋枰 | 九路十线')
def slab(name,w,d,bottom,top,r,mat,x=0,y=0):
    g = Mesh()
    g.verts = [(a*w/2,b*d/2,z) for z in (bottom,top) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    for ring in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
        g.face(ring,mat)
    o = g.finish(name,smooth=False,uv=(w,d))
    o.location = (x,y,0)
    if r:
        bevel = o.modifiers.new('倒圆','BEVEL')
        bevel.width,bevel.segments,bevel.harden_normals = r,4,True
        o.modifiers.new('加权法线','WEIGHTED_NORMAL')
    return o

X,Y = 4*STEP,4.5*STEP
slab('底座',2*X+2.55,2*Y+2.55,-.49,-.344,.072,frame)
slab('包边 · 黄铜',2*X+2.51,2*Y+2.51,-.35,-.292,.016,bronze)
slab('紫檀围框',2*X+2.6,2*Y+2.6,-.303,-.035,.095,frame)
slab('胡桃木盘心',2*X+1.89,2*Y+1.89,-.078,0,.024,board)
g = Mesh()
def path(p,w,m,z=.002):
    g.line([(x,y,z) for x,y in p],w,m,s=6,depth=.20)
def rule(x,y,u,v,w=.014):
    path([(x,y),(u,v)],w*1.52,shadow,.0004)
    path([(x,y),(u,v)],w,brass,.003)
for i in range(10):
    y = (i-4.5)*STEP
    rule(-X,y,X,y)
for i in range(9):
    x = (i-4)*STEP
    if i in (0,8):
        rule(x,-Y,x,Y)
    else:
        for s in (-1,1): rule(x,s*STEP*.5,x,s*Y)
for s in (-1,1):
    for x in (-STEP,STEP): rule(x,s*Y,-x,s*2.5*STEP,.011)
    for j,files in [(2.5,[-3,3]),(1.5,[-4,-2,0,2,4])]:
        for i in files:
            for a in (-1,1):
                if abs(i+a)>4:continue
                for b in (-1,1):
                    x,y = i*STEP+a*.074,j*s*STEP+b*.074
                    path([(x+a*.168,y),(x,y),(x,y+b*.168)],.018,brass,.004)
for margin,w in [(.074,.012),(.115,.024),(.785,.014),(.849,.028),(.9,.009)]:
    a,b = X+margin,Y+margin
    path([(-a,-b),(a,-b),(a,b),(-a,b),(-a,-b)],w,brass,.004)
for a in (-1,1):
    for b in (-1,1):
        for flip in (0,1):
            p = [(-.86,.64),(.64,.64),(.64,.26),(.46,.26),(.46,.44),(.56,.44)]
            path([(a*(X+(y if flip else x)),b*(Y+(x if flip else y))) for x,y in p],.023,brass,.004)
        g.bead((a*(X+.30),b*(Y+.30),0),.095,.012,brass,20,6)
g.finish('棋路 · 九宫与星位')
col = group('河界 | 江山一线')
for x,ch in zip((-6.19,-4.54,4.54,6.19),'楚河汉界'):
    type_mesh(ch,None,(x,0,.003),1.1,ink,.003,.0015)
# A minute gold-line landscape between the two banks.
g = Mesh()
for a in (-1,1):
    for j in range(3):
        pts = []
        for i in range(102):
            t = i/101
            x = a*(.15+j*.30+(2.36-.30*j)*t)
            y = -.198+.025*j+.075*sin(7*t+j)+(.25+.03*j)*exp(-((t-.56-.05*a+.13*j)/.155)**2)
            y += (.037*cos(42*t+a*9)+.014*sin(105*t+j)+.031*sin(26*t+j))*sin(t*pi)
            pts.append((x,y,.004))
        g.line(pts,lambda f:.001+.008*sin(pi*f),brass,s=5,depth=.37)
    for j in range(9):
        x,y = a*random.uniform(.1,2.1),random.uniform(-.36,-.24)
        path([(x,y),(x+a*random.uniform(.08,.63),y)],.005,brass)
    for j in range(2):
        x,y = a*(.36+.32*j),.178+.064*a-.076*j
        path([(x-.105,y+.047),(x-.045,y+.035),(x,y),(x+.036,y+.048),(x+.082,y+.061)],.007,ink)
g.bead((0,.085,-.002),.146,.007,ink,48,8)
g.finish('金线 · 远山归雁')
bpy.data.fonts.remove(font)

col = group('摄影棚 | 灯光与镜头')
slab('墨色台面',160,160,-.59,-.49,0,desk)['skip_web'] = True
scene.world = bpy.data.worlds.new('暖灰天光')
scene.world.use_nodes = True
scene.world.node_tree.nodes['Background'].inputs[0].default_value = (.36,.41,.52,1)
scene.world.node_tree.nodes['Background'].inputs[1].default_value = .38
def aim(o,center):
    o.rotation_euler = (Vector(center)-o.location).to_track_quat('-Z','Y').to_euler()
def area(name,loc,energy,w,h,color,center=(0,0,0)):
    data = bpy.data.lights.new(name,'AREA')
    data.shape,data.energy,data.size,data.size_y,data.color='RECTANGLE',energy,w,h,color
    o = place(name,data,loc)
    aim(o,center)
area('主光 | 左窗',(-4,-3.4,7.0),690,5,3.4,(1,.85,.68))
area('轮廓 | 右后',(5.6,3.6,4),540,4.5,1.25,(.80,.90,1))
area('掠光 | 西侧',(-6,2,3),370,4,1,(1,.75,.46))
area('字面 | 柔光',(2,-5,5.8),290,4,4,(1,.94,.9))
def camera(name,loc,center,focal):
    data = bpy.data.cameras.new(name)
    o = place(name,data,loc)
    aim(o,center)
    data.lens = focal
    data.clip_end = 300
    return o
scene.camera = camera('01 · 六子对照',(2.05,-8.15,12.75),(0,0,.18),77)
camera('02 · 全枰',(2.5,-17,36),(0,-1.12,-.12),59)
camera('03 · 云纹细节',(1.52,-4.7,3.76),(0,-.87,.3),90)
scene.render.engine = 'CYCLES'
scene.cycles.samples = 16
scene.cycles.max_bounces = 5
scene.cycles.use_denoising = True
scene.render.resolution_x,scene.render.resolution_y = 1800,1280
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format='PNG'
scene.render.filepath='//cover.png'
scene.view_settings.view_transform='AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.view_settings.exposure = -.18
scene.frame_end = 600
scene.render.fps = 30
bpy.ops.object.select_all(action='DESELECT')
bpy.context.view_layer.objects.active = None
for screen in bpy.data.screens:
    for space in screen.areas:
        if space.type == 'VIEW_3D':
            view = space.spaces.active
            view.overlay.show_overlays = False
            view.shading.color_type = 'MATERIAL'
            view.region_3d.view_perspective='CAMERA'
            view.region_3d.view_camera_zoom = 13
runpy.run_path(str(ROOT/'source'/'dragons.py'), run_name='__main__')


runpy.run_path(str(ROOT/'source'/'steeds.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'thunder.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'wheel.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'landscape.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'guards.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'infantry.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'opening.py'), run_name='__main__')
runpy.run_path(str(ROOT/'source'/'board.py'), run_name='__main__')
