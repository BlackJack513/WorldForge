from pathlib import Path
import bpy,random,sys,numpy as np,math,json
from math import *
from mathutils import Matrix,Vector,Quaternion
folder=Path(__file__).resolve().parent
src=folder.parent;root=src.parent;out=root/'character-study';out.mkdir(exist_ok=True)
sys.path.insert(0,str(folder))
import motion,follow
from motion import V,Q,at,X,Y,Z,smooth
code=(src/'model.py').read_text('utf8')
exec(code[code.index('R=random.uniform'):code.index('def art(')])
random.seed(228)
base=(src/'v21/figure.py').read_text('utf8')
exec(base[base.index('skin='):base.index("group('Z21")]+base[base.index('def bead'):base.index('# Fluted')])
def load(name):exec((folder/(name+'.py')).read_text('utf8'),globals())
load('set')
group('start','27   知秋  /  雪与银')
def piece(k,n):group('ZQ_'+k+'_'+n)
load('face');load('body');group('end')
poses=[at(j/30) for j in range(600)]
rest={k:V(p) for k,(p,r,s) in poses[120].items()}
for key in ['lids','eyes','shut']:rest[key]=rest['head']+V((0,0,-.0277))
for k in ['L','R']:
 rest['cloth'+k]=rest['thigh'+k]
 for child,parent,l in [('lower','upper',.246),('hand','lower',.238),('calf','thigh',.445),('foot','calf',.45)]:
    rest[child+k]=rest[parent+k]+V((0,0,-l))
 rest['thumb'+k]=rest['hand'+k]+V((0,-.025,.019))
 for j in range(4):
    name='finger'+str(j)+k
    rest[name]=rest['hand'+k]+V((0,-.080+.004*abs(j-1),.024-j*.016))
    rest['tip'+str(j)+k]=rest[name]+V((0,-[.041,.044,.041,.034][j],0))
for k in 'LR':
 for j in range(3):rest['hem'+k+str(j)]=rest['calf'+k]
 for j in range(4):rest['locks'+k+str(j)]=rest['head']
 rest['temple'+k]=rest['head']
 rest['silk'+k]=rest['upper'+k]
for j,n in enumerate(follow.tailknots):rest['tail'+str(j)]=rest['hip']+V(follow.path[n])
rest['scene']=V((0,0,0))
keys=list(rest);bi={b:i for i,b in enumerate(keys)}
def skinweight(k,title,v):
 x,y,z=v
 if k=='lids':
    x=abs(x)
    u=min(1.,max(0.,(x-.018)/.045))
    lo,hi=aperture(u)
    weight=(hi-lo+.0017)/.028
    if '遮片' in title:weight*=1-smooth((z-hi-.001)/(.03-hi-.001))
    if '上睫' in title and x>.055 and z<hi:
        weight*=.27+.73*smooth((z-.007)/.006)
    if x>.059:weight=weight*(1-smooth((x-.059)/.014))+.165*smooth((x-.059)/.014)
    return {'lids':weight,'head':1-weight}
 if k.startswith('thigh'):
    w=smooth((-z-.381)/.128)
    return {k:1-w,'calf'+k[-1]:w}
 if k.startswith('locks'):
    f=min(2.999,max(0.,(.045-z)/.266));j=int(f);w=f-j
    return {k[:-1]+str(j):1-w,k[:-1]+str(j+1):w}
 if k=='fringe' and z<-.027:
    w=smooth((-z-.027)/.18)
    return {k:1-w,'temple'+('L' if x>0 else 'R'):w}
 if k=='tail0':
    a=max(0,min(6.999,float(tailweight(v))))
    j=int(a);return {'tail'+str(j):1-(a-j),'tail'+str(j+1):a-j}
 if k.startswith('upper') and '垂袖' not in title:
    a=smooth((-z-.193)/.106)
    b=smooth((z+.099)/.128)*smooth((.032-x*(1 if k[-1]=='L' else -1))/.098)
    return {k:1-a-b,'lower'+k[-1]:a,'chest':b}
 if '垂袖' in title:
    w=smooth((-z-.105)/.092)
    return {k:1-w,'silk'+k[-1]:w}
 if '裙裾' in title:
    if z>.025:
        v=smooth((z-.025)/.20)
        return {'hip':1-v,'waist':v}
    w=smooth((x+.091)/.182)
    v=smooth((.009-z)/.129)*smooth((y+.23)/.04)
    c=smooth((-z-.332)/.256)
    q='cloth' if y>0 else 'thigh'
    layer=max(0,min(1.999,(y-.024)*6.25+1))
    m=int(layer);l=smooth(layer-m)
    if c>0:
        out={}
        for k,r in [('L',w),('R',1-w)]:
            out[q+k]=r*(1-c)
            out['hem'+k+str(m)]=c*r*(1-l)
            out['hem'+k+str(m+1)]=c*r*l
        return dict(sorted(out.items(),key=lambda kv:-kv[1])[:4])
    return {'hip':1-v,q+'L':v*w,q+'R':v*(1-w)}
 if k=='waist':
    a=smooth((z+.052)/.221)
    return {'hip':1-a,'waist':a}
 return {k:1.}
