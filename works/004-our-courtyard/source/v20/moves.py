"""Local origin deltas in Blender metres; shared by the film, glTF and Blender."""
from math import sin,cos,pi,exp
from v20.story import starts
from motion import smooth
from v12.rig import rig,pose as ovens
from v13.rig import moving,pose as wash
north=('Gtray0','Gtray1','Sarm','Gdoor','Gb0','Gb1','Gwheel','Gseat','Ggrip','Gcord','Gchill','Gwater0','Gwater1','Gcloth','Hvent0','Hvent1','Hdoor','Hcan','Hwet','Hplant','Hfruit','Hbloom0','Hbloom1','Hherb','Sdoor','Sline0','Sline1','Sbody','Sthrow','Sback','Spillow','Sleg','Sbook','Scurtain','ROOF17shade','ROOF18shade')
def delta(name,t):
 k=name.split('_')[0]
 x=y=z=r=rz=ry=0;sx=sy=sz=1
 def f(a,b=1):return smooth((t-a)/b)
 if k=='ENTRY':x=(1.61 if name.startswith('ENTRY_0') else .81)*(f(4.15,1.6)-f(10,1.6))
 if k=='E15kit':x=.474*(f(17.26)-f(20))
 if k=='Hdoor':x=-1.28*(f(25)-f(64))
 if k=='Sdoor':y=1.13*(f(347)-f(351))
 if k=='Gdoor':y=1.13*(f(215)-f(240))
 if k.startswith('Hvent'):r=.74*(f(40,2)-f(67,2))
 if k=='Hplant':y=.622*f(49.5,2);z=.26*(f(49)-f(51.32))
 if k in ('Hcan','Hwet'):
    y=.622*(f(51.8)-f(54));z=.536*(f(51.27)-f(54.67))
    if k=='Hwet':sz=1+3.7*(f(52.4,.34)-f(53.65,.3))
 if k=='Hfruit':z=-6*f(62.2,.7)
 if k=='Hbloom0':
    a=f(57,1.1);x=5.78*a;y=-13.74*a;z=-.703*a;sz=1-.39*a;z+=.35*(f(56.6)-f(57.7))
 if k=='Hherb':
    a=f(265);x=1.366*a;y=-4.351*a;z=-.321*a;r=1.57*a;sx=sy=sz=1-.69*a
 if k.startswith('Gb'):
    sec=min(max(t-217,0),9 if k=='Gb0' else 15)
    y=-((sec*(.536 if k=='Gb0' else .806))%.107)
 if k in ('Gseat','Ggrip','Gwheel','Gcord'):
    a=max(0,min(7.5,t-227));u=.5-.5*cos(a*2*pi/2.5)
    if k=='Gseat':y=-.661*u
    if k=='Ggrip':y=-.734*u
    if k=='Gwheel':r=7*(a+min(1,max(0,t-234.5))*.52)
    if k=='Gcord':sy=1+.734*u/.52
 if k=='Gchill':z=-.622*(f(234)-f(238))
 if k.startswith('Gtray'):sy=1+.508*f(235.1+int(k[-1])*.56,.85)/.384
 if k.startswith('Gwater'):y=-.508*f(235.1+int(k[-1])*.56,.85)
 if k.startswith('S') and k not in ['Sdoor','Scurtain','Sbook']:
    a=max(0,t-352)
    th=.159*exp(-.051*a)*sin(a*2.141)*(1-smooth((a-15)/4))
    if k.startswith('Sline'):r=th
    else:
        y=2.14*sin(th);z=2.14*(1-cos(th))
        lean=.77*(f(352,4)-f(369,3))
        if k in ('Sback','Spillow'):r=lean
        if k=='Sleg':r=.77*lean
 if k=='Sarm':sx=.082+.918*f(372,1.83);sz=.19+.81*f(372,1.5)
 if k=='Sbook':r=.74*f(372,2);x=-1.018*f(372,2);y=-.12*f(372,2);z=.456*f(372,2)
 if k=="Scurtain":sy=1
 if name.startswith(rig):return ovens(name,max(0,t-271))
 if name.startswith(moving):
    if k=='L13clean':x=-.462*(f(199)-f(210))
    else:return wash(name,min(6.5,max(0,t-187)))
 return [0,0,0,x,y,z,r,rz,sx,sy,sz,ry]
def robot(t):
 if 192<=t<195:return 'hello',t-192
 if 324<=t<327:return 'hello',t-324
 if 338<=t<347:return 'carry',min(21,15+(t-338)*.75)
 return 'carry',min(21,max(0,t-196))



