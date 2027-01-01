"""Master suite, 1 BU = 1 m. Furniture origin at centre line x=7.892."""
BX=7.892
def quilt(x,y,z,w,d,h,f,seed):
    # Lofted duvet with rounded edges, quilted channels and a raised binding.
    X,Y=42,33
    def point(i,j):
        u=i/X;v=j/Y
        edge=min(u,1-u,v,1-v)
        loft=(1-exp(-edge*33))**.5
        dip=.012*(max(0,cos(8*pi*u))**12+max(0,cos(6*pi*v))**10)
        return (x+(u-.5)*w+.008*sin(v*18+seed),y+(v-.5)*d+.011*sin(13*u+seed),
                z+.012+loft*(h+.006*sin(u*24+v*8+seed)-dip))
    n=len(vs)
    for j in range(Y+1):
        for i in range(X+1):
            vs.append(point(i,j))
            if i*j:
                b=n+j*(X+1)+i
                face((b-X-2,b-X-1,b,b-1),f,True)
    outline=[point(i,0) for i in range(X)]+[point(X,j) for j in range(Y)]+[point(i,Y) for i in range(X,0,-1)]+[point(0,j) for j in range(Y,0,-1)]
    line(outline+[outline[0]],.008,'Fcfaf86')
    box(x,y,z-.005,w-.006,d-.007,.066,f,.031)
def trinkets(x,y,z):
    for k in [-1,1]:
        ring(x+.04*k,y,z+.012,.018,.004,gold)
        ball(x+.04*k,y-.016,z+.016,.006,.008,.007,'c2edf1',10)
    ring(x,y+.072,z+.008,.047,.004,gold,ratio=.77)
    for j in range(17):
        a=j*tau/17
        ball(x+.048*cos(a),y+.036*sin(a)+.072,z+.011,.006,.006,.006,white,8)
