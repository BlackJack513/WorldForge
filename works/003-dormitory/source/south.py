
group('07 | 生活服务 · 洗衣房和温泉')
slab(35,43,46,29,'b9dad4')
slab(44.5,19,27,18,'91bc71')
for i,t in enumerate(['理发','便利店','药房','维修']):
    stall(16+i*7.48,54,t,[rose,orange,mint,blue][i],1)
with at(27,40,.4):
    for j in range(3):
        y=j*5
        for i in range(12):
            x=(i-5.5)*2.24
            box(x,y,1.21,2.06,2,2.42,white)
            box(x,y-1.04,2.04,1.93,.1,.5,sea)
            box(x-.45,y-1.13,2.04,.65,.12,.22,ice)
            for r,c,d in [(.77,steel,1.1),(.65,air,1.16),(.52,blue,1.2)]:
                tube((x,-1+y,1),(x,y-d,1),r,c,16)
            if i%3==0:human(x,y-2.24,0,None,3)
    for j in range(2):
        y=-8+j*3.1
        for i in [-1,1]:box(12*i,y,1.91,.11,.12,3.82,steel)
        box(0,y,3.62,24,.088,.088,navy)
        for i in range(16):
            x=(i-7.5)*1.42
            c=choice(colors)
            box(x,y,2.78,.88,.084,1.69,c)
            box(x,y,3.24,1.29,.08,.49,c)
            box(x,y,2.07,.9,.097,.14,paper)
gate(27,28.92,'03   洗 衣 大 厅',blue)
with at(49,43,.4):
    box(0,0,.17,16,26,.34,wood)
    for k in [-1,1]:
        cyl(0,6*k,.67,5.17,.63,tan,28)
        cyl(0,6*k,1,4.61,.055,air,28)
        for i in range(6):
            a=tau/6*i
            cyl(3.96*cos(a),6*k+3.96*sin(a),1.21,.41,.43,skin,8)
            cyl(3.96*cos(a),6*k+3.96*sin(a),1.47,.36,.13,paper,8)
        for j in range(4):
            box(k*6.4,j*6-9,1.18,1.6,4,1.64,paper)
            for m in [-1,1]:
                cyl(k*6.4,j*6-9+m,2.07,.56,.12,blue)
                box(k*6.92,j*6-9+m,2.34,.13,.18,.66,steel)
    sign(0,12,3.12,'公共浴场',10,2.3,sea)
    for i in [-4,4]:box(i,12,1.04,.26,.26,2.08,ink)
with at(44.5,19,.4):
    for i in range(10):
        a=i*tau/10
        tree(10.42*cos(a),6.12*sin(a),R.uniform(3,6))
    cyl(0,0,.26,4,.52,paper,32)
    cyl(0,0,.53,3.58,.042,air,32)
    cyl(0,0,1.32,.31,1.8,paper)
    cyl(0,0,2.11,1.19,.35,sea,16,1.8)
    cyl(0,0,2.46,.21,.51,ice)
    for i in range(12):
        a=i*tau/12
        for j in range(8):
            def arc(k):
                t=k/8
                return (cos(a)*t*2.93,sin(a)*t*2.93,2.65+4*t-6*t*t)
            tube(arc(j),arc(j+1),.072,ice,6)
    for j in [-1,1]:
        bench(j*6,0,0,-j*D)
        human(j*5,1.5,0,None,j)
finish('南苑 · 三十六台洗衣机与浴场',a=pi)
group('08 | 工作区 · 办公与配送')
slab(-35,43,46,29,'cadecd')
slab(-44.5,19,27,18,'fabf64')
with at(-35,43,.4):
    for i in range(5):
        for j in range(5):
            x=(i-2)*8.6;y=(j-2)*4.54
            box(x,y,1.02,7.5,1.8,.19,wood)
            box(x,y+.81,1.35,7.5,.13,1.37,mint)
            for s in [-1,1]:
                box(x+3.53*s,y,.51,.14,1.73,1,steel)
            for k in [-2.4,0,2.4]:
                v=x+k
                box(v,y,1.43,.17,.15,.72,ink)
                box(v,y,1.85,1.41,.16,.92,ink)
                box(v,y-.09,1.85,1.27,.046,.78,choice([air,ice,blue,grape]))
                box(v,y-.57,1.14,.84,.31,.072,light)
                cyl(v,y-1.58,.4,.094,.8,navy)
                box(v,y-1.58,.78,.88,.81,.184,steel)
                box(v,y-1.93,1.29,.88,.17,1.13,navy)
                if R.random()<.26:human(v+.87,y-1.35,0,None,pi)
    box(0,12.82,3.15,42,.43,6.33,navy)
    sign(0,12.41,3.52,'共享工位     /     00:00 — 24:00',25.3,2.92,ink,sun)
    for i in [-1,1]:
        for j in range(6):
            box(i*(14+j*1.1),12.56,2.9,.69,.19,R.uniform(1.3,5),mint)
gate(-35,29,'04   工 作 中 心',orange)
for i in range(3):
    with at(-53+i*7,25,.4):
        box(0,0,2,6.82,2,4,navy)
        for l in range(5):
            for m in range(4):
                box((l-2)*1.31,-1.04,.51+m*.98,1.23,.14,.91,choice([gold,orange,paper]))
                box((l-2)*1.31+.36,-1.13,.51+m*.98,.18,.09,.09,ink)
        if not i:sign(0,-1.23,4.83,'快递驿站',6,1.65,ink)
        human(2,-2,.0,3,3.44)
        for j in range(10):
            x=(j%5)*1.36-2.83;y=-5-(j//5)*1.31
            h=R.uniform(.72,1.42)
            box(x,y,h/2,1.2,1.14,h,wood)
            box(x,y,h/2,.21,1.16,h+.05,paper)
            box(x+.39,y,h+.033,.28,.42,.05,white)
for i in range(3):
    with at(-53+i*7,14,.4):
        van(0,0,gold,D)
        human(-2.69,0,0,3)
finish('工位大厅 · 快递柜及货运站',a=pi)

