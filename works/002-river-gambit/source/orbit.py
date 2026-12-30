"""Hardware rasterization of the approved Blender geometry. No view-dependent impostors."""
import io,json,struct,sys,time,os,subprocess
from pathlib import Path
import numpy as np
import moderngl as gl
from PIL import Image,ImageDraw,ImageFont
from orbit_path import *
out=ROOT/'renders/orbit'
out.mkdir(exist_ok=True,parents=True)
def norm(a):return a/np.linalg.norm(a)
def look(eye,target):
    eye=np.array(eye)
    z=norm(eye-target)
    x=norm(np.cross([0,0,1],z));y=np.cross(z,x)
    M=np.eye(4);M[:3,:3]=[x,y,z];M[:3,3]=-M[:3,:3]@eye
    return M
def camera(pos,tgt,width,dist,offset):
    n=max(.04,dist*.011);f=dist+60
    P=np.zeros((4,4));P[0,0]=2*dist/width;P[1,1]=P[0,0]*16/9
    P[0,2]=-offset*2;P[1,2]=-.062;P[2,2]=(f+n)/(n-f);P[2,3]=2*f*n/(n-f);P[3,2]=-1
    return P@look(pos,tgt)
def matrix(prog,name,m):prog[name].write(m.T.astype('f4').tobytes())
def scene(ctx,prog,depth):
    data=(ROOT/'model.glb').read_bytes()
    k=struct.unpack_from('<I',data,12)[0];g=json.loads(data[20:20+k])
    bin=memoryview(data)[28+k:]
    def view(i):
        v=g['bufferViews'][i];o=v.get('byteOffset',0)
        return bin[o:o+v['byteLength']]
    def arr(i):
        a=g['accessors'][i];n=a['count']
        return np.frombuffer(view(a['bufferView']),dtype={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}[a['componentType']],offset=a.get('byteOffset',0),count=n*{'VEC3':3,'VEC2':2,'SCALAR':1}[a['type']]).reshape(n,-1)
    tex=[]
    for i,t in enumerate(g['images']):
        im=Image.open(io.BytesIO(view(t['bufferView']))).convert('RGB')
        z=ctx.texture(im.size,3,im.tobytes());z.build_mipmaps();z.anisotropy=4
        z.use(i);tex.append(z)
    for i,s in enumerate(['walnut','red','blue']):prog[s]=i
    groups={'base':[]}
    for node in g['nodes']:
        x,z,b=node.get('translation',(0,0,0))
        if abs(b)<1:code='base'
        else:code='abcdefghi'[round(x/1.84)+4]+str(round(4.5-b/1.84))
        groups.setdefault(code,[]).append(node)
    assert len(groups)==33
    buffers={}
    def mesh(key):
        if key in buffers:return buffers[key]
        verts=[];faces=[];off=0
        def insert(v,f):
            nonlocal off
            verts.append(v);faces.append(np.asarray(f,'u4').ravel()+off);off+=len(v)
        if key=='base':
            v=np.zeros((4,14),'f4');v[:,:3]=[[-100,-100,-.495],[100,-100,-.495],[100,100,-.495],[-100,100,-.495]]
            v[:,5]=1;insert(v,[0,1,2,0,2,3])
        for node in groups[key]:
            x,z,b=node.get('translation',(0,0,0))
            X,Y,h=opening.get(key,(0,0,1))
            move=((x-X)*h,(-b-Y)*h,z)
            sx,sz,sy=node.get('scale',(1,1,1))
            for part in g['meshes'][node['mesh']]['primitives']:
                attrs=part['attributes'];mat=g['materials'][part['material']]['pbrMetallicRoughness']
                p=arr(attrs['POSITION']);N=arr(attrs['NORMAL'])
                v=np.empty((len(p),14),'f4')
                v[:,:3]=p[:,[0,2,1]]*[sx,-sy,sz]+move
                v[:,3:6]=N[:,[0,2,1]]*[1,-1,1]
                v[:,6:8]=arr(attrs['TEXCOORD_0']) if 'TEXCOORD_0' in attrs else 0
                v[:,8:11]=mat.get('baseColorFactor',[1]*3)[:3]
                tid=g['textures'][mat['baseColorTexture']['index']]['source']+1 if 'baseColorTexture' in mat else 0
                v[:,11:]=[mat.get('metallicFactor',1),mat.get('roughnessFactor',1),tid]
                insert(v,arr(part['indices']))
        vb=ctx.buffer(np.concatenate(verts));ib=ctx.buffer(np.concatenate(faces))
        a=ctx.vertex_array(prog,[(vb,'3f 3f 2f 3f 3f','P','N','UV','albedo','properties')],ib)
        d=ctx.vertex_array(depth,[(vb,'3f 44x','P')],ib)
        buffers[key]=(a,d)
        return a,d
    return mesh,tex
