group('双人电竞舱  /  吸音格栅','06   电竞与体感客厅')
box(-9,-1.73,.023,7.67,5.611,.04,'F292942',.016)
box(-9.804,1.174,1.534,5.948,.042,3.056,'15192c')
slats(-9.81,1.118,1.555,5.93,3.051,'343349',.077)
for side in [-1,1]:
    x=-9.795+1.297*side
    light='L40dbfd' if side<0 else 'Lff609e'
    seat='L' if side<0 else 'R'
    group('DESK_'+seat+'_升降桌')
    box(x,.491,.761,2.581,1.112,.073,ink,.024)
    box(x,-.065,.753,2.549,.019,.013,light)
    xx=x-.165*side
    box(xx,.939,1.257,.084,.096,.899,metal)
    box(xx,.883,.819,.408,.26,.041,metal,.017)
    curved(xx,light,side)
    group('KEY_'+seat+'_键盘')
    box(xx,.28,.811,1.191,.515,.016,'35384e',.006)
    box(xx-.091,.281,.835,.568,.201,.029,metal,.012)
    for i in range(17):
        for j in range(6):box(xx-.347+i*.032,.202+j*.032,.856,.027,.027,.016,light if j in [0,5] or i%8==0 else pick([white,'838ba9',ink]))
    ball(xx+.368,.226,.856,.043,.071,.034,white)
    # Freestanding headset dock with padded headband and ear cups
    u=xx-side*.624
    cyl(u,.511,.836,.117,.048,metal)
    rod((u,.543,.847),(u,.543,1.219),.013,steel)
    box(u,.496,1.227,.124,.117,.031,metal,.013)
    arc=[(u+.149*cos(i*pi/20),.406,1.104+.166*sin(i*pi/20)) for i in range(21)]
    line(arc,.025,ink)
    line([(a,b-.02,c) for a,b,c in arc],.006,light)
    for k in [-1,1]:
        ball(u+k*.139,.408,1.083,.053,.085,.113,metal,20)
        ball(u+k*.104,.408,1.083,.042,.081,.097,'e1d9db',16)
        ring(u+k*.19,.408,1.084,.053,.009,light,(1,0,0))
    comfort(x,xx,side,light)
    for k in [-1,1]:
        box(x+k*1.136,.491,.406,.091,.159,.67,metal,.015)
        box(x+k*1.136,.491,.076,.117,.838,.064,metal,.019)
    group('PC_'+seat+'_冷却回路')
    # See-through showcase facing the seat
    u=x+side*1.012
    for v in [.822,1.589]:box(u,.586,v,.506,.704,.047,metal,.017)
    box(u,.906,1.203,.502,.06,.773,ink)
    box(u,.674,1.214,.426,.046,.655,'252c42')
    box(u,.221,1.196,.498,.01,.713,glass)
    for s in [-1,1]:
        box(u+s*.239,.56,1.199,.031,.692,.744,metal)
        box(u+s*.213,.219,1.199,.009,.012,.692,light)
        box(u+s*.13,.49,1.515,.203,.434,.07,ink)
    box(u,.506,1.022,.422,.373,.074,steel,.008)
    box(u,.313,1.025,.39,.014,.018,light)
    rod((u-.055,.449,1.256),(u-.055,.654,1.256),.086,metal,28)
    ring(u-.055,.438,1.256,.067,.014,light,(0,1,0))
    cyl(u+.126,.403,1.239,.046,.312,light)
    for z in [1.066,1.403]:cyl(u+.126,.403,z,.058,.048,steel)
    for path in [[(-.055,1.324),(-.055,1.424),(.126,1.424)],[(.126,1.057),(.126,.919),(-.17,.919),(-.17,1.259),(-.127,1.259)]]:
        line([(u+a,.375,z) for a,z in path],.014,light)
        for a,z in path:ball(u+a,.375,z,.019,.019,.019,steel,8)
    # Visible radiator fan behind a wire guard
    fx=u-.084;fz=1.277
    box(fx,.329,fz,.262,.039,.268,ink,.018)
    ring(fx,.298,fz,.118,.009,light,(0,1,0))
    ring(fx,.288,fz,.106,.004,steel,(0,1,0))
    for j in range(4):
        a=.785+pi/2*j
        rod((fx,.255,fz),(fx+.161*cos(a),.255,fz+.161*sin(a)),.005,steel)
    group(('FAN_L' if side<0 else 'FAN_R')+'_水冷风扇')
    for i in range(9):
        a=tau*i/9
        ball(fx+.064*cos(a),.281,fz+.064*sin(a),.025,.009,.049,'62717e',10,(cos(a+.51),0,sin(a+.51)))
    rod((fx,.252,fz),(fx,.311,fz),.039,light,24)
    group('WALL_'+seat+'_灯板')
    box(x,1.029,2.45,2.501,.033,.016,light)
    for j in range(7):
        px=x+(j-3)*.248;pz=2.68+.195*(j%2)
        rod((px,1.026,pz),(px,1.081,pz),.132,light if j%3 else '516083',6)
    group('人体工学椅')
    x=xx;y=-.734
    for j in range(5):
        a=tau*j/5;q=(x+.294*cos(a),y+.294*sin(a),.104)
        rod((x,y,.151),q,.027,metal);ball(*q[:2],.089,.046,.041,.046,ink,10)
    cyl(x,y,.29,.054,.35,metal)
    box(x,y,.519,.626,.581,.16,'303541',.073)
    box(x,y-.281,1.019,.542,.153,.957,'292e39',.076,0,.137)
    box(x,y-.376,1.368,.411,.102,.217,'444554',.049,0,.137)
    for k in [-1,1]:
        box(x+k*.239,y-.369,1.048,.023,.023,.711,light,.01,0,.137)
        box(x+k*.338,y,.612,.052,.084,.223,ink)
        box(x+k*.338,y,.719,.083,.29,.061,metal,.029)
