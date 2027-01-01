"""One world-space motion description for the saved Blender project, movie and web."""
from evening import state
from five import garden_pose
from math import sin,cos,pi
from route import shots
from pages import library_motion
from springs import spa_keys,spa_pose
from rest import rest,sleeper,cart
from breakfast import culinary,food
starts={}
duration=0
for name,seconds,*_ in shots:
    starts[name]=duration
    duration+=seconds
def smooth(x):
    u=max(0,min(1,x))
    return u*u*(3-2*u)
def opening(t):
    return max(0,min(1,(t-.43)/2.5,(6.67-t)/2.5))
storage=('CUT12_','DEEP_','FRESH_','STORE_','BASKET_','OATS_','GELATO_')
def storage_pose(key,t):
    def slide(a,b):return smooth((t-a)/.84)-smooth((t-b)/.84)
    x=y=0
    if key.startswith('STORE_'):x=(1.16-.38*int(key[6]))*slide(12,18)
    elif key.startswith(('BASKET_','OATS_')):y=-.39*slide(13,17)
    elif key.startswith('FRESH_'):y=-.59*slide(5,6.6)
    elif key.startswith(('DEEP_A','CUT12_')):y=-.59*slide(7.6,9)
    else:y=-.59*slide(10,11.1)
    return [0,0,0,x,y,0,0,0,1,1,1,0]
def movement(key,t,ds=None,ws=None):
    # pivot, xyz displacement, Euler X & Z, scale XYZ
    p=[0,0,0];d=[0,0,0];rx=rz=0;s=[1,1,1]
    if key.startswith(storage):return storage_pose(key,t-starts["冷藏"])
    if key.startswith("Y9"):return garden_pose(key,t-starts["入夜"],smooth)
    if key.startswith("DEN"):return state(key,t-starts['晚饭以后'],smooth)
    if key.startswith("LIB"):return library_motion(key,t,starts,smooth)
    if key.startswith(spa_keys):return spa_pose(key,t,starts,smooth)
    if key.startswith(sleeper):return rest(key,t,starts,smooth)
    if key.startswith(culinary):
        u=food(key,t-starts['冷藏'])
        a=t-starts['床上早餐']
        if key.startswith(('TOAST_','CUPA_','CUPB_','BEAN_','CREAM_')) and 0<=a<6:
            shift,up,_=cart(a,smooth)
            u[3]+=10.482;u[4]-=2.31+1.99-shift;u[5]+=up-.005
        return u
    if key.startswith(('DISH','RACK')):
        a=opening(t-starts['洗碗机']) if ds is None else ds
        if key.startswith('DISH'):
            p=[-1.801,5.649,.095];rx=-pi*.5*smooth(a*1.63)
        else:d[1]=.435*smooth((a-.623)/.377)
    elif key.startswith('LEAF'):
        side=-1 if 'LEAF_L' in key else 1
        bay=int(key[6])
        p=[5.775,-1.42+(bay-1)*1.034+side*.484,0]
        a=opening(t-starts['衣柜']) if ws is None else ws
        rz=side*1.489*smooth((a-.076*bay)*1.21)
    elif key.startswith(('BOT','SPIN')):
        if starts['晚饭以后']<=t:
            a=smooth((t-starts['晚饭以后'])/3.6)
            p=[.146,3.74,0];d=[3.916*a,-.07*a,0];rz=pi*.5*a
            if key.startswith('SPIN'):
                sign=-1 if 'SPIN_L' in key else 1
                x=.151*sign;v=-.136
                p=[.146+x,3.74+v,0]
                d=[d[0]+cos(rz)*x-sin(rz)*v-x,d[1]+sin(rz)*x+cos(rz)*v-v,0]
            return [*p,*d,0,rz,*s,0]
        u=(t*36/37)%12
        # Travelling down the aisle and back, braking before the turn.
        def pose(u):
            y=-3.354*(smooth(u/5)-smooth((u-6)/5))
            r=pi*(smooth(u-5)+smooth(u-11))
            return y,r
        y,r=pose(u)
        p=[.146,3.74,0];d=[0,y,0];rz=r
        if key.startswith('SPIN'):
            k=-1 if 'SPIN_L' in key else 1
            x0=.151*k;v=-.136
            p=[.146+x0,3.74+v,0]
            d=[cos(r)*x0-sin(r)*v-x0,y+sin(r)*x0+cos(r)*v-v,0]
            rz+=k*t*6.5
    elif key.startswith('FAN'):
        p=[(-12.104 if 'FAN_L' in key else -7.486)-.084,.281,1.277]
    elif key.startswith('SHIP'):
        k=1 if 'SHIP_B' in key else -1
        d=[0,k*.359*sin(1.88*t),k*.167*sin(3.1*t)]
    elif key.startswith('FIRE'):
        p=[0,0,.199];s[2]=1+.14*sin(8.3*t)+.09*sin(13.49*t)
    elif key.startswith('RIPPLE'):
        p=[9.207,7.109,.581];s[0]=s[1]=1+.49*sin(t*5)
    elif key.startswith('FLOW'):
        p=[9.207,7.109,.71];s[0]=s[1]=1+.135*sin(t*15)
    ry=0
    if key.startswith(desktop):
        sign=-1 if key.split('_')[1]=='L' else 1
        a=t-starts['升降']-(0 if sign<0 else .76)
        d[2]=.376*(smooth((a-.24)/1.69)-smooth((a-3.87)/1.57))
        if key.startswith('FAN'):ry=4.18*t
    elif key.startswith(('BACK_','FOOT_')):
        sign=-1 if key.split('_')[1]=='L' else 1
        u=smooth((t-starts['躺平']-(.26 if sign<0 else .97))/2.49)
        if key.startswith('BACK_'):
            p=[-9.927,-2.647+sign*.618,.45];ry=-.985*u
        else:
            p=[-8.79,-2.647+sign*.618,.398];ry=-.133*u;d=[.09*u,0,.112*u]
    elif key.startswith('ICE_'):
        p=[-12.259,-3.677,.565]
        a=t-starts['可乐']
        rz=-1.62*(smooth((a-.31)/1.46)-smooth((a-6.42)/1.48))
    elif key.startswith('COLA_'):
        sign=-1 if key.split('_')[1]=='L' else 1
        a=t-starts['可乐']-(2.59 if sign<0 else 3.19)
        u=smooth((a-.51)/2.05)
        d=[.984*smooth(a/.51)+(1.602+2.182*sign)*u,(3.375-.056*sign)*u,
           1.144*smooth((a-.51)/.83)-1.09*smooth((a-2.14)/.99)]
    elif key.startswith(('DRAPE_','BLIND_')):
        a=key.split('_')[1]
        u=smooth((t-starts['遮光']-.26)/3.49) if a.startswith('GAME') else smooth((t-starts['入夜']-.3-(4.0 if a.startswith('LOUNGE') else 0))/4.06)
        if key.startswith('DRAPE'):
            if a.startswith('LOUNGE') and starts['晚饭以后']<=t<starts['入夜']:
                r=t-starts['晚饭以后'];u=.19*(smooth((r-20)/4)-smooth((r-38)/4))
            if a.startswith('BED'):u=smooth((t-starts['枕边']-2.17)/3.26)
            if a.startswith('LOUNGE') and t>=starts['入夜']:u*=.72
            mid,w,axis=tracks[a[:-1]]
            p[axis]=mid+w*(.5 if a[-1]=='B' else -.5)
            s[axis]=1+(w/.78-1)*u
        else:
            p[2]=3.0405;s[2]=1+((.84 if a=='GAME' else 2.90)/.131-1)*u
    return [*p,*d,rx,rz,*s,ry]