post_vertex="""#version 330
out vec2 tc;
void main(){
  vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));
  tc=vec2(p.x,1.-p.y);gl_Position=vec4(2.*p-1.,0.,1.);
}"""
post_frag="""#version 330
in vec2 tc;
out vec4 final;
uniform sampler2D rgb,sub,tit;
uniform float fade,label,hasSub;
void main(){
    vec4 sample0=texture(rgb,tc);
    vec3 c=sample0.rgb;
    if(sample0.a>.07){
       vec2 d=vec2(1./1920.,1./1080.)*sample0.a*6.;
       vec3 sum=c;
       for(int i=0;i<12;i++){
         float a=float(i)*2.39996;
         sum+=texture(rgb,tc+d*vec2(cos(a),sin(a))*sqrt((float(i)+1.)/12.)).rgb;
       }
       c=mix(c,sum/13.,smoothstep(.07,.34,sample0.a));
    }
    vec2 uv=vec2(tc.x,1.-tc.y);
    c*=1.-.27*dot((uv-.5)*1.27,(uv-.5)*1.27);
    if(label>0.){
        vec4 t=texture(tit,uv);c=mix(c,t.rgb,t.a*label);
    }
    if(hasSub>0.){
        c*=1.-.65*smoothstep(.785,1.,uv.y);
        float y=(uv.y*1080.-922.)/134.;
        if(y>=0. && y<=1.){
            vec4 s=texture(sub,vec2(uv.x,y));c=mix(c,s.rgb,s.a);
        }
    }
    final=vec4(c*fade,1);
}"""
class Studio:
    def __init__(self,w,h,msaa=4):
        self.w,self.h=w,h
        c=self.c=gl.create_standalone_context()
        print('GPU',c.info['GL_RENDERER'],flush=True)
        vs,fs=(ROOT/'source/orbit.glsl').read_text().split('// ----')
        self.p=c.program(vertex_shader=vs,fragment_shader=fs)
        self.d=c.program(vertex_shader="""#version 330
in vec3 P; uniform mat4 vp; uniform vec3 pose;
void main(){gl_Position=vp*vec4(P*vec3(pose.zz,1)+vec3(pose.xy,0),1);}""",fragment_shader='#version 330\nvoid main(){}')
        self.post=c.program(vertex_shader=post_vertex,fragment_shader=post_frag)
        self.quad=c.vertex_array(self.post,[])
        self.mesh,self.tex=scene(c,self.p,self.d)
        self.shadow=c.depth_texture((3072,3072))
        self.shadow.repeat_x=self.shadow.repeat_y=False
        self.sf=c.framebuffer(depth_attachment=self.shadow)
        self.shadow.use(3);self.p['shade']=3
        self.fb=c.framebuffer(c.renderbuffer((w,h),4,samples=msaa),c.depth_renderbuffer((w,h),samples=msaa))
        self.res=c.texture((w,h),4);self.res.repeat_x=self.res.repeat_y=False
        self.target=c.framebuffer(self.res)
        self.screen=c.simple_framebuffer((w,h),components=4)
        self.res.use(4);self.post['rgb']=4
        self.subtitle=c.texture((1920,134),4);self.subtitle.use(5);self.post['sub']=5
        self.title=c.texture((1920,1080),4);self.title.use(6);self.post['tit']=6
        self.last=self.lastcap=self.lasttitle=None
    def draw(self,M,depth=False):
        prog=self.d if depth else self.p
        matrix(prog,'vp',M)
        for code,pose in self.parts.items():
            if not depth and code!='base':
                # Reject off-camera pieces using the six frustum planes.
                c=M@np.array([pose[0],pose[1],.28,1])
                if any(c[3]+sgn*c[k]<-.90*np.linalg.norm(M[3,:3]+sgn*M[k,:3]) for k in (0,1,2) for sgn in (-1,1)):continue
            prog['pose']=pose;self.mesh(code)[int(depth)].render()
    def stage(self,tag):
        self.last=tag
        active=placements(tag)
        self.parts={'base':(0,0,1),**active}
        centres=np.zeros((32,2),'f4')
        for i,v in enumerate(active.values()):centres[i]=v[:2]
        self.p['centres'].write(centres);self.p['count']=len(active)
        r=15 if tag in ['board','river'] else 6.1 if tag=='rank' else 2.62
        centre=np.array([0,0 if tag in ['board','river'] else -3.68,0])
        L=look(centre+np.array([-.63,-.46,1])*22,centre)
        P=np.diag([1/r,1/r,-1/28,1.]);P[2,3]=-1.
        lv=P@L
        matrix(self.p,'lv',lv);self.p['texel']=2*r/3072
        self.sf.use();self.sf.clear(depth=1.)
        self.draw(lv,True)
    def render(self,f):
        tag,pos,tgt,width,dist,offset=path(f)
        self.c.enable_only(gl.DEPTH_TEST)
        if self.last!=tag:self.stage(tag)
        P=camera(pos,tgt,width,dist,offset)
        self.fb.use();self.fb.clear(.03,.05,.05,1)
        self.p['eye']=pos;self.p['forward']=tuple(norm(np.array(tgt)-pos))
        self.p['focus']=dist;self.p['field']=width*(.82 if tag in ('board','river','rank') else .46)
        self.draw(P)
        self.c.copy_framebuffer(self.target,self.fb)
        self.screen.use();self.c.enable_only(0)
        self.post['fade']=1.
        self.overlay(f)
        self.quad.render(vertices=3)
        return self.screen.read(components=4)
    def overlay(self,f):
        key=0 if f<=130 else 27 if f>=3315 else -1
        alpha=0.
        if key>=0:
            if key!=self.lasttitle:
                img=Image.new('RGBA',(1920,1080))
                g=ImageDraw.Draw(img)
                def line(y,txt,sz,face='msyh.ttc',color='#e6bb79'):
                    font=ImageFont.truetype('C:/Windows/Fonts/'+face,sz)
                    g.text((292,y),txt,anchor='mm',font=font,fill=color,stroke_width=1,stroke_fill='#191512')
                line(323,'W O R L D F O R G E',27,'georgia.ttf')
                line(461,'楚河金错',104,'STXINWEI.TTF','#fff1cb')
                for i in (-1,1):g.line((292+14*i,565,292+135*i,565),fill='#bb925a',width=2)
                g.polygon([(286,565),(292,558),(298,565),(292,572)],fill='#efc371')
                line(634,'第 二 件 作 品   /   0 0 2',29)
                if key:line(720,'github.com/BlackJack513/WorldForge',25,'georgia.ttf','#efdeba')
                self.title.write(img.tobytes());self.lasttitle=key
            alpha=min(1.,(131-f)/12.) if not key else min(1.,(f-3314)/14.)
        self.post['label']=alpha
        cap=next((n for n,(a,b,_) in enumerate(CUTS['captions']) if a<=f<b),None)
        self.post['hasSub']=float(cap!=None)
        if cap!=None and self.lastcap!=cap:
            self.subtitle.write(Image.open(ROOT/f'renders/edit/sub{cap:02}.png').convert('RGBA').tobytes())
            self.lastcap=cap
