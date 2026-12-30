import bpy, numpy as np
from math import cos, sin, tau
from mathutils import Vector
# Small mesh batches share an editable origin at the base centre of the piece.
class Mesh:
    def __init__(self):
        self.verts,self.faces,self.ids,self.mats = [],[],[],[]
    def face(self,f,m):
        if m not in self.mats: self.mats.append(m)
        self.faces.append(f)
        self.ids.append(self.mats.index(m))
    def finish(self,name,parent=None,smooth=True,uv=None):
        data = bpy.data.meshes.new(name)
        data.from_pydata(self.verts,[],self.faces)
        for m in self.mats: data.materials.append(m)
        data.polygons.foreach_set('material_index',np.asarray(self.ids,dtype=np.int32))
        if smooth: data.polygons.foreach_set('use_smooth',np.ones(len(self.ids),dtype=bool))
        if uv:
            layer = data.uv_layers.new()
            coords = np.asarray(self.verts)[:,:2] / uv + .5
            idx = np.empty(len(data.loops),dtype=np.int32)
            data.loops.foreach_get("vertex_index",idx)
            layer.data.foreach_set("uv",coords[idx].astype('float32').ravel())
        data.update()
        o = bpy.data.objects.new(name,data)
        (parent.users_collection[0] if parent else bpy.context.scene.collection).objects.link(o)
        o.parent = parent
        return o
    def lathe(self,profile,n=128):
        start = len(self.verts)
        for j,(r,h,mat) in enumerate(profile):
            a = len(self.verts)
            self.verts.extend((r*cos(t*tau/n),r*sin(t*tau/n),h) for t in range(n))
            if j:
                for i in range(n):
                    k = (i+1)%n
                    self.face((a-n+i,a-n+k,a+k,a+i),mat)
        self.face(tuple(range(start+n-1,start-1,-1)),profile[0][2])
        self.face(tuple(range(a,a+n)),profile[-1][2])
    def band(self,r,z,w,d,m,n=128,segs=8):
        start = len(self.verts)
        for i in range(n):
            t = i*tau/n
            for j in range(segs):
                b = j*tau/segs
                R = r+w*cos(b)
                self.verts.append((R*cos(t),R*sin(t),z+d*sin(b)))
        self.join(start,n,segs,True,m)
    def join(self,start,n,s,loop,m):
        for i in range(n if loop else n-1):
            a,b = start+i*s,start+(i+1)%n*s
            for j in range(s):
                k = (j+1)%s
                self.face((a+j,b+j,b+k,a+k),m)
    def bead(self,xyz,r,h,m,n=10,rows=6):
        x,y,z = xyz
        a = len(self.verts)
        for i in range(rows+1):
            angle = (i/rows-.5)*3.12
            for j in range(n):
                b = -j*tau/n
                self.verts.append((x+r*cos(b)*cos(angle),y+r*sin(b)*cos(angle),z+h*sin(angle)))
        self.join(a,rows+1,n,False,m)
        self.face(tuple(range(a,a+n)),m)
        self.face(tuple(reversed(range(a+n*rows,a+n*(rows+1)))),m)
    def line(self,points,w,m,side=False,s=6,depth=.66):
        start = len(self.verts)
        P = [Vector(p) for p in points]
        for i,p in enumerate(P):
            t = (P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized()
            up = Vector((p.x,p.y,0)).normalized() if side else Vector((0,0,1))
            v = t.cross(up).normalized()
            size = w(i/(len(P)-1)) if callable(w) else w
            for j in range(s):
                b = tau*j/s
                self.verts.append(tuple(p+v*(size*cos(b))+up*(size*depth*sin(b))))
        self.join(start,len(P),s,False,m)
        self.face(tuple(range(start,start+s)),m)
        self.face(tuple(reversed(range(len(self.verts)-s,len(self.verts)))),m)

def radial(t,r,h):
    return (r*cos(t),r*sin(t),h)


