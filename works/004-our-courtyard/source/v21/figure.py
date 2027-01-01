"""Sculpted sections, tapered locks, layered irises, knotwork and folded wings.
Rest axes for a standing adult facing south. Meshes are local to anatomical frames."""
skin='ffe1d7';shade='e5a798';lip='ab5968';iris='8070b1';rim='493657';lash='43293f';brow='956b81'
silk='Ff9f6ff';silver='Mada5c5';edge='M776789';thread='Mdebd86';blush='f9c9c1'
hair='f4efff';cold='dcd5ef';deep='b5a9d6';lilac='Fcfc1ea';violet='F655579'
group('Z21pelvis_腰胯与分片裙','21  知秋  /  白龙')
def piece(k,n):group('Z21'+k+'_'+n)
def bead(p,r,c):ball(*p,r,r,r,c,16)
def section(rows,c,n=40,ruffle=0):
 # rows (height, horizontal half-width, depth, y centre, optional x centre)
 start=len(vs)
 for j,(z,w,d,y,*offset) in enumerate(rows):
    for i in range(n):
        a=tau*i/n;r=1+ruffle*(1-j/(len(rows)-1))*cos(a*12)
        vs.append(((offset or [0])[0]+w*cos(a)*r,y+d*sin(a)*r,z))
        if j:
            u=start+j*n+i;v=start+j*n+(i+1)%n
            face((u-n,v-n,v,u),c,True)
 face(tuple(range(start+n-1,start-1,-1)),c)
 face(tuple(range(len(vs)-n,len(vs))),c)
def lock(pts,radii,c,flat=.56,n=10):
 if len(pts)>=4:
    raw=[Vector((*v,r)) for v,r in zip(pts,radii)]
    raw=[raw[0]]+raw+[raw[-1]]
    rr=[]
    for a,b,d,e in zip(raw,raw[1:],raw[2:],raw[3:]):
        for u in (0,.33333,.66667):rr.append(b+(.5*u)*((d-a)+u*((2*a-5*b+4*d-e)+u*(3*b-a-3*d+e))))
    rr.append(raw[-1]);pts=[r[:3] for r in rr];radii=[max(.00025,r[3]) for r in rr]
 pts=list(map(Vector,pts));start=len(vs);b=Vector((0,1,0))
 for j,(p,r) in enumerate(zip(pts,radii)):
    d=(pts[min(len(pts)-1,j+1)]-pts[max(0,j-1)]).normalized()
    if abs(d.dot(b))>.995:b=Vector((0,0,1))
    x=b.cross(d).normalized();b=d.cross(x).normalized()
    for i in range(n):
        a=tau*i/n
        vs.append(tuple(p+r*(cos(a)*x+flat*sin(a)*b)))
        if j:
            u=start+j*n+i;v=start+j*n+(i+1)%n
            face((u-n,v-n,v,u),c,True)
 face(tuple(range(start+n-1,start-1,-1)),c);face(tuple(range(len(vs)-n,len(vs))),c)
def knot(p,r):
 x,y,z=p
 bead(p,r*.46,edge)
 for j in range(6):
    a=tau*j/6
    path=[(x+r*(cos(a)*(.54+.44*cos(v))-.29*sin(a)*sin(v)),y-.006+.003*cos(v),z+r*(sin(a)*(.54+.44*cos(v))+.29*cos(a)*sin(v))) for v in (k*tau/14 for k in range(15))]
    line(path,r*.152,edge);line([(x0,y0-r*.084,z0) for x0,y0,z0 in path],r*.094,hair)
 bead((x,y-.012,z),r*.215,thread)
 for s in [-1,1]:
    rod((x,y,z-r*.62),(x+s*r*.38,y,z-r*(1.72+s*.18)),.00155,thread)
    ball(x+s*r*.38,y,z-r*(1.98+s*.18),r*.102,r*.102,r*.34,iris)
# Fluted wrap tunic, side openings over close-fitting silk, hem above knees for walking.
section([(-.397,.255,.337,-.02),(-.36,.25,.313,-.017),(-.258,.231,.257,-.012),(-.165,.214,.198,-.003),(-.09,.195,.164,0),(.013,.179,.134,.012),(.078,.158,.12,.011),(.141,.135,.103,.009)],silk,72,.045)
for z,w,d,c in [(.077,.159,.123,edge),(.087,.155,.119,thread)]:
 ring(0,.006,z,w,.003,c,ratio=d/w)
