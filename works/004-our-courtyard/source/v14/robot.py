"""Local part axes: +Z up, -Y front. Independent tool, shoulder and face pivots."""
iv='fdf4e2'; fir='P17554b';coal='P102831';honey='Me6b567';mint='L8fffea';pink='Eff9168'
def piece(k,label):
    group('Z14'+k+'_'+label)
def bead(x,y,z,r,c):ball(x,y,z,r,r,r,c,20)
def disc(x,y,z,r,d,c):
    rod((x,y-d*.5,z),(x,y+d*.5,z),r,c,40)
def drop(x,y,z,v,c):
    ball(x,y,z,.013,.008,.032,c,24,v)
group('Z14base_静音轮座','29   知秋  /  叶子归家')
for s in [-1,1]:
    for j in [-1,1]:
        rod((s*.105,.101*j,.051),(s*.156,.101*j,.051),.051,coal,32)
    box(s*.122,.304,.20,.103,.09,.122,coal,.016)
    box(s*.122,.347,.2,.087,.004,.08,honey)
box(0,.208,.19,.315,.139,.118,fir,.04)
lathe(0,0,0,[(.181,.035),(.207,.052),(.223,.084),(.22,.115),(.188,.15)],coal,64)
lathe(0,0,0,[(.185,.094),(.219,.101),(.23,.124),(.231,.154),(.224,.176),(.20,.215),(.184,.227),(.134,.232)],iv,64)
ring(0,0,.108,.222,.004,honey)
lathe(0,0,0,[(.187,.221),(.184,.24),(.16,.271),(.125,.28)],fir,64)
ring(0,0,.24,.182,.003,honey)
for i in range(-2,3):
    box(i*.023,-.23+.0014*i*i,.143,.014,.009,.021,mint if i<2 else fir,.004)
cyl(0,0,.34,.104,.145,metal,48)
for i in range(5):ring(0,0,.303+i*.023,.105,.003,honey)
piece('coat','森林绿围裙与伸缩腰')
lathe(0,0,0,[(.121,.235),(.164,.257),(.185,.28),(.187,.321),(.155,.441),(.153,.50),(.176,.595),(.175,.641),(.154,.67),(.094,.697)],iv,64,.89)
lathe(0,0,0,[(.181,.27),(.197,.282),(.198,.31),(.176,.398),(.163,.476),(.159,.501)],fir,64,.902)
ring(0,0,.298,.198,.004,honey,ratio=.9)
ring(0,0,.486,.164,.006,honey,ratio=.9)
cyl(0,0,.708,.084,.085,coal,48)
ring(0,0,.691,.111,.016,fir)
ring(0,0,.695,.12,.006,honey)
for s in [-1,1]:
    rod((s*.13,0,.616),(s*.225,0,.616),.063,coal,32)
    bead(s*.22,0,.616,.062,fir)
    rod((s*.272,0,.616),(s*.284,0,.616),.038,honey,32)
    drop(s*.026,-.159,.623,(s,0,.9),honey if s==1 else fir)
disc(0,-.158,.556,.054,.019,honey)
disc(0,-.169,.556,.048,.008,iv)
piece('maple','收藏的红枫')
outline=[(0,.042),(.008,.02),(.016,.027),(.013,.004),(.024,.018),(.025,.011),(.039,.014),(.034,.002),(.04,-.002),(.018,-.018),(.02,-.024),(.002,-.021)]
outline += [(-x,z) for x,z in outline[:0:-1]]
for i,(x,z) in enumerate(outline):
    a,b=outline[(i+1)%len(outline)]
    n=len(vs);vs.extend([(0,-.007,-.014),(x,0,z),(a,0,b)])
    face((n,n+2,n+1),'d74b23' if x>0 else 'f58a32')
rod((0,-.007,-.014),(0,-.004,-.039),.002,wood)
piece('head','弧屏与双叶耳机')
# Squircle sections across the ceramic shell, champagne bezel and smoked glass.
def visor(profile,c):
    start=len(vs);N=76
    p=lambda u:copysign(abs(u)**.69,u)
    for y,w,h in profile:
        for i in range(N):
            t=tau*i/N
            vs.append((w*p(cos(t)),y,h*p(sin(t))))
    for j in range(len(profile)-1):
        for i in range(N):
            k=start+j*N;l=(i+1)%N
            face((k+i,k+l,k+N+l,k+N+i),c,True)
    face(tuple(range(start+N-1,start-1,-1)),c)
    face(tuple(range(len(vs)-N,len(vs))),c)
