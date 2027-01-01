import {pantry} from './pantry.js'
import {cook} from './cook.js'
import * as T from 'three'
import {el} from './console.js'

const steps=['厨房冰箱','砧板','煎锅','咖啡吧','双人早餐']
const drinkNames=['美式','拿铁','摩卡']
const goal=[6,8.08,14.36,19.8,22.5]
const tagNames=['取番茄','切片','煎双蛋','萃取','上桌']
const ease=n=>n<0?0:n>1?1:n*n*(3-2*n)
const move=(x,y,d)=>x+Math.sign(y-x)*Math.min(d,Math.abs(y-x))
function sample(rows,t){
  const x=t*10
  let lo=0,hi=rows.length-1
  while(hi-lo>1){const m=(lo+hi)>>1;if(rows[m][0]>x)hi=m;else lo=m}
  const a=rows[lo],b=rows[hi]
  const f=T.MathUtils.clamp((x-a[0])/(b[0]-a[0]),0,1)
  return a.slice(1).map((v,i)=>v+(b[i+1]-v)*f)
}
export function brunch({items,scene,go,tracks,show,say,clock}){
  const keys=Object.keys(tracks)
  const moving=items.filter(a=>keys.some(k=>a.o.name.startsWith(k))).map(a=>{
    const id=keys.find(k=>a.o.name.startsWith(k))
    return {...a,rows:tracks[id]}
  })
  const find=key=>items.find(i=>i.key===key)
  const light=new T.PointLight(0xe5f6ff,0,1.65,1.3)
  light.position.set(-2.04,1.733,-11.49);scene.add(light)
  const glow=new T.PointLight(0xff6413,0,.86,1.4)
  glow.position.set(-4.16,1.01,-7.82);scene.add(glow)
  const cafe=new T.PointLight(0xffdc9a,0,1.27,1.27)
  cafe.position.set(4.172,1.32,-5.094);scene.add(cafe)
  for(const [x,y,z] of [[-2.65,2.55,-10.09],[-4,2.28,-13.53]]){
    const soft=new T.PointLight(0xffdfaf,2.15,3.6,1.42)
    soft.position.set(x,y,z);scene.add(soft)
  }
  const ring=find('HEAT').o
  ring.material=ring.material.clone()
  const cups=moving.filter(a=>a.key==='CREAM')
  for(const a of cups)a.o.traverse(m=>{if(m.isMesh)m.material=m.material.clone()})
  const flavors=[1,0]
  let lift=null,trip=false
  let panTime=0,coffeeTime=15,service=20,order=-1,active=-1,pause=false,opened=false,drawer=false
  let doors=0,bin=0,force=true,frame='',stage=-1,heat=1
  const panel=el('page4')
  const button=(id,title)=>'<button id="'+id+'">'+title+'</button>'
  const row=(...html)=>'<div class="row">'+html.join('')+'</div>'
  panel.innerHTML='<h3>两人份 · 番茄煎蛋吐司<span id="mealState"></span></h3>'+
    '<progress id="mealProgress" max="22.5" value="0"></progress>'+
    row(button('runMeal','一起做早餐'),button('holdMeal','暂停'),button('resetMeal','重置'))+
    '<h3>冷藏与备菜</h3>'+row(button('coldDoor','开冰箱'),button('crisper','果蔬抽屉'),button('food0','取番茄'))+
    row(button('food1','切番茄'),button('food2','煎双蛋'),button('fireLevel','中火'))+
    '<h3>两杯咖啡<span>点杯子换口味</span></h3>'+
    row(button('tasteA','白杯'),button('tasteB','绿杯'))+
    row(button('food3','萃取两杯'),button('food4','端上餐桌'))+
    '<p>选好咖啡，点「一起做早餐」看完整过程。也可以点冰箱、番茄、刀、锅或咖啡机，分步操作。</p>'
  function bind(id,fn){el(id).onclick=fn}
  function label(id,str){if(el(id).textContent!==str)el(id).textContent=str}
  function refresh(){
    label('coldDoor',opened?'关冰箱':'开冰箱')
    label('crisper',drawer?'收回抽屉':'果蔬抽屉')
    label('holdMeal',pause?'继续':'暂停')
    el('holdMeal').disabled=order<0
    label('runMeal',service>=22.5?'再做一次':'一起做早餐')
    label('fireLevel',['小火','中火','大火'][heat])
    for(let i=0;i<2;i++)label(i?'tasteB':'tasteA',(i?'绿杯 · ':'白杯 · ')+drinkNames[flavors[i]])
    for(let i=0;i<5;i++){
      const v=i===4?service:i===3?coffeeTime:panTime
      el('food'+i).setAttribute('aria-pressed',String(v>=goal[i]))
    }
    const done=service>=22.5
    label('mealState',pause?'已暂停':done?'开饭啦':active>=0?tagNames[active]:'自由操作')
    el('mealProgress').value=done?22.5:Math.min(22.4,panTime+coffeeTime-15+service-20)
    force=true
  }
  const stock=pantry({items,button,row,bind,panel,go,say,cold:()=>opened,
    tomato:()=>panTime<3.15?'果蔬':panTime<5.95?'取用中':panTime<7.2?'砧板':'已切片',
    open(value){
      if(order!==-1&&panTime<6&&order!==3){say('请等番茄放上砧板');return false}
      opened=value;if(!opened)drawer=false
      refresh();return true
    }})
  function reset(){
    lift=null;trip=false;panTime=0;coffeeTime=15;service=20;order=active=stage=-1;pause=opened=drawer=false
    doors=bin=0;refresh()
  }
  function cue(i){
    if(stage===i)return
    stage=i;active=i;go(i===0&&panTime>=1.95?'果蔬与鲜食':steps[i]);refresh()
  }
  function next(){
    if(order===3&&coffeeTime<goal[3])return 3
    if(order!==3&&panTime<goal[Math.min(order,2)])return panTime<6?0:panTime<8.08?1:2
    if(order===4&&coffeeTime<goal[3])return 3
    if(order===4&&service<22.5)return 4
    return -1
  }
  function action(i,tour=false){
    trip=false;lift=null;force=true
    if(tour){reset();clock(8*60+15);show(4,false)}
    if(service>=22.5&&i!==4)reset()
    if(i===3&&coffeeTime>=goal[3])coffeeTime=15
    const v=i===4?service:i===3?coffeeTime:panTime
    if(v>=goal[i]){go(steps[i]);return}
    pause=false;order=i;stage=-1;opened=drawer=false
    if(panTime<.01&&order!==3&&doors>0){
      const inverseSmooth=v=>.5-Math.sin(Math.asin(1-2*v)/3)
      panTime=doors>=.99?2+.91*inverseSmooth(bin):.18+1.77*inverseSmooth(doors)
    }
    cue(next());refresh()
  }
  function finish(){
    const n=order
    order=active=stage=-1;pause=false;refresh()
    say(['番茄放上砧板了','番茄切好了，下一步开火','煎蛋已出锅，等你上桌','咖啡好了 · '+flavors.map(f=>drinkNames[f]).join(' / '),'早安，早餐好了'][n])
  }
  function manual(binMode){
    if(order!==-1&&panTime<6&&order!==3){say('请等番茄放上砧板');return}
    if(binMode){drawer=!drawer;opened=true}
    else {opened=!opened;if(!opened)drawer=false}
    go(binMode?'果蔬与鲜食':steps[0]);refresh()
  }
  function flavor(i){
    if(service>20||coffeeTime>15){
      if(order>=0){say('本轮已开始萃取');return}
      if(service>20){say('这两杯已经上桌，重置后可重新选饮品');return}
      coffeeTime=15
    }
    flavors[i]=(flavors[i]+1)%3
    refresh();say((i?'绿杯 · ':'白杯 · ')+drinkNames[flavors[i]])
  }
  for(let i=0;i<5;i++)bind('food'+i,()=>action(i))
  bind('runMeal',()=>action(4,true))
  bind('holdMeal',()=>{pause=!pause;refresh()})
  bind('resetMeal',()=>{reset();stock.reset();go('大厨房')})
  bind('coldDoor',()=>manual(false));bind('crisper',()=>manual(true))
  bind('tasteA',()=>flavor(0));bind('tasteB',()=>flavor(1))
  bind('fireLevel',()=>{heat=(heat+1)%3;refresh()})
  const hotWall=cook({items,scene,button,row,bind,panel,go,say,stock,current:()=>order})
  bind('brunch',()=>{show(4);hotWall.enter()})
  refresh()
  function click(key,seat){
    if(hotWall.click(key,seat))return true
    if(stock.click(key,seat))return true
    const fn={FRIDGE:()=>manual(false),LARDER:()=>manual(false),STOCK:()=>action(0),CRISPER:()=>manual(true),
      TOMATO:()=>action(panTime>=6?1:0),SLICE:()=>action(2),BLADE:()=>action(1),SKILLET:()=>action(2),
      HEAT:()=>el('fireLevel').click(),TURN:()=>action(2),EGGS:()=>action(4),BREWER:()=>action(3),
      CUPA:()=>flavor(0),CUPB:()=>flavor(1),TOAST:()=>show(4)}
    if(!Object.hasOwn(fn,key))return false
    fn[key]();return true
  }
  function update(dt){
    const changed=stock.update(dt)|hotWall.update(dt)
    if(order>=0&&!pause){
      const n=next()
      if(n===-1)finish()
      else {
        const delta=Math.min(1.45,dt)
        if(n<=2){
          panTime=move(panTime,goal[n],delta*(n===2?[.76,1,1.32][heat]:1))
          const prior=panTime-delta
          if(prior<1.95&&panTime>=1.95&&panTime<5.07)go('果蔬与鲜食')
          cue(panTime<5.07?0:panTime<9?1:2)
        }else if(n===3){cue(3);coffeeTime=move(coffeeTime,goal[3],delta)}
        else {service=move(service,22.5,delta);cue(service<21?3:4)}
        refresh()
      }
    }
    if(panTime>0&&panTime<6){
      if(pause&&panTime>5.5)return changed
      doors=panTime<5.5?ease((panTime-.18)/1.77):move(doors,0,dt*.7)
      bin=ease((panTime-2)/.91)-ease((panTime-3.95)/.80)
    }else{
      bin=move(bin,+(drawer&&doors>=.99),dt*1.31)
      doors=move(doors,+(opened||bin>0),dt*.68)
    }
    const sig=[panTime,coffeeTime,service,doors,bin,heat,lift?.shift,lift?.up,...flavors].join('/')
    if(!force&&sig===frame)return changed
    frame=sig;force=false
    let temp=panTime
    if(service>20)temp=14.36+(service-20)*1.03
    const drink=service>20?service:coffeeTime
    for(const a of moving){
      const {key,o,p}=a
      if(key==='FRIDGE'){o.rotation.y=(a.seat==='L'?-1:1)*1.588*doors;continue}
      if(key==='CRISPER'){o.position.z=p.z+.59*bin;continue}
      const isCafe=['CUPA','CUPB','BEAN','CREAM','POUR'].includes(key)
      const moment=isCafe?drink:key==='TOAST'?service:temp
      const [x,y,z,rx,rz,sz]=sample(a.rows,moment)
      o.position.set(p.x+x,p.y+z,p.z-y);o.rotation.x=rx;o.rotation.y=rz;o.scale.y=sz
      if(lift!==null&&service>=22.5&&(key==='TOAST'||(isCafe&&key!=='POUR'))){
        o.position.x+=10.482;o.position.y+=lift.up-.005;o.position.z+=4.3-lift.shift
      }
      if(key==='CREAM'){
        const choice=flavors[a.seat==='A'?0:1]
        o.visible=choice>0&&drink>18.9
        o.traverse(m=>{if(m.isMesh&&m.material.name==='cd874a')m.material.color.set(choice===2?0x744122:0xd89456)})
      }
      if(key==='BEAN')o.visible=drink>=15.97
      if(key==='POUR')o.visible=drink>15.55&&drink<18.78
      if(key==='TOAST')o.visible=service>21.2
      if(key==='TOMATO'){o.visible=panTime<7.2;if(!panTime)o.position.z+=.59*bin}
      if(key==='SLICE')o.visible=panTime>7.04&&panTime<9.67
      if(key==='FRY'||key==='EGGS'||key==='VAPOR')o.visible=temp>9.48&&temp<15.1
    }
    const hot=+(panTime>9&&panTime<=14.36&&service===20)
    ring.material.emissive.set([0xe34413,0xff4b06,0xff6a0b][heat]);ring.material.emissiveIntensity=hot*(heat+1)*.66
    glow.intensity=hot*(.091+heat*.14);light.intensity=doors*.64
    cafe.intensity=coffeeTime>15&&service===20?.67:0
    for(const {mat,p} of find('CHILL').lights)mat.emissiveIntensity=p*doors
    return true
  }
  return {click,update,
    harvest(){if(order!==-1||panTime>0)return false;action(0);return true},
    serve(){if(service<22.5)action(4);trip=true},
    get trip(){return trip},get ready(){return service>=22.5&&order===-1},
    get paused(){return pause},get flavors(){return flavors.map(i=>drinkNames[i]).join(' · ')},
    carry(value){lift=value;if(value===null)trip=false},
    stop:()=>{hotWall.stop();if(order>=0){pause=true;refresh()}}}
}
