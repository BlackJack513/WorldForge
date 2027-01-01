"""万人食堂 | 一层通厅，米制。四区各 5 组，每组 50 张十人桌。"""
import bmesh
R=random.Random(10000)
choice=R.choice
B=-34
wine='a52b23'; jade='10685e'; dark='163442'; butter='ffd68a'
peach='ffc482'; brass='dd9941'; tile='f2deb8'; cyan='50caba'
glow='ffed9a'; coral='fe5734'; coral2='da3e21'
palette=[coral,'139685','4179c0','e69420']
# Connected details of three tables and nearby passers-by make room for the lift landing.
old=bpy.data.objects['旋转菜带 · 21 桌火锅与八个档口']
assert len(old.data.vertices)==28069,'Previously edited hot pot floor. Check the lift footprint.'
bm=bmesh.new()
bm.from_mesh(old.data)
seen=set(); cut=[]
for v in bm.verts:
    if v in seen:continue
    part={v}; q=[v]
    while q:
        t=q.pop()
        for e in t.link_edges:
            n=e.other_vert(t)
            if n not in part:part.add(n);q.append(n)
    seen.update(part)
    if all(-44.5<p.co.x<-25 and 35.5<p.co.y<40.9 for p in part):cut.extend(part)
    # Move the centre lantern strand clear of the new sign.
    if all(-33.8<p.co.x<-32.8 and p.co.z>.38 for p in part) and max(p.co.z for p in part)>7.55:
        for p in part:p.co.x+=8.26
bmesh.ops.delete(bm,geom=cut,context='VERTS')
bm.to_mesh(old.data);bm.free()
old.name='首层 · 火锅与夜市'
group('12 | 首层 · 万人食堂直达梯')
def lifts():
    for i in range(4):
        with at((i-1.5)*3.18,0):
            box(0,0,2,3.16,3.19,4,jade)
            box(0,-1.62,1.64,2.64,.11,3.28,ink)
            for s in [-1,1]:
                box(s*.574,-1.712,1.51,1.103,.12,3,air)
                box(s*.57,-1.798,2,.62,.066,1.12,steel)
                box(s*1.37,-1.72,1.22,.18,.12,.46,gold)
            sign(0,-1.71,3.61,'0'+str(i+1),1.2,.57,ink,sun)
    box(0,0,4.21,13.4,4.19,.42,coral)
    box(0,-2.11,4.27,13.3,.12,.15,sun)
with at(-35.23,37.85,.4):
    lifts()
    sign(0,-1.5,5.4,'B1   万人食堂直达梯',13.2,2.12,dark,glow)
    for x in (-5.5,5.5):box(x,0,5.3,.24,3,1.96,wine)
finish('食堂入口 · 四部直达梯')
def out(name):
    return finish('B1_'+name,(0,0,B))
def lantern(x,y,z,r,c=coral):
    for h,a,b in [(-.75,.49,.81),(-.45,.81,1),(-.15,1,1),(.15,1,1),(.45,1,.81),(.75,.81,.49)]:
        cyl(x,y,z+h*r,a*r,.3*r,c,12,b*r)
    for s in (-1,1):cyl(x,y,z+s*.92*r,.49*r,.12*r,gold,12)
    cyl(x,y,z-1.26*r,.087*r,.59*r,gold,6)
def plant(x,y,h):
    with at(x,y):
        cyl(0,0,.43,.76,.86,tile,10,.99)
        cyl(0,0,.88,.96,.09,jade)
        cyl(0,0,h*.39,.137,h*.78,wood,7)
        for i in range(6):
            a=tau*i/6
            r=h*.205
            u,v=cos(a)*r*.78,sin(a)*r*.78
            z=h*(.68+.05*(i%3))
            c=choice([leaf,'91bf49','349263','49ac77'])
            cyl(u,v,z,r*.72,r,c,7,r)
            cyl(u,v,z+.91*r,r,.82*r,c,7,r*.27)
