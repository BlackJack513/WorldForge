import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'

const $=id=>document.getElementById(id)
const view=JSON.parse($('view').textContent)
const film=location.search==='?film'
const up=new T.Vector3(0,1,0)
async function start(){
  document.documentElement.dataset.dark=''
  if(film) document.body.classList.add('clean')
  const css=document.createElement('style')
  css.textContent=`
  header,aside{z-index:1}header small{letter-spacing:.14em}
  header h1{font-family:"Microsoft YaHei",sans-serif;font-weight:900;margin:3px 0;letter-spacing:.05em}
  footer,nav{background:#102335ed;color:#fffaed;border:1px solid #bbf6fa44;box-shadow:0 4px 24px #07152548}
  nav{position:fixed;left:50%;transform:translateX(-50%);top:4vh;display:flex;gap:5px;padding:6px;border-radius:14px;align-items:center}
  nav>*{height:34px;border-radius:9px;background:#233f55;border:0;color:#fff;font:inherit;padding:0 9px;white-space:nowrap}
  nav input{width:87px}nav input::placeholder{color:#bdd6e5}
  nav select{cursor:pointer;max-width:145px}
  nav output{position:absolute;top:54px;left:50%;transform:translateX(-50%);white-space:nowrap;line-height:34px;background:#102335ed}
  nav output:empty{display:none} button:hover,#play:hover{background:#386071}
  #play,#go{background:#ffb941;color:#182a42;font-weight:700} #go:hover{background:#ffda85}
  .clean nav,.clean body:before{display:none}
  body:not(.clean):before{content:"";position:fixed;inset:0 0 auto;height:145px;pointer-events:none;background:linear-gradient(#071c31b3,transparent)}
  @media(max-width:1100px){aside{display:none}nav{right:2vw;left:auto;transform:none}}
  @media(max-width:740px){nav{top:90px;left:50%;right:auto;transform:translateX(-50%);font-size:12px}nav>*{padding:0 6px}
  nav input{width:70px}nav select{max-width:105px}header{top:16px!important}footer{bottom:16px}nav button{min-width:40px}}
  @media(max-width:350px){nav{gap:2px}nav input{width:60px}nav select{width:85px}}
  #meal{background:#bc4024;color:white;font-weight:700;white-space:nowrap;padding:0 14px}
  #meal:hover{background:#922b13}
  #rush{position:fixed;top:calc(4vh + 58px);left:50%;transform:translateX(-50%);padding:0 16px;height:34px;border:1px solid #ffffff55;color:#fff;background:#102335ed;font-size:13px;white-space:nowrap}
  #rush:before{content:'';width:8px;height:8px;background:#83dabe;border-radius:50%}
  #rush[aria-pressed=true]:before{background:#ffb941}
  #rush[hidden],.clean #rush{display:none}
  @media(max-width:740px){#rush{top:144px}}
  @media(max-width:480px){footer{font-size:12px;gap:0}#play,#meal{padding:0 8px}footer button{min-width:30px;padding:0 5px}}
  `
  document.head.append(css)
  $('detail').after($('overview-template').content.cloneNode(true))
  $('overview').setAttribute('aria-label',view.overview.label)
  $('overview').title=view.overview.label
  document.body.insertAdjacentHTML('beforeend',`<nav>
    <select id="tour" aria-label="区域导览"><option>中庭全景</option></select>
    <input id="num" inputmode="numeric" placeholder="输入床号" aria-label="床号 1 到 100000" maxlength="6">
    <button id="go">找床</button><button id="day">夜景</button><button id="fly">漫游</button>
    <output id="msg"></output></nav>`)
  $('detail').innerHTML='床位'
  $('overview').textContent='全楼'
  if(view.stops.some(p=>p.dining)) $('home').insertAdjacentHTML('afterend','<button id="meal">万人食堂</button>')
  document.body.insertAdjacentHTML('beforeend','<button id="rush" hidden title="切换日常与满座">满座</button>')
  const renderer=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:film})
  const canvas=renderer.domElement
  document.body.prepend(canvas)
  renderer.setPixelRatio(Math.min(devicePixelRatio,1.6))
  const data=atob($('asset').textContent), bytes=new Uint8Array(data.length)
  for(let i=0;i<data.length;++i)bytes[i]=data.charCodeAt(i)
  const model=(await new GLTFLoader().parseAsync(bytes.buffer,'')).scene
  const scene=new T.Scene(),camera=new T.PerspectiveCamera(59,1,.045,900)
  const ctl=new OrbitControls(camera,canvas)
  ctl.minDistance=.26;ctl.maxDistance=480;ctl.maxPolarAngle=Math.PI*.93
  const sky=new T.HemisphereLight(0xfff7e9,0xaecce5,1.92)
  const sun=new T.DirectionalLight(0xffebcb,2.17)
  sun.position.set(-36,95,42)
  Object.assign(sun.shadow.camera,{left:-90,right:90,top:90,bottom:-90,near:1,far:230})
  sun.shadow.camera.updateProjectionMatrix()
  sun.shadow.mapSize.set(2048,2048);sun.shadow.normalBias=.05;sun.shadow.bias=-.00018
  sun.castShadow=true
  const paint=new T.MeshLambertMaterial({vertexColors:true})
  const dusk={value:0}
  paint.onBeforeCompile=s=>{
    s.uniforms.dusk=dusk
    s.fragmentShader='uniform float dusk;\n'+s.fragmentShader
    s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
      float lamp=smoothstep(.75,.97,diffuseColor.r)*smoothstep(.39,.64,diffuseColor.g)*(1.-smoothstep(.36,.68,diffuseColor.b));
      outgoingLight+=lamp*diffuseColor.rgb*.65;
      float windowLight=smoothstep(.40,.79,diffuseColor.b)*smoothstep(.39,.74,diffuseColor.g)*(1.-smoothstep(.41,.69,diffuseColor.r));
      outgoingLight+=dusk*(windowLight*diffuseColor.rgb*.72+smoothstep(.91,.99,diffuseColor.r)*diffuseColor.rgb*.17);
      #include <opaque_fragment>`)
  }
  // Linked beds retain full geometry at arm's length. Bake each actual section once for long views.
  const facades=new Map(), sections=[]
  function facade(geom){
    if(facades.has(geom))return facades.get(geom)
    const stage=new T.Scene(), c=new T.OrthographicCamera(-12,12,12.83,-.17,.01,12)
    c.position.z=5
    const rt=new T.WebGLRenderTarget(1024,512,{generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter})
    const key=sun.clone();key.castShadow=false;key.position.set(-3,4,5)
    stage.add(new T.Mesh(geom,paint),sky.clone(),key)
    renderer.setRenderTarget(rt);renderer.render(stage,c);renderer.setRenderTarget(null)
    const panel=new T.Mesh(new T.PlaneGeometry(24,13).translate(0,6.33,.59),new T.MeshBasicMaterial({map:rt.texture}))
    panel.material.onBeforeCompile=s=>{
      s.uniforms.dusk=dusk
      s.fragmentShader='uniform float dusk;\n'+s.fragmentShader
      s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
        vec2 cells=vMapUv*vec2(10.,5.);
        vec2 delta=(fract(cells)-vec2(.23,.68))*vec2(1.,1.2);
        float bulb=exp(-60.*dot(delta,delta));
        float lit=step(.31,fract(sin(dot(floor(cells),vec2(12.34,71.3)))*433.54));
        outgoingLight+=dusk*lit*vec3(1.,.58,.19)*bulb*1.7;
        #include <opaque_fragment>`)
    }
    facades.set(geom,panel)
    return panel
  }
  const halls=[],city=[],tables=[],reduced=new Map()
  // Drop small faces at long range while retaining the actual chairs.
  function distant(g){
    if(reduced.has(g)) return reduced.get(g)
    const p=g.attributes.position, index=g.index.array, keep=[]
    const a=new T.Vector3(),b=new T.Vector3(),c=new T.Vector3()
    for(let i=0;i<index.length;i+=3){
      a.fromBufferAttribute(p,index[i])
      b.fromBufferAttribute(p,index[i+1]).sub(a)
      c.fromBufferAttribute(p,index[i+2]).sub(a)
      if(b.cross(c).lengthSq()>.00045)keep.push(index[i],index[i+1],index[i+2])
    }
    const simple=new T.BufferGeometry()
    simple.attributes=g.attributes
    simple.setIndex(keep)
    reduced.set(g,simple)
    return simple
  }
  model.traverse(o=>{
    if(!o.isMesh)return
    o.material=paint
    if(o.name.startsWith('B1_')){
      halls.push(o)
      o.receiveShadow=true
      o.castShadow=!/ROOF|换乘|直达梯|高窗|吊旗/.test(o.name)
      if(/^B1_(TABLE|RUSH)_/.test(o.name))tables.push([o,o.geometry,distant(o.geometry)])
      return
    }
    if(o.name.startsWith('BED_')){
      const proxy=facade(o.geometry).clone()
      proxy.position.copy(o.position);proxy.quaternion.copy(o.quaternion)
      sections.push([o,proxy])
      scene.add(proxy)
    }else {
      city.push(o)
      o.receiveShadow=true
      o.castShadow=!/升降机|连廊及电梯|空中平台/.test(o.name)
    }
  })
  if(sections.length!==2000) throw Error('检查住宅模组数量')
  scene.add(model,sky,sun)
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap
  renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true
  let dirty=true,active=view,night=false,playing=false,fly=false
  let below,full=true
  function occupancy(){
    $('rush').setAttribute('aria-pressed',String(full))
    $('rush').textContent=full?'满座 10,000 人  ·  切换日常':'日常 3,706 人  ·  切换满座'
    dirty=true
    renderer.shadowMap.needsUpdate=true
  }
  $('rush').onclick=()=>{full=!full;occupancy()}
  occupancy()
  function layer(){
    const dining=halls.length>0 && (!!active.dining || (fly && camera.position.y < -1.85))
    const near=dining ? (active.plan ? 2 : .32) : .045
    if(camera.near!==near){
      camera.near=near
      camera.updateProjectionMatrix()
    }
    $('rush').hidden=!dining||fly||!tables.length||!!$('msg').textContent
    if(dining!==below){
      below=dining
      for(const o of city)o.visible=!below
      if($('meal')) $('meal').textContent=below?'返回中庭':'万人食堂'
      sun.position.set(-36,below?61:95,42)
      sun.target.position.set(0,below?-34:0,0)
      sun.target.updateMatrixWorld()
      renderer.shadowMap.needsUpdate=true
    }
    for(const o of halls)o.visible=below&&(full||!o.name.startsWith('B1_RUSH_'))&&(!o.name.startsWith('B1_ROOF')||camera.position.y<-6.8)
    if(below){
      scene.fog.density=night?.0048:.0031
      for(const [o,g,lod] of tables)o.geometry=o.position.distanceToSquared(camera.position)>24*24?lod:g
    }
  }
  function light(){
    dusk.value=night?1:0
    scene.background=new T.Color(night?0x132845:0xafd9e5)
    scene.fog=new T.FogExp2(night?0x172c54:0x96bfd3,night?.0068:.0054)
    if(active===view.overview)scene.fog.density=.0009
    sky.intensity=night?.64:1.92;sun.intensity=night?.39:2.17
    sky.color.set(night?0x7598ed:0xfff7e9)
    for(const panel of facades.values())panel.material.color.set(night?0x69779b:0x9cb1c3)
    $('day').textContent=night?'白天':'夜景'
    dirty=true
  }
  light()
  $('day').onclick=()=>{night=!night;light()}
  function resize(){
    camera.aspect=innerWidth/innerHeight
    camera.fov=(active.fov||59)+(camera.aspect<.8?18:0)
    camera.updateProjectionMatrix()
    renderer.setSize(innerWidth,innerHeight);dirty=true
  }
  function play(p){
    if(p&&fly)roam(false)
    playing=p;$('play').textContent=p?'Ⅱ 暂停':'▶ 环绕'
    $('play').setAttribute('aria-pressed',String(p))
  }
  const keys=new Set()
  function roam(p){
    fly=p;ctl.enabled=!p
    dirty=true
    $('fly').textContent=p?'退出':'漫游'
    $('msg').textContent=p?'拖动转向 · WASD 移动 · Q/E 升降 · Shift 加速':''
    keys.clear()
    if(p)play(false)
    else {ctl.target.copy(camera.position).addScaledVector(camera.getWorldDirection(new T.Vector3()),3);ctl.update()}
  }
  $('fly').onclick=()=>roam(!fly)
  function pose(p){
    if(fly)roam(false)
    play(false);active=p
    $('msg').textContent=''
    $('tour').selectedIndex=p===view?0:p===view.overview?view.stops.length+1:view.stops.includes(p)?view.stops.indexOf(p)+1:view.stops.length+2
    scene.fog.density=p===view.overview?.0009:night?.0068:.0054
    ctl.target.set(...p.target);camera.position.copy(ctl.target).add(new T.Vector3(...p.offset))
    camera.lookAt(ctl.target);ctl.update();resize()
  }
  function bed(id){
    if(!Number.isInteger(id)||id<1||id>100000){$('msg').textContent='请输入 1 至 100000 的床号';return}
    const q=id-1,i=q%50,f=Math.floor(q/50)%50,b=Math.floor(q/2500)%2,r=Math.floor(q/5000)%5,s=Math.floor(q/25000)
    const dest=new T.Vector3((i-24.5)*2.4*(b?-1:1),2.6*f+1.15,-63-r*6.4+(b?-.61:.61)).applyAxisAngle(up,s*Math.PI/2)
    const a=new T.Vector3(0,.18,b?-2.27:2.27).applyAxisAngle(up,s*Math.PI/2)
    pose({target:dest.toArray(),offset:a.toArray(),fov:68})
    const k=(3*s+r+b+2*Math.floor(f/5)+Math.floor(i/10))%4
    $('num').value=id
    const u=i%10,v=f%5
    $('msg').textContent='北西南东'[s]+(r+1)+' 区 · '+(b?'外':'内')+'侧 '+(f+1)+' 层 '+(i+1)+' 铺 · '+['司机','护士','精神小妹','快递员'][(u+v+k+(u*u+3*v*u+7*k*v)%7)%4]
  }
  const tour=$('tour')
  if($('meal'))$('meal').onclick=()=>pose(below?view:view.stops.find(p=>p.dining))
  for(const p of view.stops||[])tour.add(new Option(p.label))
  tour.add(new Option('全楼鸟瞰'));tour.add(new Option('住户床位'))
  tour.onchange=()=>{const i=tour.selectedIndex;if(i===view.stops.length+2)bed(Number($('num').value)||1026);else pose(i?view.stops[i-1]||view.overview:view);tour.selectedIndex=i;tour.blur()}
  $('go').onclick=()=>bed(Number($('num').value))
  $('num').onkeydown=e=>{if(e.key==='Enter'){$('go').click();$('num').blur()}}
  $('play').onclick=()=>play(!playing)
  $('detail').onclick=()=>bed(1026)
  $('overview').onclick=()=>pose(view.overview)
  $('home').onclick=()=>{pose(view);$('num').value=''}
  $('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
  function hide(){document.body.classList.toggle('clean')}
  $('hide').onclick=hide
  ctl.addEventListener('start',()=>play(false))
  ctl.addEventListener('change',()=>dirty=true)
  let pos
  canvas.onpointerdown=e=>{pos=[e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)}
  canvas.onpointermove=e=>{
    if(!fly||!e.buttons)return
    camera.rotation.order='YXZ'
    camera.rotation.y-=e.movementX*.004
    camera.rotation.x=T.MathUtils.clamp(camera.rotation.x-e.movementY*.004,-1.54,1.54)
    dirty=true
  }
  canvas.onclick=e=>{if(pos&&document.body.classList.contains('clean')&&Math.hypot(e.clientX-pos[0],e.clientY-pos[1])<5)hide()}
  addEventListener('keydown',e=>{
    if(e.target.matches('input,select')||e.ctrlKey||e.metaKey||e.altKey)return
    keys.add(e.code)
    if(e.repeat)return
    if(e.code==='KeyH')hide()
    if(e.code==='Space'){e.preventDefault();play(!playing)}
    if(e.code==='Escape'&&fly)roam(false)
  })
  addEventListener('keyup',e=>keys.delete(e.code))
  addEventListener('blur',()=>keys.clear())
  addEventListener('resize',resize)
  function draw(){
    const radius=Math.hypot(camera.position.x,camera.position.z)
    scene.fog.density=Math.min(night?.0068:.0054, .32/Math.max(radius,camera.position.y,1))
    layer()
    for(const [o,p] of sections){
      const d=camera.position.distanceToSquared(o.position)
      o.visible=!below&&d<22*22
      p.visible=!below&&!o.visible
    }
    renderer.render(scene,camera);dirty=false
  }
  let last=performance.now()
  function frame(now){
    const dt=Math.min((now-last)*.001,.22)
    last=now
    if(playing){camera.position.sub(ctl.target).applyAxisAngle(up,dt*Math.PI*2/view.seconds).add(ctl.target);ctl.update();dirty=true}
    if(fly&&keys.size){
      const speed=dt*(keys.has('ShiftLeft')?24:4)
      const axis=(a,b)=>(+keys.has('Key'+a)-keys.has('Key'+b))*speed
      camera.translateZ(axis('S','W'));camera.translateX(axis('D','A'));camera.position.y+=axis('E','Q');dirty=true
    }
    if(dirty)draw()
    requestAnimationFrame(frame)
  }
  pose(!film&&location.hash==='#dining'?view.stops.find(p=>p.dining)||view:view);draw()
  if(film)window.renderFrame=f=>{camera.position.set(...view.offset).applyAxisAngle(up,f*2*Math.PI).add(ctl.target);ctl.update();draw();return canvas}
  else requestAnimationFrame(frame)
  $('err').remove()
}
start().catch(e=>{$('err').textContent='加载失败 '+e.message;console.error(e)})

