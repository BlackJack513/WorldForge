from math import *
def ease(x):
 t=max(0,min(1,x));return t*t*(3-2*t)
cuts=[0,65,127,226,293,350,450]
def camera(j,pose):
 if j>=450:
    t=(j-450)/149
    x,y,z=pose['head'][0]
    a=(x-.014,y-.05,z+.006)
    az=.02+.17*ease(t)
    return (a[0]+2.3*sin(az),a[1]-2.3*cos(az),a[2]+.016),a,13.02-.91*sin(pi*t)**2
 def blend(a,b):return [x+(y-x)*u for x,y in zip(a,b)]
 i=next(i for i in range(6) if j<cuts[i+1])
 u=(j-cuts[i])/(cuts[i+1]-cuts[i]-1);u=.41*u+.59*ease(u)
 x,y,z=pose['head'][0]
 if i==0:return blend((-1.009,-1.29,1.145),(-.825,-1.11,1.175)),(0,1.157,.864),34
 if i==1:return blend((2.295,-1.034,.943),(2.207,-1.32,1.034)),(0,1.037,.795+.14*ease((j-80)/38)),43
 if i==2:return blend((2.41,-2.008,1.101),(2.92,-1.565,.932)),(0,.47+(y-.82)*.775,.912),43.6
 if i==3:return blend((-1.111,-3.017,1.413),(-1.131,-2.832,1.299)),(0,-1.73,1.252-.22*ease((j-230)/60)),46
 if i==4:return blend((.365,-2.665,1.185),(.359,-2.611,1.248)),(0,-1.891,.818+.212*ease((j-314)/37)),36
 return blend((.571,-3.37,1.526),(.059,-2.743,1.618)),(x,y-.091,z-.136+.147*ease((j-351)/80)),32-11.6*u

