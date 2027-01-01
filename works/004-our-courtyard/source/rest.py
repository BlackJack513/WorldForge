from math import sin
sleeper=('HEAD_','KNEE_','QUILT_','BEDSIDE_','VSTOOL_','JEWEL_','SCENT_','LID_','VOILE_','STARS_','CANVAS_','LENS_','TRAY_','TROLLEY_','CASTER_','LOCK_','MEAL_')
def cart(a,smooth):
    # Raise first, release the brake, then roll. The feet settle before the close-up.
    move=smooth((a-1.05)/2.84)
    return 1.99*move,.345*smooth((a-.08)/.97),.095*(smooth((a-.71)/.32)-smooth((a-3.89)/.32))
def rest(key,t,starts,smooth):
    k,seat=key.split('_')[:2]
    a=t-starts['床上早餐'];b=t-starts['枕边'];c=t-starts['梳妆'];e=t-starts['卧室']
    meal=1 if 0<=a<6 else 0
    shift,up,brake=cart(a if meal else 0,smooth)
    p=[0,0,0];d=[0,0,0];s=[1,1,1];rx=0
    rise=smooth((b-(.2 if seat=='L' else 1.48))/2.56)
    if k=='HEAD':
        p=[0,-.178,.64];rx=.534*rise+meal*(.31+.2*smooth(a/2.47))
    if k=='KNEE':p=[0,-.79,.64];rx=-.162*rise
    if k=='QUILT':
        p=[0,-1.017,.69]
        open_=smooth((b-.23)/1.6)-smooth((b-3)/1.32) if seat=='L' else 0
        s[1]=1-.64*open_;s[2]=1+.68*open_
    if k=='TRAY':d=[0,shift,up]
    if k=='MEAL' and meal:d=[0,shift-1.99,.485+up]
    if k=='TROLLEY':d[1]=shift
    if k=='LOCK':d=[0,shift,brake]
    if k=='CASTER':
        p=[0,-2.84+(-.247 if seat=='F' else .247),.121]
        d[1]=shift;rx=-shift/.067
    if k=='BEDSIDE':d[1]=-.327*(smooth((e-.3)/1.5)-smooth((e-2.3)/1.4))
    if k=='LID':
        p=[0,-1.755,.47];rx=-1.19*(smooth((e-.34)/1.46)-smooth((e-2.23)/1.47))
    if k=='JEWEL':d[0]=.284*(smooth((c-.94)/1.74)-smooth((c-5)/1.66))
    if k=='VSTOOL':d[0]=.308*(smooth(c/1.09)-smooth((c-6.39)/1.48))
    if k=='SCENT' and seat=='2':d[2]=.178*(smooth((c-2.31)/.84)-smooth((c-3.89)/.85))
    if k=='VOILE':
        axis=0 if seat[0]=='S' else 1;w=[4.04,3.21][axis]
        p[axis]=[7.12,-2.2][axis]+(-1 if seat[1]=='A' else 1)*w/2
        s[axis]+=smooth((b+.31)/3.83)*(w/.54-1)
    if k=='CANVAS':p[2]=2.9;s[2]+=(1/.012-1)*smooth((b-5.16)/2.57)
    if k=='LENS':d[2]=-.342*smooth((b-4.78)/1.75)
    if k=='STARS':d[2]=-.078*smooth((b-3.73)/1.27)
    return [*p,*d,rx,0,*s,0]