def dressing():
    v=-3.706
    group('DRESS_奶油石梳妆台')
    box(5.317,v,.817,.432,1.119,.052,white,.022)
    for k in [-1,1]:
        box(5.305,v+.529*k,.396,.384,.034,.776,wood,.016)
        box(5.304,v+.529*k,.081,.385,.04,.054,gold)
    box(5.171,v,.705,.114,1.034,.159,wood)
    # Mirrored metal with gold bevel and three-tone ring
    rod((5.11,v,1.417),(5.156,v,1.417),.462,gold,64)
    rod((5.153,v,1.417),(5.164,v,1.417),.438,'M9db6be',64)
    ring(5.169,v,1.417,.435,.009,gold,(1,0,0))
    group('HALO_柔光镜')
    ring(5.172,v,1.417,.407,.016,'Lffe3bf',(1,0,0))
    for j in range(3):rod((5.171,v+.057*(j-1),1.081),(5.18,v+.057*(j-1),1.081),.014,white,16)
    group('JEWEL_首饰与表')
    box(5.343,v,.662,.341,.998,.023,wood)
    box(5.343,v,.678,.327,.974,.014,'F8e5050')
    for k in [-1,1]:
        box(5.348+.159*k,v,.72,.026,1.002,.122,oak,.01)
        box(5.344,v+.49*k,.717,.34,.018,.121,oak)
    box(5.528,v,.729,.029,.99,.122,oak,.011)
    box(5.563,v,.726,.044,.226,.016,gold,.006)
    for j in range(4):box(5.35,v-.312+.204*j,.699,.294,.014,.035,wood)
    for j in [-1,0,1]:trinkets(5.36,v+.203*j-.035,.689)
    for k in [-1,1]:
        box(5.359,v+k*.402,.696,.235,.047,.019,dark,.008)
        cyl(5.359,v+k*.402,.717,.037,.028,gold)
        cyl(5.359,v+k*.402,.734,.031,.009,white if k>0 else ink)
        rod((5.36,v+k*.402,.741),(5.377,v+k*.417,.741),.003,oak)
    group('VSTOOL_丝绒梳妆凳')
    cyl(5.804,v,.216,.183,.394,'F90715c',36)
    cyl(5.804,v,.053,.188,.057,gold,36)
    cyl(5.804,v,.427,.217,.117,'Fabb59d',48)
    ring(5.804,v,.448,.217,.006,cream)
    group('ROSE_香氛与口红')
    box(5.348,v-.352,.863,.26,.299,.035,'d8b58c',.016)
    for i in range(4):
        u=v+.23+i*.068
        cyl(5.43,u,.903,.024,.121,metal,20)
        cyl(5.43,u,.961,.02,.047,gold,20)
        cyl(5.43,u,.996,.016,.04,['bb4f45','a83237','d67c65','8e2c37'][i],20)
    cyl(5.275,v+.42,.929,.063,.165,'cc985d')
    for i in range(7):
        a=tau*i/7
        q=(5.274+.079*cos(a),v+.42+.071*sin(a),1.116+.016*(i%3))
        rod((5.275,v+.42,.946),q,.006,dark)
        ball(*q,.021,.018,.038,'945d37',10)
    cyl(5.266,v+.23,.896,.06,.102,'f3dacf')
    cyl(5.266,v+.23,.962,.063,.032,gold)
    for i in range(3):
        group('SCENT_'+str(i)+'_香水')
        x,y=[(5.276,v-.43),(5.291,v-.289),(5.418,v-.363)][i]
        h=[.138,.117,.099][i]
        box(x,y,.883+h/2,.09,.109,h,['d5a764','b87674','6f9e91'][i],.022)
        box(x+.046,y,.883+h/2,.008,.067,.056,white)
        cyl(x,y,.895+h,.019,.031,gold)
        cyl(x,y,.929+h,.032,.047,metal if i==0 else gold)
    group('PORTRAIT_两个人的海边剪影')
    box(5.225,v+.007,.963,.043,.268,.237,wood,.009)
    box(5.25,v+.007,.97,.009,.233,.203,'f5d3ac')
    rod((5.256,v-.04,.992),(5.26,v-.04,.992),.063,'de875e',28)
    for k in [-1,1]:
        ball(5.266,v+k*.032,.901,.009,.041,.053,'514339')
        ball(5.267,v+k*.03,.947+.008*k,.009,.025,.03,'433435')
    box(5.283,v+.006,.863,.012,.26,.017,gold)
