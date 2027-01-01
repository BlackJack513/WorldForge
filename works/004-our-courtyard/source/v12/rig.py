from math import pi
rig=('OVEN12_','PAN12_','RAIL12_','LOAF12_','BIN12_','IRON12_','HOOK12_','SLIDE12_')
def pose(name,t):
    def ramp(a,b):
        u=max(0,min(1,(t-a)/(b-a)))
        return u*u*(3-2*u)
    def pulse(a,b):return ramp(a,a+1.3)-ramp(b,b+1.3)
    x=y=z=ry=rz=0
    if name.startswith('OVEN12'):ry=pi/2*pulse(.2 if '_A_' in name else 2,19 if '_A_' in name else 17)
    if name.startswith(('PAN12','RAIL12','LOAF12')):x=.59*pulse(4,14)
    if name.startswith('BIN12'):y=.448*pulse(9,17)
    if name.startswith('IRON12'):x=.467*pulse(6,16)
    if name.startswith('SLIDE12'):x=.295*pulse(4,14)
    if name.startswith('HOOK12'):rz=4*pi*(ramp(.2,10)-ramp(11,21))
    return [0,0,0,x,y,z,0,rz,1,1,1,ry]
