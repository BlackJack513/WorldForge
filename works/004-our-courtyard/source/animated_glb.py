"""Package a short looping glTF clip without changing the neutral web asset."""
from pathlib import Path
import json,struct,math
from breakfast import culinary,food
from rest import sleeper
from v12.rig import rig,pose
from v13.rig import moving,pose as laundry_pose
from motion import storage,storage_pose,spa_keys,movement,active,slow,starts,desktop
root=Path(__file__).resolve().parents[1]
data=(root/'model.glb').read_bytes()
k=struct.unpack_from('<I',data,12)[0]
g=json.loads(data[20:20+k]);binary=bytearray(data[28+k:])
def floats(values,kind):
    offset=len(binary)
    for v in values:binary.extend(struct.pack('<'+'f'*len(v),*v))
    view=len(g['bufferViews'])
    g['bufferViews'].append(dict(buffer=0,byteOffset=offset,byteLength=len(binary)-offset))
    item=dict(bufferView=view,componentType=5126,count=len(values),type=kind)
    if kind=='SCALAR':item.update(min=[values[0][0]],max=[values[-1][0]])
    g['accessors'].append(item)
    return len(g['accessors'])-1
N=370;times=floats([(j/30,) for j in range(N+1)],'SCALAR')
clip=dict(name='A home for two',samplers=[],channels=[])
g['animations']=[clip]
for i,node in enumerate(g['nodes']):
    name=node['name']
    if not active(name) and not name.startswith(rig+moving):continue
    assert not ('matrix' in node or 'rotation' in node or 'scale' in node)
    base=node.get('translation',[0,0,0])
    trs={key:[] for key in ('translation','rotation','scale')}
    for j in range(N+1):
        t=j/30
        door=lambda q:max(0,min(1,q/2.3,(6.6-q)/2.3))
        u=movement(name,t,door(t-.4),door(t-5.38))
        if name.startswith('LIB'):
            phase='唱片' if name.startswith(('LIBCOVER','LIBTONE','LIBVU','LIBVOL','LIBLP','LIBSLEEVE')) else '书房' if name.startswith(('LIBWORK','LIBPEN','LIBPC','LIBLADDER','LIBPULL')) else '茶歇'
            u=movement(name,starts[phase]-.4+min(j,N-j)/30*2.42) if 0<j<N else movement(name,0)
            if name.startswith(('LIBCLOCK','LIBHOUR','LIBEMBER')):u=movement(name,0)
        if name.startswith(moving):u=laundry_pose(name,min(j,N-j)/30)
        if name.startswith(rig):u=pose(name,min(j,N-j)*22.5/(N/2))
        if name.startswith(storage):u=storage_pose(name,min(j,N-j)*22.5/(N/2))
        if name.startswith(culinary):
            u=food(name,min(j,N-j)*22.5/(N/2))
        if name.startswith(sleeper):
            phase='梳妆' if name.startswith(('JEWEL','VSTOOL','SCENT')) else '卧室' if name.startswith(('LID','BEDSIDE')) else '枕边'
            u=movement(name,starts[phase]+min(j,N-j)*9/(N/2))
        if name.startswith(('TRAY_','TROLLEY_','CASTER_','LOCK_')):
            u=movement(name,starts['床上早餐']+min(j,N-j)/30*.82)
        if name.startswith(spa_keys):
            phase='暖衣' if name.startswith(('LINEN','ROBE')) else '盥洗' if name.startswith(('DRAWSPA','CABINET','VANITYLED')) else '雨幕' if name.startswith(('GLIDE','SPRAY')) else '冰饮' if name.startswith(('SHELF','CHILLER','COOLTEA')) else '泡澡'
            u=movement(name,starts[phase]-1+min(j,N-j)/30*(1.18 if phase=='泡澡' else .89))
        if name.startswith(slow):
            phase='升降' if name.startswith(desktop) else '躺平' if name.startswith(('BACK','FOOT')) else '遮光' if 'GAME' in name else '入夜' if name.startswith(('DRAPE','BLIND')) else '可乐'
            if name.startswith('DRAPE_BED'):phase='枕边'
            local=t if phase=='升降' else min(j,N-j)/30*(1.06 if phase=='可乐' else .84)
            u=movement(name,starts[phase]+local)
        if name.startswith('DEN'):
            u=movement(name,starts['晚饭以后']+min(j,N-j)*(.072 if name.startswith(("DENrunner","DENcup")) else .156)) if 0<j<N else movement(name,0)
        if name.startswith('Y9'):
            u=movement(name,starts['入夜']+30.9+min(j,N-j)*.073) if 0<j<N else movement(name,0)
        x,y,z=u[3:6];rx,rz=u[6:8];ry=u[11]
        phi=j*math.tau/N
        if name.startswith('LIBLP'):rz=-6*phi
        if name.startswith('FAN'):ry=8*phi
        if name.startswith('SPIN'):rz+=(1 if 'SPIN_R' in name else -1)*(13*phi-6.5*t)
        if name.startswith('SHIP'):
            side=1 if 'SHIP_B' in name else -1
            y=side*.359*math.sin(4*phi);z=side*.167*math.sin(6*phi)
        if name.startswith('FIRE'):u[10]=1+.14*math.sin(16*phi)+.09*math.sin(27*phi)
        if name.startswith('FLOW'):u[8]=u[9]=1+.135*math.sin(30*phi)
        if name.startswith('RIPPLE'):u[8]=u[9]=1+.49*math.sin(10*phi)
        trs['translation'].append([base[0]+x,base[1]+z,base[2]-y])
        trs['rotation'].append([math.sin(rx/2),math.sin(rz/2),-math.sin(ry/2),math.cos((rx+ry+rz)/2)])
        trs['scale'].append([u[8],u[10],u[9]])
    for path,v in trs.items():
        if all(a==v[0] for a in v):continue
        if path=='rotation':
            assert all(abs(sum(q*q for q in r)-1)<1e-6 for r in v)
            assert abs(abs(sum(a*b for a,b in zip(v[0],v[-1])))-1)<1e-6
        else:assert max(abs(a-b) for a,b in zip(v[0],v[-1]))<1e-5
        idx=floats(v,'VEC4' if path=='rotation' else 'VEC3')
        clip['channels'].append(dict(sampler=len(clip['samplers']),target=dict(node=i,path=path)))
        clip['samplers'].append(dict(input=times,output=idx,interpolation='LINEAR'))
