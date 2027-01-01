from math import sin,pi
def shot(name,sec,fov,a,b,c,d=None):
    return (name,sec,fov,a,b,c,d or b,0)
evening=[
shot('晚饭以后',5,58,(-.51,3.85,1.63),(2.54,.10,1.09),(1.55,3.32,1.51),(2.93,.07,1.10)),
shot('小满',5,43,(1.98,3.84,.84),(2.98,6.19,.57),(1.42,1.81,.993),(2.98,2.42,.46)),
shot('到沙发边',4,46,(3.92,.22,1.31),(2.91,2.79,.63),(3.58,.17,1.11),(1.78,1.87,.67)),
shot('两人躺榻',6,59,(3.95,2.55,1.96),(2.22,.21,.49),(4.07,.87,1.84),(2,.21,.55)),
shot('格栅',5,48,(1.94,1.15,1.19),(4.66,-.14,1.29),(1.68,.33,1.07),(4.64,-.17,1.26)),
shot('航行',5,39,(1.74,.03,1.08),(4.67,-.16,1.394),(2.33,-.03,1.12),(4.66,-.16,1.342)),
shot('你睡吧',4,48,(3.17,-.932,1.206),(1.376,.34,.771),(2.766,-.843,1.167),(1.393,.574,.711)),
shot('双叶',4,36,(2.136,1.905,1.171),(1.805,1.512,.776),(2.007,1.796,1.095),(1.825,1.512,.781)),
shot('留到明晚',5,51,(1.765,1.176,1.106),(4.601,-.176,1.237),(1.904,1.394,1.069),(4.474,-.334,1.031)),
shot('夜饮',4,53,(.536,1.77,.59),(2.98,3.01,.28),(1.239,2.51,.654),(3.14,5.74,.59)),
shot('池水',5,54,(1.865,.243,1.115),(2.86,-5.751,.953),(2.119,.186,1.129),(2.71,-6.95,.784)),
shot('又是黄昏',3,54,(2.119,.186,1.129),(2.71,-6.95,.784),(1.865,.243,1.115),(2.86,-5.751,.953)),
shot('接着看',5,47,(1.628,.512,1.159),(4.651,-.16,1.292),(1.916,.155,1.109),(4.67,-.16,1.32))]
def state(key,t,f):
    p=[0.,0.,0.];d=p.copy();sz=[1.,1.,1.];ry=rz=0.
    def k(a,b):return f((t-a)/(b-a))
    side=1 if '_L' in key else -1
    # Tuck the smaller table beside the hearth before unfolding.
    table=k(14,16)-k(59,60)
    leg=k(16,19.4)-k(56,59)
    door=k(20,22.2)-k(39.9,42.5)+k(54.6,56.4)
    tv=k(22,24)-k(38.2,39.9)+k(56.4,58)
    if key.startswith('DENleg'):
        d=[.833*f(leg*1.37),0,.148*f((leg-.73)/.27)]
    if key.startswith('DENback'):
        p=[1.13,0,.511];ry=-leg*(.72 if side<0 else .43)
    if key.startswith('DENmajor'):d=[.672*table,.17*table,0]
    if key.startswith('DENminor'):d=[.362*table,-.098*table,0]
    if key.startswith('DENmiddle'):d[2]=-.232*leg
    if key.startswith('DENbridge'):d=[.833*f(leg*1.37),0,.16*f((leg-.73)/.27)]
    if key.startswith('DENshutter'):
        p[1]=-.16+side*1.18;sz[1]=1-.942*door
    if key.startswith(('DENscreen','DENsail')):
        d[2]=-.18*tv
        if key.startswith('DENsail'):
            play=max(0,min(t-21,15)) if t<55 else 12+max(0,t-55)
            d[1]=.42*sin(play*.224)
    if key.startswith('DENflame'):
        p[2]=.208
        if t>0:sz[2]=1.+.068*sin(t*8+side+int(key[9]))-.43*tv
    if key.startswith('DENkey'):d[2]=.036*(k(35.2,35.7)-k(56,57))
    if key.startswith('DENlight'):d[2]=.025*(k(29,32) if side<0 else k(33,36))
    if key.startswith('DENpath'):d[2]=.04*(k(42+int(key[8])*.74,42.44+int(key[8])*.74)-k(47,48))
    if key.startswith(('DENrunner','DENcup')):
        travel=k(4.9,11)-k(44,49.6)
        d=[-1.171*(k(10.8,13.8)-k(40.1,43.6)),-4.464*travel,0]
        # Cut over the hand-off. At the next shot the cups rest on the armrests.
        if key.startswith("DENcup") and 14<=t<38:d=[1.361-2.98-side*.113,.24+side*1.272-6.51,.247]
    if key.startswith('DENlace'):
        p[0]=4.875*side;sz[0]+=3.84*(k(20,25)-k(38,42))
    return [*p,*d,0,rz,*sz,ry]