def bedside(k,s):
    x=BX+1.426*k
    group('NIGHT_'+s+'_双层床头柜')
    for a in [-1,1]:box(x+.228*a,.614,.341,.038,.504,.539,wood,.015)
    box(x,.619,.226,.448,.485,.303,oak,.018)
    box(x,.61,.622,.526,.552,.056,white,.025)
    box(x,.621,.086,.462,.423,.068,gold,.02)
    group('BEDSIDE_'+s+'_私人物品')
    box(x,.566,.396,.431,.415,.034,wood,.014)
    box(x,.359,.484,.432,.043,.188,oak,.02)
    box(x,.328,.502,.145,.037,.016,gold,.008)
    for h in [-1,1]:box(x+h*.205,.561,.456,.023,.363,.119,wood)
    if k<0:
        for h in [-1,1]:
            ball(x+.036*h,.462,.445,.023,.035,.021,white)
            rod((x+.036*h,.462,.452),(x+.043*h,.506,.448),.008,white)
        box(x,.59,.445,.245,.076,.04,ink,.019)
    else:
        for j in [-1,1]:ball(x+.054*j,.489,.442,.069,.054,.024,'F7f584e')
        ring(x,.489,.441,.135,.009,'F7f584e',ratio=.61)
        box(x,.665,.437,.182,.049,.041,'d99571',.016)
    group('TOUCH_'+s+'_场景键')
    box(x+.128*k,.416,.679,.192,.081,.053,metal,.016)
    for i in range(4):
        cyl(x+.128*k+(i-1.5)*.041,.416,.706,.012,.006,[lamp,'E99caca','Eefa0ac','Eafaddc'][i],16)
    group('SKIN_'+s+'_充电托盘')
    px=x-.153*k
    box(px,.518,.67,.135,.236,.037,dark,.016)
    ring(px,.511,.689,.054,.004,gold)
    box(px,.527,.705,.084,.163,.026,metal,.012)
    box(px,.527,.72,.074,.146,.008,'273948',.003)
    box(px,.527,.727,.021,.011,.004,'E6de8b8')
    if k<0:
        book(x-.028,.617,.655,'3e685a',.205,-.164)
        for j in [-1,1]:ring(x-.027+.042*j,.601,.699,.038,.004,gold,ratio=.75)
        line([(x-.108,.654,.702),(x-.108,.599,.699),(x+.056,.599,.699),(x+.056,.655,.702)],.003,metal)
        cyl(x+.012,.793,.738,.042,.164,'8fb7bc')
        ring(x+.012,.793,.824,.04,.004,white)
    else:
        trinkets(x+.096,.588,.654)
        cyl(x+.136,.787,.729,.035,.157,'d89d76')
        cyl(x+.136,.787,.825,.032,.041,gold)
        ring(x-.142,.773,.704,.051,.014,ink,(1,0,0))
        box(x-.142,.766,.751,.057,.065,.023,gold,.009)
        box(x-.142,.766,.766,.05,.059,.009,ink)
        cyl(x+.041,.773,.708,.039,.107,'bd8463')
        for a in [-1,0,1]:rod((x+.04,.774,.73),(x+.04+.054*a,.78,.952),.003,dark)
    group('READLAMP_'+s+'_独立阅读灯')
    rod((x,.697,1.599),(x,.697,3.093),.007,metal)
    cyl(x,.697,1.565,.031,.151,gold)
    lathe(x,.697,1.351,[(.151,0),(.177,.048),(.151,.14),(.076,.175),(.044,.205)],'efca98',40)
    ring(x,.697,1.356,.151,.007,gold)
    ball(x,.697,1.347,.104,.104,.051,lamp)
    line([(x,.995,1.131),(x,.883,1.131),(x-.136*k,.749,1.172)],.014,gold)
    q=(x-.136*k,.749,1.172);b=(x-.184*k,.665,1.101)
    rod(q,b,.042,metal,24,.059);rod(b,(b[0]-.003*k,b[1]-.007,b[2]-.007),.05,lamp,24)

def suite_movie():
    group('CASING_隐藏幕盒')
    box(7.62,-4.12,2.99,3.02,.154,.155,white,.021)
    group('CANVAS_海上日落')
    box(7.62,-4.12,2.09,2.92,.024,1.62,ink)
    # An original sunset projected onto the linen.
    for i in range(32):
        t=i/31
        c='E'+''.join('%02x'%round(a*(1-t)+b*t) for a,b in zip([249,154,106],[41,52,98]))
        box(7.62,-4.1,1.35+.048*i,2.81,.009,.049,c)
    rod((8.126,-4.09,1.99),(8.126,-4.087,1.99),.228,'Lffcf81',48)
    for j,c in enumerate(['E734d69','E253c54']):
        for i in range(96):
            u=i/95
            h=.426+.147*sin(u*6+.88*j)+.102*cos(14*u+j)+.028*cos(35*u)-.138*j
            box(6.23+u*2.78,-4.083+.007*j,1.33+h/2,.03,.007,h,c)
    box(7.62,-4.069,1.505,2.81,.006,.356,'E466982')
    for i in range(21):box(8.12+.062*sin(5*i),-4.064,1.357+.015*i,.045+.18*abs(sin(i)),.004,.008,'Effbd7e')
    vs[:]=[(x,y,2.9+(z-2.9)*.012) for x,y,z in vs]
    group('LENS_升降投影')
    box(7.62,.477,3.193,.438,.331,.199,white,.032)
    rod((7.751,.31,3.184),(7.751,.286,3.184),.066,metal,36)
    rod((7.751,.286,3.184),(7.751,.279,3.184),.049,'L8bd6ed',36)
    for i in range(9):box(7.43+.024*i,.309,3.178,.013,.011,.076,ink)
    group('STARS_星空顶')
    rng=random.Random(518)
    for i in range(208):
        r=rng.uniform(.004,.013)
        ball(rng.uniform(5.3,9.51),rng.uniform(-3.89,.978),3.155,r,r,.004,'Lffeaca' if i%3 else 'Lbbd8ff',8)
    for s,w,start in [('S',4.04,5.1),('E',3.21,-3.805)]:
        east=s=='E'
        for k in [-1,1]:
            group('VOILE_'+s+('A' if k<0 else 'B')+'_纱帘')
            for i in range(42):
                v=start+(w if k>0 else 0)-k*(i+.5)*.27/42
                r=.014*sin(i*.91)
                box(9.604+r if east else v,v if east else -4.458+r,1.732 if east else 1.573,.022 if east else .0027,.0027 if east else .022,2.65 if east else 2.965,'Ffff2d9')