def guest(x,s,role):
    # Local +Y is the diner's back. Hands rest above the tray.
    with at(x,s*.786,0,0 if s==1 else pi):
        coat=[sea,rose,gold,blue,paper,grape,red,leaf][role]
        hair=choice([ink,'793727','351d28',navy])
        for n in (-1,1):
            box(n*.088,-.133,.51,.146,.419,.144,navy)
            box(n*.088,-.27,.29,.131,.13,.38,steel)
            box(n*.088,-.332,.078,.15,.242,.149,ink)
            box(n*.211,-.05,.826,.091,.19,.234,coat)
            box(n*.211,-.204,.848,.083,.29,.085,skin)
            box(n*.211,-.35,.861,.093,.108,.093,skin)
        box(0,0,.792,.35,.279,.47,coat)
        box(0,-.02,1.195,.35,.319,.33,skin)
        box(0,-.003,1.36,.387,.354,.132,hair)
        box(0,.118,1.215,.387,.117,.263,hair)
        for n in (-1,1):box(n*.078,-.187,1.21,.028,.018,.042,ink)
        if role in (1,5):
            for n in [-1,1]:box(n*.18,.085,1.15,.08,.15,.339,hair)
            box(0,.178,1.302,.18,.137,.131,rose)
        if role in (2,3):
            box(0,-.048,1.408,.407,.46,.052,coat)
            box(0,0,1.465,.375,.317,.098,coat)
def tray(x,s,k):
    with at(x,s*.275,.799,0 if s==1 else pi):
        box(0,0,.019,.576,.416,.038,sea if k%2 else wine)
        box(.023,0,.04,.48,.37,.015,light)
        for u in [-.266,-.236]:box(u,0,.061,.014,.346,.018,wood)
        if k%3:
            cyl(.104,0,.077,.146,.061,white,10)
            cyl(.104,0,.126,.123,.041,paper,10,.085)
            for j in range(2):
                box(-.102,j*.174-.087,.077,.157,.15,.056,leaf if j else orange)
                for n in range(3):
                    box(-.15+.046*n,j*.174-.088,.118,.034,.103,.029,lime if j else red)
        else:
            cyl(0,0,.126,.117,.153,paper,12,.18)
            cyl(0,0,.205,.149,.015,orange,12)
            cyl(.061,.04,.224,.067,.027,paper,9)
            cyl(.062,.041,.24,.038,.015,gold,9)
            for j in range(4):box(-.08,-.075+j*.048,.224,.069,.03,.023,leaf)
def table(c,k):
    # Ten separate seat pads with stems, foot plates and curved colour blocks.
    box(0,0,.755,3.82,1.08,.086,'e7a967' if k%2 else 'ffd79f')
    box(0,0,.68,3.72,.96,.08,wood)
    for x in [-1.22,0,1.22]:
        box(x,0,.34,.11,.64,.67,steel)
        box(x,0,.034,.31,.9,.067,navy)
    box(0,0,.817,3.78,.052,.038,c)
    occupied=R.sample(range(10),[2,4,6,3][k])
    for i in range(10):
        s=1 if i<5 else -1
        x=(i%5-2)*.746
        y=s*.79
        box(x,y,.032,.31,.328,.064,navy)
        box(x,y,.234,.084,.084,.383,steel)
        box(x,y,.435,.484,.442,.08,c)
        box(x,s*.99,.604,.454,.063,.323,c)
        if i in occupied:
            guest(x,s,R.randrange(8))
            tray(x,s,i+k)
        elif (i+k)%4==0:tray(x,s,i)
    for x in (-1.82,1.82):
        cyl(x,0,.916,.062,.236,red,8)
        cyl(x,0,1.05,.04,.04,gold,8)
        box(x+.17*(-1 if x>0 else 1),0,.869,.163,.123,.14,paper)
    return occupied
group('13b | 午高峰 · 加座住户')
rush=col
group('13 | B1 · 四区一万席')
row0=[7.55,22.45,42,56.95,71.9]
directions=[(-1,1),(1,1),(1,-1),(-1,-1)]
for q,(sx,sy) in enumerate(directions):
    letter='ABCD'[q]
    col=bpy.data.collections['13 | B1 · 四区一万席']
    kinds=[]
    for k in range(4):
        taken=table(palette[q],k)
        normal=mesh('十座一桌 '+letter+str(k))
        for n in range(10):
            if n in taken:continue
            x=(n%5-2)*.746
            s=1 if n<5 else -1
            guest(x,s,R.randrange(8))
            if (n+k)%4!=0:tray(x,s,n)
        kinds.append((normal,mesh('午高峰 '+letter+str(k)),len(taken)))
    for g,first in enumerate(row0):
        for r in range(5):
            for j in range(10):
                pos=(sx*(17+5.4*j+(2 if j>=5 else 0)),sy*(first+2.8*r),B+.019)
                num=g*50+r*10+j+1
                name='%s%d_%03d'%(letter,g+1,num)
                normal,extra,count=choice(kinds)
                o=put('B1_TABLE_'+name,normal,pos,choice([0,pi]))
                o['diners']=count
                o['seats']=10
                o['first_seat']=q*2500+(num-1)*10+1
                regular=col
                col=rush
                p=put('B1_RUSH_'+name,extra,pos,o.rotation_euler.z)
                p['diners']=10-count
                col=regular
