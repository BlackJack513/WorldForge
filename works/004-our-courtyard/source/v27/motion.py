from math import *
import follow
from mathutils import Vector as V, Quaternion as Q, Matrix
def X(a):return Q((1,0,0),a)
def Y(a):return Q((0,1,0),a)
def Z(a):return Q((0,0,1),a)
def sat(a):return max(0,min(1,a))
def smooth(a):
 a=sat(a);return a*a*(3-2*a)
def S(t,a,b):return smooth((t-a)/(b-a))
def link(a,b,hint,l,r):
 d=b-a;mag=d.length
 assert abs(l-r)<mag<l+r+.00002,(mag,l+r,a,b)
 e=d.normalized();v=(hint-e*hint.dot(e)).normalized()
 h=(l*l-r*r+mag*mag)*.5/mag
 return a+e*h+v*sqrt(max(0,l*l-h*h))
def axis(a,b,x):
 k=(a-b).normalized();j=k.cross(x).normalized()
 return Matrix((j.cross(k),j,k)).transposed().to_quaternion()
def at(t):
 studio=t>=15
 sec=u=t-15
 gesture=0
 if studio:
    t=4.075+.009*sin(u*3)
    gesture=S(u,1.05,2.87)*(1-S(u,3.85,4.98))
 h=lambda a,b:S(t,a,b)
 jump=lambda a,b,c,d:h(a,b)*(1-h(c,d))
 stand=h(2.14,4.03);seated=1-stand
 breath=sin(2.8*(u if studio else t)+.4)
 wind=sin(t*2.47)
 leanSeat=.61*jump(1.68,2.73,2.94,4.07)
 rise=h(2.68,4.02)
 pick=jump(7.76,9.47,10.68,12.47)
 hold=h(10.03,10.45);carry=h(10.51,12.40)
 show=jump(12.26,13.95,14.66,16)
 # Footprints in the ground plane. Alternate weight bearing, heel strike and toe off.
 steps=[.365,-.118,-.589,-1.058,-1.459,-1.292]
 times=[4.22,4.79,5.32,5.84,6.38,6.95,7.56]
 feet={};swing=0
 for s in [-1,1]:
    y=.691+.129*h(1.66+(s+1)*.19,2.45+(s+1)*.14)
    x=.074+.024*h(1.75,2.67)
    yaw=s*(.08+.05*seated);extra=0;angle=0
    for i,goal in enumerate(steps):
        if s!=(-1)**i:continue
        u=sat((t-times[i])/(times[i+1]-times[i]))
        b=smooth(u);m=smooth((u-.1)/.82)
        y+=(goal-y)*m
        x+=(.057+(.031 if i>3 else 0)-x)*b
        yaw+=(s*(.056 if i<4 else .115)-yaw)*b
        angle=.268*sin(tau*u)*sin(pi*u)**.72
        extra=.046*sin(pi*u)**2+max(0,.152*sin(angle),-.051*sin(angle))
        swing+=s*sin(pi*u)
    if studio:
        y=.062*s; x=.043
    feet[s]=V((s*x,y,.082+extra)),Z(yaw)@X(angle)
 # Stance phase, pelvis and counter-rotation.
 knots=[(4.18,.82),(4.79,.592),(5.32,.124),(5.84,-.352),(6.38,-.823),(6.95,-1.237),(7.62,-1.376)]
 ys=[v for _,v in knots]
 mid=ys[0]
 for i,((a,y),(b,v)) in enumerate(zip(knots,knots[1:])):
    u=sat((t-a)/(b-a))
    slope0=(v-ys[i-1])*.5 if i else 0
    slope1=(ys[i+2]-y)*.5 if i+2<len(knots) else 0
    mid+=(v-y)*smooth(u)+u*(1-u)*((1-u)*slope0-u*slope1)
 phase=sum((-1)**i*smooth((t-times[i])/(times[i+1]-times[i])) for i in range(6))
 walk=jump(4.04,4.61,6.93,7.69)
 stride=walk*(2*phase-1)
 shift=.019*h(7,7.9)-.026*jump(3.8,4.28,4.32,4.69)-.036*swing+.024*show
 hip=V((shift,mid+.38*(1-h(2.09,3.83))+.044*pick,
        .545+.426*rise-.034*walk+.028*abs(swing)**2-.117*pick+.002*breath*rise))
 if studio:hip.xy=(.021*gesture,0)
 height=hip.z
 for s,(a,_) in feet.items():
    v=hip+V((s*.087,0,0))-a
    limit=a.z+sqrt(max(.01,.891**2-v.x**2-(abs(v.y)+.010)**2))
    # Smooth stance limit, keeping the knee just short of full extension.
    height=min(height,limit)-.0035*max(0,1-abs(height-limit)/.014)**2
 hip.z=height
 pelvis=Z(-.108*stride+.083*show)@Y(.048*swing+.025*show)
 lean=.088*seated+leanSeat+.63*pick+.045*walk-.032*show+.009*breath
 torso=Z(.091*stride+.048*pick+.153*show+.022*wind)@Y(-.035*swing-.028*show)@X(lean)
 if studio:
    pelvis=Z(-.066-.084*gesture)@Y(.036*gesture)
    torso=Z(-.024-.29*gesture)@X(.006*breath)@Y(-.046*gesture)
 body=hip+V((0,0,.092))
 chest=body+torso@V((0,0,.166))
 neck=body+torso@V((0,-.008,.449))
 look=jump(.66,1.53,1.74,2.59)
 gazedown=jump(6.96,8.16,11.72,13.27)
 yaw=-.24*look+.048*stride+-.114*show-.06*gazedown-.035*seated
 pitch=.17*seated-.199*look+.12*leanSeat+.72*gazedown+.014*show+.014*wind
 headR=Z(yaw)@X(pitch)@Y(-.071*look+.025*swing+.134*show)
 if studio:
    u=sec
    hrise=S(u,.83,2.13)*(1-S(u,3.8,4.8))
    headR=Z(-.225*hrise+.014*sin(u*2))@X(.009*breath+.035*gesture)@Y(-.191*hrise)
 neckR=torso.slerp(headR,.65)
 head=neck+neckR@V((0,-.018,.117))
 d={}
 def put(k,p,r=Q(),scale=(1,1,1)):d[k]=(V(p),r,V(scale))
 put('hip',hip,pelvis);put('waist',body,torso);put('chest',chest,torso)
 put('neck',neck,neckR);put('head',head,headR)
 blink=max([jump(n-.079,n,n+.024,n+.149) for n in [.67,2.31,4.04,6.84,9.41,12.39,14.69]])
 if studio:blink=max(S(u,n-.08,n)*(1-S(u,n+.015,n+.16)) for n in [.89,3.72])
 # The upper lids sweep down the eye surface. Irises retain their diameter.
 if studio:
    seek=S(sec,.51,.73)*(1-S(sec,3.47,3.74))
    gaze=.00282*seek+.00028*sin(sec*4.5)
    ey=.00023*seek-.00062*(1-seek)
 else:
    gaze=-.00275*jump(.38,.65,1.96,2.34)+.0017*show+.00057*stride
    ey=.00048*look-.00165*gazedown+.00081*show
 put('lids',head+headR@V((0,0,-.0277-.028*blink)),headR)
 put('eyes',head+headR@V((0,0,-.0277+ey)),headR@Z(gaze/.089))
 put('shut',head+headR@V((0,0,-.0277)),headR)
 put('fringe',head,headR@X(-.009*wind-.018*swing+(.011*sin(4*sec) if studio else 0)))
 put('wings',body+torso@V((0,.045*seated,0)),torso@X(-.4*lean-.07*wind),(1,1-.48*seated,1))
 # Towel is still until grip closure. Palms rotate into the side surfaces before lifting.
 linen=V((0,-1.953,.816))
 lift=h(10.49,11.22)
 linen.z+=.114*lift
 linen=linen.lerp(hip+torso@V((0,-.35,.204)),carry)
 angle=Z(.153*show+.022*wind*carry)
 put('linen',linen,angle)
 for s,k in [(1,'L'),(-1,'R')]:
    ankle,foot=feet[s]
    thigh=hip+pelvis@V((s*.087,0,0))
    knee=link(thigh,ankle,V((.069*s,-1,0)),.445,.45)
    put('thigh'+k,thigh,axis(thigh,knee,V((1,0,0))))
    put('cloth'+k,thigh,d['thigh'+k][1],(1,1-.45*(1-h(2.92,3.55)),1))
    put('calf'+k,knee,axis(knee,ankle,V((1,0,0))))
    put('foot'+k,ankle,foot)
    upper=body+torso@V((s*.109,-.007,.381))
    liftarm=h(7.54+.16*(s+1),9.8+.075*(s+1))
    close=h(9.71+.042*(s+1),10.39+.031*(s+1))
    reach=V((s*.203,-.059+.119*stride*s,.034+.047*abs(stride)))
    wrist=hip+Z(.06*stride)@reach
    palm=Z(-.098*s)@X(1.21+.15*s*stride)
    lap=1-h(2.62+.07*s,3.94)
    onKnee=V((s*.108,knee.y+.191,.657+.027*(s+1)+(.072-.027*(s+1))*h(1.78,2.68)+.002*breath))
    onKnee.y-=.043*h(1.67,2.77)
    onKnee.x+=s*.102*h(2.64,3.46)
    onKnee.z+=.063*h(2.87,3.82)
    wrist=wrist.lerp(onKnee,lap)
    palm=palm.slerp(Z(-s*.21)@Y(-s*1.33)@X(.13),lap)
    prep=jump(7.38,8.47,8.6,9.62)
    wrist+=V((0,-.204,.116))*prep
    grip=linen+angle@V((s*(.163+.046*(1-close)),.077,.005+.057*(1-close)))
    wrist=wrist.lerp(grip,liftarm)
    palm=palm.slerp(angle@Y(-s*.094),liftarm)
    upper+=V((0,-.080*liftarm,-.022*liftarm))
    hint=V((s*(.38+.32*lap),.85+.26*lap,-.91+.62*lap))
    if studio:
        wrist=hip+V((s*.284,-.148,.108))
        palm=Z(s*1.10)@X(.768)@Y(-s*.455)
        hint=V((-.285*s,1.,-.22))
        if s>0:
            wrist=wrist.lerp(hip+V((.413,-.218,.341+.015*breath)),gesture)
            palm=palm.slerp(Z(1.28)@X(-.245)@Y(.39),gesture)
            hint=hint.lerp(V((.4,.26,-1.)),gesture)
        else:
            wrist=wrist.lerp(hip+V((-.211,-.191,.352)),gesture)
            palm=palm.slerp(Z(.69)@X(-.61)@Y(.44),gesture)
            hint=hint.lerp(V((-.81,.07,-1.)),gesture)
    elbow=link(upper,wrist,hint,.246,.238)
    put('upper'+k,upper,axis(upper,elbow,V((1,0,0))))
    put('lower'+k,elbow,axis(elbow,wrist,V((1,0,0))))
    put('hand'+k,wrist,palm)
    for i in range(4):
        curl=h(9.84+.054*i,10.33+.041*i)
        start=wrist+palm@V((0,-.080+.004*abs(i-1),.024-i*.016))
        flex=(.15+.063*i)*(1-liftarm)+.052+([.104,.127,.175,.239][i])*curl
        q=palm@Z(-s*flex)@X((i-1.5)*.038*(1-close))
        if studio:
            bend=([.015,.6,.86,.78] if s>0 else [.42,.58,.71,.85])[i]
            q=palm@Z(-s*(.143+.018*i+gesture*bend))@X((i-1.5)*.079)
        put('finger'+str(i)+k,start,q)
        p=start+q@V((0,-[.041,.044,.041,.034][i],0))
        put('tip'+str(i)+k,p,q@Z(-s*((.16+gesture*bend) if studio else .25*(1-liftarm)+.15*curl)))
    put('thumb'+k,wrist+palm@V((0,-.025,.019)),palm@Z(-s*((.068 if studio else .21)+.232*close))@X(-.46-.407*liftarm+.026*close))
 follow.run(d,15+u if studio else t,put,S,X,Y,Z)
 return d
if __name__=='__main__':
 for i in range(600):
    try:at(i/30)
    except:print(i/30);raise
 print("IK 600 OK")
