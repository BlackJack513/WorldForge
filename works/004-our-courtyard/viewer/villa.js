import * as T from 'three'
import {smart} from './smart.js'
import {household} from './household.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'

const el=id=>document.getElementById(id)
async function start(){
  const v=JSON.parse(el('view').textContent)
  const style=document.createElement('style')
  style.textContent=`
  body{color:#4c3527;background:linear-gradient(#a9d4e7,#f7ecd7 59%,#aecfc9)}
  header,aside{color:#fffdf0;text-shadow:0 1px 7px #22140a,0 1px 14px #281c10;top:3.7vh}
  header{left:3vw} h1{font-size:clamp(20px,2.4vw,36px);margin:5px 0} small{letter-spacing:.15em;font-size:10px}
  small:before{background:#ffca7b} aside{right:3vw}
  footer{bottom:3.4vh;gap:2px;background:#fffcf4f5;max-width:98vw;box-shadow:0 4px 26px #44240b38}
  #play{background:#24534c} button:hover{background:#efdcca}
  select{border:0;color:#3c4234;outline-color:#c78441;border-radius:28px;height:38px;background:#eee6d9;padding:0 8px;font:inherit;cursor:pointer;max-width:126px}
  #overview{padding:0 12px}
  @media(max-width:899px){body:not(.clean) #remote #drawer:has(:is(#page4,#page10):not([hidden])){max-height:39dvh!important}}
  @media(max-width:600px){footer{font-size:12px;gap:0;padding:4px}select{max-width:84px;padding:0 4px}
  #overview{padding:0 5px;min-width:33px}#play{padding:0 9px}button{min-width:30px;padding:4px}footer i{display:none}}
  `
  document.head.append(style)
  const renderer=new T.WebGLRenderer({antialias:true,alpha:true})
  const canvas=renderer.domElement
  document.body.prepend(canvas)
  const fullRatio=Math.min(devicePixelRatio,1.6)
  renderer.setPixelRatio(fullRatio)
  renderer.shadowMap.enabled=true
  renderer.shadowMap.type=T.PCFSoftShadowMap
  renderer.shadowMap.autoUpdate=false
  const scene=new T.Scene()
  const bytes=Uint8Array.from(atob(el('asset').textContent),x=>x.charCodeAt(0))
  const home=(await new GLTFLoader().parseAsync(bytes.buffer,'')).scene
  const roof=[],trees=[],westGrove=[]
  const water=new T.ShaderMaterial({
    transparent:true,depthWrite:false,uniforms:{time:{value:0},day:{value:1},yard:{value:0},swim:{value:0},beam:{value:1}},
    vertexShader:`varying vec3 p;
      void main(){p=(modelMatrix*vec4(position,1.)).xyz;
        gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
    fragmentShader:`varying vec3 p;uniform float time,day,yard,swim,beam;
      void main(){
        float f=1.-abs(normalize(cameraPosition-p).y);
        float wave=sin(23.*p.z+sin(p.x*4.+time)+sin(p.z*6.2)+time)+sin(12.*p.x+4.*sin(p.z*7.+time*.3));
        vec2 q=p.xz-vec2(4.5*sin(time*.41),9.);
        wave+=swim*1.21*sin(26.*length(q)-time*4.5)*exp(-length(q)*.51);
        float sparkle=smoothstep(1.62,2.,wave);
        vec3 color=mix(vec3(.026,.29,.31),vec3(.21,.61,.62),f*f);
        gl_FragColor=vec4(color*mix(vec3(.24,.42,.75),vec3(1.),day)*(1.+.092*wave)+vec3(.23*sparkle),mix(1.,.28,yard));gl_FragColor.rgb*=beam;
        #include <colorspace_fragment>
      }`
  })
  home.traverse(obj=>{
    if(obj.name.startsWith('ROOF'))roof.push(obj)
    if(obj.name.startsWith('庭树')||obj.name.startsWith('鸡爪槭'))trees.push(obj)
    if(!obj.isMesh)return
    const m=obj.material
    if(obj.parent?.name.startsWith('苔岸')&&['557574','396454','405b42','687d49','254839','W50352a'].includes(m.name))westGrove.push(obj)
    if(m.name==='P369fa8')obj.material=water
    if(m.transparent){m.depthWrite=false;m.opacity=.082;m.side=T.FrontSide}
    else obj.castShadow=obj.receiveShadow=true
  })
  scene.add(home)
  const sky=new T.HemisphereLight(0xfff9f1,0xf6d7b9,1.86)
  const sun=new T.DirectionalLight(0xffe0aa,3.18)
  sun.position.set(-19,23,29)
  sun.castShadow=true
  const sh=sun.shadow
  sh.mapSize.set(2048,2048)
  const size=v.shadowSize/2
  Object.assign(sh.camera,{left:-size,right:size,bottom:-size,top:size,near:1,far:86})
  sh.camera.updateProjectionMatrix()
  sh.normalBias=.018;sh.bias=-.00019
  const rim=new T.DirectionalLight(0xb2dfff,.56);rim.position.set(5,10,-6)
  scene.add(sun,rim,sky)
  for(const [x,y,z,c,p] of [[-11.18,1.64,-.4,0x35cbff,4.3],[-8.35,1.64,-.4,0xff477b,4.4],[-2.55,2.25,-5.01,0xffbe73,5.8],[7.57,2,.05,0xffb667,4.7]]){
    const l=new T.PointLight(c,p,3.38,1.65)
    l.position.set(x,y,z);scene.add(l)
  }
  const base=new T.Mesh(new T.PlaneGeometry(380,380),new T.MeshBasicMaterial({color:0x92c3cb}))
  base.position.y=v.floor;base.rotation.x=-Math.PI/2;scene.add(base)
  const camera=new T.PerspectiveCamera(40,1,.036,300)
  const ctrl=new OrbitControls(camera,canvas)
  const menu=document.createElement('select')
  menu.setAttribute('aria-label','选择空间')
  const views=[v,v.overview,v.detail,...v.stops]
  views.forEach((p,i)=>menu.add(new Option(p.label||'泳池外景',i)))
  el('detail').after(el('overview-template').content.cloneNode(true))
  el('overview').innerText='俯视'
  el('overview').setAttribute('aria-label',v.overview.label)
  el('overview').title=v.overview.label
  el('overview').after(menu)
  let active=v,dirty=true,playing=false,indoor=false
  function play(on){
    if(on&&indoor)pose(v)
    playing=on
    el('play').innerHTML=on?'Ⅱ　暂停':'▶　环绕'
    el('play').setAttribute('aria-pressed',String(on))
  }
  function fit(){
    const ratio=innerWidth/innerHeight
    camera.aspect=ratio
    if(indoor){
      camera.fov=Math.min(91,active.fov*Math.max(1,Math.sqrt(1.5/ratio)))
    }else{
      const h=Math.max(active.height,active.minWidth/ratio)
      camera.fov=2*Math.atan(h/(2*new T.Vector3(...active.offset).length()))*180/Math.PI
    }
    camera.updateProjectionMatrix()
    renderer.setSize(innerWidth,innerHeight)
    dirty=true
  }
  function pose(p){
    play(false)
    active=p
    menu.selectedIndex=views.indexOf(p)
    indoor=p!==v&&p!==v.overview
    for(const o of roof)o.visible=p!==v.overview&&!p.cutaway
    renderer.shadowMap.needsUpdate=true
    const delta=new T.Vector3(...p.offset)
    ctrl.target.set(...p.target)
    camera.position.copy(ctrl.target).add(delta)
    if(indoor)ctrl.target.copy(camera.position).addScaledVector(delta.normalize(),-.045)
    ctrl.minDistance=indoor?.045:3
    ctrl.maxDistance=indoor?.045:69
    ctrl.minPolarAngle=.003;ctrl.maxPolarAngle=indoor?3.05:1.52
    ctrl.enableZoom=!indoor;ctrl.enablePan=!indoor
    ctrl.rotateSpeed=indoor?-.43:.82
    camera.zoom=1
    document.querySelector('aside').innerHTML=indoor?'拖动环顾　·　滚轮缩放　·　方向键移动<br>H 隐藏界面　·　空格回到外景环绕':'拖动旋转　·　滚轮缩放　·　右键平移<br>空格播放或暂停　·　H 隐藏界面'
    fit();ctrl.update()
  }
  function hide(){document.body.classList.toggle('clean');dirty=true}
  el('play').onclick=()=>play(!playing)
  el('home').onclick=()=>pose(v)
  el('detail').onclick=()=>pose(v.detail)
  el('overview').onclick=()=>pose(v.overview)
  el('hide').onclick=hide
  el('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
  menu.onchange=()=>{pose(views[menu.selectedIndex]);menu.blur()}
  ctrl.addEventListener('start',()=>play(false))
  ctrl.addEventListener('change',()=>dirty=true)
  canvas.addEventListener('wheel',e=>{
    if(!indoor||!ctrl.enabled)return
    camera.zoom=T.MathUtils.clamp(camera.zoom*Math.exp(-e.deltaY*.001),.84,3.65)
    camera.updateProjectionMatrix();dirty=true
  })
  let down
  canvas.addEventListener('pointerdown',e=>down=[e.clientX,e.clientY])
  canvas.addEventListener('click',e=>{
    if(document.body.classList.contains('clean')&&down&&Math.hypot(e.clientX-down[0],e.clientY-down[1])<6)hide()
  })
  addEventListener('keydown',e=>{
    if(e.defaultPrevented||!ctrl.enabled||e.target.closest?.('input,select,textarea')||e.altKey||e.ctrlKey||e.metaKey)return
    if(e.code==='Space'&&!e.repeat){e.preventDefault();play(!playing)}
    if(e.code==='KeyH'&&!e.repeat)hide()
    if(indoor){
      const a=['ArrowUp','ArrowLeft','ArrowDown','ArrowRight'].indexOf(e.code)
      if(a>=0){
        e.preventDefault()
        const dir=camera.getWorldDirection(new T.Vector3());dir.y=0
        dir.normalize().applyAxisAngle(new T.Vector3(0,1,0),a*Math.PI/2).multiplyScalar(.09)
        camera.position.add(dir);ctrl.target.add(dir);ctrl.update();dirty=true
      }
    }
  })
  addEventListener('resize',fit)
  const system={dock:false,live:true}
  const animate=household(home,water,views,pose,()=>active,()=>dirty=true,system)
  const update=smart({scene,home,camera,ctrl,pose,views,renderer,sky,sun,rim,base,water,current:()=>active,system})
  // Bound the fragment shader cost of local lights. Keep the count stable to
  // avoid recompiling shaders when a reading lamp switches on.
  const locals=scene.children.filter(o=>o.isPointLight)
  function prioritizeLights(){
    const at=indoor?camera.position:ctrl.target
    for(const l of locals){
      const d=l.position.distanceToSquared(at)
      l.userData.weight=l.intensity/(1+d/(indoor?1:120))
    }
    locals.sort((a,b)=>b.userData.weight-a.userData.weight)
    for(let i=0;i<locals.length;i++)locals[i].visible=i<7
  }
  // Keep the food in view when the kitchen console covers part of the canvas.
  let framing=''
  function frameKitchen(){
    const remote=el('drawer')
    const visible=indoor&&!remote.hidden&&(!el('page4').hidden||!el('page10').hidden||!el('page11').hidden||!el('page12').hidden||!el('page13').hidden)&&!document.body.classList.contains('clean')
    const size=visible?[innerWidth,innerHeight,remote.offsetHeight,active.label].join('/'):''
    if(framing===size)return
    framing=size
    if(!visible)camera.clearViewOffset()
    else{
      const w=innerWidth,h=innerHeight,box=remote.getBoundingClientRect()
      const side=w>=900
      const x=side?box.left*.47:w/2,y=side?h*.50:(box.bottom+h-70)/2
      const scale=side?Math.min(.90,box.left/(h*1.2)):Math.max(.42,Math.min(.89,(h-70-box.bottom)/(h*.62)))
      camera.setViewOffset(w*scale,h*scale,w*scale/2-x,h*scale/2-y,w,h)
    }
    dirty=true
  }
  let slowOrbit=false,priorOrbit=0
  pose(v)
  let last=performance.now(),tick=last
  function loop(now){
    if(now-tick>39){
      if(ctrl.enabled&&animate(Math.min(2,(now-tick)/1000)))dirty=true
      if(update(Math.min(1.65,(now-tick)/1000)))dirty=true
      tick=now
    }
    if(playing){
      if(priorOrbit&&now-priorOrbit>130)slowOrbit=true
      priorOrbit=now
      const theta=Math.min(now-last,200)*Math.PI*2/(v.seconds*1000)
      camera.position.sub(ctrl.target).applyAxisAngle(new T.Vector3(0,1,0),theta).add(ctrl.target)
      ctrl.update();dirty=true
    }
    if(!playing)priorOrbit=0
    const ratio=playing&&slowOrbit?Math.min(fullRatio,.62):fullRatio
    if(renderer.getPixelRatio()!==ratio){renderer.setPixelRatio(ratio);dirty=true}
    last=now
    frameKitchen()
    if(dirty){
      prioritizeLights()
      // Keep the far garden, clear foreground canopies while inspecting façades.
      const p=camera.position
      const r=Math.hypot(p.x,p.z)
      for(const o of westGrove)o.visible=indoor||p.y>r*.92||p.x> -6&&p.z> -9
      for(const o of trees){
        const q=o.position
        o.visible=indoor||r<12||p.y>r*.92||q.x*p.x+q.z*p.z<r*8
      }
      renderer.render(scene,camera);dirty=false
    }
    requestAnimationFrame(loop)
  }
  loop(last)
  el('err').remove()
}
start().catch(e=>{el('err').textContent='加载失败 '+e.message;console.error(e)})


