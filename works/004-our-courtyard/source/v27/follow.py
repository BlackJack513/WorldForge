from math import *
from mathutils import Vector as V,Quaternion as Q
# Locations are local to the hip. Only the base follows the pelvis rigidly.
path=[(0,.075,.05),(.048,.205,-.011),(.193,.311,-.136),(.333,.438,-.335),(.403,.53,-.518),(.405,.573,-.664),(.357,.554,-.754),(.258,.495,-.818),(.16,.424,-.821),(.136,.387,-.758)]
radii=[.076,.105,.108,.095,.075,.056,.038,.023,.012,.0003]
tailknots=[0,2,3,4,5,6,7,8]
def interp(u):
 i=min(8,int(u));v=u-i
 raw=[V((*p,r)) for p,r in zip(path,radii)]
 a,b,c,d=[raw[max(0,min(9,n))] for n in [i-1,i,i+1,i+2]]
 z=b+.5*v*(c-a+v*(2*a-5*b+4*c-d+v*(3*b-a-3*c+d)))
 return V(z[:3]),max(z[3],.00012)
def run(d,t,put,S,X,Y,Z):
 g=lambda u,a,b:S(u,a,b)
 sit=1-g(t,3.24,4.98)
 fold=1-g(t,4.26,5.67)
 tuck=g(t,3.02,3.98)*(1-g(t,4.44,5.09))
 hip,pelvis,_=d['hip'];head,hr,_=d['head']
 def wave(lag):
    u=t-lag
    # Smooth start and a damped overshoot on the last step.
    cycle=5.814*(u-4.23)
    amp=g(u,4.04,4.83)*(1-g(u,6.88,7.87))
    return sin(cycle)*amp,cos(2*cycle-.45)*amp,amp
 def lean(u):
    return .61*g(u,1.68,2.73)*(1-g(u,2.94,4.07))+.63*g(u,7.76,9.47)*(1-g(u,10.68,12.47))
 def gust(u):
    return g(u,4.06,4.84)*(1-g(u,6.9,7.76))
 last=None
 for j,n in enumerate(tailknots):
    p=V(path[n]);k=j/7
    side,bob,amp=wave(.08+.43*k)
    orient=Z(-.031-.045*sin(t*1.93-k*3)+.13*side)@Y(-1.324*sit-.104*side+(.047-.042*sit)*sin(t*2.11-k*4))@X(-.637*fold-.142*tuck+.07*lean(t)+.045*bob+.063*amp)
    if last is None:P=hip+pelvis@p
    else:P=P+prev@(p-last)
    put('tail'+str(j),P,orient)
    prev=orient;last=p
 for sign,key in [(1,'L'),(-1,'R')]:
    # Curved guide for the back hair, with different phase on each side.
    for j in range(4):
        v=j/3;lag=v*(.39+sign*.045)
        side,bob,amp=wave(lag)
        drape=lean(t-lag)
        q=Z(.044*sin(1.9*t-lag*6)+.055*side)@Y((.113*side+.018*sin(2.1*t+sign-v*2))*v)@X(.105+.72*drape+.09*gust(t-lag)+(.032*bob+.014*sin(2.89*t+sign-v*2))*v)
        if t>=15:
            time=t-15-lag
            arc=g(time,.83,2.13)*(1-g(time,3.8,4.8))
            # A delayed return while the root follows the head. Damping limits tip acceleration.
            release=time-2.13
            wavelet=sin(release*6.1)*exp(-2.7*release) if release>0 else 0
            q=Z(-.148*arc+.026*sin(time*3.35+sign)-.053*wavelet)@Y(-.099*arc+.026*sin(3.15*time+sign)*v-.041*wavelet)@q
        q=hr.slerp(q,min(1,.06+v*2.2))
        u=1-g(t,2.94,4.04)
        push=V((sign*.017*v*v*amp,-.038*u*v,.179*u*v*v+.01*bob*v*v))
        put('locks'+key+str(j),head+push,q)
    side,bob,amp=wave(.135+sign*.018)
    sway=.028*sin(3.3*t+sign)+.06*(g(t,15.92,16.53)-g(t,16.53,17.5))-.041*(g(t,18.9,19.3)-g(t,19.3,20))
    put('temple'+key,head,hr@Y(.067*side+sway)@X(.02*bob-.06*lean(t)))
    for j,part in enumerate(['Front','Side','Back']):
        side,bob,amp=wave(.108+.067*j+.021*sign)
        knee,rot,_=d['calf'+key]
        thigh=d['thigh'+key][1]
        blend=[.24,.34,.14][j]*g(t,3.83,4.43)*(1-g(t,7.43,8.17))
        tilt=rot.slerp(thigh,blend)
        r=tilt@X(.052*bob+.045*side*sign+.083*amp+.018*sin(2.29*t+sign+j))@Y(.074*side+.013*sin(3*t-j)-sign*(.029+.02*bob))
        put('hem'+key+str(j),knee+V((.009*side,.012*amp-.156*(1-g(t,3.82,4.46)),.008*bob+.027*(1-g(t,3.67,4.12))+.026*amp)),r)
    arm,rot,_=d['upper'+key]
    side,bob,amp=wave(.18)
    # A hanging sleeve pivots at its embroidered upper band.
    pivot=V((0,0,-.108))
    gather=.707*(1-g(t,2.81,4.09))+.594*g(t,7.54,9.51)*(1-g(t,10.87,12.63))
    silkR=Y(-sign*(.026+.037*amp))@X(.059*side*sign+.012*sin(t*2.9+sign)+.055*amp)
    scale=V((1-.58*gather,1-.49*gather,1-gather-.049*gust(t)-.009*g(t,4.0,4.38)*(1-g(t,14.8,15.0))))
    outside=.071*(1-g(t,2.63,4.02))+.067*g(t,7.3,9.22)*(1-g(t,11.13,12.54))
    recover=(1-g(t,4.28,4.83))
    push=V((sign*outside,-.12*recover+.132*g(t,7.41,9.32)*(1-g(t,11.07,12.36)),0))
    put('silk'+key,arm+rot@pivot-silkR@(pivot*scale)+push,silkR,scale)