group('14 | B1 · 餐厅地面与分流')
box(0,0,-.91,186,186,1.78,dark)
box(0,0,-.025,184,184,.05,'d2c5aa')
for q,(sx,sy) in enumerate(directions):
    c=palette[q]
    for g,y in enumerate(row0):
        for x in (27.8,56.8):
            box(x*sx,sy*(y+5.6),.006,26.51,13.51,.012,'989882')
            box(x*sx,sy*(y+5.6),.014,26.21,13.31,.009,'ece0c9')
            for i in (-1,1):box(x*sx+i*12.91,sy*(y+5.6),.025,.174,13.31,.015,c)
    for i in (12.35,72.55):box(i*sx,sy*45,.016,.194,82,.018,c)
    for j in range(5):
        for x in [14.27,70.35]:
            y=(row0[j]+5.6)*sy
            box(x*sx,y,2,.18,.28,4,navy)
            for a in (0,pi):
                with at(x*sx,y,4,a):
                    sign(0,-.128,0,'ABCD'[q]+str(j+1),2.05,1.37,c,white)
            cyl(x*sx,y,4.862,.194,.38,glow)
    for j in range(14):box(6.1*sx,(j*5+14)*sy,.018,.158,2,.022,paper)
    for i in range(17):box((16+i*4.18)*sx,sy*4.75,.018,2.6,.156,.022,c)
out('彩带分区与桌号')


group('15 | B1 · 落客厅与传菜')
with at(-35.23,37.85):
    lifts()
    box(0,0,18.22,12.86,3.34,27.56,steel)
    for j in range(4):
        x=(j-1.5)*3.18
        box(x,-1.72,18.22,2.68,.19,27.4,dark)
        box(x,-1.86,18.22,.19,.11,27.4,glow)
        box(x,-1.95,9+j*4,2.36,.46,2.75,cyan)
    sign(0,-2.22,5.58,'A 区   /   火锅街直达',13.2,2.23,dark,glow)
out('火锅街直达梯')
# Passenger lifts under the corner transfer galleries of the bed racks.
for sx,sy in directions:
    with at(sx*79.2,sy*65.98,0,D*sx):
        lifts()
        box(0,0,18.22,13.04,3.42,27.56,steel)
        for x in (-5.6,5.6):
            box(x,-1.73,18.22,.19,.1,27.56,glow)
        sign(0,-2.32,5.35,'宿舍换乘   01 — 50F',13.24,2.12,dark,sun)
out('四角换乘梯厅')
# Texture-free trays and cook line; one linked eight-metre counter per window.
stalls=[]
for i,c in enumerate(palette):
    box(0,.67,1.95,8.28,3.1,3.9,steel)
    box(0,-.91,2.2,7.84,.2,2.25,ink)
    box(0,-1.5,.15,8.28,1.32,.3,steel)
    for x in [-2.31,0,2.31]:
        human(x,-1.66,.3,7)
        cyl(x,-1.66,2.18,.28,.32,white)
        cyl(x,-1.66,2.35,.341,.21,paper)
        box(x,-1.84,1.28,.39,.05,.41,c)
    for x in (-4,4):box(x,-1.51,2,.28,1.43,3.8,steel)
    box(0,-3.02,.56,8.04,1.62,1.12,c)
    box(0,-3.03,1.14,8.23,1.89,.15,paper)
    box(0,-3.86,.37,8.04,.12,.23,brass)
    for u in (-3.85,3.85):
        box(u,-3.17,2.41,.14,.18,2.61,dark)
        lantern(u*.86,-3.64,2.87,.34)
    for j in range(8):
        x=(j-3.5)*.827
        box(x,-3.34,1.26,.73,.87,.12,ash)
        for p in range(3):
            for t in range(3):
                cyl(x-.22+p*.22,-3.61+t*.26,1.37,.104,.111,choice([gold,orange,leaf,coral,paper]),6)
    for j in range(14):
        clr=paper if j%2 else c
        box((j-6.5)*.59,-2.56,3.91,.59,3.44,.24,clr)
        box((j-6.5)*.59,-4.22,3.64,.59,.118,.49,clr)
    box(0,-3.06,3.46,6.24,.21,.13,glow)
    stalls.append(mesh('出餐岛 '+str(i)))
