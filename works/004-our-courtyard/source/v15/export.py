from v15.rig import positions
def entry_clip(g,floats):
    clip=dict(name='回家了 · 北门与应急柜',samplers=[],channels=[])
    for key,track in positions.items():
        i=next(i for i,n in enumerate(g['nodes']) if n['name'].startswith(key+'_'))
        x,y,z=g['nodes'][i]['translation']
        times=floats([((f-1)/30,) for f,_ in track],'SCALAR')
        values=floats([(x+a,y+c,z-b) for _,(a,b,c) in track],'VEC3')
        clip['channels'].append(dict(sampler=len(clip['samplers']),target=dict(node=i,path='translation')))
        clip['samplers'].append(dict(input=times,output=values,interpolation='LINEAR'))
    g['animations'].append(clip)

