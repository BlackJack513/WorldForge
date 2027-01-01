# Retain the eastern wall picture. The original lower box leaves space for a real roll-out.
o=get('通廊家政柜.001')
assert len(o.data.vertices)==1366
remove_vertices(o,0,40)
o.name='东廊 · 挂画与绿植'
# Place the plant in a wall shelf to keep the entire floor usable.
for v in o.data.vertices[472:]:
    q=o.matrix_world@v.co
    v.co+=Vector((7.327+.464*(q.x-8.64),2.604+.464*(q.y-2.4),1.251+.464*q.z))-q
group('东廊 · 双格床品柜','32  东廊 / 晒好的床品')
panel(7.327,2.615,1.224,.62,.333,.054,wood)
for x in (7.109,7.545):panel(x,2.747,1.131,.057,.066,.136,brass)
box(9.786,2.09,1.362,.052,1.399,2.724,wood)
for y in (1.416,2.764):panel(9.464,y,1.359,.605,.05,2.718,oak)
panel(9.474,2.09,1.315,.572,.048,2.63,cedar)
for z in (.941,1.518,2.09,2.672):
    panel(9.466,2.09,z,.609,1.331,.052,oak)
    for y in [1.754,2.426]:
        box(9.233,y,z-.03,.023,.536,.012,'Lffdda2')
box(9.17,2.09,2.655,.107,1.432,.105,pine,.015)
box(9.112,2.09,2.671,.009,1.412,.014,brass)
for j,y in enumerate((1.753,2.426)):
    group(['晒过的薄被 · 蜂蜜','换洗套件 · 松林'][j])
    accent=[clay,fern][j];color=['Fe5aa76','F88af9f'][j]
    panel(9.142,y,1.517,.05,.384,.094,pine)
    east(['琥 珀','青 松'][j],9.115,y,1.517,.212,.055,white)
    for i in range(3):
        z=1.041+i*.136
        box(9.469,y,z,.511,.575,.135,[color,white,color][i],.052)
        for k in (0,1):
            rail(9.215,y,z-.016+.024*k,.466,.005,accent)
        for k in (-1,1):box(9.208,y+.199*k,z,.012,.034,.079,linen,.005)
    for i in range(2):
        z=1.661+i*.226
        box(9.462,y,z,.52,.59,.223,linen if i else color,.086)
        rail(9.202,y,z,.46,.008,accent)
        for s in (-1,1):
            line([(9.203,y+s*.23,z),(9.212,y+s*.256,z),(9.245,y+s*.283,z),(9.361,y+s*.298,z)],.007,accent)
    for k in range(2):
        yy=y-.135+.27*k
        disk(9.459,yy,2.255,.128,.487,linen if k else color)
        for r in (.044,.085,.119):loop(9.21,yy,2.255,r,.004,accent)
    panel(9.463,y,2.459,.481,.57,.136,color)
    for a in range(4):box(9.218,y-.196+a*.019,2.459,.009,.009,.119,white)
group('干区 · 备用枕套与收纳篮')
for z in [.064,.478]:
    panel(9.47,2.425,z,.58,.626,.042,cedar)
    for i in range(3):
        panel(9.468,2.425,z+.082+.104*i,.501,.556,.101,[jade,white,linen][i])
        box(9.216,2.425,z+.082+.104*i,.008,.415,.009,fern)
group('G32cart_带脚轮床品车')
xc=9.426;yc=1.754
panel(xc,yc,.127,.516,.518,.049,wood)
for x in [xc-.179,xc+.179]:
    for y in [yc-.192,yc+.192]:
        rail(x,y,.051,.038,.05,coal)
        rail(x,y,.051,.046,.027,brass)
        cyl(x,y,.09,.016,.057,steel)
for s in (-1,1):
    for i in range(8):
        u=(i-3.5)*.061
        panel(xc+s*.244,yc+u,.417,.016,.034,.519,oak)
        panel(xc+u,yc+s*.244,.417,.034,.016,.519,oak)
    for j in range(11):
        z=.185+j*.045
        box(xc+s*.253,yc,z,.011,.506,.016,'c58954')
        box(xc,yc+s*.253,z,.506,.011,.016,'c58954')
    panel(xc+s*.231,yc,.417,.01,.457,.521,jade)
    panel(xc,yc+s*.231,.417,.457,.01,.521,jade)
    panel(xc+s*.242,yc,.689,.04,.522,.053,pine)
    panel(xc,yc+s*.242,.689,.455,.04,.053,pine)
    cyl(xc-.244,yc+s*.173,.762,.014,.162,brass)
rail(xc-.244,yc,.843,.382,.021,wood)
for i in range(3):box(xc,yc,.565+i*.071,.401,.421,.072,[linen,clay,white][i],.033)
panel(xc-.265,yc,.44,.016,.328,.131,fern)
east('换 洗',xc-.276,yc,.44,.204,.073,white)

