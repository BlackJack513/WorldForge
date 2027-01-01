# Convex eye surfaces. All measurements here use the lower tear duct as vertical datum.
# Lid, sclera and pupils are separate meshes. The iris never scales with the blink.
def orbit(x,z=0):
    return -.0979+.0035*(1-smooth((abs(x)-.017)/.009))+.0202*(abs(x)/.062)**2.43+.0018*smooth((abs(x)-.047)/.022)+.00050*((z-.008)/.021)**2
def aperture(u):
    # Soft tension at the inner corner, raised outer tail, no full ellipse.
    u=min(1,max(0,u))
    lo=.00105-.00743*sin(pi*u)**.84+.0023*u+.00036*cos(2*pi*u)+.00324*smooth((u-.79)/.22)
    hi=.00436+.00934*sin(pi*u*.86)**.72+.00348*u+.00061*u**6
    return lo,hi
def surface(s,rows,c):
    n=len(vs);stride=len(rows[0])
    for j,row in enumerate(rows):
        for i,(x,z,d) in enumerate(row):
            vs.append((s*x,orbit(x,z)-d,z))
            if i and j:
                k=n+j*stride+i
                face((k-stride-1,k-1,k,k-stride)[::s],c,True)
def ribbon(s,pts,c):
    surface(s,[[(x,a,d),(x,b,d)] for x,a,b,d in pts],c)
def stroke(s,path,r,c,d):
    lock([(s*x,orbit(x,z)-d,z) for x,z in path],r,c,.48,9)
piece('shut','眼白与下睑')
for s in [-1,1]:
    white=[];rim=[];water=[]
    for i in range(65):
        u=i/64;x=.018+.045*u;a,b=aperture(u)
        if u>.94:break
        f=smooth((u-.86)/.0775)
        b+=(.0095-b)*f
        a+=(.0095-a)*f
        white.append([(x,a+(b-a)*t,.00011+.00013*sin(pi*t)) for t in [0,.25,.5,.75,1]])
        rim.append((x,a-.00025-.00032*u,a+.00016,.00056))
        water.append((x,a-.00125,a-.0003,.00048))
    surface(s,white,'fff7f6')
    # Feather the lower tearline into the cheek, masking the iris below the lid.
    rows=[]
    for i in range(69):
        u=i/68;x=.018+.045*u;lo,hi=aperture(u)
        fade=smooth((.064-x)/.009)*smooth((x-.017)/.008)
        def lower(t,d):
            return (x,lo-t,d*fade+(orbit(x,lo-t)-skinY(x,lo-t-.0277)-.00055)*(1-fade))
        rows.append([(x,lo-.016,orbit(x,lo-.016)-skinY(x,lo-.0437)-.001),
                     lower(.0022,.00151),lower(0,.00274)])
    surface(s,rows,skin)
    ribbon(s,[(x,a,b,.00289) for x,a,b,d in rim[26:57]],'b08292')
    stroke(s,[(.060,.012),(.059,.0061),(.057,.0022),(.054,.0002)],[.00128,.00086,.00049,.0001],'794354',.00224)
    stroke(s,[(.056,.001),(.059,.00035),(.061,.0006)],[.00036,.00027,.0001],'995c6d',.00193)
piece('eyes','虹膜 · 晨雾与微光')
for s in [-1,1]:
    def oval(cx,cz,w,h,depth,colors):
        n=28
        if len(colors)==16:
            keys=[bytes.fromhex(c) for c in colors]
            colors=[]
            for i in range(64):
                x=max(0,min(15,(i+.5)*.25-.5))
                a=min(14,int(x))
                colors.append(bytes(round(u+(v-u)*(x-a)) for u,v in zip(keys[a],keys[a+1])).hex())
        for j,c in enumerate(colors):
            rows=[]
            for l in (j,j+1):
                v=2*l/len(colors)-1
                r=w*sqrt(max(.000002,1-v*v))
                rows.append([(.03728+cx+r*(2*i/n-1),cz+h*v,depth) for i in range(n+1)])
            surface(s,list(zip(*rows)),c)
    def spot(cx,cz,w,h,d,c):oval(cx,cz,w,h,d,[c]*12)
    oval(0,.00761,.01302,.01446,.00088,['c899b0','a282b2','816194','624775','52355e','432848','39233d','352031'])
    oval(0,.00752,.01216,.01386,.00112,['ffeff9','f5e4fb','ebdefd','dccff3','c6bce7','b3abdf','a29ad1','8a80b7','70639b','5b497f','483865','3f315c','443057','382749','332340','342340'])
    # Light gathered along the lower rim, with a broken meniscus.
    for r1,r2,zoff,c in [(.0117,.01205,.0077,'ecd9fe'),(.0094,.01055,.0087,'dccdfa'),(.00908,.00932,.0088,'c1afe7')]:
        band=[]
        for i in range(42):
            t=i/41;a=pi*(1.065+.86*t)
            band.append([(.03728+r*cos(a),zoff+1.035*r*sin(a),.00128) for r in (r1,r1+(r2-r1)*sin(t*pi)**.51)])
        surface(s,band,c)
    for sign in [-1,1]:
        spot(.0079*sign,.005,.00138,.0022,.0013,'bfaee8')
    # Thin inner uprights and lower glints under the clear corneal coating.
    for j in range(15):
        a=pi*(1.12+.76*j/14)
        rx,rz=.0104*cos(a),.0096+.0119*sin(a)
        stroke(s,[(rx*(.66+.18*sin(j*4)),.0096+(rz-.0096)*(.66+.18*sin(j*4))),(rx,rz)],[.00009,.00026],'ede6ff',.00139)
    spot(0,.0076,.00239,.0039,.00148,'796498')
    spot(0,.00774,.00181,.0031,.00159,'473052')
    spot(0,.008,.0013,.00246,.00171,'301f42')
    spot(.00035,.00531,.00111,.00085,.00182,'b092c1')
    spot(-s*.00645,.00878,.00204,.00189,.00186,'c2c0e9')
    spot(-s*.00656,.00886,.00166,.00165,.00194,'Effffff')
    spot(-s*.00314,.01014,.00071,.00072,.00202,'Effffff')
    spot(s*.00816,.00211,.00119,.00105,.00189,'Efffafd')
    spot(s*.00662,.00069,.00047,.00055,.00195,'Efffafd')
    spot(-s*.0041,-.00176,.00056,.00044,.00198,'Effffff')