def deform(frame,k):
 if k=='scene':return Matrix.Identity(4)
 m=Matrix.LocRotScale(*frame[k])
 return m@Matrix.Translation(-rest[k])
transforms=np.array([[list(deform(p,k)) for k in keys] for p in poses],dtype='f4')
def matrix_array(a):return np.array(a,dtype=np.float32)
verts=[];indices=[];offset=0;bindings={}
for o in list(sc.objects):
 if o.type!='MESH':continue
 me=o.data
 k=o.name.split('_')[1] if o.name.startswith('ZQ_') else 'scene'
 vtx=np.empty((len(me.vertices),3),'f4');norm=np.empty_like(vtx)
 me.vertices.foreach_get('co',vtx.ravel());me.vertices.foreach_get('normal',norm.ravel())
 vtx+=np.array(o.location)
 n=len(vtx)
 ws=np.zeros((n,10),'f4')
 if k=='scene':
    ws[:,0]=bi['scene'];ws[:,5]=1
 else:
    for j,v in enumerate(vtx):
        for i,(b,w) in enumerate(skinweight(k,o.name,v).items()):ws[j,i]=bi[b];ws[j,i+5]=w
    ws[:,5:]/=ws[:,5:].sum(1)[:,None]
    bindings[o]=ws
    vtx+=np.array(rest[k]);me.vertices.foreach_set('co',vtx.ravel());o.location=(0,0,0)
 me.calc_loop_triangles()
 count=len(me.loop_triangles)
 tri=np.empty((count,3),'i4');colid=np.empty(count,'i4')
 me.loop_triangles.foreach_get('vertices',tri.ravel());me.loop_triangles.foreach_get('material_index',colid)
 # Split vertices only where the colour changes.
 idx,inv=np.unique(tri.astype('i8').ravel()+np.repeat(colid,3)*n,return_inverse=True)
 j=idx%n
 cols=[]
 for m in me.materials:
    c=m.name
    cols.append([*list(bytes.fromhex(c[-6:])),(' MWFLSEH'.index(c[0]) if len(c)>6 else 0)+(0 if k=='scene' else 10)])
 colors=np.array(cols,'f4')[idx//n]
 colors[:,:3]/=255
 verts.append(np.column_stack([vtx[j],norm[j],colors,ws[j]]).astype('f4'))
 indices.append(inv.astype('i4')+offset);offset+=len(j)
print('geometry',offset,len(keys),flush=True)
v_out=np.vstack(verts)
import drape
zfloor=drape.samples(v_out,keys,transforms)
lift=drape.smooth_guide(zfloor)
for j,p in enumerate(poses):
    for k in keys:
        if k.startswith('hem'):
            p[k][0].z+=float(lift[j])
            transforms[j,bi[k],2,3]+=lift[j]
final_floor=drape.samples(v_out,keys,transforms)
print('Skirt clearance before, after',min(zfloor),min(final_floor),flush=True)
np.savez(out/'mesh.npz',v=v_out,f=np.concatenate(indices).flatten(),bones=transforms,keys=keys,rest=np.array(list(rest.values())))
if '--save' in sys.argv:load('save')


