from math import sin,pi
spa_keys=('ROBE_','DRAWSPA_','LINEN_','CABINET_','VANITYLED_','CHILLER_','COOLTEA_','WCLID_','WCLEAF_','SPRING_','FILL_','FROTH_','BLOSSOM_','JETRING_','SPRAY_','GLIDE_','SHELF_','DRIZZLE_','PONDWAVE_')
def spa_pose(key,t,starts,smooth):
    n,s=key.split('_')[:2];k=-1 if s.startswith('L') else 1
    p=[0,0,0];d=[0,0,0];r=z=0;scale=[1,1,1]
    def cue(tag,start,length):return smooth((t-starts[tag]-start)/length)
    def pulse(tag,a,b,l):return cue(tag,a,l)-cue(tag,b,l)
    u=cue('泡澡',.16,4.7)
    if n=='ROBE':
        p=[5.69,6.153+.994*k,0];z=k*1.521*pulse('暖衣',.14+.2*(k+1),4,1.48)
    if n=='LINEN':d[0]=.29*pulse('暖衣',1.41,3.43,1)
    if n=='DRAWSPA':d[1]=-.338*pulse('盥洗',.14,2.61,1.22) if s.endswith('2') else 0
    if n in ('CABINET','VANITYLED'):d[2]=.69*pulse('盥洗',.41,2.54,1.11) if k>0 else 0
    if n=='CHILLER':
        p=[8.89,7.788,0];z=1.631*pulse('冰饮',0,3.4,1.21)
    if n=='COOLTEA':
        lag=(k+1)*.22;v=cue('冰饮',2.16+lag,1.907);h=cue('冰饮',1.23+lag,.89)
        d=[(2.492+.847*k)*v,-.818*h+.165*v,.47*cue('冰饮',1.706+lag,.987)-.391*cue('冰饮',3.342+lag,.742)]
    if n=='SHELF':d[0]=-k*.552*cue('冰饮',.86,2.51)
    if n=='GLIDE':d[0]=.894*pulse('雨幕',-1,.47,.893)
    if n=='SPRAY':
        p=[0,0,2.406];scale[2]+=97*pulse('雨幕',.416+.26*k,3.51,.55)
    if n=='SPRING':
        p=[10.94,6.81,0];d[2]=u*.376;scale[0]=scale[1]=1+.028*u
    if n=='FILL':
        p=[0,0,.928];scale[2]+=(47-23*u)*pulse('泡澡',.15,4.8,.29)
    if n in ('FROTH','BLOSSOM','JETRING'):
        p=[10.94,6.81,0]
        on=cue('泡澡',3.15 if n=='FROTH' else 4,.98)
        if n=='FROTH':on-=cue('雨夜',1.22,1.93)
        d[2]=on*(.183+.376*u+.007*sin(t*4))
        if n=='JETRING':scale[0]=scale[1]=1+on*.093*sin(6*t)
        if n=='BLOSSOM':z=on*.097*sin(.7*t)
    if n=='DRIZZLE':d[2]=cue('雨夜',-.66,.65)*(4-((t*2.29)%1)*.288)
    if n=='PONDWAVE':d[2]=.008*cue('雨夜',-.66,.65)*sin(t*3.7)
    return [*p,*d,r,z,*scale,0]

