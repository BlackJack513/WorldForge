import * as T from 'three'
import {el} from './console.js'

const labels=['晨间洗漱','快速冲澡','双人泡泡浴','浪漫之夜','雨夜温泉','深度放松','深夜起身','自动清洁']
const flavors=['清澈温泉','牛奶浴','玫瑰浴','泡泡浴','森林浴']
const tint=[0x438f98,0xfff1da,0xd89b96,0x77bdcc,0x639788]
const drinks=['柠檬茶','青柠气泡水','冰可乐','西瓜汁','椰子水']
const tones=[0xe79237,0x96c476,0x592e1f,0xee564a,0xf1eada]
const sides=['L','R']
const clamp=x=>Math.min(1,Math.max(0,x))
const smooth=x=>{x=clamp(x);return x*x*(3-2*x)}
const move=(x,y,d)=>Math.abs(x-y)<=d?y:x+Math.sign(y-x)*d
const button=(id,title)=>'<button type="button" id="'+id+'">'+title+'</button>'
const row=(...a)=>'<div class="row">'+a.join('')+'</div>'
const slide=(id,title,min,max,value)=>'<label class="window">'+title+'<input id="'+id+'" type="range" min="'+min+'" max="'+max+'" value="'+value+'"><output id="'+id+'Out"></output></label>'
const mark=(id,v)=>{if(el(id).getAttribute('aria-pressed')!==String(!!v))el(id).setAttribute('aria-pressed',String(!!v))}
const text=(id,v)=>{if(el(id).textContent!==v)el(id).textContent=v}
const bind=(id,f)=>{el(id).onclick=f}
const bx=10.94,by=6.81
function weather(home,scene,get){
  // Drops travel down the actual glazing. Steam and warm air are separate layers.
  const pane=new T.Mesh(new T.PlaneGeometry(3.814,2.96),new T.ShaderMaterial({
    transparent:true,depthWrite:false,side:T.DoubleSide,
    uniforms:{t:{value:0},frost:{value:0},rain:{value:0}},
    vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}`,
    fragmentShader:`varying vec2 v;uniform float t,frost,rain;
      float hash(vec2 p){return fract(sin(dot(p,vec2(32.7,17.64)))*3547.5);}
      void main(){
        vec2 g=v*vec2(171.,8.);
        g.y+=t*(.75+hash(vec2(floor(g.x),14.)))+hash(vec2(floor(g.x),1.))*14.;
        vec2 a=fract(g)-.5;
        a.x+=.09*sin(6.*g.y+g.x);
        float w=1.-smoothstep(.033,.157,length(a*vec2(1.,8.)));
        w+=.19*(1.-smoothstep(.01,.071,abs(a.x)))*(1.-smoothstep(.01,.38,abs(a.y)));
        gl_FragColor=vec4(.73,.86,.86,clamp(frost+rain*.6*w,0.,1.));
      }`}))
  pane.position.set(bx,1.56,-8.537);scene.add(pane)
  const canvas=document.createElement('canvas')
  canvas.width=canvas.height=96
  const c=canvas.getContext('2d'),g=c.createRadialGradient(48,48,0,48,48,48)
  g.addColorStop(0,'#ffffffed');g.addColorStop(1,'#ffffff00');c.fillStyle=g;c.fillRect(0,0,96,96)
  const texture=new T.CanvasTexture(canvas)
  const puffs=Array.from({length:34},(_,i)=>{
    const o=new T.Sprite(new T.SpriteMaterial({map:texture,transparent:true,depthWrite:false,color:i<23?0xfff3e3:0xffbd75}))
    scene.add(o);return o
  })
  const rain=get('DRIZZLE').o
  // Make each falling streak wrap at a different phase.
  rain.traverse(o=>{
    if(!o.isMesh)return
    o.material=new T.MeshBasicMaterial({color:0xd9ebff,transparent:true,opacity:.53,depthWrite:false})
    o.frustumCulled=false
    o.material.onBeforeCompile=shader=>{
      shader.uniforms.phase=pane.material.uniforms.t
      shader.vertexShader='uniform float phase;\n'+shader.vertexShader.replace('#include <begin_vertex>',
        'vec3 transformed=position; transformed.y-=mod(phase*3.1+fract(position.x*2.2)*1.2,1.21);')
    }
  })
  const fluid=get('SPRING').o
  const water=new T.ShaderMaterial({
    uniforms:{t:pane.material.uniforms.t,paint:{value:new T.Color(tint[0])},jets:{value:0}},
    vertexShader:`varying vec3 q;void main(){vec4 p=modelMatrix*vec4(position,1.);q=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
    fragmentShader:`varying vec3 q; uniform float t,jets; uniform vec3 paint;
      void main(){
        vec2 p=q.xz-vec2(10.94,-6.81);
        float u=sin(p.x*16.+t+cos(16.*p.y+t))*.33+cos(p.y*26.-t*1.73)*.31+sin(p.x*7.+p.y*11.+t*1.7)*.32;
        float w=abs(sin(p.y*54.+u*6.+t)*sin(p.x*8.+u*4.+.3*t));
        float rings=sin(53.*length(vec2(abs(p.x)-.46,p.y-.116))-t*9.);
        vec3 rgb=paint*(.90+.12*u)+vec3(.014,.035,.042)+pow(w,13.)*(.08+.077*jets)+.021*jets*rings;
        gl_FragColor=vec4(rgb,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`})
  fluid.traverse(o=>{if(o.isMesh)o.material=water})
  const showerFog=new T.Mesh(new T.PlaneGeometry(2.612,2.35),new T.MeshBasicMaterial({transparent:true,color:0xbddfe5,side:T.DoubleSide,depthWrite:false}))
  showerFog.position.set(11.48,1.271,-4.961);scene.add(showerFog)
  return (t,v,waterline,recipe,fog)=>{
    pane.visible=!!(v.rain||v.frost)
    const u=pane.material.uniforms;u.t.value=t;u.frost.value=v.frost;u.rain.value=v.rain
    rain.visible=v.rain>.02;rain.position.y=4.18
    showerFog.visible=fog>0;showerFog.material.opacity=.37*fog
    water.uniforms.paint.value.set(tint[recipe]);water.uniforms.jets.value=v.jets
    for(const [i,o] of puffs.entries()){
      const dry=i>=23,h=(i*.339+t*(dry?.58:.167))%1,a=i*2.398
      o.visible=dry?v.dryer>0:v.steam>0&&waterline>.22
      if(!o.visible)continue
      o.material.opacity=Math.sin(h*Math.PI)*(dry?.26*v.dryer:.171*v.steam)
      o.scale.set(dry?.31:.31+h*.529,dry?.91:.29+h*.616,1)
      o.position.set(dry?6.18+.22*Math.sin(a):bx+.91*Math.cos(a)+.129*Math.sin(t+h*4+i),
        dry?2.77-2.41*h:waterline+.76*h,dry?-4.62+.39*Math.cos(a):-by+.61*Math.sin(a))
    }
  }
}
export function spa({home,scene,go,show,get,light,add,shade,motors,clock,say,kitchen,bedroom,system}){
  const v={},goal={},speed={}
  const obj=(k,s)=>get(k,s).o
  const effects=weather(home,scene,get)
  const waterLight=add(10.891,1.138,-6.758,0x66dbde,3.1)
  const lantern=add(10.01,1.694,-10.871,0xff873f,4.5)
  const dryLight=add(6.037,1.588,-5.91,0xffcc82,3.71)
  const barLight=add(8.422,1.038,-7.723,0xffcd90,2.18)
  const low=add(6.18,.226,-3.581,0xffad5c,3.59)
  let mode=-1,recipe=0,timer=0,level=0,fill=0,clean=0,elapsed=0,fog=0,last='',tone=2,temp=39,time=0
  const orders=[0,1],hues=[37,39]
  const group=labels.map((s,i)=>button('soak'+i,s))
  el('page6').innerHTML='<h3>双人汤浴<span id="spaState"></span></h3>'+row(...group.slice(0,4))+row(...group.slice(4))+
    '<progress id="spaVolume" value="0" max="1"></progress>'+
    row(button('seeBath','看浴池'),button('inBath','坐进浴池'),button('sleepAfter','准备睡觉'))+
    '<h3>温泉<span id="recipeName"></span></h3>'+row(button('startTap','放水'),button('drainBath','排水'),button('jets','按摩'),button('steam','蒸汽'))+
    row(...['清泉','牛奶','玫瑰','泡泡','森林'].map((a,i)=>button('flavor'+i,a)))+
    slide('degree','水温模拟',34,42,39)+row(button('garden','看内庭'),button('rain','下雨'),button('frost','雾化玻璃'),button('shadeSpa','卷帘'))+
    '<h3>池畔水吧<span>点杯子送到托盘</span></h3>'+row(button('chiller','冷柜门'),button('twoDrinks','送两杯'),button('putAway','收回'))+
    sides.map((s,i)=>row(button('shelf'+s,(i?'右':'左')+'托盘'),button('taste'+s,drinks[i]),button('drink'+s,'送一杯'))).join('')+
    '<h3>暖衣与烘干<span id="warmState"></span></h3>'+
    row(button('robe','暖衣柜'),button('warmer','预热衣物'),button('dry','暖风烘干'),button('vent','除湿'))+
    row(button('towelL','左浴巾'),button('towelR','右浴巾'),button('linen','脏衣篮'),button('blower','吹风机'))+
    '<h3>双人淋浴<span id="showerState"></span></h3>'+row(button('slideDoor','玻璃门'),button('sprayL','左顶喷'),button('sprayR','右顶喷'),button('jetSide','侧喷'))+
    slide('degreeL','左侧水温',32,42,37)+slide('degreeR','右侧水温',32,42,39)+
    '<h3>洗漱与起夜</h3>'+row(button('wash','洗漱台'),button('haloSpa','镜灯'),button('defog','除雾'),button('nightSpa','脚灯'))+
    row(button('mirrorL','左镜柜'),button('mirrorR','右镜柜'),button('drawerSpa','分层抽屉'))+
    row(button('wc','独立卫生间'),button('wcDoor','移门'),button('wcSeat','翻盖'))+
    '<p>顶喷、镜柜、浴巾和饮品托盘可分左右操作。水温、热风、除湿和清洁为加速演示。点击「准备睡觉」联动主卧。</p>'
  el('dock').insertAdjacentHTML('afterend','<button hidden id="robeQuick" style="background:#ffdda1;color:#193c39;margin-top:8px;float:right">取暖浴袍</button>')
  bind('robeQuick',()=>{set('dryer',0);set('linen',0);set('robe',1);go('暖衣柜');say('两件浴袍和睡衣都在这里')})
  el('page0').insertAdjacentHTML('beforeend',row(button('afterGame','打完游戏 · 准备泡澡')))
  el('page5').insertAdjacentHTML('afterbegin',row(button('beforeBed','睡前泡澡')))
  let floor=0
  function set(k,n,rate=1){
    if(!(k in v))v[k]=0
    goal[k]=+n;speed[k]=rate
    if(el(k))mark(k,n)
  }
  const swap=k=>set(k,!goal[k])
  const keys='jets steam rain frost chiller shelfL shelfR drinkL drinkR robe warmer dryer vent linen blower towelL towelR slideDoor sprayL sprayR jetSide defog nightSpa mirrorL mirrorR wcDoor wcSeat rinse'.split(' ')
  for(const k of keys)set(k,0)
  for(let j=0;j<3;j++)set('drawer'+j,0)
  function changeRecipe(i){
    recipe=i;text('recipeName',flavors[i]);flavors.forEach((_,j)=>mark('flavor'+j,i===j))
    if(i===4)set('rain',1)
  }
  function pair(k,n){for(const s of sides)set(k+s,n)}
  function tap(x){fill=x;clean=0}
  function serve(i,val){
    const s=sides[i]
    if(val)set('shelf'+s,1)
    set('drink'+s,val,.32)
  }
  function heating(on){set('warmer',on);pair('towel',on)}
  function curtains(f){shade('BATH',f)}
  function preset(n){
    kitchen.stop();mode=n;clean=0;timer=0;fill=0
    labels.forEach((_,i)=>mark('soak'+i,n===i))
    for(const k of keys)set(k,0)
    for(let j=0;j<3;j++)set('drawer'+j,0)
    for(let i=0;i<2;i++)serve(i,0)
    tone=n===0?2:0
    clock([425,1100,1170,1260,1305,1275,150,1350][n])
    curtains(n===6||n===1?1:0)
    if(n===0)set('defog',1)
    if(n===1){pair('spray',1);heating(1);set('vent',1)}
    if(n>=2&&n<=5){
      changeRecipe([3,2,0,4][n-2])
      heating(1);fill=1;set('steam',1);set('jets',n!==3)
      if(n===4||n===5)set('rain',1)
      if(n===2||n===4)for(let i=0;i<2;i++)serve(i,1)
    }
    if(n===6){set('wcDoor',1);set('wcSeat',1);set('nightSpa',1)}
    if(n===7){changeRecipe(0);set('vent',1);clean=1;fill=-1}
    go(['双人洗漱','双人淋浴','浴缸','浴缸','泡澡视角','浴缸','独立卫生间','浴缸'][n])
    show(6,false);say(['晨光 · 镜面除雾','双人雨幕 · 浴巾预热','泡泡浴 · 饮品准备中','玫瑰浴 · 池边暖光','雨落枫庭 · 两杯冰饮','森林浴 · 水疗按摩','起夜 · 只亮低位灯','排水、冲洗、除湿'][n])
  }


  const showerJets=[]
  const vapour=[]
  for(const [i,s] of sides.entries()){
    obj('SPRAY',s).traverse(m=>{
      if(!m.isMesh)return
      const a=m.geometry.attributes.position
      for(let j=0;j<a.count;j++)a.setY(j,Math.min(-.00038,a.getY(j)))
      a.needsUpdate=true
      m.material=new T.MeshBasicMaterial({color:0xb8e5f5,transparent:true,opacity:.36,depthWrite:false})
    })
    const x=11.475+(i?1:-1)*.352
    const lines=[]
    for(let j=0;j<3;j++)for(let k=-2;k<=2;k++){
      const y=.892+.225*j
      lines.push(x,y,-3.16,x+.071*k,y-.093,-4.04)
    }
    const geo=new T.BufferGeometry()
    geo.setAttribute('position',new T.Float32BufferAttribute(lines,3))
    const jets=new T.LineSegments(geo,new T.LineBasicMaterial({color:0xc6f6ff,transparent:true,opacity:.62}))
    scene.add(jets);showerJets.push(jets)
    const mask=new T.Mesh(new T.CircleGeometry(.445,40),new T.MeshBasicMaterial({color:0xf7f8fa,transparent:true,depthWrite:false}))
    mask.position.set(6.5+(i?.668:-.668),1.807,-8.209);scene.add(mask);vapour.push(mask)
    obj('COOLTEA',s).traverse(o=>{
      if(o.isMesh&&['dc9645','95b280'].includes(o.material.name)){
        o.material=o.material.clone()
        o.userData.juice=true
      }
    })
  }
  const blower=obj('BLOWER'),blowerBase=blower.position.clone()
  const toneOptions=[0x080807,0xffb262,0xffe3c5,0xc4e6ff]
  function mixer(i){
    orders[i]=(orders[i]+1)%drinks.length;text('taste'+sides[i],drinks[orders[i]])
  }
  function target(k,where){bind(k,()=>{swap(k);go(where)})}
  function pairDrinks(){for(let i=0;i<2;i++)serve(i,1);go('浴缸');show(6,false)}
  bind('bath',()=>{show(6);go('大浴室')})
  labels.forEach((_,i)=>bind('soak'+i,()=>preset(i)))
  flavors.forEach((_,i)=>bind('flavor'+i,()=>{changeRecipe(i);go('浴缸');if(level<.01)tap(1)}))
  for(const id of ['beforeBed','afterGame'])bind(id,()=>preset(4))
  for(const [id,name] of Object.entries({seeBath:'浴缸',inBath:'泡澡视角',garden:'私家庭院',wash:'双人洗漱'}))bind(id,()=>{go(name);show(6,false)})
  bind('sleepAfter',()=>{
    preset(7);set('nightSpa',1);curtains(1);el('rest4').click()
    say('暖光引路 · 主卧准备好，浴室正在清洁')
  })
  bind('startTap',()=>{tap(fill===1?0:level>.999?-1:1);go('浴缸')})
  bind('drainBath',()=>{tap(-1);go('浴缸')})
  bind('shadeSpa',()=>{curtains(+(motors.BATH.to<.5));go('泡澡视角')})
  for(const [k,where] of Object.entries({steam:'浴缸',jets:'浴缸',frost:'泡澡视角',chiller:'饮品柜',linen:'烘干区',
    blower:'烘干区',vent:'烘干区',nightSpa:'烘干区',wcDoor:'独立卫生间',wcSeat:'独立卫生间',
    defog:'双人洗漱',slideDoor:'双人淋浴'}))target(k,where)
  bind('rain',()=>{swap('rain');curtains(0);go('泡澡视角')})
  bind('robe',()=>{swap('robe');go('暖衣柜')})
  bind('warmer',()=>{heating(!goal.warmer);go('暖衣柜')})
  bind('dry',()=>{
    set('robe',0);swap('dryer');mark('dry',goal.dryer)
    if(goal.dryer){heating(1);show(6,false)}
    go('烘干区')
  })
  bind('wc',()=>{set('wcDoor',1);set('wcSeat',1);go('独立卫生间')})
  bind('jetSide',()=>{swap('jetSide');if(goal.jetSide&&!goal.sprayL&&!goal.sprayR)pair('spray',1);go('双人淋浴')})
  bind('haloSpa',()=>{tone=(tone+1)%4;go('双人洗漱')})
  bind('twoDrinks',pairDrinks)
  bind('putAway',()=>{set('chiller',0);for(let i=0;i<2;i++){serve(i,0);set('shelf'+sides[i],0)}go('浴缸')})
  function drawer(j){for(let i=0;i<3;i++)set('drawer'+i,+(i===j))}
  bind('drawerSpa',()=>{floor=(floor+1)%4;drawer(3-floor);go('双人洗漱');say(['抽屉归位','牙线与口腔护理','吹风机与卷发棒','备用浴巾'][floor])})
  for(const [i,s] of sides.entries()){
    for(const [k,where] of [['towel','浴巾'],['mirror','双人洗漱'],['spray','双人淋浴']])target(k+s,where)
    bind('shelf'+s,()=>{swap('shelf'+s);go('浴缸')})
    bind('drink'+s,()=>{serve(i,!goal['drink'+s]);go('浴缸')})
    bind('taste'+s,()=>mixer(i))
  }
  for(const [i,id] of ['degreeL','degreeR','degree'].entries()){
    el(id).oninput=()=>{
      const n=+el(id).value
      text(id+'Out',n+'°C');if(i===2)temp=n;else hues[i]=n
    }
    el(id).oninput()
  }
  changeRecipe(0)
  function click(k,s){
    const side=s==='L'||s==='R'?s:''
    if(k==='DRAWSPA'){const j=Number(s[1]);drawer(goal['drawer'+j]?-1:j);return true}
    const id={COOLTEA:'drink'+side,SHELF:'shelf'+side,TOWEL:'towel'+side,CABINET:'mirror'+side,
      VANITYLED:'haloSpa',CHILLER:'chiller',LOUNGEBOX:'chiller',ROBE:'robe',LINEN:'linen',WCLID:'wcSeat',
      WCLEAF:'wcDoor',DRYER:'dry',BLOWER:'blower',AIRVENT:'vent',SHOWER:'spray'+side,GLIDE:'slideDoor',
      SPRING:'startTap',FILL:'startTap',JETRING:'jets','双人半下沉浴池 · 防滑坐台':'startTap',
      '暖衣柜 · 香杉内衬':'robe','干区 · 换衣凳与全身镜':'dry','独立卫生间':'wc'}[k]
    if(!id||!el(id))return false
    el(id).click();return true
  }
  function stop(n){
    if(n===0||n===3){
      for(const k of keys)set(k,0)
      fill=0;clean=0;mode=-1;tone=n===3?0:2
      labels.forEach((_,i)=>mark('soak'+i,false))
    }
  }
  function update(dt,t){
    timer+=dt
    el('robeQuick').hidden=!(goal.dryer&&el('drawer').hidden&&document.querySelector('select option:checked')?.textContent==='烘干区')
    mark('dry',goal.dryer)
    const before=level
    if(clean){
      elapsed+=dt
      if(clean===1&&level<=0){clean=2;elapsed=0;fill=1}
      if(clean===2&&elapsed>=1.3){clean=3;fill=-1}
      if(clean===3&&level<=0){clean=4;elapsed=0;fill=0}
      if(clean===4&&elapsed>=3){clean=0;set('vent',0);say('冲洗完成 · 已除湿')}
    }
    level=clamp(level+fill*dt*(fill<0?.233:.156))
    if(level===1||level===0&&fill<0)fill=0
    if(before<1&&level===1)say('水已放好 · '+temp+'°C')
    const movingTea=()=>sides.some(s=>v['drink'+s]!==goal['drink'+s])
    for(const k of keys.concat(['drawer0','drawer1','drawer2'])){
      let n=goal[k],r=speed[k]
      if(k==='chiller')n=+(n||movingTea())
      if(k.startsWith('drink')&&v.chiller<.96)continue
      if(k==='robe')r=.66
      if(k==='shelfL'||k==='shelfR')r=.59
      if(k==='steam')r=.352
      v[k]=move(v[k],n,r*dt)
    }
    fog=move(fog,Math.max(v.sprayL,v.sprayR,level*v.steam)*.66,dt*(v.vent?.57:.119))
    const w=.178+level*.376,hot=level>.12&&temp>=36
    effects(t,v,w,recipe,fog)
    const key=[mode,recipe,fill,level,clean,tone,fog,temp,...orders,...hues,...Object.values(v),motors.BATH.to].join(',')
    const live=system.live
    if(key===last&&!live)return false
    last=key
    const ease=k=>smooth(v[k])
    const ice=!!v.chiller
    const ripples=obj('PONDWAVE')
    ripples.position.y=.008*Math.sin(3.7*t)
    ripples.visible=!!v.rain||Math.sin(t*3)>.09
    obj('SPRING').visible=level>.002
    obj('SPRING').position.y=level*.376
    obj('SPRING').scale.x=obj('SPRING').scale.z=1+.028*level
    obj('FILL').visible=fill>0
    obj('FILL').scale.y=(.928-w)/.016
    for(const [id,yes] of [['FROTH',recipe===3],['BLOSSOM',recipe===2],['JETRING',v.jets>.01]]){
      const o=obj(id)
      o.visible=yes&&level>.02
      o.position.y=w-.008+.008*Math.sin(2.71*t)
      const u=id==='JETRING'?1+.091*Math.sin(5.97*t):smooth(level*2)
      o.scale.set(u,1,u)
      if(id==='BLOSSOM')o.rotation.y=.092*Math.sin(.58*t)
    }
    obj('CHILLER').rotation.y=1.63*ease('chiller')
    obj('GLIDE').position.x=.908*ease('slideDoor')
    obj('WCLEAF').position.x=.863*ease('wcDoor')
    // Here the static-origin lid is rotated about the hinge behind it.
    const seat=obj('WCLID'),angle=1.48*ease('wcSeat')
    seat.rotation.x=angle
    seat.position.y=.541-.541*Math.cos(angle)-3.302*Math.sin(angle)
    seat.position.z=-3.302-.541*Math.sin(angle)+3.302*Math.cos(angle)
    blower.position.copy(blowerBase);blower.position.x+=.372*ease('blower')
    for(const [i,s] of sides.entries()){
      const k=i?1:-1
      obj('ROBE',s).rotation.y=k*1.52*ease('robe')
      obj('LINEN',s).position.x=.306*ease('linen')
      for(let j=0;j<3;j++)obj('DRAWSPA',s+j).position.z=.349*ease('drawer'+j)
      const lift=.693*ease('mirror'+s)
      obj('CABINET',s).position.y=obj('VANITYLED',s).position.y=lift
      vapour[i].position.y=1.807+lift;vapour[i].material.opacity=v.defog?0:fog*.813
      for(const {mat} of get('VANITYLED',s).lights)mat.emissive.set(toneOptions[tone])
      const tray=ease('shelf'+s)
      obj('SHELF',s).position.x=-.552*k*tray
      const cup=obj('COOLTEA',s),u=v['drink'+s]
      const f=smooth((u-.32)/.58)
      cup.position.set((2.492+k*(1.399-.552*tray))*f,.47*smooth((u-.18)/.35)-.391*smooth((u-.785)/.215),
        .818*smooth(u/.31)-.165*f)
      cup.traverse(m=>{if(m.userData.juice)m.material.color.set(tones[orders[i]])})
      text('drink'+s,goal['drink'+s]?'收回':'送一杯')
      light(get('TOWEL',s),ease('towel'+s))
      const spray=obj('SPRAY',s)
      spray.visible=v['spray'+s]>.01
      spray.scale.y=1+96*ease('spray'+s)
      showerJets[i].visible=spray.visible&&!!v.jetSide
      spray.traverse(m=>{if(m.isMesh){
        m.material.opacity=.42+.079*Math.sin(t*16+i)
        m.material.color.set(hues[i]<36?0x71cdff:hues[i]>39?0xffce9b:0xc8ecef)
      }})
    }
    light(get('DRYER'),ease('dryer'));light(get('PATHSPA'),ease('nightSpa'))
    dryLight.position.set(6.087,1.57+.737*v.dryer,-5.935+1.33*v.dryer)
    dryLight.intensity=1.34*v.warmer+1.63*v.dryer+.81*v.robe
    barLight.intensity=ice?1.36:0;low.intensity=v.nightSpa*.83
    waterLight.intensity=(.94+level*2.52)*(mode===6?.01:1)
    waterLight.color.set(recipe===2?0xff9f83:hot?0x95dee7:0x66b1fe)
    lantern.intensity=mode===6?0:3.91+v.rain*3.73
    lantern.color.set(recipe===4?0xb0de97:0xff8e48)
    text('haloSpa',['镜灯关','暖光','自然光','冷光'][tone])
    text('warmState',goal.dryer?'暖风开启':goal.warmer?'浴袍保温中':goal.vent?'自动除湿':'待机')
    text('showerState',[goal.sprayL?'左 '+hues[0]+'°':'',goal.sprayR?'右 '+hues[1]+'°':''].join('  '))
    mark('shadeSpa',motors.BATH.to>.5)
    text('startTap',fill>0?'暂停':level>=1?'排水':level>0?'继续放水':'放水')
    text('spaState',(clean?['','排水','冲洗','排空','除湿'][clean]:fill>0?'注水中':fill<0?'排水中':labels[mode]||'自由调节')+' · '+Math.round(level*100)+'%')
    el('spaVolume').value=level
    return true
  }
  return {update,click,stop}
}