for z in [-.394,-.375]:
 line([(.257*cos(a)*(1+.045*cos(12*a)),.338*sin(a)*(1+.045*cos(12*a))-.02,z) for a in [i*tau/96 for i in range(97)]],.0035,silver if z>-.39 else edge)
for s in (-1,1):
 line([(0,-.117,.082),(s*.085,-.098,.065),(s*.146,-.073,.046)],.003,silver)
 knot((s*.134,-.082,.059),.032)
 for j in range(3):
    a=s*(.34+j*.21)
    line([(w*sin(a),-d*cos(a)-.003,z) for w,d,z in [(.266,.366,-.393),(.238,.277,-.258),(.208,.185,-.09),(.179,.146,.01)]],.0014,silver)
piece('spine','脊柱与斜襟')
section([(.025,.171,.125,.01),(.112,.151,.115,.005),(.20,.123,.094,.006),(.245,.122,.096,.003),(.33,.14,.109,.0),(.408,.16,.133,-.012),(.462,.167,.106,0),(.497,.176,.091,.007),(.509,.122,.077,0),(.529,.061,.056,-.002),(.548,.054,.05,-.002)],silk,56)
for z,w,c in [(.549,.055,edge),(.537,.057,silver)]:ring(0,-.002,z,w,.002,c,ratio=.94)
for d in [0,.007]:
 line([(-.047+d,-.034,.539),(-.014+d,-.077,.516),(.077+d,-.089,.484),(.132+d,-.077,.42),(.141+d,-.029,.348)],.0023,edge if not d else silver)
for j in range(4):
 x=.018+.033*j;z=.503-j*.019
 bead((x,-.091,z),.005,thread)
knot((0,-.106,.469),.021)
for s in [-1,1]:
 line([(s*.13,-.076,.378),(s*.098,-.083,.308),(s*.087,-.067,.2),(s*.119,-.075,.111)],.0025,silver)
piece('neck','颈')
section([(-.025,.048,.046,0),(.046,.041,.043,0),(.09,.054,.047,0)],skin)
piece('head','眉眼与霜角')
# Formed chin, cheek planes, temples and cranium.
section([(-.091,.014,.016,-.059),(-.083,.038,.039,-.043),(-.068,.057,.056,-.032),(-.041,.078,.077,-.018),(-.022,.085,.086,-.01),(.005,.089,.093,-.004),(.046,.091,.097,.003),(.087,.082,.084,.006),(.113,.053,.059,.012),(.124,.017,.02,.013)],skin,64)
# Hand drawn curved eye outline is geometry, with separate cornea, iris, limbal ring and glints.
for s in [-1,1]:
 x=s*.038;z=.002
 ball(x,-.085,z,.0255,.0105,.0143,'fff8fa',32)
 ball(x,-.0926,z+.0006,.0135,.005,.0141,rim,32)
 ball(x,-.0945,z-.0008,.0118,.0045,.012,iris,32)
 ball(x,-.096,z-.0057,.0098,.0033,.0067,'c5b0fa',26)
 ball(x,-.098,z+.001,.0051,.002,.009,'392849',28)
 ball(x-.004,-.1006,z+.006,.0035,.0012,.0035,'Efffdf8',20)
 ball(x+.005,-.0995,z-.005,.0015,.001,.0015,'ffffff')
 lock([(s*u,v,w) for u,v,w in [(.012,-.097,.004),(.022,-.098,.013),(.036,-.097,.016),(.049,-.094,.015),(.062,-.088,.012),(.072,-.083,.02)]],[.0005,.002,.003,.0034,.0036,.0002],lash,.95)
 line([(s*.062,-.089,.012),(s*.055,-.092,-.005),(s*.047,-.096,-.009)],.00115,brow)
 lock([(s*.013,-.096,.029),(s*.033,-.094,.035),(s*.055,-.083,.035),(s*.068,-.073,.031)],[.0008,.0021,.0017,.0002],brow,.85)
 for j in range(3):line([(s*(.05+j*.004),-.082+j*.002,-.019),(s*(.052+j*.004),-.082+j*.002,-.015)],.00065,shade)
 # Tapered ear, inner pinna, ear pendant.
 lock([(s*.077,.001,-.025),(s*.1,.002,-.01),(s*.138,.012,.01)],[.023,.016,.0003],skin,.64)
 line([(s*.087,-.012,-.022),(s*.106,-.005,-.007),(s*.125,.004,.003)],.0026,shade)
 bead((s*.095,-.015,-.031),.005,thread);rod((s*.095,-.015,-.032),(s*.095,-.015,-.071),.0016,silver)
 ball(s*.095,-.015,-.074,.004,.004,.012,iris)
