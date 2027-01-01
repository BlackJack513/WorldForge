"""V8 furnishings. Run in the villa primitive namespace, in metres."""
random.seed(804)
group('起居 · 羊毛地毯与胡桃木底座','05B   明晚，接着看')
box(2.55,.20,.021,3.68,2.92,.032,'Fc9b293',.015)
for s in [-1,1]:
    for i in range(4):
        box(2.55,.20+s*(1.39-.042*i),.039,3.57,.012 if i!=1 else .032,.003,white if i!=1 else 'F976d51')
    for i in range(64):
        box(.82+.055*i,.2+s*1.49,.024,.016,.071,.015,cream)
box(1.45,.24,.158,1.03,2.656,.182,dark,.057)
box(1.45,.24,.28,1.14,2.72,.193,cream,.077)
def twin(x,y,z,r):
    cyl(x,y,z,r,.015,gold,48)
    cyl(x,y,z+.008,r*.85,.003,'21504a',48)
    for s in [-1,1]:
        ball(x+s*r*.274,y,z+.011,r*.17,r*.052,r*.41,'Effe89f',16,(s*.52,1,0))
        rod((x,y-r*.39,z+.012),(x+s*.39*r,y+.193*r,z+.012),.0016,gold)
for s,label,cloth in [(1,'L','Fbd643d'),(-1,'R','F617d6b')]:
    y=.24+s*.599; arm=.24+s*1.272
    group('起居 · '+label+'座 / 缝边与控制台')
    box(1.464,y,.433,1.063,1.032,.208,cream,.101)
    for h in [.401,.473]:box(1.985,y,h,.015,.871,.009,'Fceb28e',.004)
    box(1.455,arm,.504,1.123,.244,.477,cream,.102)
    box(1.536,arm,.744,.771,.196,.036,wood,.017)
    cyl(1.31,arm,.766,.078,.009,ink)
    ring(1.31,arm,.772,.069,.004,gold)
    twin(1.824,arm,.774,.071)
    group('DENkey_'+label+'_双叶书签')
    ring(1.824,arm,.750,.073,.0032,'Lffbc59')
    group('DENheat_'+label+'_暖座')
    box(1.44,arm,.769,.038,.009,.006,lamp)
    group('DENtray_'+label+'_旋臂边桌')
    cyl(1.572,arm,.789,.033,.053,gold)
    box(1.427,arm,.82,.368,.192,.021,oak,.01)
    box(1.427,arm,.832,.346,.171,.005,'615044',.002)
    cyl(1.361,arm,.835,.071,.004,dark)
    ring(1.361,arm,.838,.064,.002,gold)
    group('DENback_'+label+'_独立靠背')
    box(1.071,y,.759,1.17,.265,.736,cream,.127,pi/2,-.16)
    box(1.026,y,1.117,1.064,.253,.184,cream,.09,pi/2,-.16)
    box(1.304,y+s*.254,.747,.474,.184,.469,cloth,.088,pi/2+s*.18,-.32)
    for k in [-1,1]:box(1.382,y+s*.254+k*.163,.756,.011,.012,.322,cloth,.005,0,0)
    ball(1.416,y+s*.254,.745,.028,.027,.026,cloth)
    group('DENlumbar_'+label+'_腰托')
    ball(1.244,y-s*.185,.637,.095,.286,.112,'Fdec7a2')
    group('DENleg_'+label+'_伸缩腿托')
    box(1.571,y,.296,.833,1.031,.182,cream,.086)
    box(1.539,y,.188,.77,.785,.042,dark,.017)
    group('DENbox_'+label+'_毯子与耳机')
    box(1.431,y,.19,.832,.916,.047,wood,.02)
    box(1.855,y,.225,.053,.922,.163,oak,.021)
    box(1.886,y,.235,.015,.26,.024,gold,.007)
    for j in range(3):box(1.45,y+.16,.231+j*.045,.58,.435,.042,cloth,.021)
    ring(1.47,y-.221,.247,.126,.012,ink)
    for k in [-1,1]:ball(1.493,y-.221+k*.113,.266,.067,.033,.058,metal)
    group('起居 · 黄铜阅读臂 '+label)
    line([(.936,arm,.33),(.936,arm,1.346),(1.07,arm,1.43),(1.26,arm,1.43)],.013,gold)
    ball(1.275,arm,1.426,.041,.041,.041,gold)
    rod((1.275,arm,1.426),(1.338,arm-.044*s,1.326),.047,green,32,.082)
    group('DENlight_'+label+'_阅读')
    rod((1.338,arm-.044*s,1.326),(1.343,arm-.049*s,1.319),.07,lamp)
group('DENmiddle_中间扶手')
box(1.605,.24,.587,.768,.163,.239,cream,.077)
box(1.662,.24,.705,.489,.139,.029,dark,.014)
for x in [1.51,1.81]:
    cyl(x,.24,.723,.048,.011,metal)
    ring(x,.24,.729,.043,.003,gold)