def proof(frames,w=864):
    st=Studio(w,w*9//16)
    for f in frames:
        start=time.perf_counter()
        im=Image.frombytes('RGBA',(st.w,st.h),st.render(f))
        im.save(out/f'p{f}.png')
        print(f,round(time.perf_counter()-start,3),flush=True)
def movie():
    import imageio_ffmpeg
    w,h=1920,1080
    st=Studio(w,h)
    target=ROOT/'showcase.pending.mp4'
    cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-hide_banner','-loglevel','error','-y',
        '-f','rawvideo','-pixel_format','rgba','-video_size',f'{w}x{h}','-framerate','30','-i','-',
        '-i',str(ROOT/'renders/edit/yunxi.wav'),'-map','0:v:0','-map','1:a:0',
        '-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p',
        '-c:v','libx264','-preset','veryfast','-crf','16','-threads','5','-g','60',
        '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
        '-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',str(target)]
    start=time.perf_counter()
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for f in range(1,END+1):
            frame=st.render(f)
            proc.stdin.write(frame)
            if f%60==0 or f==1 or f==END:
                print('frame',f,'of',END,'elapsed',round(time.perf_counter()-start,2),flush=True)
            if f in (1,500,903,1260,1555,1820,2200,2460,2948,3450):
                Image.frombytes('RGBA',(w,h),frame).save(out/f'full{f}.png')
        proc.stdin.close()
        if proc.wait():raise RuntimeError('Failed to encode')
    (ROOT/'renders/film.json').write_text(json.dumps(dict(width=w,height=h,frames=END,fps=30)))
if __name__=='__main__':
    if '--movie' in sys.argv:movie()
    else:proof([int(a) for a in sys.argv[1:]])

