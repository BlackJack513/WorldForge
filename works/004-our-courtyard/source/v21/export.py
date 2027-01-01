import json
def append(root,g,floats):
    tracks=json.loads((root/'source/v21/tracks.json').read_text('utf8'))
    for tag,title in [('hello','知秋 · 招招手'),('carry','知秋 · 抱起浴巾')]:
        data=tracks[tag]
        clip=dict(name=title,samplers=[],channels=[])
        g['animations'].append(clip)
        count=len(data['head'])
        time=floats([(j/15,) for j in range(count)],'SCALAR')
        def channel(path,v):
            if all(x==v[0] for x in v):return
            clip['channels'].append(dict(sampler=len(clip['samplers']),target=dict(node=i,path=path)))
            clip['samplers'].append(dict(input=time,output=floats(v,'VEC'+str(len(v[0]))),interpolation='LINEAR'))
        for i,node in enumerate(g['nodes']):
            key=node['name'].split('_')[0]
            if key=='L13clean' and tag=='carry':
                x,y,z=node['translation']
                def f(u):
                    a=max(0,min(1,u))
                    return a*a*(3-2*a)
                channel('translation',[(x-.518*(f(j/15-3)-f(j/15-14)),y,z) for j in range(count)])
            if not key.startswith('Z21'):continue
            rows=data[key[3:]]
            for path,a,b in [('translation',0,3),('rotation',3,7),('scale',7,10)]:
                channel(path,[row[a:b] for row in rows])
