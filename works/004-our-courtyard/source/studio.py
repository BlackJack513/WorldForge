"""Built-in bar, monitor accessories and motorized blinds."""
def curved(x,light,side):
    # 2.65 m radius ultrawide. Follow the panel with all display elements.
    depth=lambda a:.805-a*a/5.3
    for j in range(48):
        a=(j-23.5)*.032
        box(x+a,depth(a),1.347,.033,.058,.69,ink,0,-a/2.65)
    box(x,.778,1.723,.729,.054,.048,metal,.013)
    box(x,.749,1.716,.663,.013,.012,'Lfff1bd')
    box(x,.897,1.974,.799,.047,.382,ink,.019)
    box(x,.921,1.79,.073,.061,.404,metal)
    group('PIX_'+seat+'_桌面')
    for j in range(48):
        a=(j-23.5)*.031
        # Continuous front surface with shared edges, no overlapping side faces.
        n=len(vs)
        for b,z in [(a-.0155,1.035),(a+.0155,1.035),(a+.0155,1.665),(a-.0155,1.665)]:
            vs.append((x+b,depth(b)-.0415,z))
        face((n,n+1,n+2,n+3),'E254b79' if side<0 else 'E9d395e',True)
        t=.09+.067*sin(5*a+side)+.041*cos(13*a)+R(0,.034)
        n=len(vs)
        for b,z in [(a-.0155,1.037),(a+.0155,1.037),(a+.0155,1.037+t),(a-.0155,1.037+t)]:
            vs.append((x+b,depth(b)-.051,z))
        face((n,n+1,n+2,n+3),'1a1e3f',True)
    rod((x+.197,.735,1.397),(x+.197,.752,1.397),.13,light,48)
    for k in range(17):
        a=R(-.704,.704)
        if abs(a-.197)>.157:ball(x+a,depth(a)-.047,R(1.398,1.623),.006,.005,.006,white,6)
    for k in range(5):
        box(x-.657,depth(-.657)-.058,1.579-k*.077,.042,.006,.042,[white,light,'Eefa867','Eaabbef','Eddeefa'][k])
    box(x,.733,1.08,.542,.01,.033,'212c42')
    for k in range(10):box(x-.227+k*.05,.721,1.08,.022,.006,.02,white if k%2 else light)
    # Auxiliary monitor sits above the main panel on a shared VESA arm.
    box(x,.87,1.975,.766,.013,.343,'E151b36')
    for k in range(23):
        a=k*.029-.321;t=.064+.034*sin(8*a)+.048*cos(a*12)**2
        box(x+a,.859,1.907+t/2,.018,.004,t,light)
    box(x-.172,.858,2.083,.283,.006,.013,white)
    for k in range(3):box(x+.209,.857,2.107-.024*k,.209-.034*k,.005,.006,'6c9db3')
def comfort(x,xx,side,light):
    group('GEAR_'+seat+'_理线与收纳')
    box(x,.947,.687,1.87,.19,.098,'333342',.014)
    box(x-.735*side,.332,.647,.479,.527,.139,metal,.019)
    box(x-.735*side,.061,.657,.411,.023,.017,gold)
    for k in [-1,1]:
        box(x+k*1.136,.491,.447,.069,.119,.566,steel,.011)
        box(xx+k*.492,.602,.903,.139,.126,.211,ink,.016)
        rod((xx+k*.492,.534,.893),(xx+k*.492,.527,.893),.052,metal,24)
        ring(xx+k*.492,.521,.893,.042,.004,light,(0,1,0))
    cyl(x+side*.885,.078,.806,.082,.014,metal)
    ring(x+side*.885,.078,.814,.069,.003,light)
    # microphone arm
    u=xx+side*.65
    line([(u,.437,.812),(u,.429,1.249),(u-.224*side,.159,1.134)],.016,metal)
    line([(u,.437,1.203),(u-.224*side,.159,1.088)],.009,steel)
    for q in [(u,.432,1.224),(u-.22*side,.16,1.11)]:ball(*q,.032,.032,.032,ink)
    ball(u-.217*side,.153,1.039,.047,.049,.091,metal)
    ring(u-.217*side,.151,1.022,.052,.009,light)
    box(xx-side*.492,.124,.821,.174,.195,.023,ink,.01)
    ring(xx-side*.492,.124,.834,.072,.004,light)
    box(xx-side*.491,.124,.846,.095,.163,.016,metal,.007)
    box(xx-side*.491,.124,.856,.083,.142,.005,'1b2838')
    box(xx-side*.491,.124,.861,.032,.014,.004,'L9bebb4')
    box(xx+.231,.59,.854,.143,.079,.094,metal,.017)
    box(xx+.231,.548,.939,.119,.02,.202,ink,.009,0,-.116)
    box(xx+.231,.535,.939,.106,.011,.18,'E566ca3',0,0,-.116)
    # Two different original mascots
    u=x+side*1.128
    cyl(u,.092,.816,.066,.034,metal)
    ball(u,.092,.891,.053,.047,.066,white)
    ball(u,.092,.967,.071,.059,.063,light)
    for k in [-1,1]:
        ball(u+k*.023,.039,.966,.009,.007,.013,ink,8)
        ball(u+k*.039,.092,1.032,.017,.018,.041 if side<0 else .022,white)
    group('POWER_'+seat+'_开关')
    rod((x+side*1.012,.218,.862),(x+side*1.012,.192,.862),.033,white,20)
    ring(x+side*1.012,.189,.862,.022,.004,light,(0,1,0))
    group('MEM_'+seat+'_记忆按键')
    box(x+.622,-.067,.724,.169,.054,.053,metal,.012)
    for i in range(3):box(x+.596+.043*i,-.098,.729,.021,.009,.013,light)
    group('BASE_'+seat+'_脚踏与桌脚')
    box(xx,.456,.145,.678,.372,.085,'404555',.029,0,.152)
    for j in range(7):box(xx,.36+.035*j,.19+.0053*j,.599,.008,.012,ink)
