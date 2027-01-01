"""Three separate motion demonstrations, neutral static glTF maintained."""
from math import sin,cos
from v20.moves import delta,north
def append(g,floats):
    for title,a,b,prefix in [('并肩运动',215,241,'G'),('花房到餐桌',24,65,'H'),('轻轻荡一会儿',347,378,'S')]:
        clip=dict(name=title,samplers=[],channels=[])
        g['animations'].append(clip)
        N=(b-a)*30+1
        time=floats([(i/30,) for i in range(N)],'SCALAR')
        for i,o in enumerate(g['nodes']):
            key=o['name']
            if key.split('_')[0] not in north or not key.startswith(prefix):continue
            origin=o.get('translation',[0,0,0])
            rows=[]
            for j in range(N):
                q=delta(key,a+j/30)
                x,y,z,r=q[3:7]
                rows.append([[origin[0]+x,origin[1]+z,origin[2]-y],[sin(r/2),0,0,cos(r/2)],[q[8],q[10],q[9]]])
            for path,points in zip(['translation','rotation','scale'],zip(*rows)):
                if all(p==points[0] for p in points):continue
                clip['channels'].append(dict(sampler=len(clip['samplers']),target=dict(node=i,path=path)))
                clip['samplers'].append(dict(input=time,output=floats(points,'VEC'+str(len(points[0]))),interpolation='LINEAR'))
        assert clip['channels']

