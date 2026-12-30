"""Editorial assets from the actual Cycles renders. Keep type separate from camera motion."""
from PIL import Image, ImageFont, ImageDraw, ImageFilter
from pathlib import Path
import json,math
import numpy as np
root=Path(__file__).resolve().parents[1]
out=root/'renders/edit'
pics=root/'film/stills'
pics.mkdir(exist_ok=True,parents=True)
rows=json.loads((root/'source/narration.json').read_text('utf8'))
plan=json.loads((out/'cuts.json').read_text('utf8'))
paths={"帅将":"backups/2026-12-30-dragon-clouds/cover.png","仕士":"backups/2026-12-30-guards-final/cover.png","相象":"backups/2026-12-30-landscape-final/cover.png","马":"backups/2026-12-30-frontier-final/cover.png","车":"backups/2026-12-30-wheel-final/cover.png","炮":"backups/2026-12-30-thunder-final/cover.png","兵卒":"backups/2026-12-30-infantry-final/cover.png"}
paths.update(cover='cover.png',top='renders/九路十横.png')
W,H=1920,1080
rice='#ffebc0'
gold='#e8b871'
def font(n,f='STXINWEI.TTF'):
    return ImageFont.truetype(str(Path('C:/Windows/Fonts')/f),n)
def text(g,x,y,txt,sz,c=rice,f='STXINWEI.TTF',align='mm'):
    g.text((x,y),txt,font=font(sz,f),fill=c,anchor=align)
def spaced(g,x,y,txt,sz,kerning=6,c=gold):
    ff=font(sz,'georgia.ttf')
    w=sum(ff.getlength(t) for t in txt)+(len(txt)-1)*kerning
    x-=w/2
    for t in txt:
        g.text((x,y),t,anchor='lm',fill=c,font=ff)
        x+=ff.getlength(t)+kerning
def line(g,x,y,r):
    for k in (-1,1):g.line((x+k*15,y,x+k*r,y),fill='#b98c56',width=2)
    g.polygon([(x,y-6),(x-6,y),(x,y+6),(x+6,y)],fill=gold)
def gradient(im,alpha,color):
    layer=Image.new('RGBA',im.size,color)
    layer.putalpha(Image.fromarray(np.uint8(np.clip(alpha,0,255))).resize(im.size))
    im.alpha_composite(layer)
names={4:'双龙拱珠',7:'九宫禁卫',10:'江山如画',13:'飞马过关',15:'铁骑破阵',18:'重炮镇关',21:'百战不退'}
for i,row in enumerate(rows):
    key=row[0]
    src=root/paths.get(key,'renders/'+('重檐叠拱' if i==8 else key)+'.png')
    still=pics/f'{i:02}.jpg'
    if src.exists():
        im=Image.open(src).convert('RGB')
        im.save(still,quality=97,subsampling=0)
    else:im=Image.open(still).convert('RGB')
    w,h=im.size
    title=Image.new('RGBA',(W,H))
    g=ImageDraw.Draw(title)
    plate=out/f'{i:02}.png'
    y,x=np.mgrid[0:H:4,0:W:4]
    shade=np.clip((y-815)/240,0,1)**1.5*174
    gradient(title,shade,'#070c0f')
    if i in names or i in [0,27]:
        book=i in [0,27]
        base=Image.new('RGB',(W,H),'#0a161a')
        bw=910 if book else 1450
        bh=round(bw*h/w)
        fg=im.resize((bw,bh),Image.Resampling.LANCZOS)
        X,Y=((890 if i==0 else 924),(1020-bh)//2) if book else (437,(1035-bh)//2)
        if i==27:
            bw=846;bh=round(bw*h/w);fg=im.resize((bw,bh),Image.Resampling.LANCZOS);X,Y=954, (1010-bh)//2
        if not book:
            bg=im.resize((W,H)).filter(ImageFilter.GaussianBlur(54))
            base=Image.blend(base,bg,.74)
        yy,xx=np.mgrid[:bh,:bw]
        border=np.minimum(np.minimum(xx,bw-1-xx),np.minimum(yy,bh-1-yy))
        mask=Image.fromarray(np.uint8(np.clip(border/(25 if book else 54),0,1)*255))
        base.paste(fg,(X,Y),mask)
        base.save(plate)
        gradient(title,(np.clip((460-x)/410,0,1)**1.2)*(110 if book else 212),'#081319')
        g=ImageDraw.Draw(title)
        if book:
            spaced(g,474,280,'WORLD FORGE',33,10)
            line(g,474,346,248)
            text(g,474,477,'楚河金错',152)
            text(g,474,630,'第 二 件 作 品    /    0 0 2',36,gold,'msyh.ttc')
            if i==27:
                text(g,474,754,'github.com/BlackJack513/WorldForge',32,rice,'georgia.ttf')
            else:
                text(g,474,740,'中 国 象 棋    ·    三 十 二 子',32,'#eadcc5','STKAITI.TTF')
        else:
            n=list(names).index(i)
            spaced(g,222,195,f'0{n+1}   /   07',25,4)
            line(g,222,243,102)
            if len(key)==1:text(g,222,480,key,158)
            else:
                for j,ch in enumerate(key):text(g,222,396+161*j,ch,138)
            line(g,222,725,102)
            text(g,222,796,names[i],51,gold,'STKAITI.TTF')
        # Overscan under fixed titles, retain the full coin silhouette.
        zoom=[1.009,1.051] if i%2==0 else [1.051,1.009]
        moves=[[z,-(z-1)*320,(z-1)*32] for z in zoom]
    else:
        scale=max(W/w,H/h)
        # Pan along horizontal reliefs. Keep the flags and muzzle in frame.
        moves=[]
        for j,z in enumerate([1.018,1.092] if i%2 else [1.092,1.018]):
            a=scale*z
            dist=max(0,(w*a-W)/2)
            dy=(h*a-H)/2
            shift=min(.88*dist,240)*(1 if j==0 else -1)*(1 if i%3 else -1)
            if i==25:shift=dist*.985*(1 if j==0 else -1)
            if i==2:shift=-dist*.7
            vertical={2:-.64,5:.45,8:0,11:0,20:(-.3 if j==0 else .57),22:0,26:-.2}.get(i,0)
            moves.append([a,shift,dy*vertical])
        plate=still
    title.save(out/f'title{i:02}.png')
    plan['times'][i].extend([str(plate.relative_to(root)),moves])
for i,(a,b,msg) in enumerate(plan['captions']):
    tile=Image.new('RGBA',(W,134))
    g=ImageDraw.Draw(tile)
    g.text((960,62),msg,font=font(44,'msyh.ttc'),anchor='mm',fill='#fff6e7',stroke_width=2,stroke_fill=(12,9,7,206))
    tile.save(out/f'sub{i:02}.png')
if (root/'renders/close.png').exists():
    Image.open(root/'renders/close.png').convert('RGB').save(pics/'claws.jpg',quality=97,subsampling=0)
(out/'timeline.json').write_text(json.dumps(plan,ensure_ascii=False),'utf8')

