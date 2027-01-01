"""004 • Breakfast for two. Kitchen objects use final world coordinates."""
def produce(x,y,z,r=.056,c='cd4125'):
    ball(x,y,z,r,r,.89*r,c,16)
    for k in range(5):
        a=k*tau/5
        ball(x+r*.21*cos(a),y+r*.21*sin(a),z+.834*r,.09*r,.074*r,.34*r,'458347',8,(cos(a),sin(a),.29))
def cut(x,y,z,r):
    cyl(x,y,z,r,.012,'d14222')
    cyl(x,y,z+.006,r*.846,.002,'fb7753')
    for j in range(4):
        a=tau*j/4+.38
        ball(x+r*.461*cos(a),y+r*.461*sin(a),z+.008,r*.217,r*.124,.002,'ffbc82',8,(0,0,1))
def drink(x,y,z,c,cap,scale=1):
    lathe(x,y,z,[(r*scale,h*scale) for r,h in [(.036,0),(.042,.013),(.042,.175),(.021,.207),(.021,.233)]],c,20)
    cyl(x,y,z+.242*scale,.023*scale,.022*scale,cap,20)
    cyl(x,y,z+.096*scale,.043*scale,.072*scale,white,20)
    rod((x,y-.042*scale,z+.094*scale),(x,y-.045*scale,z+.094*scale),.022*scale,cap,20)