group('巨幕  /  双人星际竞速')
# West facing 3.44 m glass panel, set into an acoustic wall
cy=-2.647
box(-5.148,cy,1.58,.069,3.917,3.027,'27233c')
for k in [-1,1]:box(-5.196,cy+k*1.84,1.56,.027,.032,2.748,'L52ddff' if k<0 else 'Lff558c')
box(-5.264,cy,1.643,.135,3.508,1.995,ink,.046)
box(-5.34,cy,1.643,.023,3.436,1.933,'E191844')
group('DISPLAY_游戏画面')
def dot(y,z,r,c,depth=.0):rod((-5.356-depth,y,z),(-5.366-depth,y,z),r,c,48)
dot(cy+.57,1.986,.483,'Eb44775')
dot(cy+.57,1.986,.4,'Efa835d',.012)
for i in range(84):
    y=R(-1.68,1.68);z=R(1.528,2.567)
    if hypot(y-.57,z-1.986)>.51:dot(cy+y,z,R(.003,.015),pick(['Effe7b9','E88d6ff']),.017)
for j in range(2):
    for i in range(90):
        y=-1.69+.038*i;h=.31+.141*sin(y*4.7+j)+.114*sin(y*7.9-j)+R(.01,.129)
        box(-5.393-.019*j,cy+y,1.123-.14*j+h*.5,.015,.039,h,'E602462' if j==0 else 'E302052')
box(-5.429,cy,.983,.011,3.414,.584,'E271744')
for j in range(-8,9):
    rod((-5.442,cy+.097*j,1.272),(-5.442,cy+.211*j,.694),.006,'E713ca1')
for i in range(8):box(-5.442,cy,.713+.542*(1-(1-i/8)**2),.009,3.403,.008,'E9751a4')
for side in [-1,1]:
    group(('SHIP_A' if side<0 else 'SHIP_B')+'_双人飞船')
    y=cy+.64*side;z=1.361+side*.061
    light='L4eeaff' if side<0 else 'Lff656f'
    ball(-5.464,y,z,.014,.219,.063,white)
    ball(-5.481,y,z+.042,.018,.077,.061,'E338cda')
    for k in [-1,1]:
        box(-5.482,y+.152*k,z,.019,.073,.16,light,.009,0,k*.35)
        ball(-5.486,y+.152*k,z-.107,.015,.024,.108,'Lffb735')
group('巨幕音响与体感摄像头')
box(-5.382,cy,2.689,.098,.303,.069,ink,.027)
dot(cy,2.685,.023,'L91fff9',.081)
box(-5.383,cy,.398,.494,3.388,.389,'383049',.044)
box(-5.498,cy,.631,.173,1.647,.081,ink,.019)
for k in [-1,1]:
    box(-5.498,cy+1.844*k,.805,.208,.252,.408,ink,.028)
    for z in [.723,.893]:dot(cy+1.844*k,z,.069,metal,.251)
group('双人躺式沙发  /  电动搁脚板')
for k in [-1,1]:
    seat='L' if k<0 else 'R'
    group('ARM_'+seat+'_独立坐垫')
    y=cy+k*.618
    box(-9.713,y,.247,1.327,1.186,.367,'403948',.119)
    box(-9.57,y,.51,1.123,1.166,.254,'F796985',.121)
    group('BACK_'+seat+'_电动椅背')
    box(-10.162,y,.913,1.13,.31,1.114,'F796985',.147,pi/2,-.436)
    box(-10.276,y,1.278,.773,.235,.331,'Fad93ac',.112,pi/2,-.436)
    group('FOOT_'+seat+'_电动搁脚')
    box(-8.79,y,.398,.477,1.084,.221,'F796985',.102)
    for t in [-1,1]:rod((-9.194,y+.35*t,.205),(-8.65,y+.35*t,.307),.036,metal)
    group('CUP_'+seat+'_冷暖杯座')
    box(-9.635,y+k*.602,.604,1.229,.196,.34,'444057',.086)
    cyl(-9.277,y+k*.602,.772,.082,.028,metal)
    ring(-9.277,y+k*.602,.793,.075,.006,'L63ceff')
    if k>0:
        for j in range(3):
            box(-9.726,y+.639,.8+.039*j,.465,.342,.049,'Fcc884a',.022)
        box(-9.726,y+.795,.642,.462,.051,.486,'Fcc884a',.025)
        for j in range(11):box(-9.931+.041*j,y+.795,.375,.011,.022,.069,cream)
    group('PAD_'+seat+'_手柄')
    # Paired controllers with thumbsticks, triggers and wrist loops
    x=-9.322
    box(x,y,.696,.176,.348,.105,white,.046)
    for j in [-1,1]:
        ball(x-.051,y+.138*j,.689,.131,.057,.06,white)
        cyl(x,y+j*.081,.764,.026,.041,ink)
        cyl(x,y+j*.081,.788,.032,.014,metal)
    for j in range(4):cyl(x+.04+.026*cos(j*pi/2),y+.128+.026*sin(j*pi/2),.75,.01,.012,['Lff6e75','L8bcdff','Lf6cc63','L77ebb7'][j])
    box(x+.021,y-.142,.754,.065,.017,.012,ink)
    box(x+.021,y-.142,.754,.017,.065,.012,ink)
    ring(x-.166,y,.652,.066,.005,metal)

group('阅读长廊')
box(-9.855,1.898,.253,2.349,.461,.479,oak,.044)
box(-9.855,1.898,.548,2.326,.454,.137,sage,.064)

