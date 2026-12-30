"""The 30 fps camera track in Blender coordinates. Width is measured at focus."""
from math import sin,cos,radians,atan,hypot
from bisect import bisect_right
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
CUTS=json.loads((ROOT/'renders/edit/cuts.json').read_text('utf8'))
END=sum(n for a,n in CUTS['times'])
# ICCS files/ranks. Signs keep each army facing its own player in the opening.
opening={x+str(y):((i-4)*1.84,(y-4.5)*1.84,1 if y<5 else -1)
         for y,files in ((0,'abcdefghi'),(9,'abcdefghi'),(2,'bh'),(7,'bh'),(3,'acegi'),(6,'acegi'))
         for i,x in enumerate('abcdefghi') if x in files}
pairs=['e0e9','d0f9','c0g9','b0h9','a0i9','b2h7','e3e6']
chapters=[(497,'帅 · 将','双龙拱珠'),(922,'仕 · 士','九宫禁卫'),(1308,'相 · 象','江山如画'),(1601,'马','飞马过关'),(1920,'车','铁骑破阵'),(2253,'炮','重炮镇关'),(2592,'兵 · 卒','百战不退')]
# azimuth, elevation, picture width, target x/y/z, radial tracking distance,
# optical centre offset, camera distance. Local studies take place at y=-3.68.
shots=[
 (1,'board',[(-21,49,39,0,-1.2,.1,0,.10,61),(-3,59,34,0,-1,.1,0,.10,60)]),
 (131,'board',[(-27,33,9,-1.6,-8,.2),(10,46,7.6,.15,-8.15,.24)]),
 (212,'board',[(-38,45,4,-7.72,-8.72,.17),(-9,27,3.15,-7.86,-8.93,.14)]),
 (340,'river',[(-19,32,7.8,-.84,0,.02),(10,47,4.65,-.22,-.15,0)]),
 (497,'e0e9',[(-22,64,4.32,0,0,.23),(9,44,4.04,0,0,.27)]),
 (657,'e0', [(-18,72,2.14,0,.18,.46),(-2,66,1.92,0,.14,.47),(18,50,2.04,0,.04,.40),(53,16,2.02,0,0,.25,.40),(112,8,1.58,0,0,.23,.68)]),
 (922,'d0f9',[(20,45,4.35,0,0,.21),(-9,65,4.16,0,0,.25)]),
 (1050,'d0',[(-30,64,2.48,0,-.09,.4),(-12,52,1.8,0,-.35,.43),(10,17,1.72,0,-.54,.35),(40,6,1.53,0,-.65,.27)]),
 (1308,'c0g9',[(-24,30,4.68,0,0,.22),(-7,57,4.43,0,0,.26),(5,74,3.78,0,0,.32),(14,69,2.07,0,0,.46),(26,49,1.45,0,0,.48)]),
 (1601,'b0h9',[(27,23,4.44,0,0,.25),(-7,60,4.16,0,0,.25)]),
 (1731,'h9',[(-29,50,2.30,0,.03,.36),(-6,63,1.87,0,.12,.44),(23,42,1.42,.015,.51,.51)]),
 (1920,'a0i9',[(-19,39,4.32,0,0,.28),(9,62,4.10,0,0,.25)]),
 (2020,'a0',[(25,66,2.01,0,.07,.42),(-3,41,2.25,0,.04,.33),(-41,10,2.04,0,0,.24,.37),(-91,6,1.51,0,0,.24,.7)]),
 (2253,'b2h7',[(21,37,4.39,0,0,.21),(-12,59,4.09,0,0,.25)]),
 (2356,'h7',[(2,62,1.89,0,.16,.45),(44,36,1.63,.07,.33,.50),(80,22,1.44,.15,.41,.49)]),
 (2488,'b2',[(-45,25,1.97,0,-.08,.37),(6,50,1.93,0,-.065,.38)]),
 (2592,'e3e6',[(-19,34,4.41,0,0,.25),(13,63,4.15,0,0,.25)]),
 (2701,'e3',[(11,61,1.96,0,-.08,.41),(-6,37,1.74,0,-.29,.37),(-30,12,1.4,0,0,.26,.55),(-66,5,1.1,0,0,.23,.74)]),
 (2906,'e6',[(25,6,1.08,0,0,.24,.75),(-45,3,1.28,0,0,.24,.7)]),
 (3044,'rank',[(-26,14,9.48,-.35,0,.21),(8,25,10.6,0,0,.26)]),
 (3173,'board',[(151,26,8.5,1.2,8.2,.23),(182,51,12.3,-.64,7.9,.23)]),
 (3315,'board',[(19,51,35,0,-1,.1,0,.10,61),(-3,68,37,0,-.65,.1,0,.10,61)])
]
def placements(tag):
    if tag=='board':return opening
    if tag=='river':return {}
    if tag=='rank':return {k+'3':((i-2)*1.84,-3.68,1) for i,k in enumerate('acegi')}
    if len(tag)==2:return {tag:(0,-3.68,1)}
    dx=.84 if tag=='c0g9' else .935
    return {tag[:2]:(-dx,-3.68,1),tag[2:]:(dx,-3.68,1)}
def path(frame):
    idx=bisect_right([r[0] for r in shots],frame)-1
    start,tag,pts=shots[idx]
    end=shots[idx+1][0] if idx<len(shots)-1 else END+1
    t=(frame-start)/(end-start)
    t=(.55*t+.45*t*t*(3-2*t))*(len(pts)-1)
    j=int(t);u=t-j
    def spline(a,b,c,d):
        return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
    values=[list(p)+[0]*(9-len(p)) for p in pts]
    az,el,width,x,y,z,track,offset,dist=[spline(*k) for k in zip(*(values[max(0,min(len(pts)-1,i))] for i in (j-1,j,j+1,j+2)))]
    a,b=radians(az),radians(el)
    if tag not in ('board','river'):y-=3.68
    x+=sin(a)*track;y-=cos(a)*track
    if tag=='board' and offset:
        width*=1.10
        offset=.14
    if len(tag)==4 and tag not in ('rank','c0g9'):
        width*=1.10
    distance=dist or width*2.16
    pos=(x+distance*cos(b)*sin(a),y-distance*cos(b)*cos(a),z+distance*sin(b))
    return tag,pos,(x,y,z),width,distance,offset

