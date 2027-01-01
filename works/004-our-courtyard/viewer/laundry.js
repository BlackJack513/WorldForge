import * as T from 'three'
import {el} from './console.js'
const clamp=x=>Math.max(0,Math.min(1,x))
function ramp(t,a,b){const u=clamp((t-a)/(b-a));return u*u*(3-2*u)}
function stroke(t,a,b){return ramp(t,a,a+.8)-ramp(t,b,b+.8)}
const button=(k,s)=>'<button id="lu'+k+'">'+s+'</button>'
const row=(...list)=>'<div class="row">'+list.map(args=>button(...args)).join('')+'</div>'
const put=(k,s)=>{const node=el('lu'+k);if(node.textContent!==s)node.textContent=s}
const mark=(k,v)=>el('lu'+k).setAttribute('aria-pressed',String(!!v))
const paths=[
  [0,'松绿篮 · 分拣','湿衣交接'],[2,'预洗','预洗池'],[4,'放入洗衣机','洗烘并排'],[7,'洗涤','洗衣机'],
  [14,'转入烘干机','洗烘并排'],[18,'烘干','烘干机'],[25,'取出浴巾','洗烘并排'],
  [28,'展开对折','折衣台'],[32,'归柜','净衣柜'],[35,'浴巾收好了','净衣柜']]
