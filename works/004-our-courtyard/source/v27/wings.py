piece('wings','折翼与翼膜')
for s in [-1,1]:
 def pt(x,y,z):return V((s*x*1.028,y,z))
 A=pt(.077,.073,.292);B=pt(.218,.221,.345)
 tips=[pt(.133,.199,.182),pt(.242,.32,.122),pt(.318,.411,.081),pt(.466,.526,-.073)]
 def vein(i,u):
    v=B.lerp(tips[i],u)
    return v+pt([-.037,.014,.04,.057][i],.018,.055)*sin(pi*u)
 lock([A,pt(.146,.15,.306),B,pt(.218,.224,.369)],[.01,.011,.012,.00018],hair,.86,14)
 for i in range(4):
    lock([vein(i,j/16) for j in range(17)],[.0079*(1-j/16)**.7+.00077 for j in range(17)],hair,.81,10)
 for i in range(3):
    def panel(u,v):
        return vein(i,u).lerp(vein(i+1,u),v)+pt(0,.013,.091*u**3.5)*sin(pi*v)*u
    for j in range(25):
        for l in range(17):
            vs.append(tuple(panel(j/24,l/16)))
            if j and l:
                n=len(vs)-1;face((n-18,n-1,n,n-17)[::s],['Hc9c2e1','Hdfd9ee','Hece7f7'][i],True)
    lock([panel(1,l/16) for l in range(17)],[.00165]*17,edge,.94,8)

