piece('tail0','珠鳞龙尾')
# A parallel-transport frame keeps the scallops coherent around the bend.
def tube_frame(u):
    p,r=follow.interp(u)
    axis=(follow.interp(min(9,u+.003))[0]-follow.interp(max(0,u-.003))[0]).normalized()
    y=axis.cross(V((1,0,0))).normalized();x=y.cross(axis)
    return p,r,x,y
def tailweight(v):
 x,y,z=v
 # Local projection with a separate branch for the upturned tip.
 u= .92*(y-.075)/.13+.08 if z>0 else 1+(-z-.011)/.125 if z>-.136 else 2+(-z-.136)/.199 if z>-.335 else 3+(-z-.335)/.183 if z>-.518 else 4+(-z-.518)/.146 if z>-.664 else 5+(-z-.664)/.09
 if z<-.704:u=max(u,6+(.554-y)/.064)
 u=min(8,max(0,u));return u/2 if u<=2 else u-1
# A continuous lattice of staggered lozenges, with a raised pearl centre and a fine bevel.
N=11
def point_at(u,v,height=1.):
    a=tau*v/N
    p,r,x,y=tube_frame(max(0,min(9,u)))
    return p+height*r*(x*cos(a)+y*sin(a))
for j in range(37):
    for i in range(2*N):
        vs.append(point_at(j/4,i*.5,.95))
        if j:
            m=j*2*N+i;n=j*2*N+(i+1)%(2*N)
            face((m-2*N,n-2*N,n,m),'Hc3b6d3',True)
for j in range(42):
    u=.222*j
    for i in range(N):
        v=i+.5*(j%2)
        start=len(vs)
        for l,(factor,height) in enumerate([(1.,.992),(.924,1.013),(.76,1.021),(.44,1.035),(.01,1.038)]):
            for m,(du,dv) in enumerate([(-1,0),(-.5,.5),(0,1),(.5,.5),(1,0),(.5,-.5),(0,-1),(-.5,-.5)]):
                vs.append(point_at(u+du*.222*factor,v+dv*.50*factor,height))
                if l:
                    a=start+l*8+m;b=start+l*8+(m+1)%8
                    face((a-8,b-8,b,a),['','Hbcafcf','He2daef','Hf6f2fd','Hfffbff'][l],True)
for j in range(11):
    u=1.29+j*.485
    p,r,x,y=tube_frame(u);q=follow.interp(u+.33)[0]
    v=(.92*x-.392*y)
    lock([p+v*r*.87,p+v*r*1.12,q+v*r*1.41,q+(q-p)*.42+v*r*1.32],[r*.214,r*.15,r*.082,.0001],pearl,.58,9)

