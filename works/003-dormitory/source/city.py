# plaza, elevated railway, clock
def tree(x,y,h=4,z=0):
    with at(x,y,z):
        cyl(0,0,.22,h*.36,.44,paper,10)
        cyl(0,0,.46,h*.33,.06,sea,10)
        cyl(0,0,h*.33,h*.049,h*.66,wood,7)
        for i in range(3):
            a=i*2.1
            u,v=cos(a)*h*.16,sin(a)*h*.16
            c=choice(['43a77b','308761','6cbd65','9bce59','14967a'])
            t=h*(.58+i*.114)
            cyl(u,v,t,h*.14,.28*h,c,7,.256*h)
            cyl(u,v,t+.268*h,.256*h,.256*h,c,7,.08*h)
def bench(x,y,z=0,a=0):
    with at(x,y,z,a):
        for i in [-.86,.86]:box(i,0,.25,.12,.63,.5,navy)
        for j in range(3):box(0,.22*(j-1),.53,2.25,.18,.12,tan)
        box(0,.29,.84,2.25,.12,.38,wood)
def rail(x,y,z,w):
    box(x,y,z+.96,w,.1,.115,navy)
    box(x,y,z+.51,w,.063,.06,fog)
    n=int(w/2)+1
    for i in range(n+1):box(x-w*.5+i*w/n,y,z+.49,.084,.084,1,steel)
def van(x,y,c,a=0):
    with at(x,y,0,a):
        box(0,0,.51,1.92,3.89,.44,ink)
        box(0,.64,1.52,2.12,2.87,1.94,c)
        box(0,-1.54,1.09,1.89,1.42,.96,paper)
        box(0,-1.46,1.73,1.84,1.33,.76,navy)
        box(0,-1.46,2.16,1.9,1.46,.16,c)
        box(0,-2.23,.92,1.72,.08,.21,ink)
        for i in [-1,1]:
            box(i*.63,-2.29,.92,.41,.064,.13,sun)
            box(i*.951,-1.56,1.73,.11,.09,.76,paper)
            box(i*1.07,.63,1.55,.05,2.86,.42,paper)
            for j in [-1.52,1.39]:
                tube((i*.83,j,.415),(i*1.09,j,.415),.415,ink,12)
                tube((i*1.09,j,.415),(i*1.106,j,.415),.235,fog)
group('02 | 城市地面 · 中央十字街')
box(0,0,-1,186,186,1.6,ink)
box(0,0,-.12,121,121,.24,'9fb3b6')
for i in range(4):
    with at(0,0,0,i*D):
        box(0,35,.015,12,50,.03,steel)
        for j in [-1,1]:
            box(j*5.68,35,.045,.15,50,.03,gold)
            for y in range(10,60,3):box(j*2.65,y,.041,.11,1.6,.02,paper)
            for y in (18,26,37,46,55):
                tree(j*7.8,y,R.uniform(3.3,5.4))
                for k in range(2):human(j*6.4,y+k*.83,0,None,R.random()*tau)
            for y in (23,33,52):
                for l in range(6):box(j*(l+.5)*.85,y,.052,.46,2.3,.035,paper)
        van(-2.1,40+i*2,choice(colors))
        van(2.16,18+i*4,choice(colors),pi)
        for n in range(4):
            with at(0,0,0,.46+n*.21):
                tree(0,18,R.uniform(3,6))
                bench(0,21,0,pi)
                human(0,15.1,0,None,i)
                human(0,24.7,0,None,-i)
finish('班车道 · 行道树与口袋公园')
group('03 | 上下铺环线')
for r,w,z,h,c in [(29,4,8,.8,navy),(29,4.1,8.33,.27,light),(31.035,.085,8.1,.21,gold),(27,.095,8,.23,orange),(28,.16,8.55,.18,ash),(30,.16,8.55,.18,ash)]:
    hoop(0,0,z,r,w,h,c,128)
