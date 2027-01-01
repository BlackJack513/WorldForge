# Bias-cut satin pinned below the waist knots. Local coordinates are metres.
piece('hip','裙裾 · 斜裁与拖尾')
def bell(x):return exp(-x*x)
def drape_height(j,sn,base,drop):
    c=sn-.078-.066*j
    slack=max(0,1-(abs(c)/(.78+.038*j))**1.45)
    return base+drop*slack+.036*sn
def skirt(a,u):
    hem=smooth((u-.582)/.418)
    fall=smooth((u-.09)/.79)
    split=smooth((u-.204)/.25)
    theta=-.61+a+split*(.37*exp(-a*3)-.327*exp((a-tau)*3))
    theta+=.047*fall+.048*hem+(.038*sin(10*u+.9)-.019*hem)*split*exp(-a*5)
    sn,co=sin(theta),cos(theta)
    front=smooth((co-.13)/.78)
    w=.12+.048*sin(min(1,u*5.7)*pi/2)+.046*u+.184*hem+.007*bell((u-.158)/.09)
    d=.114+.032*sin(min(1,u*5)*pi/2)+.025*u+.13*hem
    w-=.054*max(0,1-6*u)**2;d-=.047*max(0,1-6*u)**2
    # Fold directions fan away from the hip. The skirt flares gradually, then pools.
    bias=theta-.31*u+.081*sin(3*theta+u)+.025*sin(10*theta-3*u)
    phi=13*bias+.79*sin(5*bias+3*u)
    folds=.46*sin(phi)+.29*sin(2*phi+.56)+.25*sin(20*bias-2*u)
    ridges=sin(21*theta+2.4*u+.56*sin(5*theta))
    displacement=(.001+.011*fall+.027*hem)*folds+(.002+.013*hem)*ridges*(1-.64*front)
    # Suspended U folds are narrow at each tie, and longer toward the middle.
    gather=0.
    for j,(base,drop,spread,depth) in enumerate([(.036,.044,.015,.011),(.045,.093,.017,.014),(.069,.139,.026,.013),(.087,.211,.029,.012)]):
        c=sn-.078-.066*j
        slack=max(0,1-(abs(c)/(.78+.038*j))**1.45)
        path=drape_height(j,sn,base,drop)
        f=(u-path)/(spread*(.49+.61*slack))
        gather+=depth*(bell(f)-.62*bell((f-.99)/.71))*smooth((.91-abs(sn))/.26)
    # Diagonal tension creases from the high edge of the slit.
    for j in range(4):
        path=-.49+.123*j+(.24+.25*j)*u+.15*u*u
        dist=(sn-path)/(.038+.061*u)
        displacement+=front*(.011*bell(dist)-.008*bell((dist+.96)/.64))*smooth((u-.074)/.215)*(1-.62*hem)
    # Satin valleys broaden as the fabric drops and overlap the central drape.
    for offset,slope in [(.39,.63),(.65,.29),(.87,.34)]:
        a0=(sn-offset+slope*(.44-u)+.12*sin(4*u+.5))/(.043+.041*u)
        displacement+=front*(.011*bell(a0)-.006*bell((a0-1.2)/1.1))*smooth((u-.126)/.24)*(1-.76*hem)
    width=w+displacement
    train=.048*hem*smooth((u-.81)/.19)
    x=width*sn+(.035*fall+.027*hem)*smooth((u-.34)/.66)+train*sn*(.84+.34*sn)
    y=-(d+displacement+gather*front)*co+.024*u+.139*hem+.116*train-.092*front*hem
    y+=.015*sin(17*u-2.2)*exp(-4*a)*split
    # Uneven scalloped hem. Leave an opening above the leading shoe.
    edge=bell((a-tau+.14)/.53)
    z=.131+.086*max(0,1-6*u)**2-u*(1.076+.008*sin(theta*9+.7)-.026*edge-.049*max(0,co)**7)
    z+=hem*(.011*sin(17*theta+2*u)+.006*sin(29*theta+5*u)+.018*front*sin(5*theta-1.3))
    return V((x,y,z))
N=268;M=136
for j in range(M+1):
 for i in range(N+1):
    a=tau*i/N;u=j/M;vs.append(skirt(a,u))
    if j and i:
        m=j*(N+1)+i
        c=['Ffffdfc','Ffffcff','Ffcf9ff','Ff8f4fd','Ff3eef9'][int(2.49+2.45*sin(13*(a-.61-.18*u)+sin(4*a+u)))]
        face((m-1,m,m-N-1,m-N-2),c if j!=M-4 else 'Fdfd7ec',True)
for u in [.945,.963,.975,1]:
 line([skirt(tau*i/N,u) for i in range(N+1)],.00157,'b4a6c3' if u!=1 else edge)
for a in [0,.021,tau-.021,tau]:
 line([skirt(a,i/M) for i in range(M+1)],.00168,silver if a not in [0,tau] else edge)
for i in range(42):
 a=(i+.5)*tau/42
 line([skirt(a+u,.944+v) for u,v in [(0,-.016),(.029,0),(0,.009),(-.029,0),(0,-.016)]],.00143,'c4b7cd')
