import * as T from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {boardMotion} from './boardMotion.js'

const el=id=>document.getElementById(id)
async function init(){
  const view=JSON.parse(el('view').textContent)
  document.documentElement.toggleAttribute('data-dark',!!view.dark)
  const film=location.search==='?film'
  if(film) document.body.classList.add('clean')
  const renderer=new T.WebGLRenderer({antialias:true,alpha:true})
  document.body.prepend(renderer.domElement)
  renderer.shadowMap.enabled=true
  renderer.shadowMap.type=T.PCFSoftShadowMap
  renderer.setPixelRatio(Math.min(devicePixelRatio,1.75))
  const scene=new T.Scene()
  if(film){
    // Bake the backdrop into the canvas. No browser controls enter the video.
    const bg=document.createElement('canvas')
    bg.width=innerWidth
    bg.height=innerHeight
    const ctx=bg.getContext('2d')
    const sky=ctx.createLinearGradient(0,0,innerWidth,innerHeight)
    sky.addColorStop(0,'#c2e6ea')
    sky.addColorStop(.62,'#afd4db')
    sky.addColorStop(1,'#8bbac9')
    ctx.fillStyle=sky
    ctx.fillRect(0,0,innerWidth,innerHeight)
    ctx.scale(innerWidth,innerHeight)
    const halo=ctx.createRadialGradient(.35,.17,0,.35,.17,.58)
    halo.addColorStop(0,'#fff7db')
    halo.addColorStop(1,'#fff7db00')
    ctx.fillStyle=halo
    ctx.fillRect(0,0,1,1)
    scene.background=new T.CanvasTexture(bg)
    scene.background.colorSpace=T.SRGBColorSpace
  }
  const bytes=Uint8Array.from(atob(el('asset').textContent),c=>c.charCodeAt(0))
  const model=(await new GLTFLoader().parseAsync(bytes.buffer,'')).scene
  model.traverse(m=>{
    if(!m.isMesh) return
    m.castShadow=m.receiveShadow=true
    m.material.side=T.DoubleSide
  })
  scene.add(model)
  scene.add(new T.HemisphereLight(0xfff8eb,0xb5c9e9,1.72))
  const key=new T.DirectionalLight(0xffe0b9,2.35)
  key.position.set(-6,12,7)
  key.castShadow=true
  key.shadow.mapSize.set(2048,2048)
  Object.assign(key.shadow.camera,{left:-7,right:7,bottom:-7,top:7,near:1,far:31})
  if(view.boardMotion){
    Object.assign(key.shadow.camera,{left:-14,right:14,bottom:-14,top:14,far:38})
    key.shadow.camera.updateProjectionMatrix()
  }
  key.shadow.normalBias=.013
  key.shadow.bias=-.00018
  key.shadow.autoUpdate=false
  key.shadow.needsUpdate=true
  const rim=new T.DirectionalLight(0xd5f6ff,1.1)
  rim.position.set(2,4,-5)
  scene.add(key,rim)
  const ground=new T.Mesh(new T.PlaneGeometry(90,90),new T.ShadowMaterial({opacity:.16,color:0x254453}))
  ground.rotation.x=-Math.PI/2
  ground.position.y=view.floor
  ground.receiveShadow=true
  scene.add(ground)
  function glow(stops,size,opacity){
    const el=document.createElement('canvas')
    el.width=el.height=256
    const ctx=el.getContext('2d'),g=ctx.createRadialGradient(128,128,0,128,128,128)
    for(const [r,c] of stops) g.addColorStop(r,c)
    ctx.fillStyle=g
    ctx.fillRect(0,0,256,256)
    const map=new T.CanvasTexture(el)
    map.colorSpace=T.SRGBColorSpace
    const mat=new T.MeshBasicMaterial({map,transparent:true,opacity,depthWrite:false})
    return new T.Mesh(new T.PlaneGeometry(size,size),mat)
  }
  const shade=glow([[0,'#0b3849'],[.72,'#0b3849'],[1,'#0b384900']],view.shadowSize,.34)
  shade.rotation.x=-Math.PI/2
  shade.position.y=view.floor+.008
  const flare=glow([[0,'#fff9c2'],[.32,'#ffc34488'],[1,'#ffaf3100']],2.55,.7)
  flare.material.blending=T.AdditiveBlending
  scene.add(shade)
  if(view.flare) scene.add(flare)
  const motion=view.boardMotion&&!film ? boardMotion(renderer,scene,model) : null
  const camera=new T.OrthographicCamera(-9,9,5,-5,.05,120)
  const controls=new OrbitControls(camera,renderer.domElement)
  let dirty=true
  controls.maxPolarAngle=1.53
  controls.minZoom=view.overview ? .105 : .55
  controls.maxZoom=8
  controls.zoomSpeed=1.15
  let playing=view.autoplay!==false&&!matchMedia('(prefers-reduced-motion: reduce)').matches
  function play(on){
    playing=on
    el('play').innerHTML=on?'Ⅱ　暂停':'▶　环绕'
    el('play').setAttribute('aria-pressed',String(on))
  }
  let activePose=view
  function pose(shot){
    dirty=true
    activePose=shot
    controls.target.set(...shot.target)
    camera.position.copy(controls.target).add(new T.Vector3(...shot.offset))
    camera.zoom=shot.zoom??1
    resize()
    camera.updateProjectionMatrix()
    controls.update()
  }
  function frame(){
    const aspect=innerWidth/innerHeight
    const dock=document.body.classList.contains('clean')?0:Math.min(.24,64/innerHeight)
    let h=Math.max(view.height/(1-dock),view.minWidth/aspect)/2
    if(activePose===view.overview && !view.boardMotion) camera.zoom=2*h/Math.max(activePose.height/(1-dock),activePose.minWidth/aspect)
    if(view.boardMotion && activePose!==view.detail){
      // Reserve room for the corners during a turn, without changing
      // the user's zoom. Measure both projected axes of the board.
      const [w,d]=view.boardMotion
      const direction=camera.position.clone().sub(controls.target).normalize()
      const a=Math.atan2(direction.x,direction.z)
      const c=Math.abs(Math.cos(a)),s=Math.abs(Math.sin(a))
      const width=w*c+d*s+1.5
      const height=(w*s+d*c)*Math.abs(direction.y)+1.1*Math.hypot(direction.x,direction.z)+1.5
      h=Math.max(h,width/(2*aspect),height/(2*(1-dock)))
    }
    const shift=aspect>1 ? h*dock : 0
    Object.assign(camera,{top:h-shift,bottom:-h-shift,left:-h*aspect,right:h*aspect})
    camera.updateProjectionMatrix()
  }
  function resize(){
    frame()
    dirty=true
    renderer.setSize(innerWidth,innerHeight)
  }
  function hide(){document.body.classList.toggle('clean');resize()}
  el('play').onclick=()=>play(!playing)
  el('home').onclick=()=>{play(false);pose(view)}
  el('detail').onclick=()=>{play(false);pose(view.detail)}
  if(view.overview){
    el('detail').after(el('overview-template').content.cloneNode(true))
    const btn=el('overview')
    btn.title=view.overview.label
    btn.setAttribute('aria-label',btn.title)
    btn.onclick=()=>{play(false);pose(view.overview)}
  }
  el('hide').onclick=hide
  el('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
  let dragging=false
  controls.addEventListener('start',()=>{dragging=true;play(false)})
  controls.addEventListener('end',()=>{dragging=false;dirty=true})
  let pointer
  renderer.domElement.addEventListener('pointerdown',e=>{pointer=[e.clientX,e.clientY]})
  renderer.domElement.addEventListener('click',e=>{
    if(document.body.classList.contains('clean')&&pointer&&Math.hypot(e.clientX-pointer[0],e.clientY-pointer[1])<5) hide()
  })
  addEventListener('keydown',e=>{
    if(e.repeat||e.ctrlKey||e.altKey||e.metaKey) return
    if(e.code==='Space'){e.preventDefault();play(!playing)}
    if(e.code==='KeyH') hide()
  })
  addEventListener('resize',resize)
  pose(view)
  play(playing)
  let last=performance.now()
  const axis=new T.Vector3(0,1,0)
  controls.addEventListener('change',()=>dirty=true)
  function loop(now){
    const dt=Math.min((now-last)/1000,.2)
    last=now
    if(playing){
      camera.position.sub(controls.target).applyAxisAngle(axis,dt*2*Math.PI/view.seconds).add(controls.target)
      controls.update()
    }
    if(motion && !playing && !dragging && motionActive)dirty=true
    if(dirty){
      if(view.boardMotion)frame()
      motionActive=(playing||dragging)&&camera.zoom<2.5
      motion?.(motionActive)
      flare.quaternion.copy(camera.quaternion)
      if(view.flare)flare.position.set(...view.flare).addScaledVector(camera.getWorldDirection(new T.Vector3()),-.59)
      renderer.render(scene,camera)
      dirty=false
    }
    if(!film)requestAnimationFrame(loop)
  }
  let motionActive=false
  if(film){
    play(false)
    window.renderFrame=fraction=>{
      camera.position.set(...view.offset).applyAxisAngle(axis,2*Math.PI*fraction).add(controls.target)
      controls.update()
      dirty=true
      loop(last)
      return renderer.domElement
    }
  }
  loop(last)
  el('err').remove()
}
init().catch(e=>{el('err').textContent='预览加载失败，请使用支持 WebGL 2 的浏览器。'+e.message;console.error(e)})
