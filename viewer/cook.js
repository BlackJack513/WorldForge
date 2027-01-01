import * as T from 'three'
import {el} from './console.js'
const clamp=v=>Math.max(0,Math.min(1,v))
const ease=v=>{v=clamp(v);return v*v*(3-2*v)}
const ramp=(t,a,b)=>ease((t-a)/(b-a))
const slide=(a,b,d)=>a+Math.sign(b-a)*Math.min(d,Math.abs(a-b))
const mark=(id,v)=>el(id).setAttribute('aria-pressed',String(!!v))
const label=(id,s)=>{if(el(id).textContent!==s)el(id).textContent=s}
const stages=[
  [[0,'搅拌','揉面台'],[4,'醒发','醒面'],[8,'整形入盘','上炉'],[12,'烘烤','上炉'],[22,'出炉','出炉'],[26.8,'晾凉','晾凉'],[30,'面包好了','晾凉']],
  [[0,'取冻牛排','下层冷冻'],[2.6,'时间快进 · 备料','备牛排'],[6,'煎制','煎牛排'],[12,'送入下炉','下炉'],[16,'烘烤','下炉'],[23,'出炉','下炉'],[25.5,'装盘','出炉'],[28,'可以上桌','晾凉']]
]
export function cook({items,scene,button,row,bind,panel,go,say,stock,current}){
  function part(key,seat){return items.find(a=>a.key===key&&(seat===undefined||a.seat===String(seat)))}
  const obj=(...args)=>part(...args).o
  const levels=['关','小','中','大'],modes=['面包','曲奇','蛋糕','披萨']
  const units=['A','B'].map((s,i)=>({s,i,t:0,end:i?28:30,play:false,door:0,pan:0,open:false,out:false,lamp:false,stage:-1}))
  const [bread,beef]=units
  const zones=[0,0,0,0,0]
  let follow=null,iron=0,bin=0,ironOut=false,binOut=false,time=0,redraw=true,menu=0
  const stockList=window.readPantry
  const phase=u=>stages[u.i].findLastIndex(q=>q[0]<=u.t)
  const busy=u=>u.t>0||u.play
  const title=u=>!busy(u)?'待机':stages[u.i][phase(u)][1]
  window.readPantry=()=>[...stockList(),{id:'STEAK',name:'牛排',zone:'深冻上层',quantity:beef.t<2.6?1:0,available:beef.t<2.6,location:beef.t<2.6?'深冻上层':title(beef)}]
  window.readKitchen=()=>({ovens:units.map(u=>({id:u.s,stage:title(u),elapsed:u.t,remaining:u.end-u.t,running:u.play,
    door:u.door,tray:u.pan,light:u.lamp||u.hot,heating:u.hot})),levels:zones.slice(),iron,bin,menu:modes[menu]})
  // Move the existing nodes, including their listeners, into the breakfast tab.
  const original=document.createElement('section')
  original.append(...panel.childNodes)
  const controls=units.map(({s,i})=>
    '<h3>'+(i?'下炉 · 迷迭香牛排':'上炉 · 燕麦面包')+'<span id="status'+s+'"></span></h3>'+
    '<progress id="progress'+s+'" max="'+(i?28:30)+'" value="0"></progress>'+
    row(button('run'+s,i?'取牛排开煎':'开始烤面包'),button('track'+s,'跟看'),button('reset'+s,'复位'))).join('')
  const tabs=['并肩下厨','双烤箱','灶台与收拾','储藏与早餐']
  panel.innerHTML='<div style="margin:12px 0 8px">'+row(...tabs.map((v,i)=>button('cookTab'+i,v)))+'</div>'+
    '<section>'+controls+'<h3>灶上<span>点火力可逐档调整</span></h3>'+
    row(button('soup12','煮南瓜汤'),button('sear12','煎锅'),button('look12','看全景'))+
    '<p>先开汤锅，再分别启动两道菜。点「跟看」切换镜头，点「复位」取消这一道。时间经过压缩。</p></section>'+
    '<section>'+units.map(({i,s})=>'<h3>'+(i?'下炉':'上炉')+'<span id="manual'+s+'"></span></h3>'+
    row(button('door'+s,'开门'),button('tray'+s,'抽盘'),button('lamp'+s,'炉灯'),button('look'+s,'近看'))).join('')+
    '<h3>上炉试摆<span>仅看造型</span></h3>'+row(...modes.map((s,i)=>button('menu12'+i,s)))+
    '<p>待机时可手动开门、抽盘。烹饪时自动进出炉，暂停会保留当前位置。复位后可再试摆。</p></section>'+
    '<section><h3>双眼灶与四区电磁炉</h3>'+
    row(button('egg12','番茄煎蛋'),button('zone0','汤锅'),button('zone1','牛排锅'))+
    row(button('zone2','炒锅'),button('zone3','后左'),button('zone4','后右'))+
    '<h3>收拾厨房</h3>'+row(button('iron12','铁板抽屉'),button('bin12','分类抽屉'),button('dish12','洗碗机'))+
    row(button('counter12','中岛'),button('stow12','电器格'),button('off12','停止热厨'))+
    '<p>陶红垫放待洗碟，松绿垫放净碟。「停止热厨」暂停两炉，关闭汤锅和电磁炉。早餐可在右侧页签单独暂停。</p></section>'
  panel.append(original)
  const pages=[...panel.querySelectorAll(':scope > section')]
  let tab=0
  function view(v){follow=null;go(v)}
  function select(k){
    tab=k
    pages.forEach((q,i)=>{q.hidden=k!==i;mark('cookTab'+i,k===i)})
    view(['两个人下厨','烤箱','灶前','大厨房'][k])
    el('drawer').scrollTop=0
  }
  tabs.forEach((_,i)=>bind('cookTab'+i,()=>select(i)))
  pages.forEach((p,i)=>{p.hidden=i!==0;mark('cookTab'+i,!i)})
  function reset(u){
    if(u===beef){zones[1]=0;if(u.t<2.6)stock.freezer(false)}
    if(follow===u)follow=null
    Object.assign(u,{t:0,stage:-1,play:false,open:false,out:false,door:0,pan:0,lamp:false,hot:false})
    redraw=true
  }
  function track(u){
    follow=u
    go(stages[u.i][phase(u)][2])
    redraw=true
  }
  for(const u of units){
    const {s,i}=u
    bind('run'+s,()=>{
      if(u.t===u.end)reset(u)
      if(!busy(u)){
        if(u.pan||u.door||u.open||u.out){u.open=u.out=false;redraw=true;say('收好烤盘、关好门后再启动');return}
        if(i){stock.freezer(true);zones[1]=0}else menu=0
      }
      u.play=!u.play
      if(u.play){if(i&&u.t<2.6)stock.freezer(true);if(i&&u.t>=6&&u.t<12&&!zones[1])zones[1]=2;track(u)}
      redraw=true
    })
    bind('reset'+s,()=>reset(u))
    bind('track'+s,()=>track(u))
    bind('lamp'+s,()=>{u.lamp=!u.lamp;redraw=true})
    bind('look'+s,()=>view(i?'下炉':'上炉'))
    bind('door'+s,()=>{u.open=!u.open;if(!u.open)u.out=false;redraw=true;view('烤箱')})
    bind('tray'+s,()=>{u.out=!u.out;if(u.out)u.open=true;redraw=true;view(i?'下炉':'上炉')})
  }
  modes.forEach((_,i)=>bind('menu12'+i,()=>{menu=i;bread.open=bread.out=true;redraw=true;view('上炉')}))
  const zoneNames=['汤锅','牛排锅','炒锅','后左','后右']
  function fire(i){
    if(i===1&&busy(beef)&&(beef.t<6||beef.t>=12)){say('煎制阶段可调火');return}
    zones[i]=(zones[i]+1)%4
    if(i===1&&!zones[i]&&busy(beef))beef.play=false
    redraw=true;view(i===1?'煎牛排':'灶前')
  }
  zones.forEach((_,i)=>bind('zone'+i,()=>fire(i)))
  bind('soup12',()=>fire(0));bind('sear12',()=>fire(1))
  bind('look12',()=>view('两个人下厨'))
  bind('iron12',()=>{ironOut=!ironOut;redraw=true;view('调料与空气炸锅')})
  bind('bin12',()=>{binOut=!binOut;redraw=true;view('分类回收')})
  bind('dish12',()=>{el('dish').click();view('洗碗机')})
  bind('counter12',()=>view('中岛'));bind('stow12',()=>view('调料与空气炸锅'))
  bind('egg12',()=>{select(3);el('food2').click()})
  function stop(){units.forEach(u=>{u.play=false});zones.fill(0);follow=null;redraw=true}
  bind('off12',stop)
  original.addEventListener('click',()=>{follow=null})
  function refresh(){
    for(const u of units){
      const {s,i}=u
      const text=title(u)+(busy(u)&&u.t<u.end?' · '+(u.play?'':'暂停 ')+Math.ceil(u.end-u.t)+' 秒':'')
      label('status'+s,text);label('manual'+s,text)
      el('progress'+s).value=u.t
      label('run'+s,u.play?'暂停':u.t===u.end?'再做一次':u.t?'继续':i?'取牛排开煎':'开始烤面包')
      mark('run'+s,u.play);mark('track'+s,follow===u)
      mark('lamp'+s,u.hot||u.lamp);el('lamp'+s).disabled=u.hot
      for(const k of ['door','tray'])el(k+s).disabled=busy(u)
      label('door'+s,u.open||u.door===1?'关门':'开门');label('tray'+s,u.out||u.pan===1?'收盘':'抽盘')
    }
    modes.forEach((_,i)=>{mark('menu12'+i,menu===i);el('menu12'+i).disabled=busy(bread)})
    zones.forEach((v,i)=>{label('zone'+i,zoneNames[i]+' · '+levels[v]);mark('zone'+i,v)})
    label('soup12','南瓜汤 · '+levels[zones[0]]);label('sear12','煎锅 · '+levels[zones[1]])
    mark('soup12',zones[0]);mark('sear12',zones[1]);mark('iron12',ironOut);mark('bin12',binOut)
  }
  const warm=units.map(({i})=>{
    const l=new T.PointLight(0xffa043,0,1.02,1.6)
    l.position.set(-4.207,i?.886:1.566,-6.385);scene.add(l);return l
  })
  const task=new T.PointLight(0xffd59a,1.35,3.6,1.6)
  task.position.set(-3.56,2.07,-7.328);scene.add(task)
  const cloneMaterials=o=>{
    const m=[]
    o.traverse(q=>{if(q.isMesh){q.material=q.material.clone();m.push(q.material)}})
    return m
  }
  const rings=zones.map((_,i)=>cloneMaterials(obj('ZONE12',i)))
  const loaf=obj('LOAF12'),raw=obj('CUT12'),dough=obj('DOUGH12')
  const crust=cloneMaterials(loaf).map(m=>[m,m.color.clone()])
  const flakes=new T.InstancedMesh(new T.SphereGeometry(1,6,4),new T.MeshStandardMaterial({color:0xfce09e}),80)
  const seed=new T.Object3D()
  for(let i=0;i<80;i++){
    const a=i*2.39996,r=.37+.38*((i*23)%41)/41
    const h=.108-.036*r*r-.018*r**4
    seed.position.set(-4.425+.174*r*Math.cos(a),1.341+h,-6.385+(i<40?-.071:.071)+.0633*r*Math.sin(a)).sub(loaf.position)
    seed.rotation.set(0,a,.2);seed.scale.set(.005,.0024,.0025);seed.updateMatrix()
    flakes.setMatrixAt(i,seed.matrix)
  }
  loaf.add(flakes)
  const cuts=cloneMaterials(raw).map(m=>[m,m.color.clone(),new T.Color(m.name==='b93738'?0x823610:0xd18a46)])
  // Thin sear lines and grains of pepper follow the curved steak surface.
  const seasoning=new T.Group()
  scene.add(seasoning)
  const char=new T.MeshStandardMaterial({color:0x482714})
  const surface=(x,z)=>.006+.042*Math.sqrt(Math.max(0,1-(x/.144)**2-(z/.093)**2))
  for(let i=-3;i<=3;i++){
    const path=[]
    for(let j=-10;j<=10;j++){
      const z=j*.007,x=i*.032+.41*z
      if((x/.144)**2+(z/.093)**2<.88)path.push(new T.Vector3(x,surface(x,z),z))
    }
    seasoning.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(path),14,.0035,6,false),char))
  }
  const speck=new T.SphereGeometry(.0024,5,4),salt=new T.MeshStandardMaterial({color:0xffdeb1})
  for(let i=0;i<37;i++){
    const x=.12*Math.cos(i*2.4)*Math.sqrt(i/37),z=.077*Math.sin(i*2.4)*Math.sqrt(i/37)
    const grain=new T.Mesh(speck,i%3?char:salt)
    grain.position.set(x,surface(x,z)+.001,z);seasoning.add(grain)
  }
  // A single portion remains part of the original deep-freeze mesh inventory.
  const centre=new T.Vector3(-2.606,.578,-11.899)
  const samples=[null,...[1,2,3].map(i=>{
    const g=new T.Group();scene.add(g)
    const disk=(x,z,y,r,h,c)=>{
      const m=new T.Mesh(new T.CylinderGeometry(r,r,h,32),new T.MeshStandardMaterial({color:c}))
      m.position.set(x,y,z);g.add(m)
    }
    if(i===1)for(let a=-1;a<=1;a++)for(let b of [-1,1]){
      disk(a*.118,b*.064,.014,.052,.028,0xcf8239)
      for(let k=0;k<5;k++)disk(a*.118+.031*Math.cos(k*2),b*.064+.033*Math.sin(k*2),.03,.006,.006,0x572519)
    }else{
      disk(0,0,i===2?.055:.015,.128,i===2?.11:.03,0xb56126)
      disk(0,0,i===2?.114:.031,.115,.011,i===2?0xfff2d7:0xffb634)
      for(let j=0;j<8;j++)disk(.082*Math.cos(j*.785),.082*Math.sin(j*.785),i===2?.129:.039,.019,i===2?.022:.007,0xbb3021)
    }
    return g
  })]
  function motion(u,dt){
    if(u.play){
      const t=u.t
      if(u===beef&&t<2.6&&stock.pull<1)stock.freezer(true)
      const speed=u===beef&&t>=6&&t<12?[0,.7,1,1.35][zones[1]]:1
      u.t=Math.min(u.end,t+dt*speed)
      if(u===beef){
        if(stock.pull<1&&t<2.6)u.t=Math.min(u.t,2.4)
        if(t<2.6&&u.t>=2.6)stock.freezer(false)
        if(t<6&&u.t>=6)zones[1]=2
        if(t<12&&u.t>=12)zones[1]=0
      }
      if(u.t===u.end)u.play=false
      if(u.stage!==phase(u)){
        u.stage=phase(u)
        if(u===follow&&current()===-1)track(u)
        if(u.t===u.end)say(u.i?'牛排装盘了':'面包晾好了')
      }
    }
    const t=u.t,a=u.i?12:8,b=u.i?23:22
    u.hot=u.play&&t>=a+4&&t<b
    if(busy(u)){
      u.door=ramp(t,a,a+1)-ramp(t,a+3,a+4)+ramp(t,b,b+1)-ramp(t,b+4.1,b+5)
      u.pan=ramp(t,a+1,a+1.8)-ramp(t,a+2.2,a+3)+ramp(t,b+1,b+1.8)-ramp(t,b+3.3,b+4.1)
    }else{
      u.pan=slide(u.pan,+(u.out&&u.door===1),dt*1.3)
      u.door=slide(u.door,+(u.open||u.pan>0),dt)
    }
    const s=u.s
    obj('OVEN12',s).rotation.z=-u.door*Math.PI/2
    obj('SLIDE12',s).position.x=part('SLIDE12',s).p.x+.295*u.pan
    for(const k of ['PAN12','RAIL12']){
      const {o,p}=part(k,s);o.position.copy(p);o.position.x+=.59*u.pan
    }
    warm[u.i].intensity=u.hot?.342:u.lamp?.22:u.door*.112
    for(const l of part('BULB12',s).lights)l.mat.emissiveIntensity=u.hot||u.lamp?2.5:.06+u.door
  }
  function baking(){
    const t=bread.t
    const pan=obj('PAN12','A'),base=part('PAN12','A').p
    const x=-4.425+.59*bread.pan
    if(t>=23.8){
      // Clear the door, then move sideways before lowering onto the far rack.
      pan.position.set(-3.835-.557*ramp(t,25.1,26),base.y+.09*ramp(t,23.8,24.32)-.413*ramp(t,25.6,26.8),-6.385-.981*ramp(t,24.32,25.25))
    }
    const has=busy(bread)
    const doughOnBoard=t>=4&&t<10
    obj('HOOK12').rotation.y=Math.min(4,t)*9
    dough.visible=t<10
    dough.position.copy(part('DOUGH12').p)
    if(doughOnBoard){
      const f=.64+.53*ramp(t,4,8)
      dough.scale.set(f*1.33,f,f);dough.position.set(-4.196,.981+.066*f,-4.819)
    }else{dough.scale.set(1,1+.07*Math.sin(t*16),1);dough.rotation.y=t*6}
    loaf.visible=!menu&&(!has||t>=10)
    const rise=has?.48+.52*ramp(t,11,18):1
    loaf.scale.set(1,rise,1)
    loaf.position.copy(part('LOAF12').p).add(pan.position).sub(base)
    loaf.position.y-=(part('LOAF12').p.y-1.341)*(1-rise)
    for(const [m,c] of crust)m.color.set(0xffe1a5).lerp(c,has?ramp(t,14,21):1)
    for(let i=1;i<=3;i++){
      samples[i].visible=menu===i
      samples[i].position.set(x,1.341,-6.385)
    }
  }
  function cooking(){
    const t=beef.t
    const v=new T.Vector3(-2.606,.578,-11.899+.59*stock.pull)
    let scale=1
    if(t>=2.6){v.set(-1.451,1.024,-4.66);scale=.78}
    if(t>=6){v.set(-4.276,1.008,-8.819);scale=.71}
    if(t>=14){v.set(-4.425+.59*beef.pan,.693,-6.385);scale=.71}
    if(t>24.8){
      v.x=-3.835+.443*ramp(t,25.03,25.52)-1*ramp(t,26.3,27.55)
      v.y=.693+.08*ramp(t,24.8,25.03)+.44*ramp(t,25.52,26.21)-.17*ramp(t,27.45,28)
      v.z=-6.385-.609*ramp(t,25.85,26.27)
    }
    raw.scale.setScalar(scale)
    raw.position.copy(part('CUT12').p).sub(centre).multiplyScalar(scale).add(v)
    for(const [m,c,brown] of cuts)m.color.copy(c).lerp(brown,ramp(t,6,11))
    seasoning.visible=t>8.5
    seasoning.position.copy(v);seasoning.scale.setScalar(scale)
  }
  function update(dt){
    if(!redraw&&!zones[0]&&!units.some(u=>u.play||!busy(u)&&(u.door!==+u.open||u.pan!==+u.out))&&
      iron===+ironOut&&bin===+binOut&&beef.pull===stock.pull)return false
    redraw=false;beef.pull=stock.pull;time+=dt
    if(!beef.play&&beef.t>0&&beef.t<2.6&&stock.pull<1)stock.freezer(true)
    for(const u of units)motion(u,dt)
    baking();cooking()
    iron=slide(iron,+ironOut,dt);bin=slide(bin,+binOut,dt)
    obj('IRON12').position.x=part('IRON12').p.x+.467*ease(iron)
    obj('BIN12').position.z=part('BIN12').p.z-.448*ease(bin)
    rings.forEach((group,i)=>group.forEach(m=>{
      m.emissive.set(0xff450c);m.emissiveIntensity=zones[i]*(i===1&&busy(beef)&&!beef.play?0:.9)
    }))
    const bubbles=obj('BOIL12'),mist=obj('MIST12')
    bubbles.visible=mist.visible=!!zones[0]
    bubbles.rotation.y=time*zones[0]*.4
    mist.position.y=part('MIST12').p.y+.052*Math.sin(time*3)
    refresh()
    return true
  }
  function click(k,s){
    const key={OVEN12:'door'+s,PAN12:'tray'+s,BIN12:'bin12',IRON12:'iron12',CUT12:'upper'}[k]
    if(!key)return false
    el(key).click();return true
  }
  return {click,update,stop,enter:()=>select(tab)}
}