# Independent clips use the very same baked poses as Blender and the viewer.
from v21.export import append
append(root,g,floats)
from v15.export import entry_clip
entry_clip(g,floats)
from v20.clips import append as north_clips
north_clips(g,floats)
yard=dict(name='东晒院 · 挂取与升起',samplers=[],channels=[])
g['animations'].append(yard)
ticks=floats([(j/30,) for j in (0,26,65,118)],'SCALAR')
for i,node in enumerate(g['nodes']):
    k=node['name'].split('_')[0]
    if not k.startswith(('Lift','Stage','Quilt','Shirt','SunDoor')):continue
    x,y,z=node['translation']
    d=.676 if k.startswith('Stage') else 1.43 if k in ('LiftA','Quilt') else 1.28
    q=(x,y,z+1.122) if k=='SunDoor' else (x,y-d,z)
    yard['channels'].append(dict(sampler=len(yard['samplers']),target=dict(node=i,path='translation')))
    yard['samplers'].append(dict(input=ticks,output=floats([(x,y,z),q,q,(x,y,z)],'VEC3'),interpolation='LINEAR'))
for name,title,k,d,frames in [('G32door','玄关 · 客卫门',2,-.969,[0,54,204,257]),('G32cart','东廊 · 床品车',0,-1.25,[0,110,201,267])]:
    i=next(i for i,a in enumerate(g['nodes']) if a['name'].startswith(name))
    p=g['nodes'][i]['translation'];q=list(p);q[k]+=d
    timing=floats([(f/30,) for f in frames],'SCALAR')
    g['animations'].append(dict(name=title,samplers=[dict(input=timing,output=floats([p,q,q,p],'VEC3'),interpolation='LINEAR')],channels=[dict(sampler=0,target=dict(node=i,path='translation'))]))
g['buffers'][0]['byteLength']=len(binary)
js=json.dumps(g,ensure_ascii=False,separators=(',',':')).encode('utf8')
js+=b' '*((-len(js))%4)
(root/'animated.glb').write_bytes(struct.pack('<4sIII4s',b'glTF',2,28+len(js)+len(binary),len(js),b'JSON')+js+struct.pack('<I4s',len(binary),b'BIN\0')+binary)
print(len(clip['channels']),'channels',N/30,'s')