group('DENbridge_补齐腿托')
box(1.572,.24,.277,.827,.17,.191,cream,.061)
group('起居 · 垂落的薄毯')
# Knitted throw over the south arm, draping to the rug
for i in range(25):
    x=1.005+.0088*i
    c='Ff8d6a4' if i%8 in (1,2) else 'F987052'
    h=.793+.009*sin(i*1.1)
    line([(x,-.852,.59),(x,-.954,h),(x,-1.127,h),(x,-1.181,.681),(x,-1.19+.01*sin(i),.23+.016*cos(i))],.008,c)
    rod((x,-1.19+.01*sin(i),.23+.016*cos(i)),(x,-1.21,.16+.016*cos(i)),.003,cream)
for big in [True,False]:
    group('DENmajor_大茶几' if big else 'DENminor_小茶几')
    x,y,r,h=(2.925,.428,.466,.435) if big else (3.26,-.253,.289,.322)
    cyl(x,y,.064,r*.59,.043,dark,48)
    for k in [-1,1]:
        for j in [-1,1]:cyl(x+k*r*.418,y+j*r*.418,(h+.056)/2,.018,h-.052,gold)
    cyl(x,y,h-.023,r,.047,wood if big else wall,72)
    ring(x,y,h-.021,r,.005,gold)
    if big:
        book(x-.092,y-.113,h,green,.304,.29);book(x-.086,y-.125,h+.035,rust,.24,.18)
        bouquet(x+.118,y+.202,h,.145)
    else:
        lathe(x,y,h,[(.071,0),(.113,.058),(.105,.061),(.08,.018)],sage)
        for k in range(4):ball(x+.049*cos(k*1.57),y+.049*sin(k*1.57),h+.057,.037,.038,.036,'e89531')
group('起居 · 洞石与烟熏橡木')
box(4.927,-.16,1.901,.093,2.98,3.784,dark)
box(4.768,-.16,2.912,.202,2.922,1.637,wood,.015)
slats(4.642,-.16,2.912,2.91,1.61,oak,.069,True)
for s in [-1,1]:
    y=-.16+s*1.335
    box(4.754,y,1.347,.349,.226,1.48,'302c29',.016)
    for i in range(8):box(4.569,y+(i-3.5)*.026,1.348,.036,.016,1.453,dark,.005)
box(4.612,-.16,.101,.624,2.91,.16,'bda888',.031)
box(4.572,-.16,.54,.63,2.925,.125,'e5cfaf',.024)
box(4.695,-.16,.335,.237,2.36,.334,ink)
box(4.465,-.16,.186,.371,2.154,.025,metal)
for s in [-1,1]:box(4.577,-.16+s*1.25,.322,.593,.42,.338,'d7ba99',.014)
box(4.451,-.16,.641,.148,1.391,.071,ink,.029)
for j in range(24):
    a=-1.113+.082*j
    ball(4.405,a,.223,.084,.063,R(.025,.044),pick([dark,metal,'af4326']),10)
for j in range(6):
    y=-1.12+j*.318
    rod((4.369,y,.23),(4.462,y+.31,.283),.041,'40251d')
    for i in range(4):rod((4.333,y+i*.078,.228),(4.351,y+i*.078+.068,.261),.006,'Ed8541f')
for j in range(3):
    group('DENflame_'+str(j)+'_炭火')
    for i in range(19):
        y=-1.143+(i*3+j)*.035
        h=R(.035,.108)
        ball(4.39,y,.223+h,.023,.031,h,['Eec4c17','Lff972e','Efc6821'][j],10,(0,R(-.42,.42),1))
        ball(4.35,y,.225,.019,.027,.015,'Lff6923',8)
        if i%3==0:ball(4.38,y,.414+R(-.051,.017),.003,.003,.005,lamp,8)
group('起居 · 陶器与蕨')
vase(4.392,-1.347,.608,.285,'607464');vase(4.409,1.073,.608,.231,white)
pot(4.3,1.593,0,1.209)
group('DENscreen_影院升降屏')
box(4.779,-.16,1.565,.104,2.304,1.305,ink,.028)
# Layered cut-paper film in the screen plane. Kept editable in Blender and both GLBs.
for i in range(42):
    f=i/41
    c=bytes(int(v+(w-v)*f) for v,w in zip((251,143,83),(41,32,87))).hex()
    box(4.721,-.16,1.368+i*.0201,.006,2.25,.0204,'E'+c)
for i in range(53):
    y=R(-1.265,.95);z=R(1.764,2.188)
    rod((4.717,y,z),(4.713,y,z),R(.001,.004),lamp,6)
