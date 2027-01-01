import * as T from 'three'
import {el} from './console.js'

const button=(key,label,style='')=>'<button id="e'+key+'" class="'+style+'">'+label+'</button>'
const row=(...args)=>'<div class="row">'+args.map(a=>button(...a)).join('')+'</div>'
const at=k=>el('e'+k)
const press=(k,v)=>at(k).setAttribute('aria-pressed',String(!!v))
const write=(k,v)=>{if(at(k).textContent!==v)at(k).textContent=v}
const slide=(x,y,d)=>x+Math.sign(y-x)*Math.min(Math.abs(y-x),d)
const clip=x=>Math.min(1,Math.max(0,x))
const ease=x=>clip(x)**2*(3-2*clip(x))
const modes=['晴天','雨天','夜归']
const drawers=['体温计','常备品','应急灯','备用电源']

export function entry({get,show,go,current,add,light,helper,lounge,system,scene,time,clock}){
  el('page12').innerHTML=row(['tab0','两人回家'],['tab1','门边收纳'],['tab2','应急柜','aid'])+
    '<div id="eview0"><h3>从北门进来<span id="esky"></span></h3>'+
    row(['wc','玄关客卫'],['slide','打开客卫门'],['inside','进客卫'],['sink','洗手台'])+
    row(['linen','东廊床品柜'],['cart','拉出床品车'],['sets','两套床品'])+
    row(['mode0','晴天回家'],['mode1','雨天回家','accent'],['mode2','夜归'])+
    row(['door','北门'],['wide','看玄关'],['mat','看脚灯'],['glow','感应灯'])+
    '<h3>各自坐下换鞋<span id="epair"></span></h3>'+
    row(['shoes0','甲换鞋'],['shoes1','乙换鞋'],['slip','看鞋位'])+
    row(['rain','放好两把伞'],['towel','递两条毛巾'],['dryer','烘伞'])+
    '<p id="ehint"></p>'+
    row(['leave','都已离开'],['sweep','看扫地机'],['stop','取消清扫'])+'</div>'+
    '<div id="eview1"><h3>进门右手边<span>湿伞和充电位分开</span></h3>'+
    row(['wet','雨伞与滴水盘'],['hatch','快递柜'],['key','钥匙与充电'])+
    row(['bag','放下购物袋'],['kitchen','进厨房'],['seat','看双人凳'])+
    '<p>快递柜向上收门。放下购物袋后，在「厨房 → 储藏与早餐」把食材分区入柜。</p></div>'+
    '<div id="eview2"><h3>通廊西墙<span>不用唤醒知秋</span></h3>'+
    row(['dark','暗光找柜'],['aid','正面看柜'],['kit','取急救包','aid'])+
    row(...drawers.map((k,i)=>['drawer'+i,k]))+
    '<p id="enotice"></p>'+row(['alerts','到期与补货提醒'],['fill','模拟补齐'],['reset','重置示例'])+
    '<p>暗光会把家中时钟调到深夜。示例仅在本页有效，不采集个人信息。</p></div>'+
    '<p id="estatus"></p>'
  const sinkLight=add(-1.974,2.13,-13.367,0xffe4be,2.98)
  const wcLight=add(-1.742,2.39,-14.455,0xffe6c1,2.94)
  const closetLight=add(8.612,1.933,-1.88,0xffe2ba,2.68)
  sinkLight.intensity=.91;wcLight.intensity=1.55;closetLight.intensity=1.25
  const extra={door:false,cart:false,u:0,v:0}
  bind('wc',()=>go('玄关客卫'))
  bind('inside',()=>{extra.door=true;go('客卫内景')})
  bind('sink',()=>go('洗手台'))
  bind('linen',()=>go('东廊床品柜'))
  bind('sets',()=>go('两套床品'))
  bind('slide',()=>{extra.door=!extra.door;go('玄关客卫')})
  bind('cart',()=>{extra.cart=!extra.cart;go('取床品车')})
  let tab=0,mode=-1,shoes=[false,false],umb=false,towel=false,dry=false,empty=false
  let manual=null,hatch=false,kit=false,drawer=-1,alerts=true,filled=false,warm=false,night=20,elapsed=0,dirty=true
  let job=null,result='',previous=null
  const main=add(.874,2.277,-12.052,0xffc483,3.54)
  const guide=add(1.234,.205,-13.94,0xffa14d,1.85)
  const aid=add(.354,1.493,-9.055,0xffe4b7,1.68)
  const fill=add(.45,1.663,-13.45,0xffddac,2.18)
  const blades=[]
  for(let i=0;i<330;i++){
    const x=-1.06+((i*59)%331)*.012,z=-14.75-((i*137)%331)*.009
    blades.push(x,0,z,x+.021,.134,z)
  }
  const lines=new T.BufferGeometry(),attr=new T.Float32BufferAttribute(blades,3)
  lines.setAttribute('position',attr)
  const rain=new T.LineSegments(lines,new T.LineBasicMaterial({color:0xc4e4f3,transparent:true,opacity:.62}))
  rain.frustumCulled=false;scene.add(rain)
  const motor={hatch:0,kit:0,drawer0:0,drawer1:0,drawer2:0,drawer3:0,towel0:0,towel1:0,rain0:1,rain1:1}
  function choose(index){
    tab=index
    for(let i=0;i<3;i++){at('view'+i).hidden=i!==tab;press('tab'+i,i===tab)}
    el('drawer').scrollTop=0
  }
  const open=()=>el('arrival').getAttribute('aria-pressed')==='true'
  function door(v){if(open()!==v)el('arrival').click()}
  function priority(){
    const m=lounge.travel()
    return !!(m.aim||m.robot||m.clean||m.pending)
  }
  function cancel(){
    if(job){job.cancel=true;dirty=true}
    else if(mode===1&&!empty)result='本轮不清扫'
  }
  system.cancelEntry=cancel
  function start(i){
    cancel();manual=null;mode=i;shoes=[false,false];umb=towel=dry=empty=false
    result='';hatch=false;warm=i!==2;night=i===2?0:20
    if(i===2){if(previous===null)previous=time();clock(1410)}
    else if(previous!==null){if(time()===1410)clock(previous);previous=null}
    door(true);go(i===2?'夜归脚灯':'北门回家')
  }
  function leave(){
    if(empty)return
    empty=true;warm=false;door(false);go('双人玄关')
    if(mode!==1||result)return
    if(!helper.available()){result='未派单，可手动收拾';return}
    if(job||lounge.travel().clean||lounge.travel().pending){result='扫地机忙，未派单';return}
    job={progress:0,cancel:false,delay:1.8}
  }
  function bind(k,fn){at(k).onclick=()=>{fn();dirty=true;sync()}}
  el('entry').onclick=el('tab12').onclick=()=>{show(12);choose(0);go('双人玄关');dirty=true;sync()}
  for(let i=0;i<3;i++){
    bind('tab'+i,()=>{choose(i);go(['双人玄关','两把伞','医疗应急柜'][i])})
    bind('mode'+i,()=>start(i))
  }
  for(let i=0;i<2;i++)bind('shoes'+i,()=>{shoes[i]=!shoes[i];go('两双鞋')})
  bind('door',()=>{door(!open());go('北门回家')})
  bind('glow',()=>{manual=!(mode<0?(manual??!system.dock):warm);warm=manual;go('双人玄关')})
  bind('rain',()=>{umb=true;go('两把伞')})
  bind('dryer',()=>{dry=!dry;go('两把伞')})
  bind('towel',()=>{towel=true;go('并肩换鞋')})
  bind('leave',leave);bind('stop',cancel)
  bind('bag',()=>{el('dropBag').click();go('落袋台')})
  bind('hatch',()=>{hatch=!hatch;go('快递暂存')})
  bind('dark',()=>{if(previous===null)previous=time();clock(1410);manual=false;warm=false;night=20;go('找急救包')})
  bind('kit',()=>{kit=!kit;go(kit?'直取急救包':'医疗应急柜')})
  bind('alerts',()=>alerts=!alerts);bind('fill',()=>filled=true);bind('reset',()=>filled=false)
  for(let i=0;i<4;i++)bind('drawer'+i,()=>{drawer=drawer===i?-1:i;go(drawer<0?'医疗应急柜':['取体温计','看常备品','取应急灯','看备用电源'][drawer])})
  for(const [key,cam] of Object.entries({mat:'夜归脚灯',wide:'双人玄关',slip:'两双鞋',wet:'两把伞',key:'钥匙与充电',kitchen:'从玄关进厨房',seat:'并肩换鞋',aid:'医疗应急柜',sweep:'扫地机扫门垫'}))bind(key,()=>go(cam))
  function sync(){
    const wet=mode===1,ready=shoes.every(Boolean)&&(!wet||umb&&towel)
    for(let i=0;i<3;i++)press('mode'+i,mode===i)
    for(let i=0;i<4;i++)press('drawer'+i,i===drawer)
    for(const [k,v] of Object.entries({hatch,kit,alerts,rain:umb,towel,dryer:dry,glow:mode<0?(manual??!system.dock):warm,door:open(),shoes0:shoes[0],shoes1:shoes[1]}))press(k,v)
    write('sky',modes[mode]||'选择天气开始')
    write('pair',empty?'门厅已空':shoes.filter(Boolean).length+' / 2')
    write('kit',kit?'放回急救包':'取急救包')
    write('hatch',hatch?'关快递柜':'开快递柜')
    write('door',open()?'关北门':'开北门')
    write('alerts',alerts?'关闭主动提醒':'开启主动提醒')
    write('notice',filled?'示例已补齐':alerts?'示例 · 常备品 7 天后到期，备用电源还缺 1 件。':'已关闭到期与补货提醒。')
    write('hint',empty?'两人已离开门厅。':mode<0?'雨天从放伞开始。夜归只亮沿路脚灯。':ready?'准备好就点「都已离开」。':wet?'放伞、递毛巾，甲乙分别换鞋。等两人离开后再安排扫地机。':'两人分别换鞋，把常穿鞋收进凳下。')
    write('status',system.entryJob||result||(!helper.muted()&&alerts&&!filled&&tab!==2&&mode>=0&&mode!==2&&!system.dock&&!window.readZhiqiu().resting?'应急柜有 2 条示例提醒':'手动操作随时可用'))
    at('leave').disabled=empty||!ready||mode<0
    for(const k of ['rain','towel','dryer'])at(k).disabled=!wet||k==='dryer'&&!umb||empty&&k!=='dryer'
    for(let i=0;i<2;i++)at('shoes'+i).disabled=empty||mode<0
    at('stop').disabled=!job&&(!wet||!!result||empty)
    at('glow').disabled=mode===2&&night<8
  }
  // One physical vacuum. Return over the same path before releasing the crossing.
  function clean(dt){
    if(!job)return
    const j=job,m=lounge.travel(),busy=priority()
    if(system.dock||system.blockDelivery(0))j.cancel=true
    j.delay=Math.max(0,j.delay-dt)
    const back=j.cancel||busy
    if(back)j.progress=Math.max(0,j.progress-dt*1.8)
    else if(!j.delay&&helper.available()&&m.parking===1)j.progress+=dt
    const t=j.progress
    system.entryMoving=t>0
    if(t>0){
      const s=(a,b)=>ease((t-a)/(b-a))
      system.sweep=[4.062-3.332*s(0,4)+.52*(s(15,16)-s(16,17))+3.332*s(28,32),
        3.67+9.57*(s(4,15)-s(17,28)),Math.PI*(.5+.5*s(3,4)+s(15,17)+.5*s(28,29)),t]
    }else system.sweep=null
    const state=j.cancel?'取消回充':busy?'为茶车让行':!helper.available()?'暂停':t>28?'回充中':t>0?'清扫中':'等门厅清空'
    system.entryJob='扫地机 · 玄关 · '+state
    if(t>=32||!t&&j.cancel){
      result=j.cancel?'玄关清扫已取消':'玄关清扫完成'
      helper.log(result);job=null;system.entryMoving=false;system.entryJob='';system.sweep=null
    }
    helper.changed()
  }
  let last=''
  function update(dt){
    let change=dirty||!!job||night<8
    dirty=false;elapsed+=dt;night+=dt
    clean(dt)
    const u32=slide(extra.u,+extra.door,dt*.82),v32=slide(extra.v,+extra.cart,dt*.59)
    if(extra.u!==u32||extra.v!==v32){
      const door32=get('G32door'),cart32=get('G32cart')
      door32.o.position.z=door32.p.z-.969*ease(u32)
      cart32.o.position.x=cart32.p.x-1.25*ease(v32)
      extra.u=u32;extra.v=v32;change=true
    }
    if(change){
      write('slide',extra.door?'关上客卫门':'打开客卫门')
      write('cart',extra.cart?'收回床品车':'拉出床品车')
    }
    
    const wet=mode===1,initial=mode===-1
    rain.visible=wet&&!empty
    if(rain.visible&&(system.live||change)){
      for(let i=0;i<330;i++){
        const y=4.4-((i*.187+elapsed*3.64)%4.85)
        attr.setY(i*2,y);attr.setY(i*2+1,y+.134)
      }
      attr.needsUpdate=true;change=true
    }
    const move=(k,name,i,goal,axis,travel)=>{
      const a=get('E15'+name,i===null?null:String(i))
      const v=slide(motor[k],+goal,dt*1.6)
      if(v!==motor[k])change=true
      motor[k]=v;a.o.position[axis]=a.p[axis]+travel*ease(v)
      return a.o
    }
    move('kit','kit',null,kit,'x',.474)
    move('hatch','hatch',null,hatch,'y',.51)
    for(let i=0;i<4;i++)move('drawer'+i,'drawer',i,drawer===i,'x',.298)
    for(let i=0;i<2;i++){
      get('E15shoes',String(i)).o.visible=initial||shoes[i]
      get('E15slip',String(i)).o.visible=initial||!shoes[i]
      const r=move('rain'+i,'rain',i,initial||umb,'y',.29)
      r.position.y=get('E15rain',String(i)).p.y+.29*(1-motor['rain'+i])
      r.visible=initial||umb
      const o=move('towel'+i,'towel',i,towel,'x',-.095)
      o.visible=initial||towel&&!shoes[i]
      
    }
    const on=initial?(manual??!system.dock):warm
    main.intensity=on?2.8:0;fill.intensity=on?1.28:0
    light(get('E15warm'),on ? .85 : 0);light(get('E15dry'),dry?1:0)
    const u=night-1
    for(let i=0;i<7;i++)light(get('E15step',String(i)),Math.max(0,1-Math.abs(i-u)*.72)*2*clip(8-night))
    guide.position.x=1.699-.643*ease(u-1)
    guide.position.z=-13.94+.858*Math.max(0,Math.min(u,6))
    guide.intensity=night<8 ? .74*Math.min(1,night,8-night):0
    aid.position.set(drawer>=0 ? .548 : kit ? .765 : .354,drawer>=0?1.274-drawer*.161:kit?1.535:1.493,-9.055)
    aid.intensity=drawer>=0 ? .32 : system.dock ? .76 : .44
    const key=[system.dock,helper.muted(),open(),night<8].join('/')
    if(change||last!==key){last=key;sync();return true}
    return false
  }
  function click(k,s){
    const action={E15kit:'kit',E15drawer:'drawer'+s,E15hatch:'hatch'}[k]
    if(!action)return false
    at(action).click();return true
  }
  window.readEntry=()=>({extra:{...extra},mode:modes[mode],shoes:[...shoes],umb,towel,dry,empty,kit,hatch,drawer,alerts,filled,night,warm,job:job&&{...job},result,open:open(),steps:Array.from({length:7},(_,i)=>get('E15step',String(i)).lights[0].mat.emissiveIntensity)})
  choose(0);sync()
  return {update,click}
}