def coldstore():
    group('LARDER_嵌入式双门冰箱','14   厨房  /  冷藏和早午餐')
    cx=-4.164
    for k in [-1,1]:
        box(cx+k*.569,8.15,1.157,.043,.642,2.238,steel,.012)
        box(cx+k*.54,8.127,1.142,.022,.576,2.073,'d3e1de')
    box(cx,8.445,1.135,1.132,.048,2.219,'b6cacb')
    for z in [.101,2.19]:box(cx,8.134,z,1.114,.609,.079,steel,.012)
    box(cx,8.145,2.55,1.175,.662,.643,wood)
    for k in [-1,1]:
        box(cx+.295*k,7.799,2.543,.581,.051,.622,oak,.012)
        box(cx+.295*k,7.762,2.326,.285,.026,.022,gold)
    for j in range(4):box(cx,8.412,2.011+.023*j,.643,.019,.009,'708e95')
    # Full-depth shelves end just behind the door bins
    for z in [.485,.802,1.095,1.408,1.738]:
        box(cx,8.18,z,1.068,.458,.021,'b4cece',.008)
        box(cx,7.944,z,1.065,.029,.027,white,.006)
    group('CHILL_冷白照明')
    for k in [-1,1]:box(cx+.521*k,7.967,1.297,.013,.033,1.621,'Lcdf6ff')
    box(cx,8.136,2.141,.896,.309,.019,'Lffffe7')
    group('STOCK_牛奶果汁和保鲜盒')
    for i in range(4):
        x=-4.599+.133*i
        c=['4e8896','4e8896','cf7c3d','81a25e'][i]
        box(x,8.132,1.883,.117,.143,.258,white,.008)
        box(x,8.132,1.829,.12,.145,.104,c)
        for k in [-1,1]:box(x,8.132+k*.036,2.034,.119,.088,.011,c,0,0,-k*.61)
        box(x,8.132,2.068,.124,.011,.037,c)
        rod((x,8.056,1.84),(x,8.054,1.84),.031,white,20)
        cyl(x+.023,8.094,2.047,.019,.022,white,16)
    for i in range(4):
        drink(-4.025+i*.106,8.096,1.754,['eca32a','bb3642','d97432','86a340'][i],['5c7c4d','903b42','5c7c4d','567049'][i],1.24)
    for j in range(2):
        for i in range(4):
            x=-4.601+i*.108;v=8.078+j*.12
            cyl(x,v,1.492,.045,.134,white,20,1,.052)
            cyl(x,v,1.551,.055,.015,['698e60','cf754c','6fa6b7','9675ab'][i],20)
            cyl(x,v,1.481,.049,.043,['79974b','ca7667','6fa6b7','9675ab'][i],20)
    box(-3.923,8.16,1.458,.437,.239,.061,'d8b382',.026)
    for i in range(5):
        for j in range(2):ball(-4.086+.081*i,8.103+.104*j,1.518,.036,.036,.052,white if (i+j)%3 else 'd69761',12)
    for i in range(3):
        x=-4.508+i*.335
        z=.819
        box(x,8.145,z+.049,.303,.292,.105,['b57640','c45b42','829844'][i],.029)
        box(x,8.145,z+.108,.313,.3,.027,'d6e8df',.013)
        box(x,7.996,z+.063,.104,.008,.044,white)
        for j in range(4):
            ball(x-.098+.066*j,8.15,z+.156,.04,.095,.039,'f2ca76' if i==0 else '74a64a' if i==2 else 'ce6e55',10)
    for j in range(3):
        for i in range(4):
            produce(-4.096+.108*i,8.047+.116*j,1.156,.05,'ed9e20' if j==0 else 'efcb42')
    for j in range(3):
        for i in range(4):
            produce(-4.594+.108*i,8.04+.119*j,.552,.051,'83a43d' if i%2 else 'b03228')
    for i in range(6):
        x=-4.082+.074*i
        rod((x,8.011,.58),(x,8.31,.553),.035,'357448',12,.027)
    for i in range(6):produce(-4.54+(i%3)*.134,8.197+(i//3)*.123,1.174,.062)
    group('TOMATO_两人份鲜番茄')
    for x in [-4.47,-4.294]:produce(x,8.03,1.172,.065)
    group('CRISPER_果蔬抽屉')
    box(cx,8.132,.177,1.017,.503,.05,'cedade',.015)
    for k in [-1,1]:
        box(cx+k*.505,8.122,.291,.022,.481,.235,steel)
        for j in range(3):
            x=cx+k*(.091+.148*j)
            for i in range(2):
                y=8.024+i*.168
                if k<0:
                    for a in range(8):ball(x+.043*cos(a),y+.037*sin(a),.289,.039,.057,.097,['599253','85b567','b2ca68'][a%3],10,(.5*cos(a),.5*sin(a),1))
                else:
                    rod((x-.055,y,.26),(x+.061,y,.301),.014,'f08a22',12,.053)
                    ball(x+.069,y,.317,.025,.03,.042,green,8)
    box(cx,7.886,.302,1.023,.024,.231,glass)
    for z in [.203,.424]:box(cx,7.884,z,1.025,.041,.032,steel,.008)
    box(cx,7.851,.406,.304,.043,.036,white,.013)
    for k in [-1,1]:
        group(('FRIDGE_L' if k<0 else 'FRIDGE_R')+'_冷藏门')
        x=cx+k*.295
        box(x,7.793,1.131,.581,.071,2.093,steel,.021)
        box(x,7.834,1.144,.54,.017,2.006,'dce7e4')
        box(cx+k*.064,7.717,1.224,.033,.064,1.211,metal,.015)
        if k>0:
            box(x-.072,7.753,1.543,.151,.012,.249,ink,.006)
            for j in range(4):box(x-.071,7.745,1.612-.044*j,.078 if j else .101,.005,.013,'E82daca' if j==0 else white)
        else:
            # A small landscape postcard pinned to the fridge
            box(x-.039,7.749,1.637,.204,.014,.232,white)
            box(x-.039,7.738,1.649,.178,.01,.167,'80b5c4')
            rod((x-.009,7.727,1.687),(x-.009,7.731,1.687),.032,'ffb768',20)
            for i in range(15):
                h=.059+.027*cos(i*.51)
                box(x-.123+i*.012,7.726,1.566+h*.5,.012,.011,h,'397365')
            rod((x-.043,7.741,1.748),(x-.043,7.716,1.748),.019,'bf552e',20)
        for j,z in enumerate([.543,1.209,1.78]):
            box(x,7.887,z,.484,.104,.028,'cadae0',.012)
            box(x,7.933,z+.093,.492,.014,.054,'d1e4e1')
            for i in range(5):
                c=['7e9e51','c77337','a54135','e2b444','6f8fab'][(i+j)%5]
                drink(x-.182+.091*i,7.885,z+.015,c,white,.88 if j==2 else 1)


def egg(x,y,z):
    for j in range(7):
        a=tau*j/7
        ball(x+.025*cos(a),y+.022*sin(a),z,.039,.038,.008,'fff3ce',12)
    ball(x,y,z+.002,.052,.048,.008,white)
    ball(x-.004,y+.004,z+.01,.027,.027,.017,'ffab10',24)
    ball(x-.01,y-.006,z+.023,.006,.004,.003,'fff1a9',10)
    for k in range(8):
        a=k*2.35
        ball(x+.039*cos(a),y+.036*sin(a),z+.01,.002,.002,.002,ink,6)
def pans():
    group('SKILLET_铸铁煎锅')
    x=-2.672;y=8.041
    lathe(x,y,.962,[(.182,0),(.213,.012),(.234,.067),(.222,.069),(.207,.025),(.188,.014)],'313437',56)
    ring(x,y,1.029,.229,.004,steel)
    rod((x+.198,y-.061,1),(x+.31,y-.119,1.055),.021,metal,12)
    rod((x+.267,y-.096,1.039),(x+.467,y-.206,1.129),.033,wood,20,.027)
    ring(x+.476,y-.21,1.132,.022,.005,metal)
    cyl(x,y,.979,.191,.003,'72502a',48)
    group('HEAT_炉圈')
    ring(x,y,.962,.224,.009,'962a1d')
    group('BLADE_厨刀')
    box(-3.398,5.107,1.045,.009,.243,.085,steel,.004)
    box(-3.398,5.301,1.079,.032,.19,.035,dark,.014)
    for j in range(3):rod((-3.416,5.25+j*.043,1.08),(-3.38,5.25+j*.043,1.08),.005,gold)
    # Food that appears later starts stowed in the solid counter or table.
    group('SLICE_番茄片')
    for k in [-1,1]:
        for i in range(3):
            cut(-3.395+k*(.067+i*.048),5.228+.021*i,.81+.012*i,.061)
    group('FRY_蒜香番茄')
    for i in range(9):
        a=tau*i/9
        cut(x+.157*cos(a),y+.153*sin(a),.852+.003*(i%2),.043)
        ball(x+.149*cos(a+.29),y+.148*sin(a+.29),.859,.012,.019,.005,'e1bd7b',8)
    group('EGGS_双份煎蛋')
    for k in [-1,1]:egg(x+k*.072,y,.854)
    group('TURN_木铲')
    box(x-.102,y+.094,1.078,.079,.114,.016,oak,.007,.31,.46)
    rod((x-.092,y+.093,1.082),(x-.18,y+.344,1.36),.015,wood,12,.021)
    for j in range(3):box(x-.117+.016*j,y+.089,1.088,.005,.045,.003,wood,0,.31,.46)
    for k in range(4):
        group('VAPOR_'+str(k)+'_热气')
        line([(x+.109*cos(1.6*k)+.011*sin(j*.61+k),y+.102*sin(1.6*k)+.012*sin(.55*j),.62+.014*j) for j in range(10)],.0026,'f2e7cf')
def cup(x,y,z,s):
    c=white if s<0 else '73b4a4'
    cyl(x,y,z+.008,.104,.014,c,32)
    lathe(x,y,z+.013,[(.042,0),(.058,.013),(.074,.063),(.076,.096),(.069,.096),(.066,.066),(.052,.02),(.033,.012)],c,40)
    ring(x,y,z+.109,.073,.004,gold if s>0 else white)
    ring(x,y+s*.079,z+.069,.031,.008,c,(1,0,0))
def cafe():
    group('BREWER_双头意式咖啡机')
    x=4.389;y=5.1
    box(4.637,y,1.241,.305,.756,.561,'315450',.046)
    box(4.509,y,1.46,.565,.761,.195,'346761',.042)
    box(4.224,y,1.444,.044,.738,.133,metal,.012)
    box(4.504,y,.989,.523,.726,.072,metal,.023)
    for i in range(17):box(4.362,y+(i-8)*.039,1.028,.237,.017,.009,steel)
    for k in [-1,1]:
        v=y+.158*k
        cyl(x,v,1.339,.098,.07,steel)
        cyl(x,v,1.296,.071,.022,metal)
        cyl(x,v,1.27,.016,.052,gold)
        rod((4.203,v,1.444),(4.173,v,1.444),.055,gold,36)
        rod((4.172,v,1.444),(4.165,v,1.444),.044,white,36)
        rod((4.16,v,1.444),(4.16,v+.023*k,1.474),.004,ink)
        for j in range(3):rod((4.201,y+k*(.246+j*.041),1.441),(4.191,y+k*(.246+j*.041),1.441),.013,lamp if j==0 else steel,16)
        rod((x,v,1.335),(x-.215,v+k*.056,1.36),.016,wood,16,.023)
        group(('CUPA_' if k<0 else 'CUPB_')+'咖啡杯')
        cup(x,v,1.034,k)
        group(('BEAN_A' if k<0 else 'BEAN_B')+'_意式浓缩')
        cyl(x,v,1.068,.066,.012,'653519',36)
        ring(x,v,1.074,.061,.004,'b27037')
        group(('CREAM_A' if k<0 else 'CREAM_B')+'_奶泡拉花')
        cyl(x,v,1.045,.064,.004,'cd874a',36)
        for j in range(4):
            for h in [-1,1]:
                ball(x+.024-.012*j,v+h*(.014-.002*j),1.048,.015,.019-.002*j,.0018,white,16)
        line([(x-.044,v,1.05),(x+.038,v,1.05)],.002,white)
        group(('POUR_A' if k<0 else 'POUR_B')+'_注入')
        cyl(x,v,1.25,.006,.008,'874619',12)
        group('双头咖啡机配件')
    box(4.189,y,1.443,.017,.146,.072,'182c2d',.005)
    for j in range(5):box(4.178,y-.046+j*.023,1.444,.004,.011,.028,'L88eadc')
    line([(4.463,4.771,1.351),(4.307,4.689,1.342),(4.318,4.624,1.165)],.012,steel)
    lathe(4.339,4.598,.952,[(.079,0),(.085,.022),(.065,.193),(.068,.221),(.059,.218),(.053,.195)],steel)
    ring(4.333,4.515,1.067,.046,.009,metal,(1,0,0))
    for k in [-1,1]:
        v=y+k*.163
        cyl(4.536,v,1.578,.091,.053,ink)
        cyl(4.536,v,1.668,.089,.149,glass,32,1,.119)
        cyl(4.536,v,1.756,.121,.023,wood)
        for j in range(78):
            u=R(0,.087);a=R(0,tau)
            ball(4.536+u*cos(a),v+u*sin(a),R(1.625,1.718),.014,.009,.01,pick(['5d311a','874926','42241c']),8)
    for j in range(2):
        v=5.68+.202*j
        cyl(4.556,v,1.099,.085,.285,'8b5028' if j==0 else 'e9bf8f',24)
        cyl(4.556,v,1.249,.089,.033,oak)
        box(4.467,v,1.098,.013,.091,.066,white)
def brunch():
    coldstore();pans();cafe()
    for k in [-1,1]:
        x=-2.59+.43*k;y=1.33
        group(('TOAST_A' if k<0 else 'TOAST_B')+'_番茄煎蛋吐司')
        box(x,y,.675,.176,.193,.032,'a45a2a',.015,.16*k)
        box(x,y,.692,.16,.176,.009,'f3c782',.004,.16*k)
        for i in range(3):
            a=tau*i/3
            cut(x+.046*cos(a),y+.046*sin(a),.702,.043)
        egg(x,y,.717)
        for j in range(4):
            a=j*1.27
            ball(x+.061*cos(a),y+.055*sin(a),.728,.007,.017,.003,'50954a',10)
        for j in range(3):produce(x+.113*cos(j+1),y+.114*sin(j+1),.69,.022,'cf4325')
    group('早餐佐料  /  胡椒与黄油')
    for k in [-1,1]:
        lathe(-2.59+.074*k,1.056,.781,[(.043,0),(.041,.037),(.026,.087),(.039,.117)],wood if k<0 else white)
        ball(-2.59+.074*k,1.056,.926,.04,.04,.037,wood if k<0 else white)

