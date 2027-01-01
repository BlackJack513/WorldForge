piece('head','面部 · 颧弓与下颌')
skin='Sfff0ed';lash='492839';brow='976073';rim='524164';iris='9d89ca'
silk='Ffffcff';hair='Hfaf8ff';cold='Hece8f9';deep='Hd8d2ea';pearl='Hfffdfd';edge='M65516b';silver='Ma298b8';thread='Mdbc298'
profile=[(-.095,.001,.003,-.074),(-.092,.010,.014,-.068),(-.083,.027,.035,-.05),(-.072,.044,.052,-.039),(-.059,.056,.063,-.033),(-.046,.064,.074,-.025),(-.035,.071,.078,-.019),(-.021,.078,.082,-.014),(-.006,.085,.086,-.009),(.021,.091,.095,-.004),(.056,.087,.096,0),(.083,.08,.089,.001),(.107,.063,.068,.008),(.123,.04,.046,.01),(.132,.002,.003,.011)]
def sample(P,u):
 i=min(len(P)-2,int(u));v=u-i
 a,b,c,d=[V(P[max(0,min(len(P)-1,n))]) for n in [i-1,i,i+1,i+2]]
 return b+.5*v*(c-a+v*(2*a-5*b+4*c-d+v*(3*b-a-3*c+d)))
face_profile=[sample(profile,n/10) for n in range(10*len(profile)-9)]
def skinY(x,z):
 x=abs(x)
 for (a,w,d,y),(b,w2,d2,y2) in zip(face_profile,face_profile[1:]):
    if z<=b:
        u=max(0,(z-a)/(b-a));W=w+u*(w2-w);D=d+u*(d2-d);Y=y+u*(y2-y)
        k=max(0,1-(x/W)**2.38)**.5
        nose=.0054*exp(-((z+.042)/.0069)**2-(x/.009)**2)+.0032*exp(-((z+.033)/.014)**2-(x/.007)**2)
        lips=.0021*exp(-((z+.064)/.0056)**2-(x/.014)**2)+.00105*exp(-((z+.069)/.0034)**2-(x/.009)**2)
        return Y-D*k-nose-lips
 return -.01
for j,(z,w,d,y) in enumerate(face_profile):
 for i in range(128):
    a=tau*i/128;x=w*cos(a)
    vs.append((x,skinY(x,z) if sin(a)<0 else y+d*sin(a),z))
    if j:
        u=j*128+i;v=j*128+(i+1)%128
        face((u-128,v-128,v,u),skin,True)
for s in [-1,1]:
 def curve(points,widths,c,offset=.00065):
    lock([(s*x,skinY(x,z)-offset,z) for x,z in points],widths,c,.81)
 curve([(.014,.004),(.026,.007),(.042,.009),(.056,.010),(.068,.008)],[.00019,.00099,.00115,.00084,.00014],brow,.0032)
 curve([(.016,-.0039),(.026,.0002),(.043,.0025),(.054,.002),(.062,.0006)],[.0001,.00042,.00064,.0004,.0001],'cb909f',.0034)
 for j in range(4):
    a=.043+.003*j
    curve([(a,-.042+j*.0005),(a+.0029,-.038)],[.00023,.00008],'eeadb6')
 # Triangular pinna curves outward and back from beneath the temples.
 A=V((s*.085,-.025,-.043));B=V((s*.092,-.021,-.002));C=V((s*.165,.052,-.004))
 mid=(A+B+C)/3
 for i,(t,d) in enumerate([(1.,0.),(.85,-.004),(.71,-.005),(.59,-.002),(.33,.0002),(.0,.003)]):
    for j,(start,end) in enumerate([(A,B),(B,C),(C,A)]):
        for l in range(12):
            q=l/12;p0=start.lerp(end,q)
            off=[-.001,.004,-.001][j]
            pos=mid.lerp(p0,t)+V((s*(-d),d,off*t*sin(pi*q)))
            vs.append(pos)
            if i:
                n=len(vs)-1;m=n+1 if j!=2 or l!=11 else n-35
                face((n-36,m-36,m,n),[skin,skin,'fff4ec','ee9da7','ce7d8d','f6b3b2'][i],True)
 line([A,B,C,A],.00077,'9a5366')
 curve([(0,-.0637),(.0021,-.06315),(.0038,-.06345),(.0053,-.06435)],[.00042,.00066,.00059,.00009],'985e74')
 curve([(0,-.0641),(.0028,-.0644),(.0046,-.0639)],[.00068,.00072,.0002],'f7b1be')
curve([(0,-.04),(.0017,-.0407),(.002,-.0405)],[.00029,.00059,.00014],'eeb9bc')
curve([(0,-.039),(.0006,-.0394),(.0011,-.0396)],[.00083,.00082,.00032],'fffefd',.00023)
curve([(0,-.066),(.0025,-.0662),(.004,-.066)],[.00044,.00055,.00018],'fffefd')

load('eyes')