for a,u in [(.20,.763),(.346,.835),(.762,.905),(1.93,.902),(2.94,.893),(3.61,.9),(4.26,.87),(5.2,.89),(6.05,.866)]:
 n=len(vs);rosette(.037 if u>.88 else .029,'73627d')
 loc=skirt(a,u);U=(skirt(a+.001,u)-skirt(a-.001,u)).normalized()
 W=(skirt(a,u-.002)-skirt(a,u+.002)).normalized()
 normal=U.cross(W).normalized();U=W.cross(normal)
 for j in range(n,len(vs)):
    x,y,z=vs[j];vs[j]=loc+x*U+z*W+(.008-y)*normal
# Turned under-facings follow the scalloped outer edge, including the slit.
def facing(a,t):
    p=skirt(a,1)
    theta=a-.49
    r=.021*sin(t*pi*.84)+.008*t
    return p+V((-r*sin(theta),r*cos(theta),t*.038))
def facing_grid(A,B,func,colors):
    n=len(vs)
    for j in range(B+1):
        for i in range(A+1):
            vs.append(func(i/A,j/B))
            if i*j:
                k=n+j*(A+1)+i
                face((k-A-2,k-A-1,k,k-1),colors[min(len(colors)-1,int(j*len(colors)/(B+1)))],True)
facing_grid(N,6,lambda u,t:facing(tau*u,t),['Fe6dff1','Fd4cde8','Fbeb4d2'])
for side in [0,tau]:
    def roll(t,u):
        p=skirt(side,u)
        offset=smooth((u-.2)/.25)
        cross=sin(t*pi)
        return p+V(((.015 if side==0 else -.013)*cross*offset,.047*t*offset,.012*t*sin(26*u)))
    facing_grid(6,M,roll,['Fdcd4ed','Fd3cce6','Fe1d9eb'])
# A loose folded waist facing is secured at both rosettes.
piece('hip','裙裾 · 腰部悬褶')
def swathe(t,v):
    u=t*2-1
    wide=1-u*u
    x=u*(.087+.032*v)+.009*v*wide
    y=-.08-.04*v-.035*(1-u*u)*v-.015*abs(u)
    z=.203-.055*wide-.029*u-.028*v-.068*wide*v
    crease=sin(3.3*pi*v+.63*u+.28*sin(4*u))
    y-=.009*wide*crease+.007*sin(6*pi*t+v)*v
    return V((x,y,z))
facing_grid(100,32,swathe,['Ffffdfd','Ff8f3fe','Ffffcff','Ff9f4ff'])
for v in [0,1]:
    line([swathe(j/92,v) for j in range(93)],.00091,'c7bfd7')
# Organza falls descend from the armlets with two spiral flounces.
for s,k in [(1,'L'),(-1,'R')]:
 piece('upper'+k,'垂袖 · 双层荷叶边')
 def cascade(u,v):
    phase=pi*(10.7*u-1.71*u*u)+.94*v+.37*s+.67*sin(11.3*u+.47*s)
    width=.04+.05*smooth(u*3)+.083*u*u
    dx=.003+.062*u+.099*u*u+width*(v-.5)*1.52+(.014+.025*u)*sin(phase)*cos(pi*v)*smooth(6*u)+.012*sin(2*phase+2*v)*u
    y=.043+.225*u+(.045+.120*u)*(.5-v)+(.014+.032*u)*cos(phase)*(.34+1.6*abs(.5-v))
    z=-.121-u*(1.092+.177*sin(pi*v)+.011*s)+.019*sin(phase+.44)*u+.025*u*u*sin(11*v+1.2*s)
    y+=smooth(u*3)*(.019*sin(6*pi*v+1.9*u+.6*s)+.009*sin(10*pi*v+3*u))
    return V((s*dx,y,z))
 n=len(vs)
 for j in range(121):
    for l in range(21):
        vs.append(cascade(j/120,l/20))
        if j and l:
            m=n+j*21+l
            face((m-22,m-21,m,m-1)[::s],['Ffffaff','Ff8f3fb','Fede7f8','Fdfd8ee'][min(3,l//6)],True)
 for v in [0,.025,.976,1]:
    line([cascade(u/120,v) for u in range(121)],.00132,'776080' if v in [0,1] else pearl)
 line([cascade(1,l/20) for l in range(21)],.0015,edge)


 # Narrow front flounce runs from the underside of the cuff toward the side seam.
 def frontfall(t,v):
    phase=pi*(12.4*t-2.57*t*t)+1.36*v+.38*sin(12*t+v+.7*s)
    r=smooth(t*8)
    # The inner selvage hangs straight. The outer edge rolls over to reveal the lining.
    turn=phase+.26*s
    x=.026+.032*t*t+.014*t + (.038+.059*t)*(.42-v) +(.025+.016*t)*sin(turn)*r*v
    y=-.042-.108*r-.043*t+.042*v+(.023+.027*t)*cos(turn)*r*(.19+v)
    y+=.009*sin(2*pi*v-.32*phase)*r
    z=-.116-t*(1.128+.158*v+.054*sin(pi*v))+.039*r*v*sin(phase+.48)+.013*t*t*sin(6*v+1.37*s)
    return V((s*x,y,z))
 n=len(vs)
 for j in range(110):
    for l in range(13):
        vs.append(frontfall(j/109,l/12))
        if j and l:
            m=n+j*13+l
            face((m-14,m-13,m,m-1)[::s],['Ffffaff','Ffaf6ff','Feae3f6'][min(2,l//5)],True)
 for v in [0,1]:line([frontfall(j/109,v) for j in range(110)],.0014,'7e6c85')
 line([frontfall(1,l/12) for l in range(13)],.00124,edge)
