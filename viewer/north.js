import {requests} from './requests.js'
import {Reflector} from 'three/addons/objects/Reflector.js'
import * as T from 'three'
import {el} from './console.js'
import portrait from '../works/004-our-courtyard/source/assets/portrait.js'

const clamp=(x,lo=0,hi=1)=>Math.min(hi,Math.max(lo,x))
const move=(x,y,d)=>x+clamp(y-x,-d,d)
const ease=x=>clamp(x)**2*(3-2*clamp(x))
const at=id=>el('n'+id)
const row=(...entries)=>'<div class="row">'+entries.map(([id,text])=>'<button id="n'+id+'">'+text+'</button>').join('')+'</div>'
const title=(name,k)=>'<h3>'+name+'<span id="n'+k+'"></span></h3>'
const mark=(k,v)=>at(k).setAttribute('aria-pressed',String(!!v))
const put=(k,v)=>{if(at(k).textContent!==v)at(k).textContent=v}
const tap=(...ids)=>ids.forEach(id=>el(id).click())
export function north({get,show,go,add,current,kitchen,helper,system,scene}){
 const style=document.createElement('style')
 style.textContent=`
 #remote #dock #north{border:1px solid #9ce1c7;color:#cbf3df;font-weight:bold}
 #remote #page13 .row{margin:6px 0}#remote #page13 button{padding:0 3px}
 #page13 h3{border-top:1px solid #ffffff2e;padding-top:9px}
 #page13 #nnote{margin:9px 0 0;padding:6px 10px;color:#cbf3df;background:#06191852;border-radius:9px}
 #remote #ncard{display:flex;align-items:center;height:94px;white-space:normal;text-align:left;width:100%;margin:9px 0;gap:13px;line-height:1.65;background:linear-gradient(100deg,#eee7ff28,#cdaaff0c)}
 #ncard .portrait{height:80px;width:70px;border-radius:10px;overflow:hidden;flex:none;background:white}
 #ncard .portrait img{width:100%;height:100%;object-fit:cover;object-position:50% 0;transform:scale(1.32);transform-origin:50% 0}
 #ncard strong{display:block;font:600 16px system-ui;color:#f7e7ff}
 #nart{border:none;padding:0;border-radius:16px;background:white;cursor:zoom-out}
 #nart::backdrop{background:#081a20bc}
 #nart img{display:block;max-height:86dvh;max-width:85vw}
 #remote :is(#nread,#nharvest,#nstart0,#nstart1){color:#173c35;background:#bbdfcc}
 @media(max-width:899px){#remote:has(#page13:not([hidden])) #drawer,#remote:has(#page11:not([hidden])) #drawer{max-height:40dvh!important}}
 @media(min-width:629px) and (max-width:870px){header{top:85px!important}}
 `
 document.head.append(style)
 const page=el('page13')
 page.innerHTML=row(['tab0','健身房'],['tab1','双人温室'],['tab2','阳光房'],['tab3','知秋照料'])+
 '<div id="nview0">'+[0,1].map(i=>title((i?'乙':'甲')+' · 跑步机','speed'+i)+row(['start'+i,'开始'],['less'+i,'慢一点'],['more'+i,'快一点'],['stop'+i,'缓停'],['abort'+i,'急停 / 复位'])).join('')+
 title('划船机','rower')+row(['row0','甲划船'],['row1','乙划船'],['rest','停桨'],['side','看侧面'])+
 title('运动结束','drink')+row(['chill','开合冷柜'],['water0','甲取水'],['water1','乙取水'],['return','放回两瓶'])+
 row(['cloth','毛巾送洗'],['spa','去汤浴'],['mirror','大镜子'],['Gdoor','移门'])+'</div>'+
 '<div id="nview1">'+title('两张工作台','soil')+
 row(['plant','换盆'],['pour','浇水'],['trust','托付这一盆'],['window','气窗'],['hshade','遮阳'])+
 title('剪一枝给餐桌','bloom')+row(['red','橙红花'],['white','白花'],['table','看花瓶'],['Hdoor','移门'])+
 title('两个人的厨房','food')+row(['harvest','采两颗番茄'],['meal','继续做早餐'],['herb','剪迷迭香'],['beef','去煎牛排'])+
 row(['grow','再长一茬'],['outside','窗外看花'],['gallery','静廊'])+'</div>'+
 '<div id="nview2">'+title('四点悬挂','motion')+
 row(['up','坐起'],['mid','半躺'],['down','深躺'],['head','调头枕'],['blanket','收放毯子'])+
 row(['push','轻推'],['brake','慢停'],['read','停稳阅读'],['reset','复位'],['reduce','减少动态'])+
 row(['profile','侧面'],['eyes','我的视角'],['lines','吊点'],['hall','门外'],['Sdoor','移门'])+
 row(['veil','侧帘'],['sshade','遮阳'],['lamp','落地灯'])+
 title('只改自己的约定','who')+row(['me0','我是甲'],['me1','我是乙'],['quiet','独处'],['leave','离开'])+
 row(['lounge','客厅取水'],['south','南门内取水'])+
 '<p>独处时保留窗景。只在你指定的公共地点交接，没人来门外等。</p></div>'+
 '<div id="nview3">'+title('有需要再叫我','ai')+
 row(['tired','运动后想暖衣'],['rain','雨天回家'],['later','安静送水'],['stopAI','取消派单'])+
 row(['house','灯光与窗帘'],['task','任务簿'],['offline','暂停服务'],['resume','恢复日常'])+
 '<p>她只接受明确的委托。她负责全屋设备，私人区域需单次邀请。独处优先，急救包随时可手取。</p></div><p id="nnote" role="status"></p>'
 el('zview0').insertAdjacentHTML('afterbegin','<button id="ncard"><span class="portrait"><img alt="白龙知秋"></span><span><strong>知秋　·　全屋 AI 管家</strong>我在。需要的时候，叫我一声就好。<br>查看三维肖像　↗</span></button>'+row(['care','请她照料'],['statue','静廊落地柜'],['shell','看近照']))
 at('card').querySelector('img').src=portrait
 const art=document.createElement('dialog');art.id='nart'
 const pic=new Image();pic.alt='知秋模型近照';pic.src=portrait;art.append(pic);document.body.append(art)
 art.onclick=()=>art.close()
 const obj=k=>get(k).o
 const set=(k,x=0,y=0,z=0)=>{const {o,p}=get(k);o.position.copy(p);o.position.x+=x;o.position.z-=y;o.position.y+=z;return o}
 // Only the gym, north trees and lights are present on the reflection layer.
 const mirror=new Reflector(new T.PlaneGeometry(4.534,2.413),{color:0xb3bcb8,textureWidth:768,textureHeight:448,clipBias:.001,multisample:0})
 mirror.position.set(5.43,1.42,-12.765);mirror.rotation.y=Math.PI
 mirror.camera.layers.set(3);mirror.visible=false;scene.add(mirror)
 scene.traverse(o=>{
    if(o.isLight)o.layers.enable(3)
    if(/^(16并肩运动|16_?并肩运动|ROOF16|北窗跑台|白蜡木划船机|双瓶冷饮柜|G(b[01]|tray|cord|wheel|grip|seat|cloth|water|chill)|庭树)/.test(o.name))
      o.traverse(n=>n.layers.enable(3))
 })
 const lamp=add(-10.603,1.52,-9.548,0xffad54,3.5)
 const names=['并肩运动','双人温室','轻轻荡一会儿','白龙知秋']
 const run=[0,1].map(()=>({speed:0,target:0,lock:false,phase:0}))
 const opt={Gdoor:false,Hdoor:false,Sdoor:false,window:false,hshade:false,sshade:false,veil:false,lamp:true,head:false,blanket:true,reduce:matchMedia('(prefers-reduced-motion: reduce)').matches}
 const d=Object.fromEntries(Object.keys(opt).map(k=>[k,+opt[k]]))
 let tab=0,me=0,dirty=true,rowing=-1,rpm=0,stroke=0,wheel=0,cold=false,door=0,wet=false
 let pot=false,plant=0,pour=0,trust=false,watered=false,flower=-1,herb=false,tomatoes=false
 const bottle=[false,false],slide=[0,0]
 let theta=0,vel=0,brake=false,lean=0,pitch=0,book=0,read=false,reset=false
 const moving=()=>Math.abs(theta)+Math.abs(vel)>.0001
 function say(s){put('note',s)}
 function bind(k,fn){at(k).onclick=()=>{dirty=true;fn();sync()}}
 function open(i){
   tab=i;show(13)
   for(let j=0;j<4;j++){at('view'+j).hidden=i!==j;mark('tab'+j,i===j)}
   go(names[i]);el('drawer').scrollTop=0;dirty=true
   say(['两条跑带独立调速。换人划船前，先等滑座停稳。','左手换盆，右手采收。两颗番茄共用厨房的早餐流程。','轻推后会自然减速。上下椅前先停稳。','点「知秋」可以看她工作。'][i])
   sync()
 }
 el('north').onclick=el('tab13').onclick=()=>open(tab)
 for(let j=0;j<4;j++)bind('tab'+j,()=>open(j))
 bind('care',()=>open(3));bind('card',()=>art.showModal())
 bind('shell',()=>go('六瓣结'));bind('statue',()=>go('落地柜'))
 for(const [k,v] of Object.entries({side:'划船侧面',mirror:'健身镜',table:'餐桌插花',outside:'温室外',gallery:'静廊',profile:'秋千侧面',lines:'四点吊挂',hall:'阳光房门外'}))bind(k,()=>go(v))
 for(const k in opt)bind(k,()=>{
   opt[k]=!opt[k]
   if(k==='reduce'&&opt.reduce)brake=true
   if(k==='window'||k==='hshade')go('双人温室')
   if(k==='Sdoor')go('阳光房门外')
   if(k==='Hdoor')go('静廊')
   if(k==='Gdoor')go('双人玄关')
 })
 run.forEach((a,i)=>{
    function speed(n){
      if(a.lock||rowing===i)return say(a.lock?'先复位急停，再开始。':'先停桨，再上跑带。')
      a.target=clamp(n,0,16);go('朝北慢跑')
    }
    bind('start'+i,()=>speed(6));bind('more'+i,()=>speed(a.target+1));bind('less'+i,()=>speed(a.target-1))
    bind('stop'+i,()=>speed(0))
    bind('abort'+i,()=>{a.speed=a.target=0;a.lock=!a.lock;say(a.lock?'这台已急停。另一条跑带保持原速。':'已复位，跑带保持停止。')})
    bind('row'+i,()=>{
      if(a.speed||a.target||rowing!==-1||rpm||stroke)return say('请先停稳本人的跑带和划船机。')
      rowing=i;go('划船侧面')
    })
    bind('water'+i,()=>{bottle[i]=true;cold=true;go('冷藏饮水柜')})
    bind('me'+i,()=>{me=i;tap('zwho'+i);say('只调整自己的状态。')})
 })
 bind('rest',()=>{rowing=-1})
 bind('chill',()=>{cold=!cold;go('冷藏饮水柜')})
 bind('return',()=>{bottle.fill(false);cold=false;go('冷藏饮水柜')})
 bind('cloth',()=>{
   if(wet||window.readLaundry().loads[0].t>0)return say('这一篮正在使用，洗好后再复位。')
   tap('laundry','lugo0');wet=window.readLaundry().loads[0].play;go('湿衣交接')
 })
 el('lureset0').addEventListener('click',()=>{wet=false;dirty=true})
 bind('spa',()=>tap('bath'))
 bind('plant',()=>{if(!pour){pot=!pot;go('换盆台')}})
 function irrigate(){if(!pour&&plant===+pot){pour=3.2;go('换盆台')}}
 bind('pour',irrigate)
 function cancelCare(){trust=false;dirty=true}
 for(const id of ['zcancel','zno','zrecall','zrest'])el(id).addEventListener('click',cancelCare)
 bind('trust',()=>{
    if(!helper.ready())return say('知秋在休息，仍可自己浇水。')
    trust=!trust
    if(trust){irrigate();helper.log('花房 · 仅照看分株盆');say('只浇分株的这一盆。换盆后会再查看。')}
    else say('已收回委托。')
 })
 for(const [i,k] of ['red','white'].entries())bind(k,()=>{flower=i;go('餐桌插花')})
 bind('harvest',()=>{
    if(tomatoes||!kitchen.harvest())return say('这份早餐已有番茄。下一份先在厨房复位早餐。')
    tomatoes=true;go('两颗番茄');say('两颗番茄已采下，跟着果蔬篮到砧板。')
 })
 bind('meal',()=>tap('brunch','runMeal'))
 bind('herb',()=>{herb=true;go('迷迭香');say('已剪一枝，牛排下锅时一起放入。')})
 bind('beef',()=>{tap('brunch');if(!window.readKitchen().ovens[1].elapsed)tap('runB');else tap('trackB')})
 bind('grow',()=>{herb=tomatoes=false;flower=-1;watered=false;go('双人温室');say('新的一茬长好了。厨房的进度保留。')})
 bind('eyes',()=>go(['坐看花木','半躺看树','躺看天空'][Math.round(pitch*2)]))
 for(const [i,k] of ['up','mid','down'].entries())bind(k,()=>{reset=read=false;pitch=i*.5;if(!i){brake=true;if(moving()){reset=true;pitch=lean}}})
 bind('push',()=>{
    if(opt.reduce)return say('已减少动态。再次点「减少动态」可恢复轻推。')
    if(book||read)return say('先收书，选坐起或躺姿。')
    brake=reset=false;vel=(vel<0?-1:1)*Math.sqrt(Math.max(0,2*9.81/2.14*(Math.cos(theta)-Math.cos(.165))))
    say('轻推一次，让它自己慢慢停下来。')
 })
 bind('brake',()=>{brake=true})
 bind('read',()=>{brake=true;reset=false;read=true;go('停稳阅读')})
 bind('reset',()=>{reset=brake=true;read=false;opt.head=false;opt.blanket=true})
 bind('quiet',()=>{helper.privacy(me,!helper.quietFor(me));say(helper.quietFor(me)?'不来打扰。窗帘仍由你决定。':'已恢复你的日常。')})
 bind('leave',()=>{brake=reset=true;read=false;say('停稳后再离开。') ;exit=me})
 let exit=null
 for(const [i,k] of ['lounge','south'].entries())bind(k,()=>say(helper.pickup(me,i)?'只送到公共交接处。请在那里接杯。':'暂时无法接单。'))
 function care(fn){if(helper.ready()&&!helper.isPrivate())fn();else say('保留安静。各房间的手动控制仍可使用。')}
 bind('tired',()=>care(()=>{tap('bath');if(el('warmer').getAttribute('aria-pressed')!=='true')tap('warmer')}))
 bind('rain',()=>care(()=>tap('entry','emode1','erain','etowel')))
 bind('later',()=>{if(helper.ready()&&helper.pickup(me,0))tap('zhiqiu','ztab1','zsee');else say('交接暂缓。')})
 bind('house',()=>{show(2);go('客厅')})
 bind('task',()=>tap('zhiqiu','ztab3'))
 bind('offline',()=>{tap('zrest');say('已暂停服务，仍可手动控制。')})
 bind('stopAI',()=>{tap('zcancel');say('已取消派单。')})
 bind('resume',()=>{tap('zdaily');say('可以接单了。')})
 function sync(){
   for(const k in opt)mark(k,opt[k])
   run.forEach((a,i)=>{put('speed'+i,a.lock?'已急停':a.speed.toFixed(1)+' km/h');mark('abort'+i,a.lock);mark('row'+i,rowing===i);mark('me'+i,i===me)})
   put('rower',rowing>=0?'甲乙'[rowing]+' · 划行':rpm?'减速中':'已停稳')
   put('drink',bottle.filter(Boolean).length+' / 2 瓶')
   put('soil',pour?'浇水中':watered?'盆土湿润':pot?'已换盆':'待照料')
   put('bloom',flower===-1?'尚未采摘':['橙红花','白花'][flower])
   put('food',(tomatoes?'已采两颗':'番茄 × 2')+(herb?' · 已剪一枝':''))
   mark('trust',trust);at('cloth').disabled=wet;mark('quiet',helper.quietFor(me));mark('chill',cold)
   put('motion',moving()?brake?'慢停中':'轻荡中':book?'阅读':'已停稳')
   put('who','甲乙'[me]);put('ai',helper.ready()?'待命':'暂停')
 }
 window.readNorth=()=>({run:run.map(a=>({...a})),rowing,rpm,slide:[...slide],wet,watered,trust,flower,herb,tomatoes,theta,vel,book,lean,reduce:opt.reduce,quiet:helper.quietFor(me)})
 const sun=add(-11.38,2.31,-11.11,0xffdfb4,4),leaf=add(-7,2.53,-13.983,0xfff0cd,4),sky=add(5.33,2.25,-14.78,0xffeacc,4)
 sun.intensity=.72;leaf.intensity=1.22;sky.intensity=1.3
 function update(dt){
   mirror.visible=['健身镜','划船侧面','并肩运动','朝北慢跑','划船机','冷藏饮水柜'].includes(current()?.label)
   let change=dirty;dirty=false
   function step(x,t,k){const y=move(x,t,k*dt);if(y!==x)change=true;return y}
   for(const k in d)d[k]=step(d[k],+opt[k],1.25)
   run.forEach((a,i)=>{
     a.speed=step(a.speed,a.target,2.9)
     if(a.speed){change=true;a.phase=(a.phase+dt*a.speed/3.6)%.107}
     set('Gb'+i,0,-a.phase)
   })
   rpm=step(rpm,+(rowing>=0),rowing>=0?1.8:.51)
   if(rpm){change=true;stroke+=dt*rpm*2.45;wheel+=dt*rpm*7.2}
   else if(stroke){stroke=step(stroke,Math.ceil(stroke/(2*Math.PI))*2*Math.PI,3);if(Math.abs(Math.sin(stroke/2))<1e-5)stroke=0}
   const pull=.5-.5*Math.cos(stroke)
   set('Gseat',0,-.661*pull);set('Ggrip',0,-.734*pull);obj('Gcord').scale.z=1+.734*pull/.52;obj('Gwheel').rotation.x=wheel
   door=step(door,+(cold||slide.some((v,i)=>v&&!bottle[i])),1.48)
   set('Gchill',0,0,-.622*ease(door));obj('Gcloth').visible=!wet
   slide.forEach((v,i)=>{slide[i]=step(v,+(bottle[i]&&door===1),1.48);set('Gwater'+i,0,-.508*ease(slide[i]));obj('Gtray'+i).scale.z=1+.508*ease(slide[i])/.384})
   set('Gdoor',0,1.13*d.Gdoor);set('Hdoor',-1.28*d.Hdoor);set('Sdoor',0,1.13*d.Sdoor)
   for(let j=0;j<2;j++)obj('Hvent'+j).rotation.x=.74*d.window
   obj('ROOF17shade').scale.z=1+11.5*d.hshade;obj('ROOF18shade').scale.z=1+11.5*d.sshade
   plant=step(plant,+pot,.66);set('Hplant',0,.622*ease(plant),.226*Math.sin(Math.PI*plant))
   if(plant!==+pot)watered=false
   if(trust&&helper.ready()&&!watered&&!pour&&plant===+pot)pour=3.2
   if(pour){pour=step(pour,0,1);if(!pour)watered=true}
   const lift=ease(Math.min(pour,3.2-pour)/.82)
   set('Hcan',0,.622*plant*lift,.511*lift).rotation.x=-.22*lift
   const stream=set('Hwet',0,.622*plant,.434);stream.visible=pour>.81&&pour<2.39;stream.scale.y=3.65
   obj('Hfruit').visible=!tomatoes
   for(let j=0;j<2;j++){
      const o=set('Hbloom'+j)
      if(flower===j){o.position.set(-2.59,1.172,-1.33);o.scale.setScalar(.586)}
      else o.scale.setScalar(1)
   }
   const stem=set('Hherb')
   if(herb){
     const t=window.readKitchen().ovens[1].elapsed
     if(t<2.6)stem.position.set(-1.43,1.042,-4.67)
     else{
       const raw=obj('CUT12')
       stem.position.set(-2.606,.578,-11.899).multiply(raw.scale).add(raw.position)
       stem.position.y+=.052;stem.position.x+=.076
     }
     stem.rotation.x=1.57;stem.scale.setScalar(.31)
   }else{stem.rotation.x=0;stem.scale.setScalar(1)}
   if(moving()){
     change=true
     const n=Math.ceil(dt*120),h=dt/n
     for(let j=0;j<n;j++){
       vel-=h*(9.81/2.14*Math.sin(theta)+(brake?3.9:.174)*vel);theta+=h*vel
     }
     if(Math.abs(vel)+Math.abs(theta)<(brake?.002:.0006))theta=vel=0
   }
   if(!moving()&&(read||reset)){pitch=read?.165:0;reset=false}
   lean=step(lean,pitch,.47);book=step(book,+(read&&!moving()&&lean===pitch),1.1)
   if(exit!==null&&!moving()&&!lean&&!book){helper.privacy(exit,false);exit=null;go('静廊');change=true}
   for(const j of [0,1])obj('Sline'+j).rotation.x=theta
   const dy=2.14*Math.sin(theta),dz=2.14*(1-Math.cos(theta)),a=.77*lean
   for(const k of ['Sbody','Sthrow','Sleg','Sback','Spillow'])set(k,0,dy,dz)
   obj('Sthrow').visible=opt.blanket
   obj('Sback').rotation.x=obj('Spillow').rotation.x=a
   obj('Spillow').position.z+=.084*Math.sin(a+.328)*d.head;obj('Spillow').position.y+=.084*Math.cos(a+.328)*d.head
   obj('Sleg').rotation.x=.77*a
   set('Sarm',0,dy,dz).scale.set(.082+.918*book,.19+.81*book,1)
   set('Sbook',-1.018*book,-.12*book,.456*book+.134*Math.sin(book*Math.PI)).rotation.x=.74*book
   obj('Scurtain').scale.z=1+11.5*d.veil;lamp.intensity=d.lamp*2.04
   if(!page.hidden&&change)sync()
   return change
 }
 requests({helper,go,show,selectPerson:i=>{me=i;dirty=true}})
 return {update}
}


