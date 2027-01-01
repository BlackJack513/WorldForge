from math import sin,cos,pi
def library_motion(key,t,starts,smooth):
    n,*tail=key.split('_');n=n[3:]
    i=-1 if tail[0]=='L' else 1
    p=[0,0,0];x=y=z=a=b=c=0;s=[1,1,1]
    def step(name,offset,d):return smooth((t-starts[name]-offset)/d)
    def pulse(name,begin,end,d):return step(name,begin,d)-step(name,end,d)
    join=step('并肩',1.96,3.38)
    tuck=step('并肩',.28,1.54)
    tilt=step('并肩',3.8,2.89)
    pop=step('唱片',.29,1.7)
    playing=step('落针',.08,1.29)
    high=pulse('案头',.17,4.48,2.46)
    yy=5.73+i*.926
    if n in ('SEAT','INSIDE','LEG','REST','HEAD','BOOK','ARM','LIGHT','HEAT','QUILT'):
        y=-i*.49*join
        if n=='INSIDE':z=-.315*tuck;p=[-11.22,yy-.492*i,.536];s=[1-.986*tuck]*3
        if n=='LEG':p=[-11.685,yy,.46];c=.61*tilt;z=-.033*tilt
        if n in ('REST','HEAD'):
            p=[-10.92,yy,.52];c=.332*tilt
        if n in ('ARM','BOOK'):
            ready=step('雨落',.12,1.71)
            if n=='BOOK':
                p=[-11.56,yy,.915]
                y+=.436*ready if i<0 else 0
            else:p=[-10.992,yy+i*.494,.716]
            s=[1-.997*(ready if i>0 else 0)]*3
            if n=="ARM" and i<0:s[1]=1+.883*ready
        if n=='QUILT':p=[-11.463,yy,.57]
        if n=='HEAT':p=[-11.22,yy,.14]
    if n=='TABLE':p=[-11.4,5.73,.022];s=[1-.98*tuck]*3
    if n=='CUP':
        u=step('茶歇',3.38+.24*i,2.69)
        x=(-3.707-.271*i)*u;y=(2.273+1.42*i)*u-i*.49*join;z=.364*sin(u*pi)-.146*u
    if n=='DOOR':y=1.34*pulse('雨落',.34,3.94,1.92)
    if n=='EMBER':p=[-11.34,8,.25];s[2]=1+(.259*sin(8*t)+.174*sin(11*t))*step('书房',0,1)
    if n=='COVER':p=[-10.66,3.077,1.066];a=1.18*pop
    if n=='TONE':p=[-10.464,3.199,1.15];b=.384*playing;z=.026*sin(pi*playing)
    if n=='LP':
        p=[-10.716,3.321,1.105];u=pulse('唱片',2,3.19,1.13);x=.39*u;z=.195*u
        b=-3.49*max(0,t-starts['落针'])
    if n=='SLEEVE':z=.139*pulse('唱片',1.36,3.72,.87)
    if n=='VOL':p=[-11.325,3.568,1.02];c=1.28*playing
    if n=='VU':p=[-11.325+.112*i,3.533,1.006];c=playing*(.36*sin(11*t+i)+.212*sin(23*t))
    if n=='POT':
        u=pulse('茶歇',.08,2.77,1.02);c=.582*pulse('茶歇',.94,2.34,.48)
        p=[-8.084,3.328,1.111];x=.475*u;y=.129*u;z=.164*u
    if n=='POUR':p=[-7.609,3.457,1.002];s[2]=1+19.5*pulse('茶歇',1.21,2.55,.19)
    if n=='GRIND':p=[-8.649,3.318,1.414];b=step('茶歇',0,1.6)*pi*4
    if n in ('WORK','PC','PEN'):
        z=.341*high if i<0 else 0
        if n=='PC':
            p=[-7.807+i*.834,6.198,.817];a=1.725*pulse('书房',-.88,2.34,1.46)
        if n=='PEN':y=-.31*pulse('案头',.31,2.42,.96)
    if n=='LADDER':x=1.441*step('藏书',0,3.89)
    if n=='PULL' and tail[0]=='5':y=-.242*pulse('藏书',1.98,4.23,1.23)
    if n=='CLOCK':p=[-5.372,6.83,2.58];a=t*.011
    if n=='HOUR':p=[-5.384,6.83,2.58];a=t*.00092
    return [*p,x,y,z,a,b,*s,c]