def breakfast_tray():
    # A motorised overbed bridge. 26 mm clear beside each upholstered rail.
    park=-2.84
    group('TRAY_升降跨床桌')
    box(BX,park,.742,2.486,.754,.066,oak,.032)
    box(BX,park,.702,2.433,.713,.023,wood,.011)
    box(BX,park,.685,2.367,.629,.015,gold,.007)
    for k in [-1,1]:
        a=BX+1.191*k
        box(a,park,.449,.064,.114,.494,'Maf8854',.015)
        box(a,park,.669,.091,.594,.048,metal,.017)
        box(a,park,.788,.031,.511,.027,wood,.013)
        box(BX+1.012*k,park-.222,.778,.214,.181,.008,'946046',.004)
        ring(BX+1.012*k,park-.222,.783,.067,.004,gold)
    box(BX,park-.377,.738,.225,.013,.043,metal,.006)
    for i in range(3):
        rod((BX+.065*(i-1),park-.382,.739),(BX+.065*(i-1),park-.387,.739),.01,lamp if i==1 else gold,14)
    group('TROLLEY_双柱电驱底座')
    for k in [-1,1]:
        a=BX+1.191*k
        box(a,park,.228,.113,.664,.069,metal,.027)
        box(a,park,.412,.097,.156,.348,wood,.025)
        box(a,park,.576,.105,.163,.036,gold,.015)
        box(a,park,.268,.1,.176,.033,gold,.016)
        for j in [-1,1]:
            y=park+j*.247
            for h in [-1,1]:
                box(a+h*.038,y,.171,.015,.052,.114,gold,.007)
    for j in [-1,1]:
        y=park+j*.247
        group('CASTER_'+('F' if j<0 else 'B')+'_静音轮')
        for k in [-1,1]:
            x=BX+k*1.191
            rod((x-.031,y,.121),(x+.031,y,.121),.067,ink,32)
            for h in [-1,1]:
                rod((x+h*.03,y,.121),(x+h*.034,y,.121),.045,gold,28)
                rod((x+h*.034,y,.121),(x+h*.037,y,.121),.021,metal,24)
                for i in range(4):
                    u=y+.032*cos(i*pi/2);z=.121+.032*sin(i*pi/2)
                    rod((x+h*.034,u,z),(x+h*.036,u,z),.008,ink,10)
    group('LOCK_驻车脚撑')
    for k in [-1,1]:
        x=BX+1.191*k
        cyl(x,park,.135,.025,.139,steel)
        cyl(x,park,.077,.052,.04,metal)
        cyl(x,park,.091,.053,.01,'E94c697')
    group('MEAL_双人餐具与鲜花')
    for k in [-1,1]:
        x=BX+k*.43
        cyl(x,-.98,.299,.209,.014,sage,36)
        lathe(x,-.98,.309,[(.093,0),(.154,.023),(.153,.032),(.118,.026)],white,40)
        ring(x,-.98,.34,.15,.002,gold)
        ring(BX+.323*k,-.688,.296,.104,.005,gold)
        box(x+.228*k,-.914,.299,.102,.299,.012,'Fd1ac91',.005)
        for j in [-1,1]:
            a=x+.228*k+.022*j
            box(a,-.97,.312,.011,.18,.011,gold,.004)
            ball(a,-.862,.311,.016,.032,.006,gold)
    cyl(BX,-.826,.345,.056,.11,'c58254')
    for k in range(5):
        x=BX+.064*sin(k*2.44);y=-.826+.058*cos(k*2.44);z=.47+.023*k
        rod((BX,-.826,.361),(x,y,z),.003,green)
        for j in range(6):ball(x+.023*cos(j),y+.023*sin(j),z,.02,.017,.014,'fedace' if k%2 else white,10)
        ball(x,y,z+.013,.015,.015,.01,'e19735')