for i in range(20):
    with at(0,0,0,i*tau/20+pi/20):
        box(0,29,3.8,1.12,1.65,7.6,light)
        box(0,29,1,1.25,1.82,1.95,steel)
        box(0,29,1.93,1.26,1.86,.26,gold)
        box(0,29,7.16,2,3.8,.88,ash)
        for j in [-1,1]:tube((0,29,5),(j*2,29,7.3),.23,light)
finish('环形双轨 · 桥墩')
for idx,angle in enumerate((.62,3.98)):
    c=[red,mint][idx]
    for i in range(5):
        with at(0,0,0,angle+i*.255):
            with at(0,28.79,8.65):
                box(0,0,.19,6.67,2.6,.38,ink)
                box(0,0,.93,6.83,3.07,1.1,c)
                box(0,0,1.97,6.83,2.98,1.34,ink)
                box(0,0,2.84,6.83,3.04,.61,paper)
                box(0,0,3.15,6.72,2.76,.12,c)
                box(0,0,3.34,3,1.6,.29,ash)
                for j in [-1,1]:
                    box(0,j*1.54,1.14,6.81,.06,.14,paper)
                    for l in range(5):
                        box((l-2)*1.31,j*1.506,1.96,1.12,.04,.94,choice([air,ice,'3c8eaa']))
                    box(-1.32,j*1.533,1.37,1.34,.11,2.31,paper)
                    box(-1.32,j*1.60,1.87,.94,.04,.97,navy)
                    box(-1.32,j*1.63,1.37,.055,.03,2.28,ink)
                    if (i==0 and j==1) or (i==4 and j==-1):
                        for l in [-1,1]:box(j*3.421,l*.975,.91,.07,.51,.27,sun)
                for l in (-1,1):box(l,0,3.51,.14,1.64,.12,steel)
    finish(['橘红 · 上铺号','薄荷 · 下铺号'][idx])
for i in (0,2):
    for r,w,z,h,c in [(24.5,4.5,8,.96,steel),(24.5,4.54,8.51,.09,tan),(26.45,.23,8.59,.065,gold),(24,4,12.06,.38,orange)]:
        hoop(0,0,z,r,w,h,c,24,D-.44,.88)
    box(0,15.72,8,6,14.1,1,light)
    for j in [-1,1]:
        with at(j*2.9,15.72,8.5,D):rail(0,0,0,14)
    for j in range(-4,5):
        with at(0,0,0,.1*j):
            box(0,22.75,10.2,.17,.2,3.5,steel)
            human(.73,24.72,8.58,None,-j)
            if j%2==0:human(0,23.65,8.58,None,j)
    with at(0,0,0,pi):sign(0,-26.08,11.29,'上铺站' if i==0 else '下铺站',5.6,1.42,ink,sun)
    finish('高架站台 '+str(i),a=i*D)
group('04 | 宿管钟楼 · 车站')
for z,r,h,c in [(.19,13,.38,navy),(.46,12.52,.22,tan),(2.6,9.65,4,sea),(4.6,11.4,.4,ink),(4.97,11.4,.27,sun),
                (6.5,8.2,3,blue),(8,10,1,navy),(8.35,10.07,.22,orange),(10,5.6,3.2,sea),(11.86,6,.57,paper),
                (13,4.7,2.2,red),(14.4,5.6,.63,navy),(15,5.3,.68,orange),(24,5.69,.74,ink),(24.54,5.83,.34,sun),(25,5.46,.6,red)]:
    cyl(0,0,z,r,h,c,48)
for i in range(40):
    with at(0,0,0,i*tau/40):
        box(0,9.6,2.55,.22,.45,3.9,paper)
        box(0,8.2,6.49,.155,.26,2.71,navy)
        if i%10 not in (0,1,9):
            box(0,9.84,2.61,1.24,.08,1.65,choice([air,sun,ice]))
            human(0,11.04,.57,None,i)
            box(0,9.9,9,.09,.09,1,navy)