section([(-.031,.001,.001,-.096),(-.026,.005,.004,-.096),(-.021,.004,.005,-.096),(-.011,.002,.002,-.095)],skin,24)
line([(-.003,-.0988,-.029),(0,-.099,-.03),(.003,-.0988,-.028)],.00068,shade)
lock([(-.017,-.092,-.047),(-.006,-.094,-.05),(.005,-.094,-.050),(.016,-.092,-.047)],[.0003,.0014,.0013,.00028],lip,1)
ball(0,-.0928,-.054,.008,.0015,.0019,'faacaa')
# Hair cap behind an open face. Each curved fringe tapers independently.
ball(0,.041,.021,.12,.102,.126,cold,44)
ball(0,.006,.087,.108,.104,.068,hair,44)
for s in [-1,1]:
 for j in range(5):
    u=j/4;end=.001+.075*u+.016*sin(3*j)+.009*s
    lock([(s*.003,-.019,.142),(s*(.019+.025*u),-.068,.132),(s*(.018+.044*u),-.098+.018*u,.092),(s*(.029+.06*u),-.107+.036*u,.067),(s*end,-.108+.044*u,.039-.032*u+.013*sin(4*j+s))],[.015,.023,.022,.013,.00022],(hair,'fffaff',cold)[j%3],.55,14)
 for j in range(4):
    a=j*.012
    lock([(s*.054,0,.124),(s*(.079+a*.45),-.031+a,.084),(s*(.083+a*.71),-.047+a,.013),(s*(.085+a),-.069+a,-.051),(s*(.082+a),-.068+a,-.098-a),(s*(.051+a*2.9),-.071+a,-.132-a*2.18)],[.022,.025,.022,.018,.012,.0005],[hair,cold,hair,deep][j],.73)
 # Carved taper with curved tips and irregular banding.
 def horn(u):return (s*(.08+.039*sin(3.1*u)+.009*u),.018+.041*u,.088+.157*u)
 for j in range(13):
    a=j/13;b=(j+1)/13
    rad=lambda t:.036*(1-t)**1.16+.0007
    rod(horn(a),horn(b),rad(a),'eeeaf8' if j<10 else 'c2b5d8',16,rad(b)+.0015)
    if j%2==1:ring(*horn(a),rad(a)+.0005,.0016,silver,Vector(horn(b))-Vector(horn(a)))
knot((.098,-.067,.053),.034)
lock([(-.008,0,.147),(-.016,-.01,.175),(.002,-.009,.198),(.021,-.005,.205),(.034,-.006,.199)],[.002,.005,.004,.003,.0001],hair,.7)
piece('locks','银发长束')
for j in range(13):
 a=(j-6)/6;v=abs(a)
 pts=[(.062*a,.056,.1),(.111*a,.115-.054*v,.038),(.124*a,.135-.051*v,-.099),(.139*a,.148-.051*v,-.249),(.153*a+.012*sin(j),.169-.033*v,-.42),(.136*a+.024*sin(j),.185-.042*v,-.53),(.14*a+.056*sin(j+1),.198-.04*v,-.805+.118*v+.071*cos(j))]
 lock(pts,[.023,.043,.044,.045,.046,.035,.0004],[cold,hair,'e5dff7',deep][j%4],.79,12)
