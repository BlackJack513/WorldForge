import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
const el=k=>document.getElementById(k)
async function boot(){
 const mv=JSON.parse(el('path').textContent)
 const data=Uint8Array.from(atob(el('model').textContent),c=>c.charCodeAt(0))
 const {scene:home,animations}=await new GLTFLoader().parseAsync(data.buffer,'')
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(38,1,.033,38)
 const renderer=new T.WebGLRenderer({antialias:true,alpha:true})
 scene.background=new T.Color('#f5e7d2')
 renderer.outputColorSpace=T.SRGBColorSpace
 renderer.setPixelRatio(Math.min(1.65,devicePixelRatio))
 document.body.prepend(renderer.domElement)
 scene.add(home)
 const ctrl=new OrbitControls(cam,renderer.domElement)
 ctrl.minDistance=.32;ctrl.maxDistance=16;ctrl.maxPolarAngle=Math.PI*.83
 const mix=new T.AnimationMixer(home)

 const actions=animations.map(clip=>mix.clipAction(clip).setLoop(T.LoopOnce,1))
 actions.forEach(a=>a.clampWhenFinished=true)
 const amb=new T.HemisphereLight(0xfff5f8,0xf1d5dd,1.94)
 const key=new T.DirectionalLight(0xfff0dc,1.51)
 const rim=new T.DirectionalLight(0xdad9ff,.76)
 key.position.set(2.95,4.2,2.6);rim.position.set(-3,3,-3)
 scene.add(amb,key,rim)
 const win=home.getObjectByName('右窗与纱帘')
 const setting=[]
 home.traverse(o=>{
   if(!o.isMesh)return
   o.frustumCulled=false
   let n=o
   while(n&&!n.name.startsWith('ZQ_')) n=n.parent
   if(!n||n.name.startsWith('ZQ_linen'))setting.push(o)
   const apply=m=>{
      m.side=T.DoubleSide
      if(m.metalness>.3)m.metalness=.18
      if(!n)return m
      if(/^ZQ_(eyes|lids|shut)_/.test(n.name)&&m.name[0]!=='S')return new T.MeshBasicMaterial({color:m.color,side:T.DoubleSide})
      
      const mat=m.clone()
      // All variants share the same callback source, so Three needs a distinct key per treatment.
      const treatment=/^ZQ_(fringe|locks|temple)/.test(n.name)&&m.name[0]==='H'?'hair':
        /裙裾|垂袖/.test(n.name)&&m.name[0]==='F'?'silk':
        /^ZQ_(head|lids|shut)_/.test(n.name)&&m.name[0]==='S'?'skin':'base'
      mat.customProgramCacheKey=()=>treatment
      mat.onBeforeCompile=shader=>{
        shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
        float nd=dot(normal,normalize(mat3(viewMatrix)*vec3(.49,.76,.46)));
        float edge=1.-smoothstep(.025,.27,abs(dot(normal,normalize(vViewPosition))));
        float level=.38+.32*smoothstep(-.25,-.07,nd)+.30*smoothstep(.1,.79,nd);
        vec3 porcelain=diffuseColor.rgb*mix(vec3(.685,.617,.79),vec3(1.058,1.035,1.062),level);
        outgoingLight=mix(porcelain,outgoingLight,.075)*(1.-.60*edge);
        ${treatment==='hair'?'outgoingLight=diffuseColor.rgb*mix(vec3(.705,.654,.849),vec3(1.052,1.035,1.054),.24+.76*smoothstep(-.42,.67,nd))*(1.-.33*edge);':''}
        ${treatment==='silk'?'outgoingLight=diffuseColor.rgb*mix(vec3(.528,.44,.67),vec3(1.093,1.068,1.118),.34+.42*smoothstep(-.25,.29,nd)+.24*smoothstep(.11,.63,nd))*(1.-.46*edge);':''}
        ${treatment==='skin'?'outgoingLight=diffuseColor.rgb*mix(vec3(.938,.817,.881),vec3(1.013,.983,1.),smoothstep(-.2,.33,nd))*(1.-.36*edge);':''}
        #include <opaque_fragment>`)
      }
      return mat
   }
   o.material=Array.isArray(o.material)?o.material.map(apply):apply(o.material)
 })
 let frame=450,clock=0,track=-1,running=false,free=false,dirty=true,t0=performance.now(),angle=9,spin=false
 const start=()=>track===1?450:0,end=()=>track===1?599:449
 function size(){
   cam.aspect=innerWidth/innerHeight
   renderer.setSize(innerWidth,innerHeight)
   cam.updateProjectionMatrix();dirty=true
 }
 size();addEventListener('resize',size)
 function pose(){
    const studio=frame>=450
    if(track!==Number(studio)){
      mix.stopAllAction();track=Number(studio);actions[track].reset().play()
      setting.forEach(o=>o.visible=!studio)
      scene.background=studio?null:new T.Color('#f5e7d2')
      el('slider').max=end()-start()
      document.body.classList.toggle('studio',studio)
    }
    actions[track].paused=false
    actions[track].time=(frame-start())/30
    mix.update(0)
    if(!free){
      const [[x,y,z],[a,b,c],f]=mv[frame]
      let bottom=document.body.classList.contains('clean')?0:Math.min(.37,(document.querySelector('footer').offsetHeight+innerHeight*.05)/innerHeight)
      if(studio){
        const close=angle===9, theta=close?.045:angle,dist=close?2.7:11.4
        ctrl.target.set(close?a:.018,close?c:.925,close?-b:Math.abs(theta)===Math.PI/2?-.19:0)
        cam.position.copy(ctrl.target).add(new T.Vector3(Math.sin(theta)*dist,close?.034:.016,Math.cos(theta)*dist))
        cam.fov=2*Math.atan((close?.248:1.004)*Math.max(1,(close?.89:.596)*(1-bottom)/cam.aspect)/dist/(1-bottom))*180/Math.PI
      }else{
        cam.position.set(x,z,-y);ctrl.target.set(a,c,-b)
        cam.fov=2*Math.atan(Math.tan(f*Math.PI/360)*Math.max(1,Math.sqrt(1.25/cam.aspect))/(1-bottom))*180/Math.PI
      }
      cam.setViewOffset(innerWidth,innerHeight,0,bottom*innerHeight/2,innerWidth,innerHeight)
      cam.updateProjectionMatrix();ctrl.update()
    }
    win.visible=!studio&&cam.position.x<1.919
    el('mode').textContent=free?'复位':'环绕'
    el('mode').classList.toggle('on',spin)
    el('slider').value=frame-start();el('toggle').textContent=running?'暂停':frame===end()?'重播':'播放'
    el('time').textContent=((frame-start())/30).toFixed(1)+' / '+(studio?5:15)+' s'
    renderer.render(scene,cam)
    dirty=false
 }
 function jump(j,play=false,reset=true){
   frame=Number(j);clock=frame/30;running=play
   if(reset){free=false;spin=false}
   t0=performance.now();dirty=true
 }
 ctrl.addEventListener('start',()=>{free=true;spin=false;dirty=true})
 ctrl.addEventListener('change',()=>dirty=true)
 el('mode').onclick=()=>{if(free){free=false;spin=false}else{free=true;spin=true}dirty=true}
 el('slider').oninput=e=>jump(start()+Number(e.target.value),false,false)
 el('toggle').onclick=()=>jump(frame===end()?start():frame,!running,false)
 for(const b of document.querySelectorAll('[data-j]'))b.onclick=()=>{angle=0;jump(b.dataset.j)}
 for(const b of document.querySelectorAll('[data-angle]'))b.onclick=()=>{
    angle=Number(b.dataset.angle);jump(frame>=450?frame:450)
 }
 el('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
 addEventListener('keydown',e=>{
    if(e.key.toLowerCase()==='h'){document.body.classList.toggle('clean');dirty=true;return}
    if(e.code==='Space'){e.preventDefault();el('toggle').click()}
    if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();jump(T.MathUtils.clamp(frame+(e.key==='ArrowLeft'?-1:1),start(),end()),false,false)}
 })
 function loop(now){
   let dt=Math.min(.2,(now-t0)/1000)
   if(spin){ctrl.autoRotateSpeed=1.25;ctrl.autoRotate=true;ctrl.update(dt);ctrl.autoRotate=false;dirty=true}
   if(running){
     clock+=dt
     const j=Math.min(end(),Math.floor(clock*30+.00001))
     if(j!==frame){frame=j;dirty=true}
     if(j===end()){running=false;dirty=true}
   }
   t0=now;if(dirty)pose();requestAnimationFrame(loop)
 }
 el('loading').remove()
 pose();requestAnimationFrame(loop)
}
boot().catch(err=>{console.error(err);if(el('loading'))el('loading').textContent=err.message})
