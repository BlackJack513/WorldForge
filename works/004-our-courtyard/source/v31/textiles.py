# Two curved, piped layers over a round rail. Stitch channels compress each cell.
group('Quilt_麦田与日出 · 双人被','31  东晒院 / 晒暖的被子')
saffron='Fe49b43';aqua='F508e82';oat='Fffedca'
def at(u,v,s,extra=0):
    a=min(pi/2,v*1.16/.067)
    t=max(0,(v*1.16-.067*pi/2)/1.055)
    puff=(abs(sin(pi*10*u)*sin(pi*5*v)))**.55
    ripple=.016*sin(18*u+4*t)+.011*sin(47*u-1.1*t)+.011*sin(6*t+18*u)
    x=6.09+s*((.065+extra+.033*puff+.016*t)*sin(a)) + ripple*t
    z=2.80+(.065+extra+.013*puff)*cos(a)-1.055*t+.016*cos(19*u)*t+.012*sin(32*u)*t*t
    return (x,11.092+(u-.5)*(2.23-.024*t)+.009*t*sin(5*t),z)
N=260;M=135
for s in [1,-1]:
    n=len(vs)
    for i in range(N+1):
        for j in range(M+1):vs.append(at(i/N,j/M,s))
    for i in range(N):
        for j in range(M):
            k=n+i*(M+1)+j
            u=(i+.5)/N;v=(j+.5)/M
            c=['Ffff1d6','Ffff3dc'][(i//26+int(v*5))%2]
            if (u-.317)**2+((v-.49)*.515)**2<.079**2:c=saffron
            if v>.662+.11*cos(9*u+.3):c='Fe6ad6c'
            if v>.735+.097*sin(8*u-.8):c='F86b6a4'
            if v>.819+.064*sin(10*u+1.1):c=aqua
            if j>=128 or i in (1,N-2):c=oat
            if j in (127,132) or i in (0,N-1):c='Fc17047'
            p=(k,k+M+1,k+M+2,k+1)
            face(p[::-s],c,True)
    for u in [0,1]:line([at(u,j/42,s) for j in range(43)],.009,clay)
    line([at(i/80,1,s) for i in range(81)],.009,clay)
    for i in range(1,10):line([at(i/10,j/38,s,.001) for j in range(39)],.00145,'Fd4b28a')
    for j in range(1,5):line([at(i/110,j/5,s,.001) for i in range(111)],.0015,'Fd4b28a')
# Close the end gussets and underside between the quilt faces.
for u in (0,1):
    for j in range(74):
        n=len(vs)
        vs.extend([at(u,v/74,s) for s,v in [(-1,j),(1,j),(1,j+1),(-1,j+1)]])
        face(tuple(range(n,n+4))[::1 if u else -1],oat)
for i in range(110):
    n=len(vs)
    vs.extend([at(u/110,1,s) for s,u in [(-1,i),(-1,i+1),(1,i+1),(1,i)]])
    face(tuple(range(n,n+4)),oat)
for y in [10.094,12.09]:
    for s in [-1,1]:
        box(6.09+s*.089,y,2.803,.025,.068,.195,clay,.011,0)
    box(6.09,y,2.891,.19,.068,.031,clay,.01)
    rail(6.09,y,2.909,.064,.015,brass)
# A continuous jersey silhouette, with gently eased shoulders and folded side seams.
for idx,(color,edging,L) in enumerate([(aqua,white,.634),(white,clay,.585),('Fb4c7d7',pine,.66),('Feba778',white,.604),('Ffaf0db',aqua,.64),('F8cb4af',white,.61)]):
    group('Shirt'+str(idx)+'_榉木挂衣架与短袖')
    x,y,z=7.674,10.047+.413*idx,2.65
    line([(x,y+.044*cos(a*.21),z+.044*sin(a*.21)) for a in range(-3,16)]+[(x,y-.044,z-.081),(x,y,z-.136)],.005,steel)
    line([(x-.211,y,z-.207),(x,y,z-.124),(x+.211,y,z-.207),(x-.211,y,z-.207)],.012,cedar)
    def shirt(u,v,s):
        w=.251+.012*cos(5*v+idx)
        r=abs(u)
        down=.129+.088*r+.042*max(0,1-4*r)**2+(L-.088*r)*v
        wave=.014*cos(u*9+v*2+idx)+.008*sin(15*u-3*v)
        return (x+u*w+.018*v*sin(idx+3*v),y+s*(.019+.046*(1-r**2)+wave)+.018*v*cos(6*u+idx),z-down+.009*v*cos(11*u+idx))
    def grid(fn,n,m,c):
        k=len(vs)
        for i in range(n+1):
            for j in range(m+1):vs.append(fn(i/n,j/m))
        for i in range(n):
            for j in range(m):
                b=k+i*(m+1)+j
                face((b,b+m+1,b+m+2,b+1),c(j),True)
    for s in [-1,1]:
        grid(lambda u,v:shirt((2*u-1)*s,v,s),40,36,lambda j:edging if j==34 or idx in (1,4) and j in (12,14,16) else color)
        line([shirt(-.31+.62*i/20,0,s) for i in range(21)],.009,edging)
        grid(lambda u,v:shirt(s,v,1-2*u*s),2,36,lambda j:color)
        def sleeve(u,v):
            a=u*tau
            return (x+s*(.192+.166*v+.048*cos(a)),y+.069*sin(a)*s,z-.253-.103*v+.091*cos(a))
        grid(sleeve,24,10,lambda j:edging if j==9 else color)
    grid(lambda u,v:shirt(2*u-1,0,2*v-1),40,2,lambda j:color)