piece('wings','收拢的双翼')
for s in [-1,1]:
 rootp=(s*.084,.115,.44)
 ribs=[(s*x,y,z) for x,y,z in [(.176,.168,.507),(.28,.232,.2),(.207,.248,.25),(.183,.268,.136),(.128,.255,.233),(.08,.221,.16)]]
 for j,(a,b) in enumerate(zip(ribs,ribs[1:])):
    n=len(vs);vs.extend([rootp,a,b]);face((n,n+1,n+2),[cold,lilac,deep,lilac,cold][j])
    line([rootp,a,b],.0034,silver)
 rod(ribs[0],ribs[1],.009,cold,12,.002)
piece('tail','鳞尾')
pts=[(0,.079,.045),(-.04,.165,-.061),(-.125,.243,-.194),(-.202,.26,-.356),(-.21,.204,-.535),(-.179,.145,-.594),(-.155,.122,-.561)]
rr=[.068,.079,.066,.044,.025,.015,.001]
lock(pts,rr,cold,1,18)
for j in range(1,5):
 for k in range(4):
    t=k/4;p=Vector(pts[j]).lerp(Vector(pts[j+1]),t)
    ring(*p,(1-t)*rr[j]+t*rr[j+1],.0024,deep,Vector(pts[j+1])-Vector(pts[j]))
for s,k in [(-1,'R'),(1,'L')]:
 piece('thigh'+k,'大腿与裙摆')
 section([(-.434,.051,.051,0),(-.32,.056,.069,0),(-.18,.078,.082,.003),(-.07,.082,.09,.006),(0,.079,.08,.007)],silk)
 
 
 ball(0,0,-.442,.05,.051,.054,skin)
 piece('calf'+k,'膝至踝')
 section([(-.44,.028,.035,0),(-.35,.029,.034,0),(-.238,.046,.049,.01),(-.148,.053,.057,.011),(-.058,.044,.048,.002),(0,.048,.047,0)],skin)
 section([(-.432,.034,.041,0),(-.405,.034,.039,0),(-.34,.035,.042,0)],silk)
 ring(0,0,-.346,.035,.003,silver,ratio=1.21)
 piece('shoe'+k,'软底鞋')
 ball(0,-.048,-.042,.041,.114,.035,silk,30)
 ball(0,-.052,-.069,.042,.111,.012,edge,32)
 ball(0,.008,-.012,.037,.051,.038,silk)
 knot((0,-.121,-.016),.014)
 piece('upper'+k,'上臂')
 
 section([(-.32,.035,.036,0),(-.23,.037,.04,0),(-.09,.046,.048,0),(-.03,.05,.053,0),(-.008,.05,.054,0),(.012,.048,.05,0),(.028,.038,.042,0),(.04,.023,.026,0),(.044,.011,.013,0)],skin)
 section([(-.31,.052,.054,0),(-.235,.061,.063,0),(-.161,.047,.052,0),(-.112,.05,.053,0)],silk,36,.052)
 ring(0,0,-.128,.051,.0038,silver,ratio=1.055)
 knot((s*.028,-.046,-.14),.017)
 ball(0,0,-.317,.037,.037,.036,silk)
 piece('lower'+k,'前臂')
 section([(-.28,.025,.028,0),(-.252,.029,.033,0),(-.19,.033,.036,0),(-.097,.044,.048,0),(-.006,.041,.041,0)],silk)
 for z in [-.261,-.239]:ring(0,0,z,.031,.003,edge,ratio=1.08)
 piece('hand'+k,'腕掌与拇指')
 ball(0,0,0,.024,.027,.023,skin)
 ball(0,-.044,0,.021,.055,.034,skin)
 lock([(0,-.029,.018),(-s*.016,-.053,.032),(-s*.035,-.082,.036)],[.014,.011,.007],skin,.97)
 piece('digits'+k,'四指')
 for i in range(4):
    z=(i-1.5)*.0156;L=[.058,.071,.075,.069][i]
    lock([(0,.006,z),(-s*.004,-L*.46,z),(-s*.009,-L*.81,z*1.06),(-s*.012,-L,z*1.08)],[.0086,.008,.007,.005],skin,.95)
    bead((-s*.012,-L,z*1.08),.005,skin)
piece('linen','叠好的两条浴巾')
iv='fdf4e2';fir='P17554b';honey='Me6b567'
exec('for j,c in enumerate([iv,'+(src/'v14/robot.py').read_text('utf8').split('for j,c in enumerate([iv,')[-1])