menus=['兰州拉面','潮汕牛肉','砂锅米线','手工水饺','重庆小面','螺蛳粉','包子铺','馄饨',
       '港式烧腊','咖喱鸡饭','隆江猪脚饭','石锅拌饭','小炒黄牛肉','木桶饭','黄焖鸡','卤肉饭',
       '蒸饺','煎饼果子','烤冷面','豆浆油条','麻辣烫','酸辣粉','章鱼小丸子','炸鸡',
       '鲜榨果汁','冰豆花','鲜奶茶','杨枝甘露','手冲咖啡','芋圆','绿豆汤','冰粉']
for a in range(4):
    for j in range(16):
        x=(j-7.5)*10.45
        p=(j//4+a)%4
        put('B1_STALL_%02d'%(a*16+j+1),stalls[p],(cos(D*a)*x-sin(D*a)*90.4,sin(D*a)*x+cos(D*a)*90.4,B),a*D)
        with at(x,90.4):
            sign(0,-3.38,5.14,menus[(a*8+j%8)%32],8.12,2.26,dark,white)
            sign(0,-4.12,2.83,'%02d  号窗口'%(a*16+j+1),3.74,.98,palette[p],paper)
            box(0,.24,5.17,6.64,1.32,2.56,ash)
            for b in [-1,1]:
                for h in range(4):box(b*1.69,-.45,4.59+h*.38,2.77,.23,.13,ink)
            if a in (1,3):
                for t in range(1+j%4):human(-.55,-5.11-t*.92,.024,(j+t)%8,pi)
            elif abs(x)<13:
                for t in range(4):human(.46,-5.35-t*1.06,.024,t,pi)
    finish('B1_美食街 '+'北西南东'[a],(0,0,B),a*D)
# Return stations, drinks and seating directory
for i,(sx,sy) in enumerate(directions):
    c=palette[i]
    for k in range(3):
        with at(9.45*sx,(21.25+k*23)*sy,0,-sx*D):
            box(0,0,.64,5.67,1.67,1.28,jade)
            box(0,0,1.3,5.87,1.79,.12,paper)
            for j in (-1,0,1):
                box(j*1.78,0,1.384,1.48,1.12,.063,ink)
                box(j*1.78,-.85,.83,1.38,.083,.44,light)
            for x in (-2.64,2.64):box(x,.6,2.18,.145,.145,1.77,steel)
            sign(0,.49,3.14,'餐盘回收   RETURN',5.71,1.35,dark,glow)
        plant(9.55*sx,(16.7+k*23)*sy,3.13)
        plant(9.55*sx,(25.8+k*23)*sy,3.8)
    for k in range(4):
        with at((22+k*14)*sx,sy*3.46,0,pi if sy<0 else 0):
            for x in [-1.03,1.03]:
                box(x,0,1.32,1.96,1.34,2.64,c if x<0 else sea)
                box(x,-.68,1.6,1.62,.085,1.61,ink)
                for j in range(4):
                    for l in range(5):box(x+(l-2)*.29,-.726,1.03+j*.383,.209,.07,.281,choice(colors))
                box(x,-.67,.42,1.33,.12,.32,navy)
                box(x,-.71,2.5,1.66,.11,.12,glow)
            for x in [-3.38,3.38]:plant(x,0,3.6)
out('十二组餐盘回收带 · 饮料柜与绿植')
group('16 | B1 · 一碗面中央厨房')
for r,z,h,c in [(10.74,.133,.26,dark),(10.49,.31,.12,butter),(7.92,2.17,3.63,jade),
                (9.15,4.09,.36,wine),(9.36,4.38,.29,glow),(9.5,4.74,.49,coral),
                (8.93,5.08,.245,butter),(6.69,6.8,3.54,navy),(8.11,8.73,.34,brass),(8.29,9.09,.4,red),
                (7.63,9.37,.18,glow),(5,9.79,.85,ink)]:
    cyl(0,0,z,r,h,c,48)
for j in range(32):
    with at(0,0,0,j*tau/32):
        box(0,-7.87,2.55,1.45,.24,2.27,ink)
        box(0,-7.95,2.94,1.33,.26,.91,orange if j%2 else butter)
        box(0,-8.64,1.39,1.69,1.38,.178,paper)
        cyl(0,-8.99,1.64,.285,.31,white,10,.41)
        cyl(0,-8.99,1.798,.34,.045,choice(colors))
        box(0,-6.69,6.81,.23,.17,3.56,gold)
        if j%2==0:lantern(0,-8.81,3.4,.55)
        if j%4==0:
            for t in (-1,1):box(.75*t,-8.22,2.12,.15,.18,3.61,wine)
for i in range(4):
    with at(0,0,0,i*D):
        box(0,-6.78,6.93,13.45,.64,3.78,brass)
        sign(0,-7.031,6.93,'万 人 食 堂',13.15,3.58,dark,glow)
        sign(0,-9.33,4.11,'B1    /    10 000  席',8.52,1.22,wine,paper)
# Enamel bowl, scallions, egg, pork slices, two giant chopsticks lifting noodles.
cyl(0,0,10.42,3.77,.52,red,48)
cyl(0,0,12.65,3.8,4.03,paper,48,7.68)
cyl(0,0,12.72,5.06,1.72,coral2,48,6.74)
hoop(0,0,14.65,7.57,.54,.47,coral,56)
cyl(0,0,14.78,7.28,.19,'c66120',56)
for j in range(16):
    with at(0,0,0,j*tau/16):
        box(0,-6.07,12.9,.473,.31,.62,gold)
for i in range(5):
    hoop(0,0,14.98+i*.044,3.61+i*.58,.34,.22,butter,48,i*.7,4.25)
for x,y in [(-3.63,-1.21),(3.01,-3.34)]:
    cyl(x,y,15.32,1.71,.36,paper,22)
    cyl(x,y,15.62,.94,.36,gold,18,.65)
for i in range(12):
    a=i*tau/12
    hoop(5.27*cos(a),5.33*sin(a),15.43,.39,.22,.29,leaf,10)
for i in range(3):
    with at(-2.94+i*.82,3+i*.31,15.53,.51):
        box(0,0,0,.74,3.1,.57,wine)
        box(0,0,.34,.25,2.93,.12,peach)
for j in [-1,1]:
    tube((-.95,j*.48,20.61),(10.4,j*1.87,26.82),.18,wine,10,.322)
    tube((8.25,j*1.606,25.646),(9,j*1.697,26.056),.339,gold,10)
for i in range(8):
    x=-.65+i*.43
    p=(x,.49,21.02+.55*(x+.94))
    tube((x+.51*sin(i),.82,14.83),p,.168,butter)
    tube(p,(x,-.51,p[2]),.168,butter)
    tube((x,-.51,p[2]),(x-.44*cos(i),-1.81,14.92),.168,butter)
out('巨碗地标 · 环形热餐岛')


group('17 | B1 · 大跨桁架和餐区导向')
for i in range(4):
    with at(0,0,0,i*D):
        box(0,92.91,15.88,186,.18,32,navy)
        for j in range(18):
            x=-85+10*j
            box(x,92.68,16,9.41,.33,15.36,'40828c')
            for k in range(4):
                box(x+(k-1.5)*2.32,92.37,16,2.07,.29,14.98,'90cbcc' if k%2 else '82b9c4')
            for k in range(4):box(x,92.17,9.19+k*4.45,9.33,.21,.164,steel)
            box(x,92.19,6.79,9.77,.45,.23,sun)
            box(x,92.19,25,9.77,.45,.23,sun)
        for j in range(5):
            x=(j-2)*34
            sign(x,91.71,19.6,['吃 饱 了 再 上 楼','排 到 你 时 请 醒 着','今日第  08  轮开饭','米 饭 免 费 续','请 勿 用 脸 盆 打 汤'][j],26,4.11,dark,glow)
out('环厅高窗与广播')
for q,(sx,sy) in enumerate(directions):
    c=palette[q]
    for j in (0,1,2):
        for x in (13.92,42.3,71.5):
            with at(x*sx,sy*(5.93+j*32.6)):
                cyl(0,0,13.6,.34,27.2,dark,8)
                cyl(0,0,1,.625,2,jade,8)
                cyl(0,0,2,.66,.17,brass,8)
                for d in [-1,1]:
                    tube((0,0,19.34),(d*5.91,0,26.94),.21,sea)
                if (x==71.5 or x==(13.92 if sy==1 else 42.3)) and j!=1:
                    for face in (0,pi):
                        with at(0,0,0,face):
                            box(0,-.39,13.59,5.77,.22,11.12,c)
                            box(0,-.56,18.77,5.78,.11,.24,paper)
                            label(0,-.521,14.78,'ABCD'[q],3.41)
                            sign(0,-.57,10.31,'2500 席',5.53,1.84,dark,glow)
                            box(0,-.56,8.57,5.78,.11,.24,paper)
    for j in range(4):
        y=(12.4+j*20)*sy
        for x in (27,55):
            with at(x*sx,y):
                for r in [-1,1]:
                    box(8*r,0,23.4,.061,.061,8.4,navy)
                box(0,0,19.22,26.4,.17,.24,navy)
                for k in range(-3,4):
                    r=.52 if k%2 else .724
                    cyl(k*3.7,0,18.6,.04,1.28,ink,6)
                    lantern(k*3.7,0,17.61,r,coral if k%2 else gold)
        for k in range(6):
            x=(k*9+18.5)*sx
            human(x,sy*(4.4-.68*(k%3)),.02,None,(-1)**k*D)
        human(4.43*sx,y,.02,None,0 if j%2 else pi)
        human(5.35*sx,y+.72,.02,None,pi)
    for j in range(26):
        human(74.81*sx,sy*(4.61+j*3.03),0,None,R.random()*tau)
out('四色吊旗与灯市')
for s in [-1,1]:
    for i in range(9):
        y=s*(14+6.77*i)
        for side in [-1,1]:
            human(side*R.uniform(1.1,2.9),y,.015,R.randrange(8),pi if side>0 else 0)
            if i%3==0:human(side*3.59,y+.27,.015,None,0)
    for i in range(4):
        with at(s*4.37,s*(17.9+i*19.2),0,pi if s==1 else 0):
            box(0,0,.47,1.53,2.52,.61,red)
            box(0,0,.93,1.62,2.63,.37,paper)
            for j in [-1,1]:
                for m in [-1,1]:
                    tube((j*.65,m*.78,.31),(j*.85,m*.78,.31),.29,ink,10)
                box(j*.73,0,1.57,.085,2.34,.89,sea)
                for k in range(4):
                    cyl(j*.34,k*.51-.76,1.34,.217,.36,tan,10)
                    cyl(j*.34,k*.51-.76,1.54,.23,.071,gold,10)
            box(0,0,2.07,1.74,2.69,.17,coral)
            sign(0,-1.32,1.82,'送餐车',1.58,.48,ink,sun)
            box(0,-1.338,.955,1.26,.068,.21,navy)
    for x in (-6.91,6.91):
        box(x,s*45,.02,.106,66,.021,white)
        for y in (18,32,47,62):
            with at(x-.43*(1 if x>0 else -1),s*y,.045,pi if x>0 else 0):
                geo([(-.41,0,0),(.41,0,0),(0,1.13,0)],[(0,1,2)],white)
out('中央大道 · 送餐车和人流')
# Visible under the slab in interior views. Hidden above eye level in the cutaway.
box(0,0,31.69,185.88,185.88,.22,steel)
for j in range(13):
    y=15*(j-6)
    box(0,y,27.6,185,.63,.56,sea)
    box(0,y,30.48,185,.63,.56,sea)
    for i in range(46):
        x=i*4-92
        tube((x,y,27.68 if i%2 else 30.44),(x+4,y,30.44 if i%2 else 27.68),.142,fog,6)
    for h in range(9):
        box(20*(h-4),y,27.24,15.2,.52,.12,glow)
for i in range(12):
    x=(i-5.5)*15
    box(x,0,31.37,.34,185,.3,navy)
    for j in range(12):
        y=(j-5.5)*15
        box(x+3.91,y,31.44,6.57,12.98,.21,ice)
        box(x-3.91,y,31.44,6.57,12.98,.21,ice)
out('ROOF_锯齿桁架与光棚')
group('18 | 食堂机位与灯光')
for x in (-56,0,56):
    for y in (-56,0,56):
        l=put('B1 · 柔光',bpy.data.lights.new('餐厅天光','AREA'),(x,y,B+25))
        l.data.energy=26800; l.data.size=34; l.data.color=(1,.886,.74)
cam=put('B1 · 万人食堂',bpy.data.cameras.new('饭点'),(-8,-52,B+19))
cam.data.lens=20
cam.rotation_euler=(Vector((0,0,B+9))-cam.location).to_track_quat('-Z','Y').to_euler()


exec((ROOT/'source/finish_dining.py').read_text('utf8'))