for i in (0,1):hoop(0,0,9.51,9.9,.09,.08,navy,32,-1.25+i*pi,2.5)
box(0,0,19.5,8,8,8.4,red)
for i in range(4):
    with at(0,0,0,i*D):
        sign(0,-5.66,12.99,['十万人宿舍','DORM  003','中央车站','DORM  003'][i],10.4,2.23,ink,sun)
        sign(0,-10.98,3.51,['宿管中心','问讯处','服务台','售票处'][i],6.52,1.65,navy,white)
        for j in [-1,1]:
            box(j*3.83,-3.9,19.48,.35,.35,8.4,gold)
            box(j*3.2,-10.8,2.02,.25,.25,3.05,navy)
        for y,r,c in [(-4.32,3.57,ink),(-4.52,3.31,gold),(-4.72,3.11,paper)]:
            tube((0,y+.38,19.48),(0,y,19.48),r,c,48)
        for j in range(12):
            a=j*pi/6
            tube((2.55*sin(a),-4.8,19.48+2.55*cos(a)),(2.89*sin(a),-4.8,19.48+2.89*cos(a)),.101,ink,6)
        for a,l in [(-pi/3,1.7),(pi/3,2.36)]:
            tube((0,-4.85,19.48),(l*sin(a),-4.85,19.48+l*cos(a)),.143,ink)
        tube((0,-4.84,19.48),(0,-5,19.48),.29,red,12)
cyl(0,0,26.68,5.24,2.84,sea,32,2.5)
cyl(0,0,28.31,2.54,.54,navy,24)
cyl(0,0,29.37,1.33,1.65,sun,16)
cyl(0,0,30.33,1.61,.4,red,16)
cyl(0,0,32.26,.16,3.67,ink)
box(1.41,0,33.17,2.8,.11,1.66,red)
label(1.41,-.06,33.17,'003',2,paper)
finish('四面钟 · 总站与宿管中心')
def slab(x,y,w,d,c):
    box(x,y,.16,w,d,.32,navy)
    box(x,y,.36,w-.28,d-.28,.08,c)
def stall(x,y,t,c,items=0):
    with at(x,y,.4):
        box(0,1.86,1.84,6.82,.34,3.68,c)
        box(0,0,.49,6.86,4,.98,wood)
        box(0,-1.33,1.135,7,1.42,.26,paper)
        box(0,-2.04,.64,6.8,.11,.7,c)
        for i in [-1,1]:
            box(i*3.35,0,1.87,.17,4,3.74,navy)
            cyl(i*2.8,-2.49,2.94,.332,.76,red,10)
            cyl(i*2.8,-2.49,2.54,.2,.1,gold)
        for i in range(10):
            color=c if i%2 else paper
            box(-3.15+i*.7,-.36,3.95,.7,4.87,.32,color)
            box(-3.15+i*.7,-2.75,3.57,.699,.14,.54,color)
        sign(0,-2.901,4.38,t,4.79,1.4,ink,white)
        for i in range(6):
            x=(i-2.5)*.89
            if items==0:
                cyl(x,-1.28,1.39,.235,.27,paper,8,.369)
                cyl(x,-1.28,1.56,.314,.078,choice([gold,orange,red,leaf]),8)
            else:box(x,-1.28,1.61,.67,.76,.69,choice(colors))
def gate(x,y,t,c):
    for i in [-1,1]:
        box(x+6.24*i,y,3.53,.48,.57,7.06,ink)
        box(x+6.24*i,y,1.1,.67,.79,2.2,c)
    box(x,y,6.89,14.7,.61,2.96,c)
    sign(x,y-.37,6.89,t,13.97,2.56,navy,paper)
for section in ['north','south','sky']:
    exec((ROOT/('source/'+section+'.py')).read_text('utf8'))