piece('lids','上眼睑遮片')
for s in [-1,1]:
    rows=[]; shade=[];shadow=[]
    for i in range(73):
        u=i/72;x=.018+.045*u;lo,b=aperture(u)
        width=b-lo
        shade.append((x,b-.155*width,b+.0002,.00351*smooth(u/.118)))
        shadow.append((x,b-.074*width,b+.0005,.00363*smooth(u/.115)))
        row=[]
        for f in [0,.2,.5,.74,1.]:
            z=(b+.00015)*(1-f)+.03*f
            d=.00324-.00010*f
            if x>.055:d-=.00215*smooth((x-.055)/.008)
            d-=.0044*(1-smooth((x-.018)/.0042))
            d-=(.0011+.003*smooth((x-.046)/.018))*smooth((z-.022)/.009)
            row.append((x,z,d))
        row.append((x,.038,orbit(x,.038)-skinY(x,.0115)-.001))
        rows.append(row)
    surface(s,rows,skin)
    ribbon(s,shade,'817099');ribbon(s,shadow,'594563')
piece('lids','上睫 · 收锋和眼尾')
# A tapered cubic in the tangent plane, carried by the upper lid.
def flick(s,guide,w,c,d):
    rows=[]
    for i in range(23):
        t=i/22
        def point(u):
            return sum((V(guide[k])*f for k,f in enumerate(((1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3))),V((0,0)))
        p=point(t);tangent=(point(t+.001)-point(t-.001)).normalized()
        n=V((-tangent.y,tangent.x))
        extent=w*((1-t)**1.3*(.65+.62*sin(t*pi))+.009)
        rows.append([(*(p+n*extent*m),d) for m in [-1,0,1]])
    surface(s,rows,c)
for s in [-1,1]:
    main=[];fine=[];edgeglow=[]
    for i in range(85):
        u=i/84;x=.018+u*.045;a,b=aperture(u)
        w=.00006+.00228*sin(pi*u*.92)**.89+.00264*u**1.64
        main.append((x,b-.00014-.00056*u,b+w,.00403))
        fine.append((x,b+w-.0001,b+w+.00056*sin(pi*u)**.47,.00399))
        edgeglow.append((x,b+.54*w,b+.85*w,.0041))
    ribbon(s,fine,'986778');ribbon(s,main,'3e2136')
    ribbon(s,edgeglow[6:34],'58334a')
    flick(s,[(.058,.0158),(.064,.0154),(.069,.0154),(.0755,.0197)],.00273,'432639',.00437)
    flick(s,[(.060,.0138),(.064,.0135),(.068,.0138),(.0716,.0152)],.00129,'593047',.00432)
    flick(s,[(.061,.014),(.061,.012),(.0605,.010),(.060,.0082)],.00174,'4d293d',.00414)
    for j,(x,h,w,span) in enumerate([(.045,.0031,.00053,.0019),(.051,.0048,.00072,.0031),(.055,.0041,.00079,.0039),(.058,.0057,.00075,.0048),(.061,.00447,.00072,.0072)]):
        z=aperture((x-.018)/.045)[1]+.00135
        flick(s,[(x,z),(x+.0016,z+.00053),(x+span*.8,z+h*.65),(x+span,z+h)],w,'582c42',.00449)
piece('shut','下睫 · 外眼角')
for s in [-1,1]:
    for i in range(2):
        x=.053+.0024*i;z=aperture((x-.018)/.045)[0]+.00015
        flick(s,[(x,z+.00055),(x+.0008,z+.0004),(x+.0018,z-.00011),(x+.0025,z-.00054)],.00031,'865163',.00323)