def soda(x,y,z,c):
    lathe(x,y,z,[(.034,0),(.039,.006),(.042,.024),(.042,.146),(.035,.158)],c,20)
    for t in [.005,.16]:cyl(x,y,z+t,.036,.006,steel,20)
    ring(x+.007,y,z+.165,.009,.002,metal)
    for k in range(9):
        a=(k-4)*.27
        ball(x+.042*cos(a),y+.042*sin(a),z+.078+.014*sin(a*3),.002,.011,.013,white,8)
def studio():
    group('BAR_西墙深色橡木餐边柜','12   零食站与场景控制')
    box(-12.759,-2.269,1.067,.075,3.009,2.052,dark)
    for y in [-3.76,-.78]:box(-12.533,y,1.092,.553,.067,2.098,wood)
    for z in [.104,1.038,2.111]:box(-12.54,-2.269,z,.566,3.025,.059,oak)
    for z in [1.068,2.123]:box(-12.254,-2.269,z,.014,2.961,.017,lamp)
    for j in range(3):
        y=-2.509+j*.68
        box(-12.531,y,.577,.489,.658,.861,wood)
        box(-12.271,y,.561,.047,.655,.846,oak)
        box(-12.242,y,.896,.027,.244,.018,gold)
    # Recess, cool white light, three stocked racks
    y=-3.298
    box(-12.697,y,.574,.037,.801,.881,'243341')
    for k in [-1,1]:box(-12.51,y+k*.398,.559,.448,.04,.906,metal)
    group('ICELED_微光')
    for k in [-1,1]:box(-12.322,y+k*.366,.568,.013,.016,.797,'L9ce6ff')
    group('COLD_气泡饮料')
    for j in range(3):
        z=.184+j*.282
        box(-12.516,y,z,.402,.749,.019,steel)
        for i in range(6):
            if j==2 and i in [2,3]:continue
            soda(-12.381,y-.279+.112*i,z+.012,['b62530','d08717','1a838b','34609a'][(i//3+j)%4])
    for k in [-1,1]:
        group(('COLA_L' if k<0 else 'COLA_R')+'_冰可乐')
        soda(-12.381,y+k*.056,.76,'cb2426')
    group('ICE_玻璃冰箱门')
    box(-12.266,y,.565,.018,.764,.839,glass)
    for k in [-1,1]:
        box(-12.259,y+k*.379,.565,.061,.044,.886,metal)
        box(-12.259,y,.565+k*.421,.061,.758,.044,metal)
    box(-12.194,y+.329,.65,.07,.028,.463,gold,.01)
    group('BIN_隐藏垃圾桶')
    box(-12.21,-1.154,.564,.05,.619,.869,wood)
    box(-12.176,-1.154,.893,.016,.214,.019,gold)
    group('TREAT_储物陈列')
    for i in range(2):
        z=1.369+i*.364
        box(-12.587,-2.138,z,.303,1.003,.033,wood)
        for j in range(5):
            v=-2.526+.191*j
            if i:
                c=['ef9d34','a43822','4e9a82','e8b767','b95335'][j]
                box(-12.551,v,z+.161,.136,.167,.271,c,.034)
                for k in [-1,1]:box(-12.55,v,z+.161+k*.144,.11,.176,.024,c)
                rod((-12.478,v,z+.167),(-12.475,v,z+.167),.061,white,16)
                rod((-12.473,v,z+.167),(-12.469,v,z+.167),.039,oak,12)
            else:
                cyl(-12.534,v,z+.13,.077,.215,'9c6137' if j%2 else 'bf9a63')
                cyl(-12.534,v,z+.245,.081,.025,gold)
                cyl(-12.534,v,z+.145,.078,.065,white)
    for i in range(5):box(-12.471,-2.49+.008*i,1.093+i*.033,.209,.27,.029,'643126' if i%2 else 'a7512f',.012)
    # Popcorn machine
    v=-3.216
    box(-12.514,v,1.16,.409,.53,.181,'b73729',.036)
    box(-12.514,v,1.537,.346,.458,.565,glass)
    for k in [-1,1]:
        for j in [-1,1]:box(-12.514+k*.178,v+.23*j,1.532,.022,.023,.577,gold)
    box(-12.514,v,1.87,.437,.569,.129,'b73729',.036)
    for i in range(7):box(-12.291,v-.21+.07*i,1.871,.01,.034,.109,wall)
    cyl(-12.514,v,1.693,.122,.159,steel)
    for i in range(100):
        ball(R(-12.65,-12.377),v+R(-.18,.18),R(1.268,1.384),.029,.027,.032,pick([white,'efbd60','ffd984']),8,flat=True)
    # Ice and chilled water dispenser
    v=-1.208
    box(-12.531,v,1.457,.368,.525,.769,'303f4a',.041)
    box(-12.339,v,1.386,.024,.389,.422,ink)
    for k in [-1,1]:
        box(-12.313,v+.094*k,1.633,.075,.054,.109,steel)
        box(-12.339,v+.094*k,1.75,.019,.056,.016,'L49d9ff' if k>0 else lamp)
    mug(-12.362,-1.849,1.07,white);mug(-12.38,-2.055,1.07,'58a6a3')
    group('PANEL_四景触屏')
    box(-5.142,.329,1.382,.094,.512,.787,metal,.043)
    for j,c in enumerate(['Lffc179','L79dffa','Lf28ca9','Ea9b8f6']):
        box(-5.201,.339,1.63-j*.168,.025,.41,.132,'1b2632',.012)
        rod((-5.217,.451,1.632-j*.168),(-5.23,.451,1.632-j*.168),.031,c,20)
        box(-5.222,.272,1.636-j*.168,.01,.159,.016,c)
    group('PATH_脚灯')
    for x in [-5.123,-12.771]:
        box(x,-2.435,.15,.028,3.776,.024,'Effb960')
    box(-9.743,1.06,.146,5.522,.023,.021,'Effb960')
    group('CONSOLE_游戏收藏柜与低音炮')
    box(-5.647,-3.773,.362,.212,.303,.463,'dddde7',.033)
    box(-5.762,-3.773,.361,.02,.133,.418,ink)
    box(-5.772,-3.769,.388,.006,.018,.272,'L28cdf6')
    box(-5.677,-1.027,.364,.454,.434,.609,ink,.048)
    rod((-5.908,-1.027,.349),(-5.932,-1.027,.349),.163,metal,28)
    for z in [.15,.487]:box(-5.636,-1.564,z,.285,.64,.046,wood)
    for i in range(14):
        v=-3.17+i*.071
        box(-5.641,v,.375,.113,.062,.238,pick(['5d88ba','9ab8aa','bf6845','8c679b','deb873']))
        box(-5.702,v,.429,.014,.033,.051,white)
    for k in [-1,1]:
        box(-5.619,-2.647+k*1.846,2.337,.121,.189,.493,metal,.019)
        for z in [2.244,2.439]:rod((-5.683,-2.647+k*1.846,z),(-5.696,-2.647+k*1.846,z),.063,ink,16)
        box(-11.756,-2.645+k*1.26,2.861,.243,.181,.347,ink,.027)
        rod((-11.63,-2.645+k*1.26,2.8),(-11.606,-2.645+k*1.26,2.8),.062,metal,20)
    group('CHARGE_双手柄充电座')
    box(-5.565,-1.564,.291,.231,.496,.109,steel,.021)
    for s in [-1,1]:
        box(-5.556,-1.562+.112*s,.36,.124,.088,.06,ink)
        box(-5.692,-1.562+.112*s,.305,.011,.063,.012,'L4bf6bf')
def shades():
    group('电机  /  隐藏轨道','13   电动帘')
    for key,x,y,w,b,top,side,c in [
        ('GAME',-8.62,-4.618,7.04,.07,3.07,0,'F423d5a'),
        ('LOUNGE',0,-1.516,9.73,.07,3.25,0,'Fe3cfaf'),
        ('BED',7.12,-4.602,4.04,.07,3.07,0,'Fad937e'),
        ('BED2',9.733,-2.2,3.21,.391,3.065,1,'Fad937e'),
        ('READ',-12.719,5.69,4.199,.04,3.046,1,'Fe8dfc4'),
        ('FOYER',3.09,8.414,3.745,.09,3.819,0,'Fe3cfaf')]:
        group('轨道 '+key)
        box(x,y,top,w if not side else .11,.11 if not side else w,.075,metal)
        for k in [-1,1]:
            tag=key+('A' if k<0 else 'B')
            group('DRAPE_'+tag+'_对开')
            a=x if side else x+k*w/2;v=y+k*w/2 if side else y
            n=round(w*4.8)
            for j in range(n):
                q=-k*(j+.5)*.39/n
                box(a if side else a+q,v+q if side else v,(top+b)/2,.091 if side else .395/n,.395/n if side else .091,top-b-.057,c if j%2==0 else ('F38354e' if key=='GAME' else 'Fbfac96'))
    for key,x,y,w,h in [('GAME',-12.732,-2.2,3.21,.84),('BATH',10.94,8.405,3.86,2.9)]:
        group('BLIND_'+key+'_防潮卷帘')
        box(x,y,2.975,w if key=='BATH' else .042,.042 if key=='BATH' else w,.131,'F939581' if key=='BATH' else 'F36354c')

