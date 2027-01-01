from math import pi
moving=('L13door','L13spin','L13rail','L13mid','L13desk','L13entry','L13west','L13clean','L13stock')
def pose(name,t):
    def ramp(a):
        u=max(0,min(1,(t-a)/.95))
        return u*u*(3-2*u)
    def pulse(a,b):return ramp(a)-ramp(b)
    x=y=z=rx=rz=0
    k=name.split('_')[0]
    if k=='L13door':rz=(1 if '_W_' in name else -1)*1.62*pulse(0,1.6)
    if k=='L13spin':rx=4*pi*(ramp(3)+ramp(4.1))
    if k=='L13rail':x=-.455*pulse(1,4.9)
    if k=='L13mid':x=-.2275*pulse(1,4.9)
    if k=='L13desk':y=-.23*pulse(.5,4)
    if k=='L13entry':y=-1.36*pulse(2,4.8)
    if k=='L13west':z=1.04*pulse(0,5)
    if k=='L13clean':x=-.462*pulse(.3,4.9)
    if k=='L13stock':z=.383*pulse(.3,4.9)
    return [0,0,0,x,y,z,rx,rz,1,1,1,0]
