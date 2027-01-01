import {el} from './console.js'
import {cinema} from './cinema.js'
const glide=x=>x*x*(3-2*x)
const clamp=x=>Math.max(0,Math.min(1,x))
const labels=['自然醒','睡前阅读','被窝影院','浪漫时刻','深度睡眠','周末赖床']
const button=(id,title)=>'<button id="'+id+'">'+title+'</button>'
const row=(...cells)=>'<div class="row">'+cells.join('')+'</div>'
const range=(id,title,max=100,min=0)=>'<label class="window">'+title+'<input type="range" id="'+id+'" min="'+min+'" max="'+max+'"><output id="'+id+'Out"></output></label>'
const text=(id,value)=>{if(el(id).textContent!==value)el(id).textContent=value}
const mark=(id,on)=>el(id).setAttribute('aria-pressed',String(!!on))
const sides=['L','R']
export function suite({home,scene,go,get,show,say,light,clock,shade,motors,kitchen,ambient,add,camera}){
  const film=cinema(home,true)
  const lamps=[6.466,9.318].map(x=>add(x,1.244,-.53,0xffbd78,1.48))
  const aisle=add(6.29,.218,1.02,0xff8937,2.69)
  const mirror=add(5.472,1.29,3.706,0xffddaa,1.63)
  const wash=add(7.9,1.79,-.62,0xff7856,3.63)
  const values={},target={},speed={}
  const set=(k,v,rate=.83)=>{
    if(!(k in values))values[k]=0
    target[k]=v;speed[k]=rate
  }
  let mode=-1,base=4.7,tone=0,want=false,progress=0,focus=false,drive=false,hold=false,back=false,parkWait=false
  let guide=0,autoGuide=true,previous=false,last='',perfume=-1
  const meal=()=>want&&kitchen.trip
  const busy=()=>drive||progress>0||meal()
  const bench=()=>go('床尾凳')
  const mirrorView=()=>go('梳妆台')
  const act=(id,f)=>el(id).onclick=f
  const on=(k,v)=>{set(k,+v);mark(k,v)}
  const slider=(id,v,suffix)=>{
    el(id).value=v;text(id+'Out',v+suffix)
  }
  const bind=(id,unit,callback)=>{
    const input=el(id)
    input.oninput=()=>{slider(id,+input.value,unit);callback(+input.value)}
  }
  const preferences=[0,1].map(()=>({firm:1,heat:28}))
  const buttons=labels.map((v,i)=>button('rest'+i,v))
  el('page5').innerHTML='<h3>两个人的卧室<span id="sleepState"></span></h3>'+
    row(...buttons.slice(0,3))+row(...buttons.slice(3))+
    row(button('deliver','早餐送到床上'),button('breakfastMenu','选咖啡'))+
    '<h3>电动跨床桌<span id="cartState"></span></h3>'+
    row(button('summon','移到床上'),button('brake','暂停'),button('seeCart','看桌子'))+
    '<h3>窗边与灯光<span>0% 全开 · 100% 合拢</span></h3>'+
    row(button('bedView','看全景'),button('starsOn','星空顶'),button('projector','投影幕'))+
    ['南窗遮光','东窗遮光','南窗纱帘','东窗纱帘'].map((n,i)=>range('cloth'+i,n)).join('')+
    row(button('nightPath','起夜灯'),button('autoPath','自动感应'),button('dressUp','清晨梳妆'))+
    '<h3>梳妆台与收纳</h3>'+
    row(button('halo','镜灯'),button('jewels','首饰抽屉'),button('fragrance','拿香水'))+
    row(button('stool','移开凳子'),button('lid','床尾取毯'),button('wardrobe','衣柜'))+
    sides.map((s,i)=>'<h3>'+(i?'右':'左')+'侧 · '+(i?'陶红':'鼠尾草绿')+'<span id="summary'+s+'"></span></h3>'+
      row(button('look'+s,'床头特写'),button('drawer'+s,'抽屉'),button('duvet'+s,'掀被子'))+
      range('read'+s,'阅读灯')+range('head'+s,'抬背',35)+range('foot'+s,'抬腿',12)+
      range('heat'+s,'床温',36,22)+row(button('firm'+s,'软硬'),button('saveBed'+s,'记住偏好'),button('loadBed'+s,'恢复偏好'))).join('')+
    '<p>从床尾看向床头分左右。点枕头抬背，点床尾绿毯抬腿。床头四色键依次是阅读、影院、浪漫、睡眠。温度与软硬为模拟设置。</p>'
  el('dock').insertAdjacentHTML('afterend','<button id="cartQuick" hidden></button>')
  act('cartQuick',()=>{if(progress===4.26&&drive)summon();else el('brake').click()})
  el('page4').lastElementChild.insertAdjacentHTML('beforeend',row(button('bedMeal','早餐送到主卧 · 两人份')))
  function level(k,n,v,unit){
    slider(k,n,unit);set(k,v)
  }
  function adjust(s,k,n){
    const id=k+s
    if(k==='foot'&&busy())n=0
    if(k==='head'&&meal())n=Math.max(18,n)
    if(k==='heat'){preferences[s==='R'?1:0].heat=n;slider(id,n,'°C')}
    else level(id,n,n/({read:100,foot:12,head:35})[k],k==='read'?'%':'°')
  }
  function firmness(i,n){
    const s=sides[i],name=['柔软','适中','偏硬'][n]
    preferences[i].firm=n
    text('firm'+s,name+' ⇄');set('firm'+s,n-1)
  }
  function duvet(s,v){
    if(busy()&&v){say('先让跨床桌退回床尾');return}
    on('duvet'+s,v);text('duvet'+s,v?'盖被子':'掀被子')
  }
  function windowTo(i,v,rate=.47){
    if(i<2)shade(['BED','BED2'][i],v)
    else set(i===2?'south':'east',v,rate)
    slider('cloth'+i,Math.round(v*100),'%')
  }
  function ring(n){
    tone=n
    text('halo',['镜灯关','暖光','自然光','冷光'][n]+' ⇄')
    mark('halo',n)
    const c=[0,0xffb679,0xffedce,0xb9e5ff][n]
    mirror.color.set(c)
    for(const {mat} of get('HALO').lights)mat.emissive.set(c)
  }
  function jewel(v){
    on('jewels',v);if(v)on('stool',true)
  }
  function scent(i){
    perfume=i
    for(let j=0;j<3;j++)set('scent'+j,+(j===i),1.8)
    text('fragrance',i<0?'拿香水':['琥珀','玫瑰','青柚'][i]+' ⇄')
    mirrorView()
  }
  function cinemaMode(v){
    on('projector',v);speed.projector=.43
    if(v){windowTo(0,1);windowTo(1,1)}
  }
  function night(v){guide=v?12:0;mark('nightPath',v)}
  function cancel(){
    want=focus=drive=hold=back=parkWait=false;kitchen.carry(null)
    text('deliver','早餐送到床上');mark('deliver',false)
  }
  function sceneMode(n){
    if(n===5&&focus&&!back){go('床上早餐');show(5,false);return}
    if(want){if(!kitchen.ready)kitchen.stop();cancel()}
    if(perfume>=0)scent(-1)
    drive=hold=false;mode=n;night(false);ring(0)
    for(let i=0;i<6;i++)mark('rest'+i,i===n)
    clock([401,1350,1290,1230,1410,525][n])
    const [a,b,c,d]=[[.04,.27,.41,1],[1,1,.64,.68],[1,1,0,0],[.71,.78,1,1],[1,1,.13,.12],[.1,.53,.03,1]][n]
    cinemaMode(n===2)
    ;[a,b,c,d].forEach((v,i)=>windowTo(i,v,n===0?.18:.46))
    on('starsOn',n===2||n===3)
    on('lid',false);jewel(false);on('stool',false)
    for(const [i,s] of sides.entries()){
      on('drawer'+s,false);duvet(s,false)
      adjust(s,'read',n===1?i?78:0:n===3?14:0)
      adjust(s,'head',n===1?i?31:0:[8,0,34,13,0,29][n])
      adjust(s,'foot',n===2?9:n===1&&i?5:0)
    }
    go(['卧室窗边','枕边','被窝影院','星空顶','卧室','枕边'][n]);show(5,false)
    say(['让晨光慢慢进来','你先睡，我再读一会儿','窗前放映 · 落日航行','一起数星星','晚安 · 脚边感应灯待命','今天不赶时间，早餐送到床上'][n])
    if(n===5)deliver()
  }
  function deliver(){
    if(want){
      if(focus&&progress>0){
        back=true;drive=hold=false;go('跨床桌');show(5,false);say('餐桌退回床尾后收餐');return
      }
      const idle=kitchen.ready
      cancel()
      if(idle){go('双人早餐');say('餐具收好，早餐回到餐桌')}
      else say('取消送餐，继续在厨房制作')
      return
    }
    if(mode!==5||target.footL||target.footR||target.duvetL||target.duvetR||target.headL<.52||target.headR<.52){sceneMode(5);return}
    on('lid',false);drive=hold=false;parkWait=progress>0;kitchen.serve();want=true
    show(5,false);text('deliver','取消送餐');mark('deliver',true)
  }
  function summon(){
    if(want){deliver();return}
    if(!drive){
      on('lid',false)
      for(const s of sides){adjust(s,'foot',0);duvet(s,false)}
    }
    hold=false;drive=!drive;go('跨床桌');show(5,false)
  }
  act('summon',summon)
  act('seeCart',()=>go('跨床桌'))
  act('brake',()=>{hold=!hold})
  act('suite',()=>{show(5);go(meal()&&kitchen.ready?'床上早餐':'卧室')})
  act('breakfastMenu',()=>{show(4);el('cookTab3').click();go('咖啡吧');el('tasteA').scrollIntoView({block:'nearest'})})
  act('bedMeal',()=>want?show(5):deliver());act('deliver',deliver)
  labels.forEach((_,i)=>act('rest'+i,()=>sceneMode(i)))
  act('bedView',()=>go('卧室'))
  act('starsOn',()=>{on('starsOn',!target.starsOn);go('星空顶')})
  act('projector',()=>{cinemaMode(!target.projector);go('被窝影院')})
  act('nightPath',()=>{night(!guide);go('卧室')})
  act('autoPath',()=>{autoGuide=!autoGuide;mark('autoPath',autoGuide)})
  act('dressUp',()=>{
    sceneMode(4);clock(425);ring(2);on('stool',true);mirrorView()
    say('窗帘留着，镜前亮一点就好')
  })
  act('halo',()=>{ring((tone+1)%4);mirrorView()})
  act('jewels',()=>{jewel(!target.jewels);mirrorView()})
  act('stool',()=>{if(target.stool)jewel(false);on('stool',!target.stool);mirrorView()})
  act('fragrance',()=>scent(perfume===2?-1:perfume+1))
  act('lid',()=>{
    if(busy()){say('先把跨床桌停回床尾');return}
    on('lid',!target.lid);bench()
  })
  act('wardrobe',()=>{go('衣柜');el('closet')?.click()})
  for(let i=0;i<4;i++)bind('cloth'+i,'%',v=>windowTo(i,v/100))
  for(const [i,s] of sides.entries()){
    const look=()=>go(i?'右床头':'左床头')
    act('look'+s,look)
    act('drawer'+s,()=>{on('drawer'+s,!target['drawer'+s]);look()})
    act('duvet'+s,()=>{duvet(s,!target['duvet'+s]);go('枕边')})
    for(const [k,unit] of [['head','°'],['foot','°'],['read','%'],['heat','°C']]){
      bind(k+s,unit,n=>{adjust(s,k,n);if(k!=='heat')go('枕边')})
      adjust(s,k,k==='heat'?28:k==='read'?42:0)
    }
    act('firm'+s,()=>{firmness(i,(preferences[i].firm+1)%3);go('枕边')})
    act('saveBed'+s,()=>{
      const p={...preferences[i],head:+el('head'+s).value,foot:+el('foot'+s).value,read:+el('read'+s).value}
      try{localStorage.setItem('villa004.bed.'+s,JSON.stringify(p));say('记住了这一侧的睡眠偏好')}catch{say('浏览器未允许保存')}
    })
    act('loadBed'+s,()=>{
      let p
      try{p=JSON.parse(localStorage.getItem('villa004.bed.'+s))}catch{}
      if(!p){say('这一侧还没有保存偏好');return}
      for(const k of ['heat','head','foot','read'])adjust(s,k,p[k])
      firmness(i,p.firm);go('枕边')
    })
    firmness(i,1);on('drawer'+s,false);duvet(s,false)
  }
  ring(0);on('starsOn',false);cinemaMode(false);on('lid',false);on('stool',false);jewel(false)
  mark('autoPath',true);windowTo(2,0);windowTo(3,0)
  for(let j=0;j<3;j++)set('scent'+j,0)
  set('path',0)

  function click(k,s,point){
    if(k==='TOUCH'){
      const offset=point.x-(7.892+(s==='L'?-1:1)*1.554)
      sceneMode(1+Math.round(clamp((offset+.0615)/.123)*3))
    }else if(k==='READLAMP')adjust(s,'read',target['read'+s]>0?0:82)
    else if(k==='HEAD'||k==='KNEE'){
      const h=k==='HEAD',id=h?'head':'foot'
      adjust(s,id,target[id+s]>.2?0:h?32:11)
    }else if(k==='VOILE'){
      const n=s[0]==='S'?2:3
      windowTo(n,+(target[n===2?'south':'east']<.5))
    }else if(k==='SCENT')scent(+s===perfume?-1:+s)
    else if(k==='PORTRAIT')sceneMode(3)
    else if(['TRAY','TROLLEY','CASTER','LOCK'].includes(k))summon()
    else if(k==='MEAL')show(5)
    else if(k==='SKIN'){go(s==='L'?'左床头':'右床头');say('手机已放好 · 无线充电中')}
    else {
      const id={QUILT:'duvet'+s,BEDSIDE:'drawer'+s,NIGHT:'drawer'+s,GUIDE:'nightPath',LID:'lid',BENCH:'lid',
        DRESS:'halo',HALO:'halo',JEWEL:'jewels',VSTOOL:'stool',STARS:'starsOn',CANVAS:'projector',
        LENS:'projector',BEDMOVIE:'projector',CASING:'projector'}[k]
      if(!id||typeof id!=='string')return false
      el(id).click()
    }
    return true
  }
  const posOutsideSuite=p=>p.x<5||p.x>9.9||p.z< -1.28||p.z>4.8||p.y>3.1
  function update(dt,t){
    if(want&&!kitchen.trip)cancel()
    if(parkWait&&progress===0)parkWait=false
    const span=4.26
    if(meal()&&kitchen.ready&&!focus&&!parkWait){
      drive=focus=true;go('跨床桌');show(5,false);say('早安 · '+kitchen.flavors)
      text('deliver','送回床尾')
    }else if(!hold&&(!drive||values.lid<.03&&values.footL<.03&&values.footR<.03)){
      if(drive){
        const before=progress
        progress=Math.min(span,progress+Math.min(dt,.68))
        if(focus&&progress===span&&before<span){go('床上早餐');say('早餐到了 · 驻车脚撑已落下')}
      }else progress=Math.max(0,progress-Math.min(dt,.68))
    }
    if(progress===0&&back){cancel();say('餐桌已归位，餐具收好')}
    const ease=x=>glide(clamp(x))
    const shift=1.99*ease((progress-1.05)/2.84)
    const up=.345*ease((progress-.08)/.97)
    const feet=.095*(ease((progress-.71)/.32)-ease((progress-3.89)/.32))
    get('TRAY').o.position.set(0,up,-shift)
    get('TROLLEY').o.position.z=-shift
    get('LOCK').o.position.set(0,feet,-shift)
    for(const s of ['F','B']){
      const wheel=get('CASTER',s)
      wheel.o.position.z=wheel.p.z-shift;wheel.o.rotation.x=-shift/.067
    }
    get('MEAL').o.visible=focus
    if(focus){
      kitchen.carry({shift,up})
      get('MEAL').o.position.set(0,.485+up,1.99-shift)
    }
    const parked=progress===0&&!drive,arrived=progress===span&&drive
    text('cartState',hold?'已暂停':parked?'床尾 · 驻车':arrived?'床上 · 驻车':drive?shift===0?'升高桌面':'靠近床头':shift===0?'降低桌面':'退回床尾')
    text('summon',want?'收餐':drive?'退回床尾':'移到床上')
    text('brake',hold?'继续':'暂停')
    el('brake').disabled=parked||arrived
    el('cartQuick').hidden=parked||!el('drawer').hidden||posOutsideSuite(camera.position)
    text('cartQuick',arrived?'退回床尾':hold?'继续移动':'暂停移桌')
    el('summon').disabled=want&&!focus||back
    el('deliver').disabled=back
    for(const s of sides){
      el('foot'+s).disabled=busy()
      el('duvet'+s).disabled=busy()
      el('head'+s).min=meal()?18:0
    }
    text('sleepState',want?(focus?back?'正在收餐':arrived?'早餐已送达':'送餐中':kitchen.paused?'厨房已暂停':'厨房准备中'):labels[mode]||'自由调节')
    for(let i=0;i<2;i++)slider('cloth'+i,Math.round(motors[i?'BED2':'BED'].to*100),'%')
    const pos=camera.position,walking=pos.x>5.76&&pos.x<9.7&&pos.z>-.87&&pos.z<2.56&&(pos.z>1.65||pos.x<6.77||pos.x>9.01)
    if(walking&&!previous&&autoGuide&&(mode===4||+el('time').value>=1260||+el('time').value<=360))night(true)
    previous=walking
    if(guide){guide=Math.max(0,guide-dt);if(!guide)night(false)}
    set('path',+(guide>0),guide?2.6:.46)
    for(const k in target){
      if((k==='jewels'&&target.jewels&&values.stool<.89)||(k==='stool'&&!target.stool&&values.jewels>.15))continue
      const delta=target[k]-values[k]
      values[k]=Math.abs(delta)<=dt*speed[k]?target[k]:values[k]+Math.sign(delta)*dt*speed[k]
    }
    const v=k=>glide(values[k])
    const stamp=[mode,tone,focus,progress,base,...Object.values(values),...preferences.map(p=>p.heat)].join('|')
    film(v('projector')>.999,t)
    if(stamp===last)return false
    last=stamp
    ambient.intensity=base*([.61,.092,.067,.14,.021,.74][mode]??1)
    for(const [i,s] of sides.entries()){
      const obj=k=>get(k,s).o
      const f=values['firm'+s]*.018
      obj('HEAD').rotation.x=v('head'+s)*35*Math.PI/180
      obj('KNEE').rotation.x=-v('foot'+s)*Math.PI/15
      obj('MID').scale.y=1+f/.121
      for(const k of ['HEAD','KNEE','QUILT'])obj(k).position.y=get(k,s).p.y+f
      obj('QUILT').scale.z=1-.64*v('duvet'+s)
      obj('QUILT').scale.y=1+.68*v('duvet'+s)
      obj('BEDSIDE').position.z=.327*v('drawer'+s)
      const read=values['read'+s]
      lamps[i].intensity=read*1.61;light(get('READLAMP',s),read)
      const p=preferences[i]
      text('summary'+s,p.heat+'°C · '+['柔软','适中','偏硬'][p.firm])
      const led=get('SKIN',s)
      for(const {mat} of led.lights)mat.emissive.set(p.heat<27?0x6fcaff:p.heat>30?0xff7c47:0x6de8b8)
      for(const side of ['A','B']){
        get('VOILE',(i?'E':'S')+side).o.scale[i?'z':'x']=1+((i?3.21:4.04)/.54-1)*v(i?'east':'south')
      }
    }
    for(let j=0;j<3;j++)get('SCENT',String(j)).o.position.y=.18*v('scent'+j)
    get('VSTOOL').o.position.x=.308*v('stool')
    get('JEWEL').o.position.x=.284*v('jewels')
    get('LID').o.rotation.x=-1.19*v('lid')
    light(get('HALO'),tone?.91:0);mirror.intensity=tone?.89:0
    get('CANVAS').o.scale.y=1+(1/.012-1)*v('projector')
    get('LENS').o.position.y=-.342*v('projector')
    get('STARS').o.position.y=-.078*v('starsOn')
    get('STARS').o.visible=values.starsOn>0
    wash.color.set(mode===2?0x7182ff:0xff7759)
    wash.intensity=v('starsOn')*(mode===3?3.25:1.3)
    light(get('GUIDE'),v('path'));aisle.intensity=.81*v('path')
    return true
  }
  function stop(n){
    if(want)cancel()
    drive=hold=false
    if(n===3||n===0){
      mode=n===3?4:-1
      for(let i=0;i<6;i++)mark('rest'+i,mode===i)
      for(const s of sides){
        adjust(s,'head',0);adjust(s,'foot',0);adjust(s,'read',n===3?0:42)
      }
      cinemaMode(false);on('starsOn',false);ring(0);night(false)
      windowTo(2,0);windowTo(3,0)
    }
  }
  return {update,click,stop,night,ambient(value){base=value}}
}