const swim=[[0,'陶红篮 · 分拣','湿衣交接'],...paths.slice(1,3),[7,'轻柔洗涤','洗衣机'],[14,'抽出晾架','洗烘并排'],[16,'转晾','晾泳衣'],[18,'泳衣已晾挂','晾泳衣']]
const shots=['洗衣房','门廊看家务房','知秋的工作区','柜底灯','洗护柜','设备维护','小件备用机','洗烘并排','晾泳衣','净衣柜']
export function laundry({get,scene,show,say,go,light,add,time,current,renderer,morning}){
  const part=(k,s)=>get('L13'+k,s)
  const obj=(...a)=>part(...a).o
  const loads=[paths,swim].map((steps,i)=>({steps,i,t:0,end:steps.at(-1)[0],play:false}))
  const units=['W','D','M'].map((key,i)=>({key,i,door:0,open:false,spin:0,run:false,left:0}))
  const [bath,suit]=loads
  const [washer,dryer,mini]=units
  const motor={rail:0,entry:0,clean:0,west:0,desk:0,stock:0,quilt:0,shirts:0,east:0}
  const goal={...motor},lastYard={...motor}
  let both=false,reserved=false
  let lamp=true,quiet=true,follow=null,last='',dirty=true
  const glow=add(3.17,1.81,-11.268,0xffb257,.94)
  const ceiling=add(3.83,2.48,-10.309,0xffedd2,3.58)
  const guide=add(2.828,.435,-10.365,0xffca83,1.91)
  const night=()=>time()>=1320||time()<360
  const waiting=()=>quiet&&night()
  const started=l=>l.t>0||l.play
  const held=u=>u===washer?loads.find(l=>started(l)&&l.t<18):u===dryer&&started(bath)&&bath.t<28?bath:null
  const stage=l=>l.steps.findLast(r=>r[0]<=l.t)
  const turning=u=>{
    if(waiting())return false
    const l=held(u)
    return !u.door&&(l?l.play&&(u===washer?l.t>=7&&l.t<14:l.t>=18&&l.t<25):u.run)
  }
  const track=l=>{follow=l;go(stage(l)[2])}
  const focus=name=>{follow=null;go(name)}
  const status=l=>!started(l)?'待机':(l.t===l.end?'':!l.play?'暂停 · ':waiting()?'等到清晨 · ':'')+stage(l)[1]
  const machineNames=['洗衣机','烘干机','小件机']
  const loadHTML=(name,i)=>'<h3>'+name+'<span id="lustate'+i+'"></span></h3><progress id="lupr'+i+'" max="'+loads[i].end+'"></progress>'+row(['go'+i,name],['cam'+i,'跟看'],['reset'+i,'复位'])
  el('page10').innerHTML=row(['tab0','洗护日常'],['tab1','洗烘设备'],['tab2','知秋的工作区'])+
    '<div id="luview0">'+loadHTML('浴巾归柜',0)+loadHTML('泳衣转晾',1)+
    '<h3>安静时段<span id="luwhen"></span></h3>'+row(['quiet','夜间延后'],['all','看全景'],['hold','全部暂停'])+
    '<p>浴巾进烘干机后，就可以接着洗泳衣。按「跟看」切换到另一筐。演示按秒计时。</p></div>'+
    '<div id="luview1">'+units.map(({i})=>'<h3>'+machineNames[i]+'<span id="ludev'+i+'"></span></h3>'+row(['open'+i,i===2?'柜门':'机门'],['turn'+i,'试转'],['stop'+i,'停止'],['unit'+i,'近看'])).join('')+
    '<h3>洗护与收纳</h3>'+row(['stock','备用洗剂'],['rail','抽拉晾架'],['clean','净衣滑门'])+
    '<p>试转 8 秒，暂停时保留机门锁。按「停止」结束试转。西廊旧机用于小件备用。</p></div>'+
    '<div id="luview2"><h3>一叶知秋<span>工作区朝南</span></h3>'+row(['nest','看工作区'],['lamp','琥珀灯'],['desk','私人抽屉'])+
    '<h3>从门廊进来</h3>'+row(['look','门廊看家务房'],['entry','家务移门'],['care','设备维护'])+
    '<p>门边的灯独立照明。隔板后是干燥的停靠位，东晒院檐下放补水壶、滤芯和拖布。</p></div>'
  const quilt=get('Quilt')
  const spare=quilt.o.clone()
  scene.add(spare)
  spare.visible=false
  el('luview0').insertAdjacentHTML('afterbegin',
    '<h3>东晒院<span>双杆各 2.56 米</span></h3>'+
    row(['yard','晨光晒院'],['east','关东门'],['plan','看布局'])+
    row(['quilt','降被杆'],['shirts','降衣杆'],['both','晒两床被'])+
    '<p>降到 1.37 米挂取。两杆可分别升起，东侧可换晒第二床被。</p>')
  function bind(k,fn){el('lu'+k).onclick=()=>{fn();dirty=true;refresh()}}
  function tab(n){
    for(let i=0;i<3;i++){el('luview'+i).hidden=i!==n;mark('tab'+i,i===n)}
    el('drawer').scrollTop=0
    focus(shots[[0,7,2][n]])
  }
  for(let i=0;i<3;i++)bind('tab'+i,()=>tab(i))
  el('laundry').onclick=()=>{show(10);tab(0)}
  el('tab10').onclick=el('laundry').onclick
  for(const [k,j] of Object.entries({all:0,nest:2,look:1,care:5}))bind(k,()=>{if(k==='look')goal.entry=0;focus(shots[j])})
  bind('yard',()=>{morning();focus('东晒院')})
  bind('plan',()=>focus('晒院俯瞰'))
  bind('both',()=>{both=!both;focus('东晒院')})
  for(const k of ['quilt','shirts','east'])bind(k,()=>{
    goal[k]=1-goal[k]
    focus(k==='east'?'洗好出门':'东晒院')
  })
  bind('quiet',()=>{quiet=!quiet;say(quiet?'夜里十点到清晨六点，暂停洗护':'取消延后，按原进度运行')})
  bind('lamp',()=>{lamp=!lamp;focus(shots[3])})
  bind('hold',()=>{for(const l of loads)l.play=false;for(const u of units)u.run=false;follow=null})
  for(const [k,j] of Object.entries({stock:4,rail:8,clean:9,desk:3,entry:1})){
    bind(k,()=>{
      if(reserved&&['rail','desk','clean'].includes(k))return say('知秋归位后再打开')
      if(k==='rail'&&started(suit)&&suit.t>=14)return say('先复位泳衣，再收晾架')
      if(k==='clean'&&bath.t>=28&&bath.t<35)return say('正在收浴巾')
      goal[k]=1-goal[k];focus(shots[j])
    })
  }
  for(const l of loads){
    const i=l.i
    bind('go'+i,()=>{
      if(reserved)return say('请等知秋回到门边')
      if(l.t===l.end)return track(l)
      if(!started(l)){
        if(held(washer)||washer.left||washer.open||washer.door)return say('洗衣机占用或门未关好')
        if(!i&&(dryer.left||dryer.open||dryer.door))return say('先停止烘干试转并关门')
        if(i)goal.rail=0
        else goal.clean=0
      }
      l.play=!l.play
      if(l.play)track(l)
    })
    bind('cam'+i,()=>track(l))
    bind('reset'+i,()=>{
      if(follow===l)follow=null
      for(const u of units)if(held(u)===l)u.open=false
      l.t=0;l.play=false;goal[i?'rail':'clean']=0
    })
  }
  for(const u of units){
    const i=u.i,cam=['洗衣机','烘干机','小件备用机'][i]
    bind('unit'+i,()=>focus(cam))
    bind('open'+i,()=>{
      focus(cam)
      if(i===2){goal.west=1-goal.west;return}
      if(reserved&&i!==2)return say('知秋在过道里')
      if(held(u)||u.left)return say('机门已锁定，结束后才能手动开门')
      u.open=!u.open
    })
    bind('turn'+i,()=>{
      if(reserved&&i!==2)return say('知秋在过道里')
      if(held(u))return say('设备由洗护流程控制')
      if(u.open||u.door)return say('关好机门再试转')
      if(i===2)goal.west=1
      u.left ||= 8;u.run=!u.run;focus(cam)
    })
    bind('stop'+i,()=>{
      if(held(u))return say('请在洗护日常暂停或复位')
      u.run=false;u.left=0
    })
  }
  function refresh(){
    put('east',goal.east?'开东门':'关东门')
    put('quilt',goal.quilt?'升被杆':'降被杆')
    put('shirts',(goal.shirts?'升':'降')+(both?'右被杆':'衣杆'))
    put('both',both?'换回衣服':'晒两床被')
    mark('both',both)
    for(const l of loads){
      const i=l.i
      put('state'+i,status(l)+(started(l)&&l.t<l.end?' · '+Math.ceil(l.end-l.t)+' 秒':''))
      put('go'+i,l.t===l.end?'看成品':l.play?'暂停':l.t?'继续':i?'泳衣转晾':'浴巾归柜')
      el('lupr'+i).value=l.t;mark('cam'+i,follow===l)
    }
    for(const u of units){
      put('dev'+u.i,held(u)?status(held(u)):u.left?(u.run?waiting()?'已延后':'试转中':'已暂停')+' · '+Math.ceil(u.left)+' 秒':u.door?'开门':'待机')
      put('turn'+u.i,u.run?'暂停':u.left?'继续':'试转')
      mark('open'+u.i,u.i===2?goal.west:u.door>0)
    }
    put('when',waiting()?'已延后 · 06:00 继续':quiet?'22:00 至 06:00':'已关闭')
    mark('lamp',lamp);mark('quiet',quiet)
    for(const k in goal)if(k!=='west')mark(k,goal[k])
  }
  for(let i=0;i<3;i++){el('luview'+i).hidden=i!==0;mark('tab'+i,i===0)}
  // Keep the original two basket meshes as the only travelling loads.
  // At the rack and folding table switch to their spread-out fabric geometry.
  const hanging=new T.Group(),folded=new T.Group()
  scene.add(hanging,folded)
  const mat=c=>new T.MeshStandardMaterial({color:c,side:T.DoubleSide,roughness:.85})
  const teal=mat(0x247d88),cream=mat(0xfff6df)
  function piping(points,r,c){
    const path=new T.CatmullRomCurve3(points.map(([y,z])=>new T.Vector3(-.031,z,-y)))
    hanging.add(new T.Mesh(new T.TubeGeometry(path,24,r,9),c))
  }
  const outline=[[-.154,1.645],[-.127,1.518],[-.162,1.344],[-.083,1.301],[-.043,1.221],[.043,1.221],[.083,1.301],[.162,1.344],[.127,1.518],[.154,1.645],[.107,1.669],[0,1.614],[-.107,1.669]]
  const shape=new T.Shape(outline.map(([y,z])=>new T.Vector2(y,z)))
  const body=new T.Mesh(new T.ExtrudeGeometry(shape,{depth:.033,bevelThickness:.006,bevelSize:.004,bevelSegments:3}),teal)
  body.rotation.y=Math.PI/2;body.position.x=-.022;hanging.add(body)
  for(const s of [-1,1]){
    piping([[s*.144,1.635],[s*.131,1.785],[s*.106,1.821],[s*.085,1.632]],.015,teal)
    piping([[s*.16,1.345],[s*.088,1.296],[s*.041,1.223]],.007,cream)
  }
  piping(outline.slice(9),.007,cream)
  for(let i=0;i<3;i++)piping([[-.127,1.497-i*.019],[0,1.485-i*.019],[.127,1.497-i*.019]],.005,cream)
  // Preserve the fabric length through the rounded crease.
  const panels=[]
  for(let k=0;k<2;k++){
    const g=new T.BoxGeometry(.528,.022,.318,60,4,36)
    const p=g.attributes.position,colors=[]
    const fabric=new T.Color(k?0x91baa6:0xfff6df),stripe=new T.Color(k?0x26695d:0xd57348)
    for(let j=0;j<p.count;j++){
      const a=new T.Vector3().fromBufferAttribute(p,j)
      const b=a.clone().clamp(new T.Vector3(-.254,-.001,-.149),new T.Vector3(.254,.001,.149))
      a.sub(b).setLength(.01).add(b)
      p.setXYZ(j,a.x,a.y+.024*k+.0115,a.z)
      colors.push(...(Math.abs(Math.abs(a.z)-.119)<.006?stripe:fabric).toArray())
    }
    g.setAttribute('color',new T.Float32BufferAttribute(colors,3))
    panels.push({g,original:p.clone()})
    folded.add(new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.93})))
  }
  function bend(u){
    const theta=Math.max(.00001,Math.PI*u),r=.088/theta
    for(const {g,original:p} of panels){
      const pos=g.attributes.position
      for(let i=0;i<p.count;i++){
        const s=p.getX(i)+.044,h=p.getY(i)-.024
        if(s<0)continue
        const a=theta*clamp(s/.088),rest=Math.max(0,s-.088)
        pos.setXYZ(i,-.044+(r-h)*Math.sin(a)+rest*Math.cos(a),.024+r*(1-Math.cos(a))+h*Math.cos(a)+rest*Math.sin(a),p.getZ(i))
      }
      pos.needsUpdate=true;g.computeVertexNormals();g.computeBoundingSphere()
    }
  }
  const rinse=new T.Group()
  scene.add(rinse)
  const water=new T.MeshStandardMaterial({color:0x83e2ef,transparent:true,opacity:.55,roughness:.11})
  const stream=new T.Mesh(new T.CylinderGeometry(.01,.014,.144,12),water)
  stream.position.set(3.484,.977,-8.945);rinse.add(stream)
  const pool=new T.Mesh(new T.BoxGeometry(.339,.104,.289),water)
  pool.position.set(3.484,.838,-8.976);rinse.add(pool)
  rinse.visible=false
  function display(l){
    const t=l.t,i=l.i,part13=part(i?'swim':'towel'),o=part13.o
    o.visible=true;o.position.copy(part13.p);o.scale.setScalar(1);o.rotation.x=0
    const place=(x,y,z)=>o.position.set(x,z,-y)
    if(t<2)return
    if(t<5){place(3.484,8.976,i?.83:.874);o.scale.setScalar(.713);return}
    if(t<16){
      const u=ramp(t,5,6)-ramp(t,14.98,15.64)
      place(4.14+.658*u,10.22+(i?0:.39*ramp(t,15.64,16)),.434)
      o.scale.setScalar(.76);o.rotation.x=(washer.spin%(Math.PI*2))*u
      return
    }
    if(i){o.visible=false;hanging.visible=true;return}
    if(t<28){
      const u=ramp(t,16.36,17.06)-ramp(t,26,27.4)
      place(4.14+.658*u,10.61+.39*ramp(t,16,16.36),.434);o.scale.setScalar(.76);o.rotation.x=(dryer.spin%(Math.PI*2))*u
    }else if(t<32){
      o.visible=false;folded.visible=true
      const u=ramp(t,28.6,31.45)
      folded.position.set(4.942,1.026,-11.741)
      bend(u)
    }else{
      place(4.244,11.571+.614*ramp(t,32.1,34.4),1.075-.036*ramp(t,34.4,35))
    }
  }
  function update(dt){
    let changed=dirty;dirty=false
    for(const l of loads){
      if(!l.play||waiting())continue
      const before=stage(l)
      l.t=Math.min(l.end,l.t+dt);changed=true
      if(l.t===l.end)l.play=false
      if(follow===l&&stage(l)!==before){
        if(current().label===before[2])go(stage(l)[2])
        else follow=null
      }
    }
    for(const u of units){
      const l=held(u),t=l?.t
      const prev=u.door
      if(l)u.door=u===washer?stroke(t,4,6.15)+stroke(t,14,16.04):stroke(t,14.5,17.1)+stroke(t,25,27.2)
      else u.door+=Math.sign(+u.open-u.door)*Math.min(dt*1.4,Math.abs(+u.open-u.door))
      if(prev!==u.door)changed=true
      if(turning(u)){
        u.spin+=(u===dryer?3.6:4.75)*(l?dt:Math.min(dt,u.left));changed=true
        if(!l){u.left=Math.max(0,u.left-dt);if(!u.left)u.run=false}
      }
      obj('spin',u.key).rotation.x=u.spin
      if(u!==mini)obj('door',u.key).rotation.y=(u===dryer?-1:1)*1.62*u.door
    }
    if(suit.t>=14)goal.rail=1
    if(bath.t>=30&&bath.t<35)goal.clean=1
    for(const k in goal){
      const d=goal[k]-motor[k]
      if(d){changed=true;motor[k]+=Math.sign(d)*Math.min(Math.abs(d),dt*(['quilt','shirts'].includes(k)?.42:1.22))}
    }
    const shift=(k,axis,d)=>{const {o,p}=part(k);o.position[axis]=p[axis]+d}
    if(changed && (spare.visible!==both || ['east','shirts','quilt'].some(k=>motor[k]!==goal[k] || motor[k]!==lastYard[k])))renderer.shadowMap.needsUpdate=true
    Object.assign(lastYard,motor)
    const lift=(key,amount)=>{
      const {o,p}=get(key)
      o.position.y=p.y-amount
    }
    lift('LiftA',1.43*motor.quilt);lift('StageA',.676*motor.quilt)
    lift('LiftB',1.28*motor.shirts);lift('StageB',.676*motor.shirts)
    lift('Quilt',1.43*motor.quilt)
    spare.position.copy(quilt.p)
    spare.position.x+=1.584;spare.position.y-=.15+1.28*motor.shirts
    spare.visible=both
    for(let j=0;j<6;j++){
      lift('Shirt'+j,1.28*motor.shirts)
      get('Shirt'+j).o.visible=!both
    }
    const panel=get('SunDoor')
    panel.o.position.z=panel.p.z+1.122*motor.east
    shift('entry','z',1.36*motor.entry);shift('west','y',1.04*motor.west)
    shift('desk','z',.23*motor.desk);shift('clean','x',-.518*motor.clean)
    shift('stock','y',.383*motor.stock)
    shift('rail','x',-.455*motor.rail);shift('mid','x',-.2275*motor.rail)
    hanging.position.set(4.656-.455*motor.rail,0,-11.846)
    light(part('light'),lamp?.52:0);glow.intensity=lamp?.14:0
    guide.intensity=night()?.37:.08;ceiling.intensity=night()?2.1:1.21
    if(changed){
      folded.visible=hanging.visible=false
      rinse.visible=loads.some(l=>l.t>=2&&l.t<4.4)
      for(const l of loads)display(l)
    }
    if(changed||last!==night()){refresh();last=night()}
    return changed
  }
  window.readLaundry=()=>({loads:loads.map(l=>({stage:status(l),t:l.t,play:l.play})),
    machines:units.map(u=>({key:u.key,door:u.door,locked:!!(held(u)||u.left),turning:turning(u),angle:u.spin,left:u.left})),
    positions:{...motor},both,waiting:waiting(),quiet,lamp,guide:guide.intensity,
    representations:[+obj('towel').visible+folded.visible,+obj('swim').visible+hanging.visible],hanging:hanging.visible,folding:folded.visible})
  refresh()
  return {update,
    reserve(){
      if(started(suit)||started(bath))return '请在家务页复位两筐衣物'
      if([washer,dryer].some(u=>u.open||u.left||u.door))return '请先停止试转、合上机门'
      if(motor.rail||goal.rail||motor.desk||goal.desk)return '请先收好晾架和私人抽屉'
      follow=null;reserved=true;goal.clean=1;dirty=true;return ''
    },
    ready:()=>motor.clean===1&&!waiting(),
    release(){reserved=false;goal.clean=0;dirty=true},
    usingTable:()=>bath.t>=28
  }
}