def bedroom():
    group('奶油羊绒与橡木','08 主卧')
    box(BX,1.155,1.543,3.537,.077,3.084,wood)
    slats(BX,1.109,1.542,3.5,3.084)
    art(BX,1.036,2.188,1.32,1.22)
    box(BX,.946,.836,2.29,.222,1.26,'Fcda37b',.098)
    for i in range(8):box(BX+(i-3.5)*.275,.84,.942,.271,.132,.923,'Fe7c7a1',.061)
    box(BX,.984,1.445,2.18,.056,.028,lamp,.01)
    box(BX,-1.254,.029,3.029,4.013,.033,'Fbd997c',.015)
    box(BX,-1.254,.046,2.93,3.92,.012,'Fe8cfab')
    for i in range(4):box(BX,-2.527-.056*i,.054,2.93,.019,.004,'Fb98861')
    box(BX,-.394,.239,2.172,2.437,.343,wood,.068)
    box(BX,-.41,.36,2.217,2.441,.22,'Fcaa37f',.087)
    for k,s,c in [(-1,'L',sage),(1,'R',rust)]:
        x=BX+k*.532
        bedside(k,s)
        group('MID_'+s+'_分区床垫')
        box(x,-.486,.554,1.057,.614,.24,white,.059)
        group('HEAD_'+s+'_阅读靠背')
        box(x,.298,.558,1.057,.954,.232,white,.061)
        box(x,.524,.791,1.01,.483,.218,cream,.103,0,.162)
        box(x,.394,.878 if k>0 else .919,.891,.425,.195,'Ffff1de',.091,.042*k,.203)
        box(x+.135*k,.141,.866,.471,.261,.39,c,.106,.117*k,.305)
        ball(x+.135*k,.018,.884,.026,.012,.026,cream)
        group('KNEE_'+s+'_抬腿')
        box(x,-1.178,.555,1.057,.777,.24,white,.056)
        quilt(x,-1.289,.71,1.045,.56,.087,cream,k)
        box(x,-1.437,.817,1.061,.364,.079,sage,.037)
        for j in range(28):
            u=x+(j-13.5)*.037
            line([(u,-1.581,.849),(u,-1.63,.784),(u,-1.664,.612+.013*sin(j))],.013,'F93a084')
        group('QUILT_'+s+'_独立羽绒被')
        quilt(x,-.593,.724,1.054,.869,.101,'Ffae8c8',k)
        box(x,-.215,.813,1.052,.182,.102,'Fe4c4a4',.047)
    group('BENCH_毯子与床尾凳')
    box(BX,-2.021,.147,1.701,.526,.165,wood,.023)
    for k in [-1,1]:
        box(BX+.822*k,-2.021,.285,.064,.534,.337,'Faa6041',.027)
        box(BX,-2.021+.237*k,.285,1.612,.064,.337,'Fbb7350',.026)
        for i in range(2):box(BX+.38*k,-2.018,.283+i*.109,.691,.404,.104,cream if k>0 else sage,.046)
    group('LID_床尾凳翻盖')
    box(BX,-2.021,.509,1.747,.557,.124,'Fcb8564',.059)
    box(BX,-2.303,.478,.123,.017,.039,gold,.008)
    group('GUIDE_夜行灯')
    for k in [-1,1]:
        box(BX+1.07*k,-.454,.139,.029,2.093,.027,lamp)
        box(BX+1.43*k,.379,.128,.426,.024,.028,lamp)
    box(5.791,-1.422,.1,.025,3.018,.025,lamp)
    dressing()
    suite_movie()
    breakfast_tray()

