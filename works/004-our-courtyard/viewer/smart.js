import {north} from './north.js'
import {entry} from './entry.js'
import {zhiqiu} from './zhiqiu.js'
import {laundry} from './laundry.js'
import {garden} from './garden.js'
import {den} from './den.js'
import {library} from './library.js'
import * as T from 'three'
import {controls,el,modes,curtains} from './console.js'
import {spa} from './spa.js'
import {suite} from './suite.js'
import {brunch} from './brunch.js'
import {cinema} from './cinema.js'
import {stars} from './star.js'

const clip=(n,max=1)=>Math.min(max,Math.max(0,n))
const fade=x=>clip(x)**2*(3-2*clip(x))
const toward=(x,y,d)=>x+Math.sign(y-x)*Math.min(d,Math.abs(x-y))
const timeLabel=m=>[Math.floor(m/60),Math.floor(m%60)].map(n=>String(n).padStart(2,'0')).join(':')
const tags=['L','R']
const colors=[0x49dbff,0xff6eac,0xffb453,0x59e5ae,0xb491ff]
const names=['冰蓝','樱粉','琥珀','薄荷','藤紫']
const span={GAME:7.04,LOUNGE:9.73,BED:4.04,BED2:3.21,READ:4.199,FOYER:1.165}
const text=(id,v)=>{if(el(id).textContent!==v)el(id).textContent=v}
const mark=(id,v)=>el(id).setAttribute('aria-pressed',String(!!v))
export function smart({scene,home,camera,ctrl,pose,views,renderer,sky,sun,rim,base,water,current,system}){
  const {show,say}=controls(),canvas=renderer.domElement
  const go=label=>{const v=views.find(x=>x.label===label);if(v&&v!==current())pose(v)}
  const game=stars(scene,camera,ctrl,pose,()=>go('沙发视角'))
  const items=home.children.map(o=>{
    const [key,seat]=o.name.split('_'),lights=[]
    o.traverse(m=>{
      if(!m.isMesh||!m.material.emissive?.getHex())return
      const mat=m.material=m.material.clone()
      lights.push({mat,c:mat.color.clone(),p:mat.emissiveIntensity})
    })
    return {o,key,seat,p:o.position.clone(),lights}
  })
  const get=(key,s)=>items.find(i=>i.key===key&&(!s||i.seat===s))
  const project=cinema(home)
  const points=scene.children.filter(o=>o.isPointLight)
  const add=(x,y,z,color,dist)=>{
    const p=new T.PointLight(color,0,dist,1.5);p.position.set(x,y,z);scene.add(p);return p
  }
  const fridge=add(-12.08,.74,3.31,0xaddfff,1.14),screen=add(-6.17,1.54,2.67,0xf487ae,5)
  const lamp=add(-10.1,2.69,2.56,0xffce90,6)
  const yard=add(0,1.76,4.32,0xffb764,8)
  const motors=Object.fromEntries(Object.keys(curtains).map(k=>[k,{x:0,to:0}]))
  const pc=tags.map((s,i)=>{
    const x=i?-7.486:-12.104
    const label=document.createElement('canvas');label.width=256;label.height=68
    const map=new T.CanvasTexture(label);map.colorSpace=T.SRGBColorSpace
    const display=new T.Mesh(new T.PlaneGeometry(.192,.052),new T.MeshBasicMaterial({map}))
    display.position.set(x-.074,1.532,-.209);scene.add(display)
    const drops=Array.from({length:5},()=>{
      const bead=new T.Mesh(new T.SphereGeometry(.012,8,6),new T.MeshBasicMaterial({color:0xffffff}))
      scene.add(bead);return bead
    })
    let memory=38
    try{memory=clip(Number(localStorage.getItem('villa004.desk.'+s)??38),38)}catch{}
    return {s,x,memory,heat:35+i*2,h:0,to:0,requested:true,on:1,delay:0,color:i,recline:0,back:0,drink:0,want:0,warm:false,
      label,display,drops,point:points[i],parts:items.filter(a=>a.seat===s&&/^(DESK|KEY|PIX|MEM|GEAR|POWER|FAN|PC|WALL)$/.test(a.key))}
  })
  let mode=0,minute=14*60,auto=false,open=false,door=0,tv=true,reading=true,t=0,shadow=-1,sceneTime=10,offAt=Infinity
  const shade=(k,to)=>{motors[k].to=to;el(k).value=to*100;text(k+'Out',Math.round(to*100)+'%')}
  const all=to=>Object.keys(motors).forEach(k=>shade(k,to))
  function clock(m){
    minute=m%1440;el('time').value=Math.floor(minute)
    text('timeOut',timeLabel(minute));text('clock',timeLabel(minute))
    system.dock=minute>=22*60||minute<6*60
  }
  function power(i,on,delay=0){
    const a=pc[i];a.requested=on;a.delay=delay
    text('pc'+a.s,on?'关机':'开机');mark('pc'+a.s,on)
  }
  function raise(i,h){
    const a=pc[i];a.to=h
    el('height'+a.s).value=h;text('height'+a.s+'Out',(80+h)+' cm')
    text('lift'+a.s,h>18?'坐姿':'站姿')
  }
  function sofa(i,u){
    pc[i].back=u;text('back'+tags[i],(i?'右座':'左座')+(u?'坐起':'躺平'))
    text('both',pc.every(a=>a.back)?'一起坐起':'一起躺平')
  }
  function ice(value){open=value;text('ice',value?'关冰箱':'开冰箱');mark('ice',value)}
  function offer(group){
    const target=+group.some(i=>!pc[i].want)
    for(const i of group){pc[i].want=target;text('cola'+tags[i],target?'收回可乐':'冰可乐')}
    text('pair',pc.every(a=>a.want)?'收回两罐':'两罐可乐')
    ice(false)
    say(target?'冰箱自动开门，送到杯垫':'可乐收回冷藏，冰箱自动关门')
  }
  function rgb(i,c){
    const a=pc[i];a.color=c;text('rgb'+a.s,names[c]+' ⇄')
    a.point.color.set(colors[c])
  }
  function television(on){tv=on;text('tv',tv?'关巨幕':'开巨幕');mark('tv',on)}
  function lampSwitch(value){reading=value;mark('light',value)}
  const kitchen=brunch({items,scene,go,tracks:views[0].breakfast,show,say,clock:m=>{auto=false;mark('auto',false);clock(m)},system,current})
  const bedroom=suite({home,scene,get,go,show,say,shade,motors,kitchen,light,add,camera,
    ambient:points[3],clock:m=>{auto=false;mark('auto',false);clock(m)}})
  const bath=spa({home,scene,get,show,say,go,shade,motors,light,add,system,bedroom,kitchen,
    clock:m=>{auto=false;mark('auto',false);clock(m)}})
  const study=library({scene,home,camera,ctrl,renderer,sky,sun,rim,system,current,go,shade,show,say,light,get,add,
    clock:m=>{auto=false;mark('auto',false);clock(m)},time:()=>minute})
  const lounge=den({get,items,show,say,go,light,add,camera,study,motors,shade,system,renderer,
    time:()=>minute,clock:m=>{auto=false;mark('auto',false);clock(m)},night:()=>bedroom.night(true)})
  const outside=garden({get,items,show,say,go,light,add,camera,study,lounge,shade,system,renderer,scene,water,current,time:()=>minute})
  const utility=laundry({get,scene,show,say,go,light,add,time:()=>minute,current,renderer,
    morning:()=>{auto=false;mark('auto',false);clock(615)}})
  const helper=zhiqiu({get,show,go,current,lounge,utility,outside,system})
  const wing=north({get,show,go,add,current,kitchen,helper,system,scene})
  const hall=entry({get,show,go,current,add,light,helper,lounge,system,scene,time:()=>minute,clock:m=>{auto=false;mark('auto',false);clock(m)}})
  function preset(n,move=true){
    if(move&&n===3)helper.rest()
    if(move&&n===3)outside.goodnight()
    if(move)lounge.mode(n)
    if(move)study.leave(n===3)
    if(move)bath.stop(n)
    if(move)bedroom.stop(n)
    if(move)kitchen.stop()
    mode=n;sceneTime=0;offAt=n===3?1.67:Infinity
    modes.forEach((v,i)=>mark('mode'+i,i===n))
    if(move){
      show(n===1?0:n===2?1:3,false)
      auto=false;mark('auto',false);clock([840,1170,1260,1410][n])
      if(n===0||n===3)all(n===3?1:0)
      else {shade('GAME',1);shade('HIGH',1)}
      if(n===1)go('双人电竞')
      if(n===2)go('双人躺椅')
      if(n===3)go('巨幕客厅')
      if(n===0)go('电动帘')
      say(['日常 · 晴天下午，窗帘打开','开黑 · 双机就绪，电竞房遮光','影院 · 关桌灯，展开双人躺椅','晚安 · 设备依次关闭，扫地机回充'][n])
    }
    ice(false);lampSwitch(n===0)
    for(let i=0;i<2;i++){
      power(i,n<2,n===3?.45+i*.48:0);sofa(i,+(n===2));rgb(i,i)
      if(n===3)raise(i,0)
    }
    if(n!==3)television(n!==1)
  }
  for(let i=0;i<4;i++)el('mode'+i).onclick=()=>preset(i)
  el('time').oninput=e=>{auto=false;mark('auto',auto);clock(+e.target.value)}
  for(const [k,m] of [['dawn',390],['night',1390],['sunset',1080],['now',-1]])el(k).onclick=()=>{
    const d=new Date();auto=false;mark('auto',false);clock(m<0?d.getHours()*60+d.getMinutes():m)
  }
  el('auto').onclick=()=>{auto=!auto;mark('auto',auto);say(auto?'12 分钟过完一天':'时间已暂停')}
  for(const k of Object.keys(motors))el(k).oninput=e=>shade(k,+e.target.value/100)
  el('openAll').onclick=()=>all(0);el('half').onclick=()=>all(.5);el('shut').onclick=()=>all(1)
  el('light').onclick=()=>lampSwitch(!reading)
  el('ice').onclick=()=>{go('冰箱');ice(!open)}
  el('pair').onclick=()=>{go('零食站');offer([0,1])}
  el('tv').onclick=()=>{offAt=Infinity;go('巨幕客厅');television(!tv)}
  el('both').onclick=()=>{go('双人躺椅');const u=+pc.some(a=>!a.back);sofa(0,u);sofa(1,u)}
  for(const [id,room] of Object.entries({desks:'双人电竞',bar:'零食站',cool:'水冷主机',sofa:'双人躺椅'}))el(id).onclick=()=>go(room)
  el('watch').onclick=()=>{
    preset(2,false);shade('GAME',1);shade('HIGH',1)
    auto=false;mark('auto',false);clock(1260);go('沙发视角');show(1,false)
    say('落日航行 · 轻点巨幕，切换到双人游戏')
  }
  el('launch').onclick=()=>{show(1,false);offAt=Infinity;television(true);game.start()}
  for(const [i,a] of pc.entries()){
    const s=a.s
    raise(i,0)
    text('cup'+s,(i?'右杯座':'左杯座')+' · 制冷')
    el('pc'+s).onclick=()=>power(i,!a.requested)
    el('rgb'+s).onclick=()=>{power(i,true);rgb(i,(a.color+1)%colors.length)}
    el('lift'+s).onclick=()=>raise(i,a.to>18?0:38)
    el('height'+s).oninput=e=>raise(i,+e.target.value)
    el('save'+s).onclick=()=>{
      a.memory=a.to
      try{localStorage.setItem('villa004.desk.'+s,a.to)}catch{}
      say((i?'右桌':'左桌')+'已记住 '+(a.to+80)+' cm')
    }
    el('recall'+s).onclick=()=>raise(i,a.memory)
    el('cola'+s).onclick=()=>offer([i])
    el('back'+s).onclick=()=>sofa(i,1-a.back)
    el('cup'+s).onclick=()=>{
      a.warm=!a.warm;text('cup'+s,(i?'右杯座':'左杯座')+(a.warm?' · 保温':' · 制冷'))
    }
  }
  el('bot').addEventListener('click',()=>{if(system.dock){auto=false;mark('auto',false);clock(540)}})
  all(0);clock(minute);preset(0,false)

  const ray=new T.Raycaster()
  let start
  canvas.addEventListener('pointerdown',e=>{start=document.body.classList.contains('clean')?null:[e.clientX,e.clientY]})
  canvas.addEventListener('click',e=>{
    if(game.active||!start||Math.hypot(e.clientX-start[0],e.clientY-start[1])>6)return
    ray.setFromCamera(new T.Vector2(e.clientX/innerWidth*2-1,1-2*e.clientY/innerHeight),camera)
    for(const hit of ray.intersectObject(home,true)){
      let o=hit.object
      while(o.parent!==home&&o.visible)o=o.parent
      if(!o.visible)continue
      const [k,s]=o.name.split('_'),i=s==='R'?1:0,a=pc[i]
      if(hall.click(k,s))break
      if(outside.click(k))break
      if(lounge.click(k,s,o,hit.point))break
      if(study.click(k,s))break
      if(bath.click(k,s))break
      if(bedroom.click(k,s,hit.point))break
      if(kitchen.click(k,s))break
      if(k==='PANEL')preset(clip(Math.round((1.632-hit.point.y)/.168),3))
      else if(k==='DRAPE'||k==='BLIND'){
        const name=k==='DRAPE'?s.slice(0,-1):s==='GAME'?'HIGH':s
        shade(name,+(motors[name].to<.5))
      }
      else if(k==='ICE')ice(!open)
      else if(k==='COLA')offer([i])
      else if(k==='COLD')offer([pc[0].want?1:0])
      else if(k==='TREAT'||k==='BAR'){show(1);go('零食站')}
      else if(['PC','POWER','PIX','FAN'].includes(k))el('pc'+s).click()
      else if(['KEY','WALL'].includes(k))el('rgb'+s).click()
      else if(['DESK','MEM','GEAR','BASE'].includes(k))el('lift'+s).click()
      else if(['ARM','BACK','FOOT'].includes(k))el('back'+s).click()
      else if(k==='CUP')el('cup'+s).click()
      else if(['PAD','CHARGE','CONSOLE','DISPLAY','SHIP'].includes(k))el('launch').click()
      else if(o.name.startsWith('巨幕'))el('tv').click()
      else if(['DISH','RACK'].includes(k))el('dish').click()
      else if(k==='LEAF')el('closet').click()
      else if(hit.object.material?.transparent)continue
      break
    }
  })
  function light(item,v){
    for(const {mat,p,c} of item.lights){
      mat.emissiveIntensity=v*p;mat.color.copy(c).multiplyScalar(.02+.98*clip(v))
    }
  }
  function station(a,i,dt,motion){
    const {s,x}=a
    a.h=toward(a.h,a.to/100,dt*.235)
    a.recline=toward(a.recline,a.back,dt*.481)
    const u=fade(a.recline)
    get('BACK',s).o.rotation.z=.985*u
    const foot=get('FOOT',s)
    foot.o.rotation.z=.133*u;foot.o.position.copy(foot.p).add(new T.Vector3(.09*u,.112*u,0))
    for(const l of get('CUP',s).lights)l.mat.emissive.set(a.warm?0xff5a17:0x59ddff)
    a.delay-=dt
    if(a.delay<=0)a.on=toward(a.on,+a.requested,dt*(a.requested?1.06:2.1))
    a.heat=toward(a.heat,23+(13+i*2+1.51*Math.sin(t*.73+i))*a.on,motion*3.7)
    const temp=Math.round(a.heat)
    text('status'+s,!a.on?'已关机':a.on<1?(a.requested?'启动中':'正在关机'):'水冷  '+temp+' °C')
    for(const item of a.parts){
      const {key,o,p}=item
      if(key!=='WALL')o.position.y=p.y+a.h
      if(key==='FAN')o.rotation.z-=motion*5.54*a.on
      if(key==='PIX')o.visible=a.on>.81
      for(const {c,mat,p:glow} of item.lights){
        const v=key==='WALL'?(mode===1?1:.45)*a.on:key==='DESK'&&mat.name==='Lfff1bd'?+reading:a.on
        if(mat.name==='L40dbfd'||mat.name==='Lff609e')mat.emissive.set(colors[a.color])
        mat.color.copy(c).multiplyScalar(.021+.979*v)
        mat.emissiveIntensity=glow*v*(key==='WALL'?1:.74)
      }
    }
    a.point.intensity=(mode===1?7.3:3.87)*a.on
    a.display.visible=a.on>.47;a.display.position.y=1.532+a.h
    if(a.last!==temp||a.tint!==a.color){
      const ctx=a.label.getContext('2d')
      ctx.fillStyle='#071426';ctx.fillRect(0,0,256,68);ctx.font='bold 49px monospace'
      ctx.fillStyle='#'+a.point.color.getHexString()
      ctx.fillText('CPU '+temp+'°',20,53)
      a.display.material.map.needsUpdate=true;a.last=temp;a.tint=a.color
    }
    for(const [j,b] of a.drops.entries()){
      b.visible=a.on>.16
      b.position.set(x+.125,1.099+a.h+.282*((t*.69+j/5)%1),-.354)
    }
    if(door>.95||a.drink>.24)a.drink=toward(a.drink,a.want,dt/2.81)
    const can=get('COLA',s),sign=i?1:-1,d=a.drink,f=fade((d-.203)/.612)
    can.o.position.copy(can.p)
    can.o.position.x+=.984*fade(d/.204)+(1.602+sign*2.182)*f
    can.o.position.z-=(3.376-.056*sign)*f
    can.o.position.y+=1.145*fade((d-.201)/.281)+(a.h-1.091)*fade((d-.762)/.238)
  }
  function skyLight(){
    const hour=minute/60,angle=(hour-6)*Math.PI/12
    const daylight=fade((Math.sin(angle)+.19)*2.48)
    const evening=clip(1-Math.abs(Math.sin(angle))*3)
    const blue=1-daylight
    sun.position.set(34*Math.cos(angle),Math.max(2,27*Math.sin(angle)),25)
    sun.intensity=3.17*daylight
    sun.color.set(0xffe0aa).lerp(new T.Color(0xff7f42),evening)
    sky.color.set(0xfffcf1).lerp(new T.Color(0x8797d5),blue)
    sky.intensity=1.83-1.13*blue;rim.intensity=.51-.33*blue
    base.material.color.set(0x92c3cb).lerp(new T.Color(0x101635),blue)
    const gradient=(a,b,c)=>'#'+new T.Color(a).lerp(new T.Color(b),blue).lerp(new T.Color(c),evening*.86).getHexString()
    document.body.style.background='linear-gradient('+gradient(0xa3d4ed,0x0c1437,0x86558b)+','+gradient(0xffedc7,0x343a6a,0xffb058)+' 55%,#597075)'
    points[2].intensity=5.8+blue*6;bedroom.ambient(4.7+blue*5)
    yard.intensity=blue*11;water.uniforms.day.value=daylight
    for(const item of items)if(item.key.startsWith('绿篱与地灯'))light(item,.06+blue*1.6)
    if(Math.abs(shadow-minute)>5){renderer.shadowMap.needsUpdate=true;shadow=minute}
  }
  let lastMinute=-1,motorPose='',lastFrame=""
  return dt=>{
    if(game.active){game.tick(dt);return false}

    const motion=system.live?dt:0
    t+=motion;sceneTime+=dt
    if(sceneTime>=offAt){television(false);offAt=Infinity}
    if(auto)clock(minute+dt*2)
    const reset=minute!==lastMinute
    if(reset){skyLight();lastMinute=minute}
    const arriving=hall.update(dt)
    const helping=helper.update(dt)
    const eveningMove=lounge.update(dt,t)
    const housework=utility.update(dt)
    const gardenMove=outside.update(dt,t)
    const readingMove=study.update(dt,t,reset)
    const spaMoving=bath.update(dt,t)
    const settling=bedroom.update(dt,t)
    const cooking=kitchen.update(dt)
    const northMoving=wing.update(dt)
    const running=pc.some(a=>a.drink!==a.want)
    door=toward(door,+(open||running),dt*.806)
    get('ICE').o.rotation.y=-1.62*fade(door)
    light(get('ICELED'),.018+door);fridge.intensity=.05+door*1.84
    for(const [k,v] of Object.entries(motors)){
      v.x=toward(v.x,v.to,dt*.465)
      if(span[k])for(const tag of ['A','B']){
        get('DRAPE',k+tag).o.scale[k==='READ'||k==='BED2'?'z':'x']=1+(span[k]/.78-1)*fade(v.x)
      }
      else get('BLIND',k==='HIGH'?'GAME':k).o.scale.y=1+((k==='HIGH'?.84:2.9)/.131-1)*fade(v.x)
    }
    for(const [i,a] of pc.entries())station(a,i,dt,motion)
    const lit=tv||game.active
    project(tv&&mode===2,t)
    get('DISPLAY').o.visible=get('SHIP','A').o.visible=get('SHIP','B').o.visible=lit&&!game.active&&mode!==2
    screen.intensity=lit?(mode===2?8:3):0
    lamp.intensity=reading?7.6:mode===1?1.6:.15
    for(const item of items)if(item.key==='CONSOLE'||item.key==='CHARGE')light(item,lit?1:.02)
    light(get('PATH'),mode===3?2.2:mode===0?.12:.68)
    for(const item of items)if(item.key.startsWith('巨幕'))light(item,lit?1:.01)
    const still=[...Object.values(motors).map(a=>a.x),door,...pc.flatMap(a=>[a.h,a.recline])].join('|')
    if(still!==motorPose&&!running&&door===+open&&pc.every(a=>a.h===a.to/100&&a.back===a.recline)&&Object.values(motors).every(a=>a.x===a.to)){
      motorPose=still;renderer.shadowMap.needsUpdate=true
    }
    if(northMoving||arriving||helping||housework||gardenMove||eveningMove||readingMove||spaMoving||cooking||settling||system.live||auto){lastFrame='';return true}
    // Keep a paused room idle once all of the user-triggered motors have stopped.
    const signature=[mode,minute,door,tv,reading,...pc.flatMap(a=>[a.on,a.h,a.color,a.recline,a.drink,a.warm]),...Object.values(motors).map(a=>a.x)].join('|')
    if(signature===lastFrame)return false
    lastFrame=signature
    return true
  }
}

