# Four cantilevered programme decks on the 26th floor. Local origin on deck.
group('10 | 二十六层 · 悬挑平台')
for i,title in enumerate(('云端电竞馆','乒乓与台球','空中图书馆','社区服务站')):
    c=[grape,sea,wood,blue][i]
    box(0,0,-.79,40,17.8,1.38,navy)
    box(0,0,-.09,40,17.8,.18,[ash,'468a85',tan,light][i])
    box(0,-8.94,-.75,40,.12,.65,c)
    rail(0,-8.75,0,39.72)
    for j in (-1,1):
        with at(j*19.88,0,0,D):rail(0,0,0,17.6)
        tube((19.74*j,-8.7,-1),(24*j,12.4,24),.193,steel)
        tube((18*j,8,-1.35),(24*j,12.5,-13),.36,steel)
        box(j*9,6.56,2.31,.21,.23,4.62,steel)
        tree(17.84*j,6.33,4)
    sign(0,6.56,5.57,'26F    '+title,19.8,3.46,ink,sun)
    if i==0:
        for k in range(2):
            for j in range(10):
                x=(j-4.5)*3.64;y=2.38-6.6*k
                hue=rose if j<5 else mint
                box(x,y,.61,3.19,1.6,1.22,ink)
                box(x,y,1.19,3.24,1.62,.11,hue)
                box(x,y,1.42,.18,.16,.42,navy)
                box(x,y,2,2.1,.19,1.14,ink)
                box(x,y-.11,2,1.96,.05,.99,grape)
                for l in range(8):
                    h=R.uniform(.09,.79)
                    box(x-.84+l*.24,y-.15,1.56+h*.5,.177,.046,h,hue)
                box(x,y-.59,1.31,1.08,.36,.12,steel)
                box(x+1.37,y,1.98,.51,1,1.48,navy)
                for t in (-.3,.3):tube((x+1.37,y-.57,1.98+t),(x+1.37,y-.49,1.98+t),.203,hue,10)
                cyl(x,y-1.53,.36,.14,.71,ink)
                box(x,y-1.53,.71,.95,.96,.16,ink)
                box(x,y-1.98,1.36,1.03,.2,1.57,hue)
                box(x,y-2.09,1.4,.69,.12,1.3,ink)
                if j%2==1:human(x-.88,y-1.95,0,2,2.3)
        sign(0,6.33,2.29,'红 队     05    /    04     蓝 队',16.92,2.21,ink,ice)
    if i==1:
        for k in range(2):
            for j in range(5):
                x=(j-2)*7.3;y=2.61-7.22*k
                for m in (-1,1):
                    for n in (-1,1):box(x+m*1.39,y+n*.77,.47,.17,.17,.94,navy)
                    human(x+m*2.92,y,0,j+m,-D*m)
                box(x,y,1,4.42,2.44,.19,wood if k else white)
                box(x,y,1.1,4.3,2.32,.056,'289268' if k else blue)
                if k:
                    for a in (-2,0,2):
                        for b in (-1,1):cyl(x+a,y+b,1.14,.123,.07,ink)
                    for a in range(7):
                        cyl(x+R.uniform(-1.6,1.6),y+R.uniform(-.85,.85),1.224,.093,.19,choice(colors))
                    box(x,y+.92,1.22,3,.05,.06,tan)
                else:
                    box(x,y,1.33,.055,2.45,.46,navy)
                    box(x,y,1.21,4.3,.056,.046,paper)
                    cyl(x+1,y,1.34,.105,.21,gold)
    if i==2:
        for j in range(5):
            x=(j-2)*7.33
            box(x,3.15,1.85,6.32,.46,3.7,wood)
            for a in range(4):
                box(x,2.83,a*.9+.13,6.33,.88,.15,wood)
                for b in range(16):
                    h=R.uniform(.36,.71)
                    box(x+(b-7.5)*.374,2.69,a*.9+.21+h*.5,.325,.51,h,choice(colors+[paper,tan]))
            box(x,-3.7,.92,4.1,1.74,.16,wood)
            for side in [-1,1]:
                box(x+side*1.6,-3.7,.43,.13,1.55,.86,ink)
                bench(x,-3.7+1.53*side,0,pi if side<0 else 0)
                box(x+side*.96,-3.7,1.04,1.11,.69,.072,paper)
                box(x+side*.96,-3.7,1.08,.04,.69,.02,wood)
            human(x+2.43,-3.9,0,5,D)
            tree(x,0,2.64)
    if i==3:
        for j,t in enumerate(['医务室','咨询台','公共卫生间']):
            x=(j-1)*12.7
            box(x,3.5,2.32,11.86,.36,4.64,steel)
            sign(x,3.13,3.84,t,7.63,1.48,sea if not j else navy)
            for a in range(3):
                if j==2:
                    box(x+3.4*(a-1),.51,1.59,3.25,4.9,3.18,sea)
                    box(x+3.4*(a-1),-1.99,1.48,2.8,.13,2.94,light)
                    box(x+3.4*(a-1)+1,-2.1,1.5,.21,.08,.16,red if a else leaf)
                else:
                    human(x+(a-1)*2.91,.96,0,1 if j==0 else 0)
                    box(x+(a-1)*2.91,-.16,.61,2.92,1.36,1.22,white)
                    bench(x+(a-1)*2.91,-4,0,pi)
        sign(12.7,-2.12,3.93,'前方排队  3728 人',11.4,1.53,ink,gold)
        for j in range(7):human(6+j*1.23,-5.7,0,j,1.37)
    finish('空中平台 · '+title,(-46*sin(i*D),46*cos(i*D),65),i*D)
group('11 | 宿管广播')
for i,t in enumerate(['今日查寝    23671 / 100000','上铺换乘    请预留 45 分钟','熄灯倒计时    00:03:59','失物招领    左脚拖鞋 619 只']):
    sign(11.9,54.53,24.36,t,19.8,2.56,ink,sun)
    finish('公告栏 '+str(i),a=i*D)

