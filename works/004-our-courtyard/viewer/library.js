import * as T from 'three'
import {el} from './console.js'
import {categories,titles,folio} from './folio.js'
import {climates,weather} from './weather.js'
import {discs,channels,player,soundDefaults} from './records.js'
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),smooth=t=>clamp(t)**2*(3-2*clamp(t))
const approach=(x,y,d)=>x+Math.sign(y-x)*Math.min(d,Math.abs(x-y))
function read(k,defaultValue){try{return JSON.parse(localStorage.getItem('west7.'+k))??defaultValue}catch{return defaultValue}}
function save(k,data){try{localStorage.setItem('west7.'+k,JSON.stringify(data));return true}catch{return false}}
const modes=['清晨阅读','双人共读','雨天书房','黑胶时光','深度专注','午后小憩','冬日壁炉','靠近一点']
const drinks=['美式','拿铁','热可可','伯爵红茶','茉莉花茶','蜂蜜柠檬']
const poseNames=['直坐','舒适阅读','懒人','午睡','看雨']
const names=['场景','天气','声音','唱片','读书','躺椅','茶吧','工作']
const btn=(id,title)=>'<button id="lib'+id+'">'+title+'</button>'
const row=(...b)=>'<div class="row">'+b.join('')+'</div>'
const grid=(k,list,n=2)=>list.map((name,i)=>i%n?'':row(...list.slice(i,i+n).map((q,j)=>btn(k+(j+i),q)))).join('')
const range=(id,label)=>'<label class="window">'+label+'<input type="range" id="lib'+id+'" min="0" max="100"><output id="lib'+id+'O"></output></label>'
const $=k=>el('lib'+k)
const label=(k,v)=>{if($(k).textContent!==v)$(k).textContent=v}
const on=(k,v)=>$(k).setAttribute('aria-pressed',String(!!v))
const set=(k,v)=>{$(k).value=v;label(k+'O',v)}
const bind=(k,fn)=>$(k).onclick=fn
function panel(){
  const css=document.createElement('style')
  css.textContent=`
  #remote #page7{font-size:12px}
  #remote #page7 .row{margin:5px 0}
  #remote #page7 button{padding:0 4px}
  #remote #page7 .tabs button {height:29px;color:#ffe1ab;background:#0d1b1e}
  #remote #page7 .tabs button[aria-pressed=true],#remote #page7 .prime{color:#233933;background:#ffc984;font-weight:600}
  #remote #libImm,#remote #libMode2{background:#ffdb97;color:#213c34;font-weight:bold}
  #remote #page7 .window{height:29px}
  #remote #libNote {background:#f7e4bc;color:#604331;width:100%;border-radius:8px;padding:8px;box-sizing:border-box;cursor:text}
  #remote #page7 h3{margin-top:10px}
  #remote #libJackets{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
  #remote #libJackets button{font-size:11px;white-space:normal;height:86px;line-height:15px;border:1px solid #ffffff28}
  #remote #libJackets button[aria-pressed=true]{outline:2px solid #f8c675}
  #libJackets i{display:block;margin:0 auto 5px;width:44px;height:44px;background:radial-gradient(circle at var(--pos) 50%,#ffebbd 0 7%,transparent 8% 22%,#f5c880 23% 25%,transparent 26% 33%,#e09d56 34% 41%,transparent 42%),linear-gradient(146deg,var(--tone),#081c25);border:1px solid #fff4}
  #libBadge{font:12px system-ui;color:#f9da9f;padding:6px 2px}
  @media(max-width:420px){#remote #dock{font-size:11px}#remote #dock button{font-size:11px}#remote #dock #toggle{flex:1.42}#remote #page7 button{font-size:11px}}
  `
  document.head.append(css)
  const parts=[
    '<h3>雨落书页<span>西窗 · 双人书房</span></h3>'+grid('Mode',modes)+row(btn('Imm','躺下听雨 · 沉浸阅读'),btn('Album','翻开《我们的家》'))+row(btn('Keep','保存此刻'),btn('Recall','恢复收藏'),btn('Leave','留灯离开'))+'<p>沉浸时按 ← → 或轻触书页两侧翻页。按 H 或轻触上方恢复界面。</p>',
    '<h3>全屋天气<span>天气和时间可以分开调</span></h3>'+grid('Sky',climates,4)+range('Wind','风力')+range('Rain','降水量')+row(btn('Window','推拉门'),btn('Drape','书房窗帘'),btn('West','去木廊'))+row(btn('View','躺着看雨'),btn('Yard','去露台'),btn('Dusk','傍晚'),btn('Day','白天'))+'<p>雨声跟随开窗、距离和耳机变化。落雪会渐渐铺上树梢。切换到声音页可以单独调节。</p>',
    row(btn('Audio','启用声音'),btn('Phones','戴上耳机'),btn('Play','播放唱片'))+channels.map((v,i)=>range('Vol'+i,v)).join('')+row(btn('Calm','纯雨声'),btn('Creek','山涧清晨'),btn('Hearth','炉边夜话'))+row(btn('SaveMix','记住混音'),btn('Restore','载入混音'),btn('Quiet','全部静音')),
    '<h3>胡桃木唱片柜<span id="libTrack"></span></h3><div id="libJackets">'+discs.map((n,i)=>btn('Disc'+i,'<i style="--pos:'+(29+7*i)+'%;--tone:'+['#315770','#c37232','#397358','#a03821','#886791','#c69b59','#3b9484'][i]+'"></i>'+n)).join('')+'</div><progress id="libSeek" max="1"></progress>'+row(btn('Start','播放'),btn('Cover','防尘罩'),btn('Needle','看唱针'),btn('Cab','全景'))+range('Volume','唱片音量')+'<p>第一张只收录雨声。唱片播完，唱臂自动归位。</p>',
    '<h3>藏书墙<span id="libCurrent"></span></h3>'+grid('Book',categories,4)+row(btn('Prev','上一页'),btn('Read','近看书页'),btn('Next','下一页'))+row(btn('Mark','夹书签'),btn('Resume','读到这里'),btn('Return','归还'),btn('Wall','看书墙'))+range('Angle','托板倾角')+range('High','阅读高度')+range('Far','阅读距离')+row(btn('Hidden','拉动暗红书脊'),btn('Ladder','移动滑梯'))+'<p>书签自动保存在本机。双人合座时共用左边的书，分开时各自阅读。</p>',
    grid('Pos',poseNames,3)+row(btn('Join','靠近一点'),btn('Throw','盖毛毯'),btn('Linen','毛毯柜'))+range('Rest','靠背')+range('Head','头枕')+range('Leg','腿托')+range('Light','阅读灯')+row(btn('Heat','加热'),btn('Massage','按摩'),btn('Turn','向窗转动'))+row(btn('Mem','记住姿势'),btn('Load','恢复姿势'),btn('Chairs','看躺椅'))+row(btn('Fire','壁炉'),btn('Glow','看炉火')),
    '<h3>今日茶单<span id="libTea"></span></h3>'+grid('Cup',drinks,3)+row(btn('Brew','为这个座位冲泡'),btn('Two','准备两杯'))+row(btn('Milk','牛奶冷柜'),btn('Towel','茶巾抽屉'),btn('Hot','杯座保温'))+row(btn('Cups','收回杯子'),btn('Bar','看茶吧'),btn('Sit','回座位')),
    '<h3>双人工作岛<span id="libTimer"></span></h3>'+range('Work','升降高度')+row(btn('PC','笔记本'),btn('Pen','文具抽屉'),btn('Printer','抽拉打印机'))+row(btn('Focus','专注 25 分钟'),btn('Break','休息 5 分钟'),btn('Stop','结束'))+'<h3>留给对方的话</h3><input id="libNote" maxlength="48" placeholder="写在软木板上的一句话">'+row(btn('Pin','钉上便签'),btn('Board','看留言板'),btn('Table','回书桌'))
  ]
  el('page7').innerHTML='<div class="tabs">'+grid('Tab',names,4)+'</div><div id="libChoose">'+row(btn('L','左 · 焦糖'),btn('R','右 · 松绿'))+'</div>'+parts.map((s,i)=>'<div id="libPage'+i+'" hidden>'+s+'</div>').join('')+'<div id="libBadge"></div>'
}
export function library(api){
  panel()
  const {get,scene,go,show,say,light,add,camera,current,shade,clock,ctrl,renderer}=api
  const wx=weather(api),tags=['L','R'],pts=[add(-11.4,1.49,-4.58,0xffca8a,2.86),add(-11.4,1.49,-6.9,0xffca8a,2.86)]
  const flame=add(-11.34,.73,-7.69,0xff8835,3.56),path=add(-15.6,1,-6,0xff9b48,4.7)
  const seat=()=>({rest:24,head:36,leg:24,heat:false,massage:false,turn:false,light:67,throw:false,work:0,pc:true,pen:false,hot:true,book:true,angle:50,high:50,far:50,cup:1,served:false})
  const s={weather:0,wind:29,wet:70,window:false,drape:false,fire:false,join:false,linen:false,vol:[...soundDefaults],phones:false,disc:5,muted:false,chairs:[seat(),seat()],cover:false,printer:false,towel:false,milk:false,secret:false,ladder:0}
  let side=0,tab=0,mode=-1,flipAt=-1,focus=0,brewing=0,order=[],immersed=false,glide=0,openBook=0,draw=0,wasInside=false,tidy=false
  const books=tags.map((tag,i)=>folio(scene,tag,(id,p)=>save('page'+i+'-'+id,p)))
  const decks=player(camera,s,()=>{s.cover=true;sync()})
  const active=()=>s.chairs[side],idx=()=>s.join?0:side,bk=()=>books[idx()]
  books[0].select(7,read('page0-7',0));books[1].select(0,read('page1-0',0))
  const bp=Object.create(null)
  function slide(k,want,speed,dt,initial=0){return bp[k]=approach(bp[k]??initial,+want,speed*dt)}
  function showPanel(n){tab=n;names.forEach((_,i)=>{$('Page'+i).hidden=i!==n;on('Tab'+i,i===n)});$('Choose').hidden=n<4;el('drawer').scrollTop=0;sync()}
  function sync(){
    const ch=active()
    tags.forEach((tag,i)=>on(tag,side===i))
    modes.forEach((_,i)=>on('Mode'+i,mode===i))
    climates.forEach((_,i)=>on('Sky'+i,s.weather===i))
    discs.forEach((_,i)=>on('Disc'+i,s.disc===i))
    categories.forEach((_,i)=>on('Book'+i,bk().id===i&&s.chairs[idx()].book))
    drinks.forEach((_,i)=>on('Cup'+i,ch.cup===i))
    channels.forEach((_,i)=>set('Vol'+i,s.vol[i]))
    for(const k of ['Rest','Head','Leg','Light','Work','Angle','High','Far'])set(k,(tab===4?s.chairs[idx()]:ch)[k.toLowerCase()])
    set('Rain',s.wet);set('Wind',s.wind);set('Volume',s.vol[0])
    for(const k of ['Window','Fire','Join','Linen','Cover','Phones','Milk','Towel','Printer','Drape','Quiet'])on(k,k==='Quiet'?s.muted:s[k.toLowerCase()])
    for(const k of ['Throw','Heat','Massage','Turn','PC','Pen','Hot'])on(k,ch[k.toLowerCase()])
    label('Audio',decks.enabled&&!s.muted?'静音':'启用声音');label('Window',s.window?'关上西窗':'推开西窗')
    label('Join',s.join?'分开坐':'靠近一点');label('Play',decks.play?'暂停唱片':'播放唱片');label('Start',decks.play?'暂停':'播放')
    label('Current','《'+titles[bk().id]+'》 '+(bk().page+1)+' / '+(bk().id===7?8:3))
    label('Track',discs[s.disc]);label('Badge',climates[s.weather]+'　·　'+(s.join?'并肩':'双座')+'　·　'+(decks.enabled&&!s.muted?(decks.play?discs[s.disc]:'环境音'):'静音'))
    draw=2
  }
  function slider(id,fn){$(id).oninput=e=>{const n=+e.target.value;fn(n);set(id,n);draw=1}}
  function listen(){decks.enable();s.muted=false}
  function pickDisc(i){s.cover=true;decks.request(i);sync()}
  const toggle=()=>{decks.toggle();s.cover=true;sync()}
  function chooseWeather(w,adjust=true){
    s.weather=w
    if(adjust){
      listen()
      s.vol.splice(1,5,...[[0,0,0,38,35],[0,0,0,25,16],[48,29,0,18,4],[76,62,33,22,0],[0,32,0,51,21],[0,0,0,28,14],[0,0,0,24,0],[0,0,0,8,0]][w])
      if(w===5)clock(1080);if(w===6)clock(1290)
    }
    sync()
  }
  function open(id,close=false){
    const i=idx();s.chairs[i].book=true
    books[i].select(id,read('page'+i+'-'+id,0));openBook=1;flipAt=id
    if(close)closeRead();else go('藏书墙')
    sync()
  }
  function turn(d){
    if(!s.chairs[idx()].book)return
    if(bk().flip(d)){decks.flip();sync()}
    else say(d>0?'翻到最后一页了':'这是第一页')
  }
  function closeRead(){
    s.chairs[idx()].book=true
    go('翻书');show(7,false);glide=0;sync()
  }
  function prepare(ids){
    order=ids;brewing=5.4
    ids.forEach(i=>s.chairs[i].served=false);listen();go('茶吧')
    sync()
  }
  function apply(n){
    mode=n;tidy=false;immersed=false;glide=0;s.join=n===7;s.fire=n===6||n===7;s.drape=false;shade('READ',0)
    clock([422,890,1010,1100,604,822,1074,1136][n])
    chooseWeather([0,1,2,5,1,4,7,2][n])
    s.window=[0,1,5].includes(n);s.vol[6]=s.fire?29:0
    s.chairs.forEach((a,i)=>Object.assign(a,{rest:[17,34,52,50,8,92,55,57][n],leg:n===4?0:n===5?100:84,heat:n>=6,throw:n>=5,turn:false,light:n===5?5:n===4?21:66,book:![3,4,5].includes(n),served:![4,5].includes(n),work:n===4?58:0,pc:n===4}))
    if(n===4){if(decks.play)decks.toggle();focus=Date.now()+1500000}
    else{focus=0;pickDisc([2,1,5,1,4,4,3,5][n])}
    if(n===7){side=0;books[0].select(7,read('page0-7',0))}
    go(['躺椅视角','阅读躺椅','躺椅视角','唱机','写字桌','阅读躺椅','书房壁炉','阅读躺椅'][n])
    show(7,false);sync();say(modes[n]+' · '+climates[s.weather])
  }
  function leave(sleep=false){
    if(decks.play)decks.toggle()
    if(sleep){s.muted=true;s.window=false;s.fire=false;s.chairs.forEach(a=>{a.light=0;a.heat=a.massage=false})}
    tidy=true;glide=0;immersed=false;mode=-1;sync()
  }
  el('library').onclick=()=>{go('书房');show(7);showPanel(0)}
  names.forEach((_,i)=>bind('Tab'+i,()=>showPanel(i)))
  modes.forEach((_,i)=>bind('Mode'+i,()=>apply(i)))
  tags.forEach((k,i)=>bind(k,()=>{side=i;sync()}))
  bind('Imm',()=>{
    if(mode<0)apply(2)
    if(!decks.play)pickDisc(s.disc)
    s.chairs[idx()].book=true;s.chairs[idx()].served=true;s.chairs[idx()].leg=96
    go('躺椅视角');show(7,false);glide=1;immersed=true;document.body.classList.add('clean')
  })
  bind('Album',()=>{side=0;open(7,true)})
  bind('Leave',()=>{leave(true);s.chairs[0].light=11;show(7,false);go('客厅')})
  bind('Keep',()=>say(save('memory',{s,minute:api.time(),play:decks.play,ids:books.map(b=>[b.id,b.page])})?'已收藏此刻':'当前浏览器不允许保存'))
  bind('Recall',()=>{const mem=read('memory');if(!mem)return say('先保存一次喜欢的组合')
    Object.assign(s,mem.s);clock(mem.minute);shade('READ',+s.drape);books.forEach((b,i)=>b.select(...mem.ids[i]));mode=-1
    decks.enable();if(mem.play)pickDisc(s.disc);else if(decks.play)decks.toggle()
    go('阅读躺椅');sync()})
  climates.forEach((_,i)=>bind('Sky'+i,()=>chooseWeather(i)))
  slider('Wind',v=>s.wind=v);slider('Rain',v=>{s.wet=v;s.vol[1]=v;sync()})
  bind('Drape',()=>{s.drape=!s.drape;shade('READ',+s.drape);sync()})
  bind('Dusk',()=>clock(1080));bind('Day',()=>clock(785))
  for(const [k,name] of Object.entries({West:'溪桥',View:'躺椅视角',Yard:'大露台',Cab:'黑胶柜',Needle:'唱机',Glow:'书房壁炉',Chairs:'阅读躺椅',Wall:'藏书墙',Bar:'茶吧',Sit:'阅读躺椅',Board:'留言板',Table:'写字桌'}))bind(k,()=>{go(name);show(7,false)})
  bind('Audio',()=>{if(!decks.enabled||s.muted)listen();else s.muted=true;sync()})
  bind('Quiet',()=>{s.muted=true;sync()})
  bind('Play',toggle);bind('Start',toggle)
  channels.forEach((_,i)=>slider('Vol'+i,n=>{listen();s.vol[i]=n;sync()}))
  slider('Volume',n=>{listen();s.vol[0]=n;sync()})
  discs.forEach((_,i)=>bind('Disc'+i,()=>{go('唱机');pickDisc(i)}))
  bind('SaveMix',()=>say(save('mix',s.vol)?'混音已记住':'无法保存'))
  bind('Restore',()=>{listen();s.vol=read('mix',[...soundDefaults]);sync()})
  ;[[0,71,34,0,0,0,0,0],[0,0,0,0,59,33,0,18],[39,0,0,0,6,0,64,37]].forEach((v,i)=>bind(['Calm','Creek','Hearth'][i],()=>{listen();s.vol=[...v];if(i===2){s.fire=true;pickDisc(3)}sync()}))
  categories.forEach((_,i)=>bind('Book'+i,()=>open(i)))
  bind('Prev',()=>turn(-1));bind('Next',()=>turn(1));bind('Read',closeRead)
  bind('Mark',()=>say(save('mark'+idx(),[bk().id,bk().page])?'夹好了书签':'无法保存'))
  bind('Resume',()=>{bk().select(...read('mark'+idx(),[7,0]));closeRead()})
  bind('Return',()=>{s.chairs[idx()].book=false;openBook=0;flipAt=-1;go('藏书墙');sync()})
  bind('Hidden',()=>{s.secret=!s.secret;flipAt=s.secret?2:-1;s.ladder=0;go('时光抽屉');show(7,false);sync()})
  bind('Ladder',()=>{s.ladder=(s.ladder+1)%4;go('藏书墙');sync()})
  for(const k of ['Angle','High','Far','Rest','Head','Leg','Light','Work'])slider(k,v=>{
    if(k==='Work')go('写字桌')
    const a=['Angle','High','Far'].includes(k)?s.chairs[idx()]:active();a[k.toLowerCase()]=v
  })
  for(const k of ['Heat','Massage','Turn','Throw','Hot','PC','Pen'])bind(k,()=>{
    const key=k.toLowerCase();active()[key]=!active()[key]
    if(k==='PC'||k==='Pen')go('写字桌')
    if(k==='Turn'&&s.join)s.join=false
    sync()
  })
  for(const k of ['Window','Fire','Linen','Cover','Join','Milk','Towel','Printer','Phones'])bind(k,()=>{
    const key=k.toLowerCase();s[key]=!s[key]
    if(k==='Join'){s.chairs.forEach(a=>{a.turn=false});go('阅读躺椅')}
    if(k==='Fire'){listen();s.vol[6]=s.fire?46:0;go('书房壁炉')}
    if(k==='Linen')go('书房壁炉')
    if(k==='Milk'||k==='Towel')go('茶吧')
    if(k==='Printer')go('留言板')
    if(k==='Phones')listen()
    sync()
  })
  poseNames.forEach((_,i)=>bind('Pos'+i,()=>{const [rest,head,leg]=[[0,15,0],[33,51,76],[67,52,91],[96,0,100],[41,69,86]][i];Object.assign(active(),{rest,head,leg,turn:i===4&&!s.join});go('阅读躺椅');sync()}))
  bind('Mem',()=>{save('seat'+side,active());say('记住了这个座位的设置')})
  bind('Load',()=>{Object.assign(active(),read('seat'+side,seat()));sync()})
  drinks.forEach((_,i)=>bind('Cup'+i,()=>{active().cup=i;sync()}))
  bind('Brew',()=>prepare([side]));bind('Two',()=>prepare([0,1]));bind('Cups',()=>{brewing=0;s.chairs.forEach(a=>a.served=false);sync()})
  bind('Focus',()=>{focus=Date.now()+1500000;go('写字桌')});bind('Break',()=>{focus=Date.now()+300000;go('溪桥')});bind('Stop',()=>{focus=0})


  const keepsake=document.createElement('canvas');keepsake.width=512;keepsake.height=320
  const ink=keepsake.getContext('2d');ink.fillStyle='#fff3cf';ink.fillRect(0,0,512,320)
  ink.fillStyle='#8a391c';ink.font='bold 30px Microsoft YaHei';ink.fillText('给一起造房子的人',39,65)
  ink.fillStyle='#3b483b';ink.font='25px Microsoft YaHei'
  ink.fillText('灯塔留着灯，棋盘留着下一步。',39,131)
  ink.fillText('现在，也给你留好了窗边的位置。',39,183)
  ink.font='21px Microsoft YaHei';ink.fillText('十二月的最后一天',39,261)
  const letterTex=new T.CanvasTexture(keepsake);letterTex.colorSpace=T.SRGBColorSpace
  const letter=new T.Mesh(new T.PlaneGeometry(.303,.18),new T.MeshBasicMaterial({map:letterTex}))
  letter.rotation.x=-Math.PI/2;letter.position.set(-8.501,.289,-8.25)
  get('LIBSECRET').o.add(letter)
  const note=document.createElement('canvas');note.width=640;note.height=308
  const tex=new T.CanvasTexture(note);tex.colorSpace=T.SRGBColorSpace
  const paper=new T.Mesh(new T.PlaneGeometry(.837,.404),new T.MeshBasicMaterial({map:tex}))
  paper.rotation.y=-Math.PI/2;paper.position.set(-5.267,1.404,-5.968);scene.add(paper)
  function pin(){
    const g=note.getContext('2d')
    g.fillStyle='#f6d9a2';g.fillRect(0,0,640,308);g.fillStyle='#85412a';g.font='bold 27px "Microsoft YaHei"';g.fillText('给你留了一盏灯',46,54)
    g.fillStyle='#33342e';g.font='30px "Microsoft YaHei"'
    const words=Array.from($('Note').value);for(let j=0;j<3;j++)g.fillText(words.slice(j*16,j*16+16).join(''),48,124+j*57)
    tex.needsUpdate=true;draw=1
  }
  $('Note').value=read('note','我在西窗等你。茶泡好了。');pin()
  bind('Pin',()=>{pin();save('note',$('Note').value);go('留言板');say('便签已钉好')})
  function interact(k,who){
    if(!k.startsWith('LIB'))return false
    if(tags.includes(who))side=tags.indexOf(who)
    if(k==='LIBPULL'){if(who==='2')$('Hidden').click();else open(+who,true);return true}
    const action={DOOR:'Window',CUP:'Hot',COVER:'Cover',LP:'Start',TONE:'Start',PEN:'Pen',PC:'PC',LADDER:'Ladder',GRIND:'Two',POT:'Two',SECRET:'Hidden',MILK:'Milk',TOWEL:'Towel',EMBER:'Fire',QUILT:'Throw',LINEN:'Linen',PRINT:'Printer',TABLE:'Join'}[k.slice(3)]
    if(action)$(action).click()
    else if(k==='LIBBOOK'){if(current().label==='翻书')turn(1);else closeRead()}
    else{show(7);showPanel(k==='LIBWORK'?7:5)}
    return true
  }
  const hit=e=>{
    if(!immersed||!document.body.classList.contains('clean')||e.clientY<innerHeight*.28)return
    e.stopImmediatePropagation();turn(e.clientX<innerWidth/2?-1:1)
  }
  renderer.domElement.addEventListener('click',hit,true)
  addEventListener('keydown',e=>{
    if(e.target.closest('input,textarea,select'))return
    if(e.code==='Escape'&&immersed){document.body.classList.remove('clean');immersed=false;glide=0}
    if((immersed||current().label==='翻书')&&['ArrowLeft','ArrowRight'].includes(e.code)){e.preventDefault();turn(e.code==='ArrowLeft'?-1:1)}
  },true)
  const parts=(name,tag)=>get('LIB'+name,tag)
  const restore=(key,tag)=>{
    const it=parts(key,tag),o=it.o;o.position.copy(it.p);o.rotation.set(0,0,0);o.scale.setScalar(1);o.visible=true;return o
  }
  const colorCups=tags.map(tag=>{
    const materials=[]
    parts('CUP',tag).o.traverse(m=>{if(m.isMesh&&m.material.name==='d99b66'){m.material=m.material.clone();materials.push(m.material)}})
    return materials
  })
  // Recompute both brass links from the moving seat to the underside of the page.
  const metal=new T.MeshStandardMaterial({color:0xd69d5a,metalness:.55,roughness:.27})
  const brassArms=tags.map(()=>Array.from({length:6},(_,i)=>{
    const m=new T.Mesh(i%2?new T.SphereGeometry(.021,12,8):new T.CylinderGeometry(.009,.009,1,10),metal)
    scene.add(m);return m
  }))
  function positionArm(i,points,f){
    brassArms[i].forEach((m,n)=>{
      m.visible=f>.03
      const a=points[n>>1],b=points[(n>>1)+1]
      if(n%2){m.position.copy(b);m.scale.setScalar(f)}
      else{m.position.copy(a).lerp(b,.5);m.scale.set(f,a.distanceTo(b),f);m.quaternion.setFromUnitVectors(axis,new T.Vector3().subVectors(b,a).normalize())}
    })
  }
  const steam=tags.map(()=>Array.from({length:9},()=>{
    const m=new T.Mesh(new T.SphereGeometry(.012,7,5),new T.MeshBasicMaterial({color:0xffebc9,transparent:true,opacity:.12,depthWrite:false}));scene.add(m);return m
  }))
  const eye=new T.Vector3(),aim=new T.Vector3(),v=new T.Vector3(),pivot=new T.Vector3(),rot=new T.Vector3()
  const axis=new T.Vector3(0,1,0)
  function look(at,target){
    camera.position.copy(at);ctrl.target.copy(at).addScaledVector(target.sub(at).normalize(),.045);ctrl.update()
  }
  function update(dt,t,reset){
    if(!document.body.classList.contains('clean')){immersed=false;glide=0}
    let tag=current().label
    const inside=camera.position.x< -5&&camera.position.x> -14.5&&camera.position.z< -2.97&&camera.position.y<3.3
    if(inside&&!wasInside)tidy=false
    if(wasInside&&!inside)tidy=true
    wasInside=inside
    const win=smooth(slide('window',s.window,.56,dt))
    restore('DOOR').position.z-=1.34*win
    wx(s,api.system.live?dt:0,t,win,api.time(),reset)
    const vu=decks.update(dt,win)
    const tucked=smooth(slide('tuck',s.join||bp.join>0,1.16,dt))
    const join=smooth(slide('join',s.join&&tucked>.99,.57,dt))
    const table=restore('TABLE');table.scale.setScalar(1-.99*tucked);table.visible=tucked<.995
    const ember=restore('EMBER');ember.visible=s.fire;ember.scale.y=1+.12*Math.sin(7*t)+.21*Math.sin(11*t)
    flame.intensity=s.fire?3.7*ember.scale.y:0;path.intensity=api.time()>1050||api.time()<420?3.38:.34
    const lid=smooth(slide('cover',s.cover||decks.loading>0,.77,dt))
    restore('COVER').rotation.x=1.19*lid
    const u=smooth(slide('tone',decks.play&&decks.loading<.85,1.1,dt))
    const needle=restore('TONE');needle.rotation.y=(.404+.382*decks.progress)*u;needle.position.y+=.032*Math.sin(u*Math.PI)
    const disc=restore('LP'),lift=Math.sin(Math.PI*clamp((2.01-decks.loading)/1.29))
    disc.rotation.y=decks.spin;disc.position.x+=lift*.401;disc.position.y+=lift*.215
    restore('SLEEVE').position.y+=lift*.166
    restore('VOL').rotation.z=-2.54*(s.vol[0]/50-1)
    $('Seek').value=decks.progress
    for(const [i,seatTag] of tags.entries())restore('VU',seatTag).rotation.z=.62-Math.min(1.26,vu*(i?1.09:.93))
    if(brewing>0){
      const old=brewing;brewing=Math.max(0,brewing-dt)
      if(old>=3.65&&brewing<3.65)decks.pour()
      if(!brewing){order.forEach(i=>s.chairs[i].served=true);go('阅读躺椅');say('热饮送到杯座')}
    }
    const b=5.4-brewing,fill=order[0]||0,offset=fill?0:-.542
    label('Tea',brewing?(b<1.12?'准备中':b<4.2?'正在冲泡':'送往窗边'):drinks[active().cup])
    const pot=restore('POT'),pour=restore('POUR'),h=smooth((b-.72)/.94)-smooth((b-3.85)/1.18)
    pot.position.add(v.set((.475+offset)*h,.164*h,-.129*h));pot.rotation.z=-.575*(smooth((b-1.51)/.51)-smooth((b-3.54)/.36))
    pour.position.x+=offset;pour.scale.y=19.5*(smooth((b-1.73)/.32)-smooth((b-3.39)/.23));pour.visible=pour.scale.y>.03
    restore('GRIND').rotation.y=b<1.38&&s.chairs[fill].cup<2?b*9.11:0
    if(focus&&focus<Date.now()){say('这一段时间到了，起来舒展一下吧');focus=0}
    const left=Math.max(0,Math.ceil((focus-Date.now())/1000));label('Timer',focus?Math.floor(left/60)+'分 '+left%60+'秒':'自由时间')
    restore('CLOCK').rotation.x=api.time()/60*Math.PI*2+t*.001745
    restore('HOUR').rotation.x=api.time()/720*Math.PI*2
    restore('LADDER').position.x=slide('ladder',s.ladder*1.166,.91,dt)
    openBook=Math.max(0,openBook-dt*.41)
    for(let j=0;j<8;j++)restore('PULL',String(j)).position.z+=.22*smooth(slide('pull'+j,flipAt===j&&(s.secret||openBook>0),1.36,dt))
    restore('SECRET').position.z+=.391*smooth(slide('secret',s.secret,.81,dt))
    restore('LINEN').position.z+=.373*smooth(slide('linen',s.linen,.91,dt))
    restore('TOWEL').position.z-=.351*smooth(slide('towel',s.towel,1.18,dt))
    restore('PRINT').position.x-=.442*smooth(slide('printer',s.printer,1.28,dt))
    const milk=restore('MILK'),mr=-1.54*smooth(slide('milk',s.milk,.78,dt))
    milk.position.set(-8.946,0,-3.796).add(v.set(.306,0,0).applyAxisAngle(axis,mr));milk.position.y=0;milk.rotation.y=mr
    // The glass-door pivot was exported in world space.
    milk.position.sub(v.set(-8.64,0,-3.796).applyAxisAngle(axis,mr))
    for(const [i,seatTag] of tags.entries()){
      const a=s.chairs[i],sign=i?1:-1,dy=sign*.49*join,cy=-5.73-sign*.926
      const shift=sign*.154*smooth(slide('swivel'+i,a.turn&&!s.join,.66,dt))
      const back=slide('rest'+i,a.rest/100,.47,dt)*.878,leg=slide('leg'+i,a.leg/100,.63,dt)*.64
      const base=slide('work'+i,a.work*.004,.24,dt)
      const chair=(k)=>{
        const o=restore(k,seatTag)
        pivot.set(-11.22,0,cy)
        o.position.sub(pivot).applyAxisAngle(axis,shift).add(pivot);o.position.z+=dy
        o.rotation.order='YXZ';o.rotation.y=shift
        return o
      }
      chair('SEAT')
      const arm=chair('INSIDE');arm.position.y-=.33*tucked;arm.visible=tucked<.99;arm.scale.setScalar(1-.986*tucked)
      const rest=chair('REST'),head=chair('HEAD');head.rotation.z=rest.rotation.z=-back
      head.position.y+=(a.head-36)*.0018
      if(a.massage){rest.position.y+=.006*Math.sin(22*t);rest.position.x+=.003*Math.sin(18*t)}
      chair('HEAT').visible=a.heat
      const blanket=chair('QUILT');blanket.scale.x=.04+.96*smooth(slide('throw'+i,a.throw,1.2,dt));blanket.visible=blanket.scale.x>.05
      const foot=chair('LEG');foot.rotation.z=-leg;foot.position.y-=.052*leg
      const value=(tidy?.1:a.light/100)
      chair('LIGHT');light(parts('LIGHT',seatTag),value*1.38)
      pts[i].intensity=value*1.23;pts[i].position.z=cy+dy-sign*.364
      const cup=restore('CUP',seatTag),serve=smooth(slide('serve'+i,a.served,.45,dt))
      const cx=-7.88+.271*sign
      v.set(-11.587,0,cy-.494*sign).sub(pivot).applyAxisAngle(axis,shift).add(pivot)
      cup.position.x=(v.x-cx)*serve;cup.position.z=(v.z+dy+3.457)*serve;cup.position.y=.37*Math.sin(serve*Math.PI)-.146*serve
      colorCups[i].forEach(m=>m.color.set([0x472512,0xd9a36d,0x874123,0xb86b23,0xc8bf64,0xe9bf39][a.cup]))
      steam[i].forEach((m,j)=>{
        const f=(t*.55+j/9)%1;m.visible=(a.hot&&serve>.96)||(brewing>0&&b>1.79&&order.includes(i))
        m.position.set(cx+cup.position.x+.016*Math.sin(f*6+j),1.02+cup.position.y+.17*f,cup.position.z-3.457+.014*Math.cos(f*7))
        m.scale.setScalar(.43+f);m.material.opacity=.17*(1-f)
      })
      const book=chair('BOOK'),boom=chair('ARM'),spread=i?0:.436*join
      const angle=.78+(a.angle-50)*.007
      const out=smooth(slide('open'+i,a.book&&(!i||join<.32),1.48,dt,1))
      book.position.z-=spread;book.position.y+=(a.high-50)*.003
      book.position.x-=(a.far-50)*.003
      book.rotation.z=.78-angle;book.rotation.y=0
      book.scale.setScalar(out);book.visible=boom.visible=out>.025
      boom.visible=false
      const pivotA=boom.position.clone(),pivotB=pivotA.clone().add(new T.Vector3(-.143,.199,0))
      const pivotD=book.position.clone().add(new T.Vector3(-.082*Math.sin(angle),-.082*Math.cos(angle),0))
      const pivotC=pivotD.clone();pivotC.z=pivotB.z
      positionArm(i,[pivotA,pivotB,pivotC,pivotD],out)
      books[i].update(dt,book,angle)
      if(i===idx()&&(tag==='翻书'||immersed)){
        const d=innerWidth/innerHeight
        if(tag==='翻书'){
          const dist=Math.max(.57,.349/Math.max(.4,d))
          eye.set(Math.sin(angle)*dist,Math.cos(angle)*dist,0).add(book.position)
          aim.copy(book.position);look(eye,aim)
        }else{
          glide=Math.max(0,glide-dt*.42)
          eye.set(-10.797,1.294+.204*smooth(glide),book.position.z)
          aim.set(-11.77,1.097+.29*smooth(glide),book.position.z)
          look(eye,aim)
        }
      }
      for(const k of ['WORK','PEN','PC']){
        const o=restore(k,seatTag);o.position.y+=base
        if(k==='PC')o.rotation.x=1.733*smooth(slide('pc'+i,!a.pc,1.09,dt))
        if(k==='PEN')o.position.z+=.301*smooth(slide('pen'+i,a.pen,1.21,dt))
      }
    }
    draw=Math.max(0,draw-dt)
    return draw>0||!!focus||brewing>0||inside||decks.play||s.weather!==0
  }
  showPanel(0)
  function maple(restore){
    if(!restore)return save('autumn',[bk().id,bk().page])
    bk().select(...read('autumn',[7,0]));closeRead()
  }
  return {click:interact,update,leave,maple,climate:()=>s.weather,setClimate:i=>chooseWeather(i,false),environment:s,decks}
}