desktop=('DESK_','KEY_','GEAR_','POWER_','MEM_','FAN_','PC_','PIX_')
tracks={'GAME':(-8.62,7.04,0),'LOUNGE':(0,9.73,0),'BED':(7.12,4.04,0),'BED2':(-2.2,3.21,1),'READ':(5.69,4.199,1),'FOYER':(1.8,1.165,0)}
slow=('BACK_','FOOT_','ICE_','COLA_','DRAPE_','BLIND_')+desktop
def active(key):return key.startswith(('Y9','DEN','LIB','DISH','RACK','LEAF','BOT','SPIN','SHIP','FIRE','FLOW','RIPPLE')+slow+storage+culinary+sleeper+spa_keys)
def bake(sc,only_evening=False):
    from mathutils import Vector,Euler
    import bpy
    # The exported first frame is the neutral pose. Make real pivots for each object.
    for ob in list(sc.objects):
        if not active(ob.name):continue
        if only_evening and not ob.name.startswith(('DEN','DRAPE','BLIND','BOT','SPIN')):continue
        if only_evening:ob.animation_data_clear()
        u=movement(ob.name,0);pivot=Vector(u[:3])
        if ob.name.startswith(('RACK','SHIP')):pivot=ob.location.copy()
        off=ob.location-pivot
        for v in ob.data.vertices:v.co+=off
        ob.location=pivot
        step=2 if ob.name.startswith(('SPIN','FIRE','FLOW','RIPPLE','FAN')) else 3
        for k in list(range(0,sc.frame_end,step))+[sc.frame_end-1]:
            t=k/30
            if ob.name.startswith(('DISH','RACK','LEAF')):
                rel=t-starts['衣柜' if ob.name.startswith('LEAF') else '洗碗机']
                if k>0 and not (-.15<rel<7.15):continue
            if k and ob.name.startswith('DEN') and t<starts['晚饭以后']-.2:continue
            if k>0 and ob.name.startswith(slow) and not (ob.name.startswith('DRAPE_LOUNGE') and t>starts['晚饭以后']-.2) and not ob.name.startswith('FAN'):
                when='升降' if ob.name.startswith(desktop) else '躺平' if ob.name.startswith(('BACK','FOOT')) else '可乐' if ob.name.startswith(('ICE','COLA')) else '遮光' if 'GAME' in ob.name else '入夜'
                if ob.name.startswith('DRAPE_BED'):when='枕边'
                if not -.24<t-starts[when]<8.63:continue
            if ob.name.startswith(spa_keys) and k and not -.35<t-starts['盥洗']<31.35:continue
            if ob.name.startswith(sleeper) and k and not (-.3<t-starts['床上早餐']<6.3 or -.3<t-starts['卧室']<30):continue
            if ob.name.startswith(culinary) and k and not -.24<t-starts['冷藏']<32.34:continue
            if ob.name.startswith("LIB") and k and not -.5<t-starts["书房"]<64.2:continue
            v=movement(ob.name,t)
            if ob.name.startswith(('BOT','SPIN')):
                v[7]+=2*pi*((t*36/37)//12)
            ob.location=pivot+Vector(v[3:6])
            ob.rotation_euler=Euler((v[6],v[11],v[7]))
            ob.scale=v[8:11]
            for field in ['location','rotation_euler','scale']:ob.keyframe_insert(data_path=field,frame=k+1)
        for curve in ob.animation_data.action.fcurves:
            for pt in curve.keyframe_points:pt.interpolation='LINEAR'
    sc.frame_set(1)

