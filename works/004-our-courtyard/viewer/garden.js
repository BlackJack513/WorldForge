import * as T from 'three'
import {el} from './console.js'
import {climates} from './weather.js'
import {discs} from './records.js'
import {nightSky} from './nightsky.js'

const clamp=x=>Math.max(0,Math.min(1,x))
const smooth=x=>clamp(x)**2*(3-2*clamp(x))
const toward=(x,y,d)=>Math.abs(x-y)<=d?y:x+Math.sign(y-x)*d
const labels=['春','夏','秋','冬']
const pos=[[7.413,7.29],[6.49,6.667],[5.19,6.32],[3.74,5.91],[2.28,5.421],[1.014,4.71],[.574,3.432],[.455,2.18]]
const chair=()=>({back:28,foot:0,head:18,waist:25,heat:26,firm:1,hum:false,cup:0})
export function garden({get,items,show,say,go,light,add,camera,study,lounge,shade,system,renderer,scene,water,current,time}){
  const weather=study.climate,env=study.environment,sky=nightSky(scene,camera)
  const Y=k=>get('Y9'+k),obj=k=>Y(k).o,$=k=>el('y'+k)
  const text=(k,v)=>{if($(k).textContent!==v)$(k).textContent=v}
  const mark=(k,v)=>$(k).setAttribute('aria-pressed',String(!!v))
  const b=(k,n)=>'<button id="y'+k+'">'+n+'</button>'
  const row=(...x)=>'<div class="row">'+x.join('')+'</div>'
  const title=(name,key)=>'<h3>'+name+(key?'<span id="y'+key+'"></span>':'')+'</h3>'
  const range=(k,n,max=100,min=0)=>'<label class="window">'+n+'<input type="range" id="y'+k+'" min="'+min+'" max="'+max+'"><output id="y'+k+'Out"></output></label>'
  const tabs=['今晚','星床','泳池','四季']
  const index=(list,prefix)=>list.map((x,i)=>b(prefix+i,x))
  el('page9').innerHTML=title('再坐五分钟','Label')+
    '<div class="row strip">'+index(tabs,'Tab').join('')+'</div>'+
    '<div id="yPage0">'+
    row(b('Map','整个庭院'),b('Tree','枫下晚餐'),b('East','伞下双床'))+
    row(b('Sit','坐看水面'),b('Lie','躺看水面'),b('Night','切到深夜'))+
    title('两个人的晚上','Timer')+
    row(b('Star','★ 再坐五分钟'),b('Sky','仰望夜空'),b('End','结束'))+
    row(b('Leave','我先进去啦'),b('Walk','看脚灯'),b('Return','我回来了'))+
    row(b('Scope','架望远镜'),b('Moon','看月球'),b('Saturn','看土星'))+
    title('晚茶与唱片','Runner')+
    row(b('Send','茶车送到门内'),b('Take','接杯回柜'),b('Drinks','看床头'))+
    row(b('Radio','床头音响'),b('Record','下一张'),b('Mute','环境声'))+
    '<p id="yDisc"></p><p>点圆桌上的星星可续时。计时结束只亮灯，确认离开前不会清扫。阴雨天可在伞下听雨。</p></div>'+
    '<div id="yPage1">'+
    row(b('Twin','独立双床'),b('Join','靠在一起'),b('Flat','星空大床'))+
    row(b('Shade','遮阳伞'),b('Net','落纱帐'),b('Nap','午睡'),b('Hood','防雨收纳'))+
    title('躺下看远山','Bed')+row(b('L','靠池 · 绿'),b('R','靠花境 · 陶红'),b('Throw','薄毯'))+
    range('back','靠背',56)+range('foot','腿托',24)+range('head','头枕')+range('waist','腰托')+range('heat','床温',36,22)+
    row(b('Firm','软硬'),b('Hum','轻按摩'),b('Cup','杯座'))+
    row(b('PanelL','暖巾柜'),b('PanelR','冷藏饮料'),b('Dry','通风干燥'))+
    '<p id="yDryState"></p></div>'+
    '<div id="yPage2">'+title('长池与浅阶','Pool')+
    row(b('Swim','下水'),b('Step','坐在浅阶'),b('Wash','冲脚取巾'))+
    row(b('Roll','合上池盖'),b('Beam','池底灯'),b('Heat','恒温'))+
    range('Temp','目标水温',32,22)+title('清洁与打理','Bot')+
    row(b('Clear','确认无人'),b('Clean','清池机出发'),b('Recall','回收清池机'))+
    row(b('Filter','清空滤篮'),b('Water','花境滴灌'),b('Watch','看清池机'))+
    '<p id="yCare"></p><p>入水、合盖、清洁互相等待。冬季停泳。设备、水质和干燥状态仅为模型演示。</p></div>'+
    '<div id="yPage3">'+title('四季生活','Season')+
    row(...index(labels,'Season'))+'<p id="ySeasonText"></p>'+
    row(b('Grill','加热烤盘'),b('Peach','分烤桃'),b('Leaf','收藏枫叶'))+
    row(b('Wipe','擦盘收油'),b('Shelf','枫叶书签'),b('Bath','回屋泡澡'))+
    title('全屋天气','Climate')+row(...index(climates,'Weather').slice(0,4))+row(...index(climates,'Weather').slice(4))+
    range('Wind','风力')+row(b('Dawn','清晨'),b('Day','午后'),b('Dusk','落日'),b('Late','深夜'))+
    '<p>季节保留当前时间与天气。大雨、雪天或强风时请回屋，模型会收伞停烤。</p></div>'
  el('page5').insertAdjacentHTML('afterbegin',title('今晚睡哪儿')+row(b('Home','回被窝'),b('Outside','庭院观星'),b('Noon','户外午睡'),b('Breeze','吹吹风')))
  el('page8').insertAdjacentHTML('beforeend',row(b('HomeSit','坐看水面'),b('HomeLie','躺看水面')))
  const seats=[chair(),chair()]
  const s={season:1,shade:true,net:false,join:false,hood:false,throw:false,panelL:false,panelR:false,scope:false,
    roll:false,swim:false,footbath:false,beam:true,heat:true,temp:28,drip:true,grill:false,oil:false,
    clear:false,alone:false,session:false,stereo:false,dry:false,leaf:false}
  try{s.leaf=localStorage.getItem('garden9.maple')==='1'}catch{}
  const path=pos.map(([x,z])=>add(x,.18,z,0xff9e53,1.9))
  const dinner=add(-11.22,1.47,8.37,0xffac60,4.3),bed=add(8.85,1.54,8.75,0xffcc84,4.6)
  const grill=add(-13.32,1.13,9.37,0xff8326,1.8)
  const trees=[]
  for(const {o} of items)if(o.name.startsWith('池畔'))o.traverse(m=>{
    if(m.isMesh&&['ad3f1c','d96129','cc4a19','f69436','f1812b'].includes(m.material.name)){
      m.material=m.material.clone();trees.push([m.material,m.material.color.clone()])
    }
  })
  const lamps=items.filter(a=>/^(床头|枫下|池畔|主跨立柱|泳池.*低位)/.test(a.key))
  obj('net').traverse(m=>{if(m.material?.transparent){m.material=m.material.clone();m.material.side=T.DoubleSide;m.material.opacity=.19}})
  obj('shade').traverse(m=>{if(m.material)m.material.side=T.DoubleSide})
  let tab=0,side=0,walk=0,reverse=false,seconds=0,expiry=0,join=0,cover=0,fold=0,net=0,run=0,returning=false,rinse=0
  let humidity=22,silt=32,dirty=1,alarm=false,shot='',lastTime=0,lastW=-1,lit=1
  const storm=()=>[3,7].includes(weather())||env.wind>=78
  const wet=()=>[2,3,7].includes(weather())
  const dark=()=>time()<360||time()>=1140
  const stars=()=>dark()&&[0,5,6].includes(weather())&&!storm()
  const winter=()=>s.season===3
  const busy=()=>run>0||s.swim||s.footbath
  const openPool=()=>!winter()&&!storm()&&!run&&!s.roll&&!cover
  const isBack=()=>s.hood||storm()
  const listen=()=>{study.decks.enable();env.muted=false}
  const focus=k=>{show(9,false);go(k)}
  const fmt=x=>Math.floor(x/60)+':'+String(Math.floor(x%60)).padStart(2,'0')
  function sync(){
    for(let i=0;i<4;i++){
      $('Page'+i).hidden=i!==tab;mark('Tab'+i,i===tab);mark('Season'+i,i===s.season)
    }
    for(let i=0;i<8;i++)mark('Weather'+i,i===weather())
    const c=seats[side]
    for(const [k,v,u] of [['back',c.back,'°'],['foot',c.foot,'°'],['head',c.head,'%'],['waist',c.waist,'%'],['heat',c.heat,'°C'],['Temp',s.temp,'°C'],['Wind',env.wind,'%']]){
      $(k).value=v;text(k+'Out',v+u)
    }
    for(const [k,v] of Object.entries({L:!side,R:side,Join:s.join,Twin:!s.join,Throw:s.throw,Shade:s.shade,Net:s.net,Hood:s.hood,PanelL:s.panelL,PanelR:s.panelR,
      Hum:c.hum,Radio:s.stereo,Scope:s.scope,Swim:s.swim,Step:s.footbath,Roll:s.roll,Beam:s.beam,Heat:s.heat,Clear:s.clear,Clean:run,Water:s.drip,Grill:s.grill,Leaf:s.leaf,Dry:s.dry}))mark(k,v)
    text('Label',labels[s.season]+' · '+climates[weather()]+' · '+el('clock').textContent)
    text('Timer',seconds?fmt(Math.ceil(seconds)):s.session?'时间到了 · 可续时':'两杯茶，一条毯子')
    text('Star',seconds?'★ 再续五分钟':'★ 再坐五分钟')
    text('Runner',el('denTravel').textContent)
    text('Radio',s.stereo?'关床头音响':'床头音响')
    text('Disc',discs[env.disc]+' · '+(study.decks.play?'播放中':'暂停')+'　'+(stars()?'适合观星':dark()?'云层遮住了星星':'入夜后可观星'))
    text('Mute',env.muted||!study.decks.enabled?'启用声音':'静音')
    text('Firm',['柔软','适中','偏硬'][c.firm]);text('Cup',['杯座常温','杯座保冷','杯座保温'][c.cup])
    text('Bed',join>0&&join<1?'家具让位中':s.hood?'收纳中':s.join?'双人床 · 约 2 米':'两侧独立调节')
    text('DryState','坐垫湿度 '+Math.round(humidity)+'% · '+(humidity<35?'干爽':s.dry?'通风中':'建议晾干')+'　'+(storm()?'风雨收伞':s.shade?'伞已展开':'伞已收起'))
    text('Pool',winter()?'冬季停泳':run?'清洁中':s.roll?'池盖关闭':s.swim?'游泳中':s.footbath?'泡脚中':storm()?'风雨停泳':'循环过滤中')
    text('Bot',run?(returning?'回收中':'池底清洁 '+Math.round(run/25*100)+'%'):'已停靠')
    text('Roll',s.roll?'打开池盖':'合上池盖');text('Swim',s.swim?'上岸':'下水');text('Step',s.footbath?'离开浅阶':'坐在浅阶')
    text('Care','撇渣篮 '+Math.round(silt)+'% · '+(s.drip?wet()||winter()?'滴灌暂停':'分区滴灌':'滴灌关闭')+' · '+(s.oil?'接油盒待清理':'烤盘干净'))
    text('Season',labels[s.season]+'季');text('SeasonText',['雨后取出干坐垫，在檐下喝杯薄荷茶。','游完最后一趟，去枫树下分一只烤桃。','捡起红叶，另存当前阅读页，不覆盖旧书签。','盖池停泳，喝过热茶回屋泡汤。'][s.season])
    text('Climate',climates[weather()]);text('Grill',s.grill?'关烤盘':'加热烤盘')
  }
  const on=(k,fn)=>$(k).onclick=()=>{fn();dirty=.4;sync()}
  const connect=(keys,fn)=>keys.forEach((k,i)=>on(k,()=>fn(i)))
  function panel(i){tab=i;show(9);sync()}
  el('garden').onclick=()=>{go('庭院');panel(0)}
  el('tab9').addEventListener('click',sync)
  connect(tabs.map((_,i)=>'Tab'+i),i=>{tab=i})
  function bedMode(mode){
    if(storm())return say('风雨收伞 · 请先回屋')
    s.clear=false;s.hood=false;s.throw=false;s.join=mode!==0
    if(mode===2)for(const c of seats)Object.assign(c,{back:0,foot:0})
    focus('合床')
  }
  connect(['Twin','Join','Flat'],bedMode)
  function end(){
    if(s.alone)seats[1].back=s.oldAngle
    seconds=expiry=walk=0;s.session=s.alone=s.scope=false;s.clear=false
    sky.observe('');shot=''
  }
  function away(){
    end();s.grill=s.net=s.shade=s.throw=s.panelL=s.panelR=false;s.hood=s.join=true
    for(const c of seats)Object.assign(c,{back:0,foot:0,hum:false})
  }
  function breeze(nap){
    if(storm())return say('风雨较大，请回屋')
    end();s.hood=false;s.shade=true;s.net=nap;s.join=nap
    for(const c of seats)Object.assign(c,{back:nap?9:27,foot:nap?6:0})
    focus('午后伞下')
  }
  function start(){
    if(storm()||busy())return say(storm()?'风雨较大，请先回屋':'等人上岸、清池机停靠再观星')
    if(!s.session){
      s.clear=false;s.grill=false;s.net=false;s.hood=false;s.shade=wet();s.session=true
      listen()
    }
    expiry=performance.now()+300000;seconds=300
    focus(s.shade?'午后伞下':'合床')
    say(wet()?'伞下听雨 · 五分钟':stars()?'等一颗流星 · 五分钟':dark()?'云层很厚，听听水声':'保留白天光线 · 可选切到深夜')
  }
  on('Star',start);on('End',()=>{end();say('小星休息了，清扫仍需确认')})
  function walkHome(back){
    if(!s.session)return say('先点小星，坐一会儿')
    if(back!==s.alone)return say(back?'两个人都在这里':'已经有一人回屋了')
    reverse=back;walk=.001;s.alone=!back
    if(!back){s.oldAngle=seats[1].back;seats[1].back=48;s.throw=false}
    else seats[1].back=s.oldAngle
    focus('脚步')
  }
  on('Leave',()=>walkHome(false));on('Return',()=>walkHome(true))
  on('Nap',()=>breeze(true));on('Noon',()=>breeze(true));on('Breeze',()=>breeze(false))
  on('Outside',()=>{if(storm()||busy())return say('请等风雨停、泳池空闲后再来');s.join=true;start();lounge.patio(true)})
  on('Home',()=>{
    away();lounge.patio(false)
    for(const id of ['heatL','heatR']){
      el(id).value=30;el(id).dispatchEvent(new Event('input'))
    }
    if(el('nightPath').getAttribute('aria-pressed')!=='true')el('nightPath').click()
    go('卧室');show(5,false);say('卧室预热 · 30°C')
  })
  for(const [k,v] of Object.entries({Map:'庭院',Tree:'枫下',East:'午后伞下',Walk:'脚步',Drinks:'床头茶柜',Watch:'清池机'}))on(k,()=>focus(v))
  for(const k of ['Sit','Lie','HomeSit','HomeLie'])on(k,()=>{
    const lie=k.endsWith('Lie');lounge.look(lie);focus(lie?'躺看水面':'坐看水面')
  })
  for(const [k,id] of Object.entries({Dawn:'dawn',Dusk:'sunset',Late:'night',Night:'night',Day:'denDay'}))on(k,()=>el(id).click())
  on('Send',()=>{lounge.patio(true);focus('南门内侧')})
  on('Take',()=>{lounge.patio(false);focus(s.join?'小星':'两杯晚茶')})
  on('Radio',()=>{s.stereo=!s.stereo;if(s.stereo){listen();if(!study.decks.play)study.decks.toggle()}})
  on('Mute',()=>{if(env.muted||!study.decks.enabled)listen();else env.muted=true})
  on('Record',()=>{s.stereo=true;study.decks.request((env.disc+1)%7)})
  on('Sky',()=>{if(!stars()||s.shade)return say(s.shade?'先收起遮阳伞':dark()?'今夜多云':'等到天黑再看星星');shot='';focus('流星')})
  on('Scope',()=>{if(!stars()||s.shade)return say('晴夜收伞后可以架镜');s.scope=!s.scope;shot='';focus('望远镜')})
  for(const k of ['Moon','Saturn'])on(k,()=>{
    if(!stars()||s.shade)return say('晴夜收伞后可以观测')
    s.scope=true;shot=shot===k?'':k;focus('流星');say('模拟观测 · 切换视角退出')
  })
  connect(['L','R'],i=>{side=i})
  for(const k of ['back','foot','head','waist','heat','Temp','Wind'])$(k).oninput=()=>{
    const v=+$(k).value
    if(k==='Wind')env.wind=v
    else if(k==='Temp')s.temp=v
    else if(!isBack()){
      seats[side][k]=v
      if(['foot','back'].includes(k))s.throw=false
    }
    dirty=.36;sync()
  }
  on('Firm',()=>{seats[side].firm=(seats[side].firm+1)%3})
  on('Hum',()=>{seats[side].hum=!seats[side].hum})
  on('Cup',()=>{seats[side].cup=(seats[side].cup+1)%3})
  on('Hood',()=>{if(s.hood&&!storm())s.hood=false;else away()})
  on('Shade',()=>{
    if(isBack()||wet()&&s.shade)return say('风雨或收纳时不切换遮阳伞')
    s.shade=!s.shade;s.net=false;s.scope=false;shot='';focus('午后伞下')
  })
  on('Net',()=>{if(!isBack()){s.net=!s.net;s.shade=true;s.scope=false;focus('午后伞下')}})
  on('Throw',()=>{
    if(isBack())return
    s.throw=!s.throw
    focus('回来')
  })
  for(const t of ['L','R'])on('Panel'+t,()=>{s['panel'+t]=!s['panel'+t];focus('床头茶柜')})
  on('Dry',()=>{s.dry=!s.dry})
  on('Wash',()=>{rinse=5;s.swim=s.footbath=false;s.clear=false;listen();study.decks.pour();focus('出水')})
  for(const k of ['Beam','Heat','Water'])on(k,()=>{
    const p=k==='Beam'?'beam':k==='Heat'?'heat':'drip'
    s[p]=!s[p]
  })
  on('Filter',()=>{silt=0;say('滤篮已清空')})
  on('Clear',()=>{if(busy()||s.session)return say('还有人在使用庭院');s.clear=!s.clear})
  on('Clean',()=>{
    if(!openPool()||busy()||s.session||!s.clear)return say('确认无人、结束观星并完全开盖后再清洁')
    run=.001;returning=false;s.clear=false;focus('清池机')
  })
  on('Recall',()=>{if(run)returning=true})
  on('Roll',()=>{
    if(busy()||winter()||rinse>0)return say('正在使用或冬季停泳，暂不可操作')
    s.roll=!s.roll;s.clear=false;focus('庭院')
  })
  for(const [k,v] of [['Swim','swim'],['Step','footbath']])on(k,()=>{
    if(!openPool()||s.session)return say('先结束观星、等清池机停靠，池盖完全打开后再入水')
    s[v]=!s[v];s.clear=false;listen()
    if(!s[v]){rinse=4;focus('出水')}else focus(v==='swim'?'清池机':'泡脚台阶')
  })
  function season(i){
    if(i===3&&busy())return say('先上岸并收回清池机')
    if(winter())s.roll=false
    s.season=i;s.clear=false
    if(winter()){s.roll=true;s.heat=false;s.grill=false;for(const a of seats)a.heat=32}
    for(const [m,c] of trees){
      m.color.copy(c)
      if(i!==2)m.color.set([0xa0bb60,0x468253,0,0x827361][i]).multiplyScalar(.48+.69*c.r)
    }
    if(tab===3)go('庭院')
  }
  connect(labels.map((_,i)=>'Season'+i),season)
  connect(climates.map((_,i)=>'Weather'+i),i=>{study.setClimate(i);listen()})
  on('Grill',()=>{
    if(wet()||storm()||s.session||winter())return say('风雨、冬季或观星时停烤')
    s.grill=!s.grill;s.oil=true;listen();focus('烤桃')
  })
  on('Peach',()=>{s.grill=false;focus('分一半')})
  on('Wipe',()=>{if(s.grill)return say('先关烤盘');s.oil=false;say('已擦拭烤盘，接油盒清空')})
  on('Leaf',()=>{
    if(s.season!==2)return say('秋天再捡一片红叶吧')
    study.maple(false);s.leaf=true
    try{localStorage.setItem('garden9.maple','1')}catch{}
    say('枫叶记住了当前阅读页')
  })
  on('Shelf',()=>{if(!s.leaf)return say('秋天先收藏一片红叶');study.maple(true)})
  on('Bath',()=>{away();el('bath').click();el('soak4').click()})
  const slides={}
  function slide(k,target,dt,speed=1){
    const p=slides[k]??0,u=toward(p,+target,dt*speed)
    slides[k]=u
    if(u!==p)dirty=.35
    return smooth(u)
  }
  for(const tag of ['L','R']){
    const cup=new T.Mesh(new T.TorusGeometry(.069,.004,6,36),new T.MeshBasicMaterial({color:0xffba61}))
    cup.position.set(8.85+(tag==='L'?-.106:.106),.652,8.876);cup.rotation.x=-Math.PI/2
    obj('table').add(cup);slides['ring'+tag]=cup
  }
  const wave=new T.Group()
  for(let i=0;i<5;i++){
    const m=new T.Mesh(new T.RingGeometry(.98,1,54),new T.MeshBasicMaterial({color:0xd8fffa,side:T.DoubleSide,transparent:true,depthWrite:false}))
    m.rotation.x=-Math.PI/2;wave.add(m)
  }
  scene.add(wave)
  function update(dt,t){
    const w=weather()
    if(lastW!==w||alarm!==storm()){
      lastW=w;alarm=storm();dirty=.38
      if(alarm){
        away();s.swim=s.footbath=false
        if(run)returning=true
        say('风雨收伞 · 停止户外活动')
      }
      if(wet()){s.grill=false;s.scope=false;shot='';if(!s.hood&&!alarm)s.shade=true}
      sync()
    }
    if(s.session){
      const old=seconds
      seconds=Math.max(0,(expiry-performance.now())/1000)
      if(old>0&&!seconds){dirty=.6;say('五分钟到了 · 还想再坐会儿吗')}
    }
    if(current().label!=='流星'||!stars()||s.shade)shot=''
    if(s.scope&&!stars())s.scope=false
    sky.update(stars(),s.season,t,shot,1-water.uniforms.day.value)
    if(shot||s.session&&lit>.16||!s.session&&lit<1)dirty=.2
    if(walk){
      walk+=dt;dirty=.34
      if(walk>=4.5){
        walk=0
        if(reverse){s.throw=true;focus('回来')}
      }
    }
    for(let i=0;i<8;i++){
      const phase=walk-.425*(reverse?7-i:i)
      const strength=walk?smooth(phase/.26)*smooth((1.42-phase)/.58):0
      obj('path'+i).position.y=strength*.063
      path[i].intensity=strength*1.08
    }
    const moving=join,dtBed=dt*.178
    join=toward(join,+s.join,dtBed)
    if(join!==moving)dirty=.36
    const u=smooth((join-.43)/.52),table=smooth((join-.06)/.34),arm=smooth(join/.23)
    for(const k of ['table','star','teaL','teaR'])obj(k).position.z=-1.205*table
    obj('teaL').visible=!s.hood
    obj('teaR').visible=!s.alone&&!s.hood
    obj('fill').position.y=.605*smooth((join-.95)/.05)
    light(Y('star'),s.session?seconds?.95:1.4+.55*Math.sin(performance.now()*.006):.39)
    if(s.session&&!seconds)dirty=.2
    obj('star').position.y=s.session?-.006:0
    for(const [i,a] of seats.entries()){
      const sign=i?1:-1,q=i?'R':'L'
      const at=(k)=>{const o=obj(k+q);o.position.x=-sign*.282*u;return o}
      at('base')
      const seat=at('seat');seat.position.y=.011*(a.firm-1)
      const tilt=slide('b'+q,a.back/56,dt,.53)*.977-.48
      for(const k of ['head','waist','back'])at(k).rotation.x=tilt
      const head=at('head');head.position.y=.33+.00086*a.head*Math.cos(tilt+.48);head.position.z=9+.00086*a.head*Math.sin(tilt+.48)
      const lumbar=at('waist')
      lumbar.position.y=.33+.00072*(a.waist-25)+(a.hum?.009*Math.sin(t*19):0)
      const foot=at('foot');foot.rotation.x=-slide('f'+q,a.foot/24,dt,.75)*.41
      const rest=at('arm');rest.position.x+=sign*.056*u;rest.scale.y=1-.975*arm;rest.position.y=.234-.18*arm
      const warm=at('warm');warm.visible=a.heat>24
      for(const l of Y('warm'+q).lights)l.mat.emissive.set(a.heat>=30?0xff9240:0x76e7f4)
      const ring=slides['ring'+q];ring.visible=a.cup>0;ring.material.color.set(a.cup===1?0x66dcff:0xff8843)
      obj('panel'+q).position.y=-.776*slide('p'+q,s['panel'+q],dt,.84)
    }
    // Leave the other seat alone. With legs up, fold the throw over the fixed cushion.
    const quilt=obj('quilt'),raised=seats[0].foot>0||seats[1].foot>0
    const width=s.join?1:.48,length=raised?.65:1
    quilt.visible=s.throw&&(join===0||join===1)
    quilt.scale.set(width,1,length)
    quilt.position.set((s.join?8.85:8.06)-8.85*width,quilt.visible?1.39:0,raised?9.34-length*9.757:0)
    const hood=obj('hood')
    hood.visible=s.hood&&join===1
    hood.scale.y=1.38;hood.position.y=1.36
    net=slide('net',s.net&&s.shade&&fold===0,dt,.63)
    fold=slide('fold',!s.shade&&!net,dt,.31)
    const retract=smooth((fold-.42)/.58)
    obj('boom').scale.x=1-.917*retract
    for(const k of ['shade','net']){
      const o=obj(k);o.position.x=8.85+1.62*retract
      o.scale.x=o.scale.z=1-.92*smooth(fold*1.7)
    }
    const canopy=obj('shade')
    canopy.rotation.x=s.shade&&!s.net&&!net&&!wet()?.105*Math.sin((time()/60-12)*Math.PI/12):0
    const veil=obj('net')
    veil.scale.y=1+net*66;veil.position.y=2.78+.678*66*net
    veil.visible=!!net
    obj('scope').position.y=1.703*slide('scope',s.scope,dt)
    obj('fire').visible=s.grill;obj('fire').position.set(.032, .011,0)
    rinse=Math.max(0,rinse-dt);obj('wash').position.y=rinse?.717:0
    if(rinse||s.swim||s.footbath)dirty=.3
    cover=slide('cover',s.roll,dt,.22)
    const lid=obj('roll');lid.visible=cover>0
    lid.position.y=1.59;lid.scale.x=Math.max(.0001,cover);lid.position.x=-6.54*(1-cover)
    if(run){
      dirty=.33;if(returning||!system.holdPool)run=toward(run,returning?0:25,dt*(returning?2.74:1))
      if(run===25)run=0
      if(!run){s.clear=false;if(!system.assignedPool)say('清池机已停靠，可以入水了')}
    }
    const bot=obj('bot')
    bot.visible=run>0
    const r=Math.min(run,25-run)
    bot.position.x=2.36+10.54*smooth((r-.4)/10.3)
    bot.position.z=1.09*Math.sin(run*.498)
    bot.position.y=.026+.46*smooth((r-10.78)/1.72)
    water.uniforms.yard.value=run?1:0
    water.uniforms.swim.value=+s.swim
    wave.visible=s.swim||s.footbath
    wave.position.set(s.swim?4.5*Math.sin(t*.41):-5.68,-.152,9)
    if(wave.visible)wave.children.forEach((m,i)=>{
      const age=(t*.45+i/5)%1;m.scale.setScalar(.12+age*.72);m.material.opacity=(1-age)*.57
    })
    if(w===7&&winter()&&lid.visible){
      lid.traverse(m=>{if(!m.isMesh)return
        if(!m.userData.snow){m.material=m.material.clone();m.userData.snow=m.material.color.clone()}
        m.material.color.lerp(new T.Color(0xe6f3ff),Math.min(dt*.22,1))
      })
    }else lid.traverse(m=>{if(m.userData.snow)m.material.color.copy(m.userData.snow)})
    if(s.dry||wet())humidity=Math.min(99,Math.max(18,humidity+dt*((wet()&&!s.hood?(s.shade?.34:2.6):0)-(s.dry?5.7:0))))
    if(humidity<=18)s.dry=false
    silt=Math.min(100,silt+dt*(s.season===2?.25:.016))
    lit=toward(lit,s.session?.16:1,dt*.38)
    water.uniforms.beam.value=s.beam?lit:.08
    for(const k of lamps)light(k,Math.max(.21,lit))
    dinner.intensity=lit*(dark()?4.6:1.1);bed.intensity=dark()?1.22+lit*1.61:.19
    grill.intensity=s.grill?1.17:0
    env.patio={dark:dark(),splash:s.swim||rinse>0,grill:s.grill,cover:s.roll,stereo:s.stereo}
    lastTime+=dt
    if(lastTime>.32){lastTime=0;if(!el('page9').hidden)sync()}
    if(dirty>0){dirty-=dt;if(dirty<=0)renderer.shadowMap.needsUpdate=true;return true}
    return false
  }
  function click(k){
    if(!k.startsWith('Y9'))return false
    const id=k.slice(2)
    const action={shade:'Shade',boom:'Shade',star:'Star',table:'Star',scope:'Scope',hood:'Hood',roll:'Roll',fire:'Grill',teaL:'Drinks',teaR:'Drinks',panelL:'PanelL',panelR:'PanelR',bot:'Recall',quilt:'Throw'}[id]
    if(action)$(action).click()
    else if(/^(base|seat|back|head|foot|arm|waist)/.test(id)){side=+id.endsWith('R');panel(1)}
    else return false
    return true
  }
  sync()
  return {update,click,goodnight:away,pool:()=>({run,returning,confirmed:s.clear,ready:openPool()&&!busy()&&!s.session})}
}

