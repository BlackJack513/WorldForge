def pots(x,y):
    box(x,y,1.24,4,1.64,.17,wood)
    for j in [-1,1]:
        box(x+1.52*j,y,.85,.23,1.35,.84,steel)
        bench(x,y+j*1.37,.4,pi if j<0 else 0)
        for k in range(3):
            cyl(x+(k-1)*1.34,y+j*.47,1.345,.235,.06,paper)
            cyl(x+(k-1)*1.34,y+j*.47,1.392,.166,.048,choice([red,leaf,gold]))
    cyl(x,y,1.43,.407,.205,ink)
    cyl(x,y,1.545,.364,.03,red)
group('05 | 一食堂 · 夜市')
slab(-35,43,46,29,tan)
slab(-44.5,19,27,18,'cb8570')
for i,t in enumerate(['砂锅粉','烤肉饭','麻辣烫','面馆','包子铺','奶茶']):
    stall(-54+i*7.5,54,t,[red,sea,orange,blue,red,mint][i])
for i in range(7):
    for j in range(3):pots(-54+i*6.25,32+j*5.56)
for i in range(2):
    for j in range(12):
        x=-54+j*3.42;y=47.9+i*2
        cyl(x,y,1,.37,1.2,navy)
        box(x,y,1.65,3.42,1.15,.33,steel)
        for k in (-.81,.81):
            cyl(x+k,y,1.85,.43,.09,paper)
            cyl(x+k,y,2.03,.29,.31,choice(colors),10,.395)
    for j in range(18):human(-53+j*2.14,46+i*4.97,.4,None,R.random()*tau)
for i in range(3):
    x=-51+i*17.7
    for y in (30,50):box(x,y,4.63,.26,.26,8.51,navy)
    box(x,40,8.85,.21,20.4,.21,ink)
    for k in range(10):
        y=31+2*k
        cyl(x,y,8.24,.37,.96,red if k%2 else gold)
        cyl(x,y,7.72,.25,.1,sun)
gate(-34,29,'01   万 人 食 堂',red)
for i in range(3):
    with at(-44,19,.4,i*tau/3):
        with at(0,4.5):
            cyl(0,0,1.84,.074,3.68,ink)
            for k in range(10):
                a=k*tau/10
                geo([(0,0,3.68),(1.98*cos(a),1.98*sin(a),2.82),(1.98*cos(a+.629),1.98*sin(a+.629),2.82)],[(0,1,2),(2,1,0)],[red,mint,gold][i] if k%2 else paper)
            cyl(0,0,.8,1.61,.22,paper)
            cyl(0,0,.4,.15,.8,steel)
            for j in range(5):cyl(2*cos(j*tau/5),2*sin(j*tau/5),.29,.34,.58,orange)
with at(-54,19,0,D):
    for i,t in enumerate(('串串','宵夜')):stall(i*7.5-3.75,0,t,red if i else sea)
for i in range(8):human(-34,13+i*1.6,.4,None,i)
for i in range(6):human(-19-i*4.4,40,.4,None,.4*i)
finish('旋转菜带 · 21 桌火锅与八个档口')
group('06 | 体育公园 · 娱乐')
slab(35,43,46,29,sea)
slab(44.5,19,27,18,'44406c')
with at(28.2,43,.4):
    box(0,0,.026,29,16,.05,orange)
    for i in [-1,1]:
        box(i*11.19,0,.069,5.56,5,.044,red)
        box(i*14,0,.09,.12,15.12,.052,white)
        box(0,i*7.5,.09,28,.12,.05,white)
        hoop(i*8.48,0,.11,1.82,.104,.05,white,32)
        for j in [-1,1]:box(i*11.2,j*2.5,.12,5.55,.106,.04,paper)
        hoop(i*12.8,0,.15,6.73,.12,.036,paper,48,(pi if i==1 else 0)-D,pi)
        box(i*14.62,0,1.78,.21,.26,3.56,ink)
        box(i*13.98,0,3.45,1.54,.17,.19,ink)
        box(i*13.12,0,3.64,.12,2,1.43,paper)
        hoop(i*12.68,0,3.1,.36,.075,.11,red,14)
        cyl(i*12.68,0,2.84,.235,.42,light,10,.345)
        for j in range(3):
            box(0,i*(8.72+j*1.17),.44+j*.3,26,1.16,.88+j*.6,steel)
            for k in range(14):box((k-6.5)*1.81,i*(8.72+j*1.17),.94+j*.6,1.56,.75,.15,choice([mint,air,blue]))
    hoop(0,0,.11,1.8,.096,.044,white,32)
    box(0,0,.09,.12,15,.036,white)
    for i in range(10):human(R.uniform(-10,10),R.uniform(-6,6),.08,4 if i%2 else 0,i)
    cyl(3,1,.39,.23,.42,wood)
gate(27,29,'02   室 友 联 赛',mint)
with at(50,43,.4):
    box(0,0,.12,12,26,.24,white)
    box(0,0,.265,11,24,.066,'26c5ec')
    for k in range(4):
        x=(k-1.5)*2.61
        box(x,0,.31,.14,21,.023,blue)
        box(x,-12.28,.61,1.3,1,.84,navy)
        box(x,-12.28,1.08,1.4,1.11,.14,white)
        if k!=3:
            for i in range(24):box(x+1.3,i-11.5,.37,.18,.96,.135,red if i%2 else paper)
        hoop(x,choice([-7,-1,4,8]),.44,.57,.24,.23,choice(colors),16)
finish('全场对抗 · 看台与泳池')
with at(44,19,.4):
    box(0,7.4,4.54,23,.61,9.08,ink)
    box(0,7,4.55,21,.24,7.61,grape)
    for k in range(21):box(k-10,6.81,2.41,.96,.12,R.uniform(.51,3.24),navy)
    tube((5.5,6.81,5.79),(5.5,6.68,5.79),1.37,gold,24)
    label(-1.5,6.64,5.64,'露天电影院',9,paper)
    for j in range(4):
        for i in range(8):
            x=(i-3.5)*1.67;y=2-j*1.96
            box(x,y,.39,1.42,1.28,.78,red)
            box(x,y-.55,.92,1.42,.33,1.29,rose)
    for i in [-1,1]:
        with at(i*10,-1,0,-i*D):
            for j in range(6):
                x=(j-2.5)*1.86
                c=choice(colors)
                box(x,0,1.29,1.66,1.48,2.58,c)
                box(x,-.772,1.72,1.4,.12,1.1,ink)
                box(x,-.84,1.72,1.18,.045,.86,air)
                box(x,-.84,1.09,1.7,.84,.22,navy)
                cyl(x,-1.12,1.28,.086,.23,red)
                if j%2:human(x,-1.74,0,2,pi)
finish('星空影院与街机巷')