visor([(.184,.04,.03),(.174,.141,.083),(.142,.211,.132),(.084,.25,.163),(.02,.264,.177),(-.05,.263,.174),(-.103,.25,.163),(-.138,.225,.147),(-.15,.202,.126)],iv)
visor([(-.133,.227,.144),(-.145,.221,.139),(-.154,.211,.133)],honey)
visor([(-.149,.216,.135),(-.168,.206,.126),(-.189,.175,.104),(-.208,.113,.069),(-.215,.039,.026)],'P102c35')
for s in [-1,1]:
    for x,r,c,w in [(.246,.086,fir,.035),(.271,.07,honey,.02),(.282,.061,iv,.015),(.29,.029,fir,.008)]:
        rod((s*x,0,0),(s*(x+w),0,0),r,c,40)
    drop(s*.285,0,.004,(0,s,.8),honey)
    for i in [-1,0,1]:
        x=s*(.133+i*.012)
        rod((x,-.202+i*.003,-.034),(x+.004,-.202+i*.003,-.02),.0034,pink)
    # Fine glints in the screen.
    bead(s*.152,-.185,.063,.005,'E81cfc6')
line([(i*.003,-.215,-.055+.012*(i/7)**2) for i in range(-7,8)],.0038,mint)
# Two enamel leaves on a short stem, asymmetrical like a seedling.
cyl(0,.012,.175,.029,.022,honey,32)
rod((0,.012,.182),(.002,.012,.202),.006,honey)
for s in [-1,1]:
    x=.042*s;z=.213+.007*s
    ball(x,.012,z,.019,.015,.05 if s>0 else .044,fir if s>0 else 'ed842f',24,(x,0,z-.193))
    rod((0,.0,.193),(x*1.65,-.002,.193+(z-.193)*1.65),.0023,honey)
piece('eyes','薄荷眼灯')
for s in [-1,1]:
    ball(.081*s,0,0,.021,.008,.039,mint,28)
    bead(.081*s-.005,-.007,.018,.006,'Lffffdf')
piece('arc','得意的眼弧')
for s in [-1,1]:
    line([(.081*s+.004*i,.002*i*s,.018-.00038*i*i) for i in range(-9,10)],.007,mint)
for s,k in [(-1,'L'),(1,'R')]:
    piece('upper'+k,'伸缩上臂')
    lathe(0,0,0,[(.037,0),(.047,.09),(.044,.61),(.039,.68),(.033,.69),(.032,1)],iv,32)
    cyl(0,0,.64,.043,.051,honey)
    piece('lower'+k,'肘节与小臂')
    ball(0,0,0,.047,.047,.161,fir,24)
    lathe(0,0,0,[(.031,.05),(.032,.35),(.042,.36),(.045,.44),(.039,.8),(.031,.9),(.029,1)],iv,32)
    cyl(0,0,.39,.044,.042,honey)
    cyl(0,0,.90,.032,.056,coal)
    piece('palm'+k,'掌托')
    bead(s*.014,.156,0,.024,fir)
    box(s*.018,.073,0,.032,.165,.048,iv,.017)
    for j in [-1,1]:
        piece(('tip' if j>0 else 'pad')+k,'软指')
        box(0,-.009,0,.023,.078,.026,fir,.009)
        box(-s*.013,-.009,0,.006,.074,.022,'dea477',.002)
piece('linen','干浴巾 · 杏与松')
for j,c in enumerate([iv,'F80b19f']):
    for i in [-1,1]:
        z=-.026+j*.052+i*.0128
        box(0,0,z,.25,.222,.0255,c,.012)
        for s in [-1,1]:
            for n in [0,1]:
                box(.002,s*(.077+n*.013),z,.247,.005,.0256,fir if j else 'dd7847',.002)
        box(-.125,.061,z,.004,.033,.012,honey,.002)
group('end')


