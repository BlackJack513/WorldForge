"""World-space rig. The offline viewer reuses sampled keys for individual actions."""
from math import sin,pi
culinary=('FRIDGE_','CRISPER_','TOMATO_','BLADE_','SLICE_','FRY_','EGGS_','TURN_','VAPOR_','CUPA_','CUPB_','BEAN_','POUR_','CREAM_','TOAST_')
def ease(v):
    v=max(0,min(1,v))
    return v*v*(3-2*v)
def food(key,t):
    p=[0,0,0];d=[0,0,0];rx=rz=ry=0;s=[1,1,1]
    def at(a,b):return ease((t-a)/(b-a))
    k=key.split('_')[0]
    if k=='FRIDGE':
        h=-1 if key.startswith('FRIDGE_L') else 1
        p=[-2.04+h*.85,11.67,0]
        rz=h*1.588*(at(.18,1.95)-at(5.54,7.16))
    if k=='CRISPER':d[1]=-.59*(at(2,2.91)-at(3.95,4.75))
    if k=='TOMATO':
        # Travel with the greens, lift past the lip, then cross the aisle.
        d=[-1.011*at(3.83,5.70),-.59*at(2,2.91)-6.062*at(3.7,5.88),
           .365*at(3.12,3.69)-.221*at(5.28,5.94)-.244*at(6.96,7.28)]
    if k=='BLADE':
        p=[-3.398,5.26,1.065]
        w=at(5.55,6.04)-at(7.75,8.26)
        d=[-.21*at(5.56,6.08)+.31*at(6.08,7.78)+.164*at(7.78,8.26),.112*w,
            w*(.106+.092*cosine(t))+.078*(at(5.42,5.68)-at(5.8,6.1))]
        rx=-.157*w
    if k=='SLICE':
        # Carry east of the open doors before turning toward the new pan.
        d=[.33*at(8.08,8.34)-1.286*at(8.91,9.56),2.592*at(8.23,9.31),.193*at(6.94,7.23)+.416*at(8.1,8.62)-.588*at(9.42,9.72)]
    if k=='FRY':d[2]=.14*at(9.46,9.79)-.14*at(14.65,15.1)
    if k=='EGGS':d[2]=.14*at(10.02,10.64)-.14*at(14.65,15.1)
    if k=='TURN':
        p=[-4.445,7.718,1.078]
        w=at(9.3,10)-at(13.98,14.65)
        d=[w*(.132+.129*sin(t*3)),w*(.04+.039*sin(4*t)),w*(.027+.026*sin(4*t))]
        rz=w*.56*sin(t*3)
    if k=='VAPOR':
        i=int(key[6]);v=t*4+i*1.59
        a=at(10.35+i*.17,10.81+i*.17)-at(14.4,14.98)
        d=[a*.017*sin(v),a*.016*sin(.81*v),a*(.519+.067*sin(v+.75))]
    if k=='TOAST':
        d[2]=.149*at(20.96,21.52)
    if k in ('CUPA','CUPB','BEAN','POUR','CREAM'):
        h=-1 if k=='CUPA' or key.startswith(('BEAN_A','CREAM_A','POUR_A')) else 1
        if k=='POUR':
            p=[4.389,5.1+h*.158,1.254]
            s[2]=1+24*(at(15.54,16.07)-at(18.35,18.77))-7*(at(16.14,18.35)-at(18.35,18.77))
        else:
            # Saucers follow a curved path around the machine, then across the aisle.
            u=at(20.16,21.91)
            d=[-.46*at(19.98,20.44)+(-6.519+h*.323)*u,(-3.478-h*.158)*u,
               .317*at(20.38,20.96)-.571*at(21.26,22.21)]
            if k=='BEAN':d[2]+=.057*at(15.97,18.45)
            if k=='CREAM':d[2]+=.092*at(18.16,19.14)
    if k in ("TURN","VAPOR"):d[0],d[1]=-d[1],d[0]
    return [*p,*d,rx,rz,*s,ry]
def cosine(t):return sin((t-6.03)*pi*5.08+pi*.5)
def sampled():
    channels=[k+suffix for k in culinary for suffix in (['L','R'] if k=='FRIDGE_' else ['A','B'] if k in ('BEAN_','CREAM_','POUR_') else list('0123') if k=='VAPOR_' else [''])]
    out={}
    for name in channels:
        frames=[]
        for i in range(226):
            v=food(name,i/10)
            row=[i]+[round(v[j],5) for j in (3,4,5,6,7,10)]
            if len(frames)>1 and frames[-1][1:]==row[1:]==frames[-2][1:]:frames.pop()
            frames.append(row)
        out[name]=frames
    return out
