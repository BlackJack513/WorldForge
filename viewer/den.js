import * as T from 'three'
import assets from '../works/004-our-courtyard/source/assets/records.js'
import {el} from './console.js'
import {climates} from './weather.js'

const modes=['回家了','晚饭以后','一起看电影','靠在一起','你睡吧','雨夜围炉','半夜喝水','一起晚安']
const cap=x=>Math.min(1,Math.max(0,x)),smooth=x=>cap(x)**2*(3-2*cap(x))
const toward=(x,y,d)=>x+Math.sign(y-x)*Math.min(Math.abs(x-y),d)
const read=(k,f)=>{try{return JSON.parse(localStorage.getItem('den8.'+k))??f}catch{return f}}
const save=(k,v)=>{try{localStorage.setItem('den8.'+k,JSON.stringify(v));return true}catch{return false}}
const stamp=t=>Math.floor(t/60)+':'+String(Math.floor(t)%60).padStart(2,'0')
const seat=()=>({back:0,leg:0,head:0,waist:35,heat:false,hum:false,read:0,desk:false,drawer:false})
const clone=x=>JSON.parse(JSON.stringify(x))
export function den({get,items,show,say,go,light,add,camera,study,motors,shade,system,renderer,time,clock,night}){
  const s={seats:[seat(),seat()],tv:false,play:false,solo:false,phones:false,join:false,fire:66,warmer:false,crackle:38,
    pool:27,volume:47,laces:[0,0],dim:55,angle:0,height:100,art:false,quiet:false,aim:0,guide:0,music:false,muted:false}

  const item=(k,q)=>get('DEN'+k,q)
  const tags=['L','R'],w=study.environment
  let clean=0,pending=false,previousQuiet=false,side=0,preset=-1,pos=0,privatePos=read('solo',0),mark=read('shared',null),snapshot=null,active=false
  let gardenRun=false,service=null, yielding=false
  const drinks=[]
  for(const q of tags)item('cup',q).o.traverse(m=>{
    if(m.material?.name==='98b7a7'){
      m.material=m.material.clone()
      drinks.push([m.material,m.material.color.clone()])
    }
  })
  function dispatch(job){
    if(robot||service||s.aim)return false
    service=job;gardenRun=job.zone===1
    wantsCups=true;s.aim=1
    if(clean||pending)yielding=true
    for(const [m,c] of drinks)job.kind==='茶'?m.color.set(0xb66521):m.color.copy(c)
    return true
  }
  function release(){
    service=null
    for(const [m,c] of drinks)m.color.copy(c)
  }
  function recall(){s.aim=0;wantsCups=false}
  const travel=()=>({robot,cups,aim:s.aim,clean,pending,yielding,parking:system.parking})

  let door=0,lift=0,table=0,bridge=0,robot=0,cups=0,wantsCups=false,lastTick=-1,nightLeft=0
  const A=tags.map(()=>({back:0,leg:0,desk:0,drawer:0,lace:0}))
  const reading=[add(1.54,1.23,-1.22,0xffcc88,1.13),add(1.54,1.23,.76,0xffcc88,1.13)]
  const hearth=add(4.055,.47,.16,0xff7b29,2.81),over=add(2.3,2.67,-.23,0xffc48d,4.3),tv=add(4.014,1.53,.14,0xffac99,3.57)
  const paths=[[1.49,1.68],[2.82,1.65],[4.29,2.97],[3.01,6.097]].map(([x,y])=>add(x,.19,-y,0xff9a43,1.74))
  // Use the existing album's lighthouse image without modifying a spread.
  const art=new T.TextureLoader().load('data:image/jpeg;base64,'+assets.folio)
  art.colorSpace=T.SRGBColorSpace;art.repeat.set(421/2048,240/2560);art.offset.set(1070/2048,1-414/2560)
  const painting=new T.Mesh(new T.PlaneGeometry(2.248,1.267),new T.MeshBasicMaterial({map:art}))
  painting.rotation.y=-Math.PI/2;painting.position.set(4.676,1.563,.16)
  item('screen').o.add(painting)
  const player=new Audio(),tune=new Audio()
  for(const a of [player,tune]){a.preload='none';a.loop=true;a.volume=0}
  function audio(a,id){
    if(!a.src)a.src='data:audio/mpeg;base64,'+assets[id]
    if(a.paused)a.play().catch(()=>say('轻点播放以启用客厅声音'))
  }
  function enable(){
    active=true;s.muted=false;study.decks.enable()
    if(s.play&&s.tv&&!s.art){
      audio(player,'Track4')
      if(player.readyState)player.currentTime=pos%54
      else player.onloadedmetadata=()=>player.currentTime=pos%54
    }else player.pause()
    if(s.music&&!s.tv)audio(tune,'Track3');else tune.pause()
  }
  const $=k=>el('den'+k)
  const btn=(k,v)=>'<button id="den'+k+'">'+v+'</button>'
  const row=(...v)=>'<div class="row">'+v.join('')+'</div>'
  const grid=(k,v)=>row(...v.slice(0,4).map((n,i)=>btn(k+i,n)))+row(...v.slice(4).map((n,i)=>btn(k+(i+4),n)))
  const range=(k,v)=>'<label class="window">'+v+'<input id="den'+k+'" type="range" min="0" max="100"><output id="den'+k+'Val"></output></label>'
  const seatRanges={back:'靠背',leg:'腿托',head:'头枕',waist:'腰托',read:'阅读灯'}
  const controls={fire:'火焰',crackle:'木柴声',volume:'电视与音乐',pool:'泳池声',dim:'起居灯',height:'电视下降',angle:'俯角'}
  const sliders=x=>Object.entries(x).map(([k,v])=>range(k,v)).join('')
  el('page8').innerHTML='<h3>明晚，接着看<span id="denNow"></span></h3>'+grid('Mode',modes)+
    row(btn('Mark','双叶 · 留到明晚'),btn('Resume','一起续看'),btn('Solo','我再看会儿'))+
    '<p id="denStamp"></p>'+row(btn('Watch','看屏幕'),btn('Key','看双叶'),btn('Home','全景'),btn('Undo','恢复上次'))+
    '<h3>两杯温水<span id="denTravel"></span></h3>'+row(btn('Send','茶车送水'),btn('Collect','收杯回柜'),btn('Dock','饮水柜'),btn('Round','扫地机回充'))+
    row(btn('Aisle','看茶车'),btn('Clean','饭后清扫'),btn('Bot','扫地机扫拖'),btn('Path','引路灯'))+
    '<p id="denSweep">收好杯子和腿托后，扫地机从充电座出发，清扫沙发前沿。</p>'+
    '<h3>舒适设置<span>面向电视 · 左侧靠厨房</span></h3>'+row(btn('L','左座'),btn('R','右座'),btn('Sofa','看沙发'),btn('Join','合成躺榻'))+
    sliders(seatRanges)+row(btn('heat','加热'),btn('hum','按摩'),btn('desk','旋出边桌'),btn('drawer','薄毯抽屉'))+
    row(btn('Store','记住这边'),btn('Recall','恢复这边'))+
    '<h3>电影与炉火</h3>'+row(btn('TV','收起电视'),btn('Play','暂停'),btn('Art','灯塔画廊'),btn('Phones','耳机模拟'))+
    row(btn('Flame','看壁炉'),btn('Warm','供暖'),btn('Music','放音乐'),btn('Mute','客厅静音'))+sliders(controls)+
    '<h3>南窗与泳池<span id="denWeather"></span></h3>'+row(btn('Pool','望向泳池'),btn('Dusk','傍晚'),btn('Late','深夜'),btn('Day','午后'))+
    range('Drape','遮光帘')+range('Left','西侧纱帘')+range('Right','东侧纱帘')+grid('Sky',climates)+
    '<p>时间和天气全屋共享。看电影只联动客厅。双叶保存共同进度和两座姿态，独看另记。再次点双叶可回看前三秒。收杯和取杯用切换位置表示交接。</p>'
  const on=(k,fn)=>$(k).onclick=()=>{fn();sync()}
  const pressed=(k,v)=>$(k).setAttribute('aria-pressed',String(!!v))
  function set(k,v){$(k).value=v;$(k+'Val').textContent=v+'%'}
  const text=(k,v)=>{if($(k).textContent!==v)$(k).textContent=v}
  const focus=name=>{show(8,false);go(name)}
  function sync(){
    for(const k in seatRanges)set(k,s.seats[side][k])
    for(const k in controls)set(k,s[k])
    for(const k of ['heat','hum','desk','drawer'])pressed(k,s.seats[side][k])
    pressed('L',!side);pressed('R',side);pressed('Join',s.join)
    pressed('TV',s.tv);pressed('Art',s.art);pressed('Phones',s.phones);pressed('Warm',s.warmer);pressed('Music',s.music)
    pressed('Mute',s.muted);pressed('Solo',s.solo);pressed('Round',s.quiet);pressed('Path',nightLeft>0)
    text('TV',s.tv?'收起电视':'打开电视');text('Play',s.play?'暂停':'播放')
    text('Stamp',(mark?'共同书签　'+stamp(mark.at):'看电影时点双叶，留住今晚的进度。')+(privatePos?'　独看　'+stamp(privatePos):''))
    $('Resume').disabled=!mark;$('Undo').disabled=!snapshot
    set('Left',s.laces[0]);set('Right',s.laces[1]);set('Drape',Math.round(motors.LOUNGE.to*100))
    text('Weather',climates[study.climate()])
    modes.forEach((_,i)=>pressed('Mode'+i,preset===i))
    climates.forEach((_,i)=>pressed('Sky'+i,study.climate()===i))
  }
  function capture(){return {s:clone(s),weather:study.climate(),drape:motors.LOUNGE.to,pos,preset}}
  function restore(){
    if(pending||clean){say("请等扫地机归位");return}
    if(!snapshot)return
    const aim=s.aim,old=snapshot;snapshot=null;Object.assign(s,old.s);s.aim=aim;wantsCups=!!aim
    pos=old.pos;preset=old.preset;nightLeft=0
    if(old.changedWeather)study.setClimate(old.weather)
    shade('LOUNGE',old.drape);enable();focus('客厅')
  }
  function remember(){
    if(s.solo){privatePos=pos;return save('solo',pos)}
    mark={at:pos,seats:clone(s.seats),join:s.join}
    return save('shared',mark)
  }
  function close(){
    s.tv=s.play=s.art=s.music=s.solo=false
    player.pause();tune.pause()
  }
  function leaf(){
    if(!s.tv||s.art){if(mark)resume();else apply(2);return}
    const solo=s.solo,stored=remember()
    close();s.phones=false;s.fire=41;s.dim=13;s.quiet=true;s.laces=[0,0];shade('LOUNGE',0)
    s.seats[1-side].read=0;s.seats[1-side].hum=false;s.seats[side].read=33
    preset=-1;focus('客厅')
    say(!stored?'浏览器未允许保存，已在本次看房记下':solo?'独看已保存 · 共同书签不变':'明晚，接着看 · '+stamp(mark.at))
  }
  function cinema(solo=false){
    const day=time()>360&&time()<1050
    s.solo=solo;s.tv=s.play=true;s.art=s.music=false;s.phones=solo
    s.fire=25;s.dim=12;s.quiet=true;s.laces=day?[19,73]:[0,20]
    shade('LOUNGE',day?.34:.11)
    if(!solo)for(const a of s.seats)Object.assign(a,{back:59,leg:100,read:0,drawer:false})
    enable();focus('客厅观影')
  }
  function resume(){
    if(!mark)return
    snapshot=capture();pos=Math.max(0,mark.at-3);cinema()
    s.seats=clone(mark.seats);s.join=mark.join;preset=2
    say('从共同书签前 3 秒继续')
  }
  function together(){
    s.join=!s.join
    if(s.join)for(const a of s.seats)Object.assign(a,{leg:100,drawer:false,back:71})
  }
  function guide(){
    nightLeft=15;night();s.quiet=true
    focus('床边到厨房');say('床边到饮水柜 · 15 秒后熄灯')
  }
  function shutdown(){
    if(s.tv&&!s.art)remember()
    close();s.fire=s.dim=0;s.quiet=true;s.join=s.warmer=false;s.seats=[seat(),seat()]
    wantsCups=false;s.aim=0;nightLeft=0;s.pool=0;s.phones=false;shade('LOUNGE',1)
  }
  function apply(n){
    snapshot=capture();preset=n;active=true
    if(n===2){if(mark&&!s.tv)resume();else{if(s.solo)pos=mark?.at||0;cinema()}sync();return}
    if(n===6){guide();sync();return}
    if(n===7){
      el('mode3').click();el('rest4').click();sync();return
    }
    if(n===0||n===1){
      if(s.tv&&!s.art)remember()
      close();s.dim=n?49:81;s.fire=n?59:32;s.laces=[0,0];s.music=true;s.phones=false;s.quiet=false;s.pool=27
      shade('LOUNGE',0);s.join=false;s.seats=[seat(),seat()]
      if(n)for(const a of s.seats)a.back=23
      focus('客厅')
    }
    if(n===3){s.join=false;together();s.dim=26;s.quiet=true;focus('双人沙发')}
    if(n===4){
      if(s.tv&&!s.solo&&!s.art){remember();s.solo=true;privatePos=pos}
      s.phones=true;s.quiet=true;s.music=false;s.dim=11;s.fire=24;s.join=false
      Object.assign(s.seats[side],{read:75,back:26})
      Object.assign(s.seats[1-side],{read:0,back:96,leg:100,hum:false,drawer:false})
      focus('双人沙发')
    }
    if(n===5){
      if(s.tv&&!s.art)remember()
      close();study.setClimate(2);snapshot.changedWeather=true
      s.fire=83;s.crackle=67;s.dim=22;s.quiet=true;s.laces=[0,0];shade('LOUNGE',0)
      focus('客厅')
    }
    enable();sync();say(modes[n]+(n===4?' · '+(side?'右':'左')+'座阅读':''))
  }
  function tidy(){
    if(system.entryJob)return say('请先等扫地机回充，或在玄关取消清扫')
    if(service)return say('茶车回柜后再清扫')
    if(pending||clean>0){say('扫地机正在完成这一趟清扫');return}
    previousQuiet=s.quiet;pending=true;s.quiet=true;s.aim=0;wantsCups=false;s.join=false
    for(const a of s.seats){a.leg=0;a.drawer=false}
    if(!system.assignedSweep){focus('双人沙发');say('收好杯子与腿托 · 扫地机准备清扫')}
  }
  on('Clean',tidy)
  function delivery(out,patio=false){
    if(service){if(!out)recall();return}
    if(out&&system.blockDelivery?.(patio?1:0))return say('此处已设为不打扰')
    if(out&&pending){say('请等扫地机出发，再预约送水');return}
    if(out&&robot>0&&patio!==gardenRun){say('先收杯回柜，再换目的地');return}
    if(out)gardenRun=patio
    wantsCups=out;s.aim=out?1:0
    if(out)for(const a of s.seats)a.desk=false
    if(patio){say(out?'茶车将停在南门内侧':'茶车正在回柜');return}
    focus('茶车送水');say(out?'茶车带两杯温水过来':'收好杯子，回饮水柜')
  }
  el('den').onclick=()=>{go('客厅');sync();show(8)}
  el('tab8').addEventListener('click',sync)
  modes.forEach((_,i)=>on('Mode'+i,()=>apply(i)))
  climates.forEach((_,i)=>on('Sky'+i,()=>{
    study.setClimate(i);if(i===7){s.warmer=true;s.fire=81}
    enable();say('全屋 · '+climates[i])
  }))
  tags.forEach((tag,i)=>on(tag,()=>side=i))
  for(const k of ['heat','hum','desk','drawer'])on(k,()=>{
    const a=s.seats[side]
    if(k==='drawer'){a.leg=0;s.join=false}
    if(k==='desk'&&(cups||wantsCups)){say('先让茶车收好杯子');return}
    a[k]=!a[k]
  })
  for(const k of [...Object.keys(seatRanges),...Object.keys(controls),'Drape','Left','Right']){
    $(k).oninput=()=>{
      const v=+$(k).value;set(k,v)
      if(k==='Drape')shade('LOUNGE',v/100)
      else if(k==='Left'||k==='Right')s.laces[+(k==='Right')]=v
      else if(k in seatRanges){
        s.seats[side][k]=v
        if(k==='leg'){s.join=false;s.seats[side].drawer=false}
      }else{s[k]=v;if(['crackle','pool','volume'].includes(k)&&!active)enable()}
      sync()
    }
  }
  for(const [k,name] of Object.entries({Home:'客厅',Sofa:'双人沙发',Watch:'客厅观影',Key:'双叶书签',Flame:'客厅炉火',Pool:'窗边泳池',Dock:'饮水柜',Aisle:'茶车送水'}))on(k,()=>focus(name))
  on('Mark',leaf);on('Resume',resume);on('Join',together);on('Undo',restore)
  on('Solo',()=>{if(s.tv&&!s.solo&&!s.art)remember();pos=privatePos||mark?.at||pos;cinema(true);say('独看 · 保留共同进度')})
  on('TV',()=>{if(s.tv){if(!s.art)remember();close()}else cinema()})
  on('Play',()=>{if(!s.tv||s.art)cinema();else{s.play=!s.play;enable()}})
  on('Art',()=>{if(s.art){close();return}if(s.tv)remember();close();s.art=s.tv=true;focus('客厅观影')})
  on('Music',()=>{if(s.tv&&!s.art)remember();const v=!s.music;close();s.music=v;enable()})
  on('Mute',()=>{s.muted=!s.muted;if(!s.muted)enable()})
  on('Phones',()=>s.phones=!s.phones);on('Warm',()=>s.warmer=!s.warmer)
  on('Store',()=>say(save('seat'+side,s.seats[side])?'已记住这边的姿态':'存储不可用'))
  on('Recall',()=>{s.seats[side]=read('seat'+side,seat());s.join=false})
  on('Send',()=>delivery(true));on('Collect',()=>delivery(false))
  on('Round',()=>{s.quiet=!s.quiet;say(s.quiet?'扫地机回充 · 留出过道':s.aim?'送水结束再扫地':'扫地机恢复日常')});on('Path',()=>{if(nightLeft)nightLeft=0;else guide()})
  on('Bot',()=>{s.quiet=false;el('bot').click();show(8,false)})
  el('bot').addEventListener('click',()=>s.quiet=false)
  for(const [k,v] of Object.entries({Day:840,Dusk:1080,Late:15}))on(k,()=>clock(v))
  addEventListener('pagehide',()=>{if(s.solo&&s.play)save('solo',pos)})
  // Only the upper cushion of the backrest telescopes, locally in the hinge frame.
  for(const [i,tag] of tags.entries()){
    const a=A[i];a.rests=[];a.head=0
    item('back',tag).o.traverse(m=>{
      if(!m.isMesh||m.material.name!=='Ff2dfbd')return
      const attr=m.geometry.attributes.position,base=[],indices=[]
      for(let j=0;j<attr.count;j++)base.push(attr.getY(j))
      const groups=new Map()
      const root=j=>groups.has(j)?root(groups.get(j)):j
      const join=(j,k)=>{const r=root(j),s=root(k);if(r!==s)groups.set(Math.max(r,s),Math.min(r,s))}
      const ix=m.geometry.index.array
      for(let j=0;j<ix.length;j+=3){join(ix[j],ix[j+1]);join(ix[j+1],ix[j+2])}
      const highest=new Set()
      for(let j=0;j<base.length;j++)if(base[j]>.65)highest.add(root(j))
      for(let j=0;j<base.length;j++)if(highest.has(root(j)))indices.push(j)
      a.rests.push({attr,base,indices})
    })
    Object.defineProperty(a,'rests',{enumerable:false})
  }
  function click(k,q,o,p){
    if(o.name.startsWith('玄关_·')||o.name.includes('全屋中控')){show(8);return true}
    if(o.name.startsWith('起居')&&p.y>.737&&p.y<.8&&Math.hypot(p.x-1.31,Math.abs(p.z+.24)-1.272)<.084){
      s.volume=(s.volume+10)%101;sync();say('客厅音量 '+s.volume+'%');return true
    }
    if(p.y>.75&&p.y<.81&&Math.hypot(p.x-1.824,Math.abs(p.z+.24)-1.272)<.088){leaf();sync();return true}
    if(k==='DENscreen'||k==='DENsail')$('Play').click()
    else if(k==='DENshutter')$('TV').click()
    else if(k==='DENrunner'||k==='DENcup')delivery(!s.aim)
    else if(k==='DENflame'){s.fire=s.fire?0:68;enable()}
    else if(k==='DENmiddle'||k==='DENbridge')together()
    else if(k==='DENback'||k==='DENleg'){side=+(q==='R');const a=s.seats[side];a.drawer=false;a.leg=a.leg?0:100;a.back=a.leg*.63;s.join=false}
    else if(k==='DENtray'){side=+(q==='R');$('desk').click()}
    else if(k==='DENlight'){side=+(q==='R');s.seats[side].read=s.seats[side].read?0:75}
    else return false
    sync();return true
  }
  sync()
  const node=(key,tag)=>item(key,tag).o
  const at=(key,tag,x=0,y=0,z=0)=>{
    const {o,p}=item(key,tag);o.position.set(p.x+x,p.y+z,p.z-y);return o
  }
  let cache='',dirty=1,previousRobot=0
  function update(dt,t){

    door=toward(door,+s.tv,dt*.62)
    lift=toward(lift,door===1?s.height/100:0,dt*.81)
    const filmOn=s.play&&s.tv&&door>.9&&!s.art
    if(filmOn){
      pos+=dt
      if(s.solo){privatePos=pos;if(Math.floor(pos)!==lastTick)save('solo',pos)}
    }
    lastTick=Math.floor(pos)
    const drop=-.18*smooth(lift)
    const screen=at('screen',null,0,0,drop)
    const boat=at('sail',null,0,.42*Math.sin(pos*.224),drop)
    // The model uses world-space pivots. Tilt around the middle of the panel.
    const angle=-.00081*s.angle*smooth(lift),cx=4.7,cy=1.565
    for(const o of [screen,boat]){
      o.rotation.z=angle
      o.position.x+=cx*(1-Math.cos(angle))+cy*Math.sin(angle)
      o.position.y+=cy*(1-Math.cos(angle))-cx*Math.sin(angle)
    }
    painting.visible=s.art;boat.visible=!s.art
    tv.intensity=s.art?.28:1.61*smooth(door)
    const occupied=pending||clean>0||s.join||s.seats.some((a,i)=>a.leg||a.drawer||A[i].leg||A[i].drawer)
    table=toward(table,+occupied,dt*.81)
    at('major',null,.672*smooth(table),.17*smooth(table))
    at('minor',null,.362*smooth(table),-.098*smooth(table))
    bridge=toward(bridge,+(s.join&&!clean&&!pending&&table===1),dt*.83)
    at('middle',null,0,0,-.232*smooth(bridge))
    const foot=(k,tag,v,h)=>at(k,tag,.833*smooth(v*1.37),0,h*smooth((v-.73)/.27))
    for(const [i,q] of tags.entries()){
      const a=A[i],b=s.seats[i],sign=i?-1:1,arm=.24+sign*1.272
      a.drawer=toward(a.drawer,+(!clean&&!pending&&b.drawer&&a.leg===0&&table===1),dt*.81)
      a.leg=toward(a.leg,!clean&&!pending&&table===1&&!a.drawer?b.leg/100:0,dt*.58)
      a.back=toward(a.back,b.back/100,dt*.54)
      a.desk=toward(a.desk,+b.desk,dt*.77)
      a.lace=toward(a.lace,s.laces[i]/100,dt*.63)
      node('shutter',q).scale.z=1-.942*smooth(door)
      node('lace',q).scale.x=1+12.5*smooth(a.lace)
      const back=at('back',q)
      if(b.head!==a.head){
        for(const {attr,base,indices} of a.rests){
          for(const idx of indices)attr.setY(idx,base[idx]+b.head*.0011)
          attr.needsUpdate=true
        }
        a.head=b.head
      }
      back.rotation.z=.72*smooth(a.back)
      at('lumbar',q,b.waist*.0011-.04+(b.hum?.006*Math.sin(t*23):0),0,0)
      foot('leg',q,smooth(a.leg),.148)
      at('box',q,.852*smooth(a.drawer))
      const r=sign*1.571*smooth(a.desk)
      at('tray',q,1.572*(1-Math.cos(r))+arm*Math.sin(r),arm*(1-Math.cos(r))-1.572*Math.sin(r)).rotation.y=r
      at('key',q,0,0,mark?.036:0)
      light(item('key',q),mark?.87+.127*Math.sin(t*2):0)
      light(item('heat',q),b.heat?1:0)
      light(item('light',q),b.read/100)
      reading[i].intensity=b.read*.027
    }
    foot('bridge',null,Math.min(bridge,smooth(A[0].leg),smooth(A[1].leg)),.16)
    const fire=s.fire/100
    for(let i=0;i<3;i++){
      const part=item('flame',String(i))
      part.o.visible=fire>.005
      part.o.scale.y=(.29+.71*fire)*(1+.114*Math.sin(7.73*t+2*i)+.069*Math.sin(15*t+i))
      light(part,fire)
    }
    hearth.intensity=fire*(3.43+.43*Math.sin(t*6))+(s.warmer?.53:0)
    over.intensity=s.dim*.092
    if(nightLeft>0){
      nightLeft=Math.max(0,nightLeft-dt)
      if(!nightLeft){if(preset===6&&snapshot)s.quiet=snapshot.s.quiet;sync()}
    }
    for(let i=0;i<4;i++){
      const lit=nightLeft?Math.min(smooth((15-nightLeft-.51*i)*2),smooth(nightLeft*.58)):0
      at('path',String(i),0,0,lit*.04)
      paths[i].intensity=lit*.83
    }
    // Reserve the crossing until both tray and chassis have cleared it.
    if(yielding&&!robot&&!s.aim){yielding=false}
    if(!system.stopSweep&&!system.holdSweep&&!yielding&&pending&&!robot&&system.parking===1&&table===1&&A.every(a=>!a.drawer&&!a.leg)){
      pending=false;clean=.001
    }
    if(clean){
      // Backtrack over the swept strip and wait at the dock until the tray returns.
      if(yielding||system.stopSweep) {
        clean=Math.max(0,clean-1.6*dt)
        if(!clean){system.sweep=null;pending=!system.stopSweep}
      }else if(!system.holdSweep)clean+=dt
      if(clean>=19){
        clean=0;system.sweep=null
        if(preset!==7&&!s.tv&&!nightLeft)s.quiet=previousQuiet
        if(!system.assignedSweep)say('沙发前沿已扫完 · 扫地机归位')
      }else if(clean){
        const f=(a,b)=>smooth((clean-a)/(b-a))
        system.sweep=[
          4.062-1.652*f(0,3)+.31*f(8,10)+1.342*f(16,19),
          3.67-4.47*f(3,8)+4.47*f(10,16),
          1.571-1.571*f(0,3)+3.142*f(8,10)-1.571*f(16,19),clean]
      }
    }
    text('Sweep',pending?'扫地机等待过道清空':clean?'沙发前沿 · '+Math.floor(clean/19*100)+'%':'收好杯子和腿托后，扫地机从充电座出发，清扫沙发前沿。')
    if(system.stopSweep&&!clean){
      pending=false
      if(preset!==7&&!s.tv&&!nightLeft)s.quiet=previousQuiet
    }
    pressed('Clean',pending||clean)
    system.quiet=!!system.entryJob||s.quiet||s.aim>0||robot>0||pending||!!clean
    if(!wantsCups)cups=0
    const wait=!!s.aim&&(system.entryMoving||!!clean||pending&&!yielding||!(system.parking>=.94))&&robot<.61 || !!(service?.paused&&s.aim)
    const branch=service?.zone>=2
    if(!wait)robot=toward(robot,s.aim,dt/(branch?10:6.58))
    if(!robot&&!s.aim)gardenRun=false
    const x=branch?((service.zone===2?5.75:5.97)-2.98)*smooth((robot-.46)/.34):gardenRun?-2.685*smooth((robot-.42)/.32):-1.171*smooth((robot-.724)/.276)
    const y=branch?-4.16*smooth(robot/.46)+(service.zone===2?-1.57:.93)*smooth((robot-.80)/.20):gardenRun?-4.16*smooth(robot/.42)-3.27*smooth((robot-.74)/.26):-4.464*smooth(robot/.724)
    at('runner',null,x,y)
    if(robot===1&&wantsCups&&(service||A.every(a=>a.desk===0)))cups=1
    for(const [i,q] of tags.entries()){
      const sign=i?-1:1
      if(cups&&!gardenRun&&!service)at('cup',q,1.361-2.98-sign*.113,.24+sign*1.272-6.51,.247)
      else at('cup',q,x,y)
    }
    if(!service&&previousRobot!==robot&&robot===1&&s.aim){if(el('drawer').hidden&&document.querySelector('footer select').selectedOptions[0]?.textContent==='茶车送水')focus('双人沙发');say(gardenRun?'茶车在门内等你取杯':'两杯温水，已经放在手边')}
    if(!service&&previousRobot!==robot&&robot===0)say('杯子收好，茶车已归位')
    previousRobot=robot
    const status=service?(cups?'托盘待取':!s.aim?'收杯中':wait?'等候中':'送'+service.kind+'中'):cups?(gardenRun?'南门待取':'已送到'):robot===0&&!s.aim?'在柜中':wait?'等扫地机通过':s.aim?'送水中':'收杯中'
    text('Travel',status);text('Now',s.tv?(s.art?'北屿灯塔':(s.solo?'独看 ':'一起 ')+stamp(pos)):climates[study.climate()])
    if(active){
      const rain=[0,0,.47,.88,.12,0,0,0][study.climate()]
      const curtain=motors.LOUNGE.x
      const vol=(s.muted?0:s.volume/100)*(s.phones?.6:Math.min(1,3/(.4+Math.hypot(camera.position.x-3,camera.position.z))))
      player.volume=vol*smooth(door);tune.volume=vol*.68
      const damp=(s.muted?0:s.phones?.18:1)
      w.lounge={window:1-curtain,rain:rain*damp*(1-.65*curtain),pool:s.pool*.01*damp*(1-.74*curtain),fire:fire*s.crackle*.01*damp}
    }
    const sig=JSON.stringify([clean,pending,door,lift,table,A,bridge,robot,cups,nightLeft,s,!!mark])
    if(cache!==sig){cache=sig;dirty=.23}
    if(dirty>0){dirty-=dt;if(dirty<=0)renderer.shadowMap.needsUpdate=true;return true}
    return filmOn||s.art
  }
  function mode(n){
    if(n===3){pending=false;shutdown();snapshot=null;preset=7;sync();return}
    if(n===0){s.quiet=false;s.dim=55;s.fire=66;s.laces=[0,0];s.pool=27}
    preset=-1;sync()
  }
  return {click,update,mode,dispatch,travel,recall,release,patio:out=>delivery(out,true),
    look(recline){
      s.laces=[0,0];shade('LOUNGE',0)
      Object.assign(s.seats[1],{back:recline?100:0,head:0,drawer:false,leg:recline?100:0})
      sync()
    }
  }
}