rod((4.716,-.664,1.642),(4.712,-.664,1.642),.156,'Lffe29c',64)
for k,c in enumerate(['ab5a61','763956','422844']):
    for i in range(140):
        y=-1.285+i*2.25/140
        a=1.53-.061*k+.052*sin(y*8+k*6.8)+.031*cos(15*y+5*k)+.007*sin(y*91)
        b=1.53-.061*k+.052*sin((y+.0161)*8+k*6.8)+.031*cos(15*(y+.0161)+5*k)+.007*sin((y+.0161)*91)
        n=len(vs);x=4.709-.003*k
        vs.extend([(x,y,1.293),(x,y,a),(x,y+.0161,b),(x,y+.0161,1.293)]);face([n,n+1,n+2,n+3],'E'+c)
for i in range(20):
    box(4.697,-.16,.943+i*.0186,.006,2.25,.019,'E'+bytes([83+7*i,45+4*i,91]).hex())
for i in range(137):
    y=R(-1.21,.89);z=R(.954,1.304)
    box(4.692,y,z,.002,R(.012,.104),.003,'Efb9972' if abs(y+.664)>.142 else lamp)
group('DENsail_落日航行')
box(4.688,.18,1.183,.003,.309,.033,ink,.001)
box(4.688,.18,1.344,.003,.008,.29,dark)
for s in [-1,1]:
    n=len(vs)
    vs.extend([(4.684,.18+s*.011,1.224),(4.684,.18+s*.131,1.224),(4.684,.18+s*.011,1.459-.037*s)])
    face([n,n+1,n+2] if s<0 else [n,n+2,n+1],'Efff1d4' if s<0 else 'Ef5ab62')
    face([n,n+2,n+1] if s<0 else [n,n+1,n+2],'Efff1d4' if s<0 else 'Ef5ab62')
for s,label in [(1,'L'),(-1,'R')]:
    group('DENshutter_'+label+'_对开格栅')
    y=-.16+s*.59
    box(4.622,y,1.398,.048,1.177,1.47,wood,.009)
    for i in range(20):box(4.583,y+(i-9.5)*.059,1.398,.051,.042,1.47,oak,.006)
    box(4.541,-.16+s*.042,1.406,.039,.018,.453,gold,.008)
    group('DENlace_'+label+'_南窗纱帘')
    for i in range(12):
        box(s*(4.854-i*.03),-1.658+.027*cos(pi*i),1.638,.041,.022,3.101,'Gf9e9cb')
group('起居 · 净饮站与小满的家')
x=2.98;y=6.51
for s in [-1,1]:
    box(x+s*.375,y,.46,.077,.752,.92,wood,.012)
box(x,y+.34,.45,.71,.044,.9,dark)
box(x,y,.951,.847,.79,.072,wall,.015)
box(x,y+.162,1.263,.652,.314,.557,green,.04)
box(x,y-.033,1.48,.618,.16,.118,green,.027)
box(x,y-.072,1.012,.602,.227,.038,metal,.011)
for s in [-1,1]:
    cyl(x+.116*s,y-.054,1.395,.026,.082,steel)
    mug(x+.116*s,y-.063,1.033,white if s==1 else sage)
    box(x+.116*s,y-.118,1.477,.055,.006,.013,lamp)
group('DENrunner_小满')
for k in [-1,1]:
    for j in [-1,1]:
        rod((x+.129*k,y+.133*j,.071),(x+.179*k,y+.133*j,.071),.071,ink,24)
lathe(x,y,0,[(.193,.082),(.244,.115),(.252,.16),(.243,.309),(.21,.346),(.156,.349)],white,48)
ring(x,y,.147,.25,.008,green)
box(x,y-.225,.236,.268,.062,.113,ink,.031)
for s in [-1,1]:
    ball(x+s*.061,y-.261,.239,.011,.008,.026,'L6cfcd4')
    cyl(x+.159*s,y,.45,.022,.231,gold)
    cyl(x+.159*s,y,.399,.03,.135,green)
cyl(x,y,.572,.269,.042,oak,56)
ring(x,y,.605,.258,.014,green)
for s in [-1,1]:
    group('DENcup_'+('L' if s==1 else 'R')+'_温水')
    u=x+s*.113
    cyl(u,y,.598,.08,.009,dark)
    lathe(u,y,.604,[(.044,0),(.052,.013),(.054,.128),(.049,.129),(.049,.105)],white if s==1 else '557c69')
    cyl(u,y,.712,.049,.003,'98b7a7')
    ring(u,y,.73,.052,.003,gold)
    ring(u,y+.054,.669,.034,.008,white if s==1 else '557c69',(1,0,0))
for i,(x,y) in enumerate([(1.49,1.68),(2.82,1.65),(4.29,2.97),(3.01,6.097)]):
    group('DENpath_'+str(i)+'_脚灯')
    box(x,y,-.028,.479,.024,.015,lamp,.006)
group('玄关 · 全屋中控')
box(2.95,7.138,1.501,.521,.027,.317,metal,.013)
for j in range(3):
    for k in range(2):box(2.801+j*.146,7.12,1.45+k*.101,.125,.009,.084,'Ee8ad6d' if j==0 else 'E3d7461',.004)
group('END')
