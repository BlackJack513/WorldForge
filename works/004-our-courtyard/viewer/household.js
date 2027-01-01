/** Model pivots are shared with the Blender timeline. Local +Y is up in GLB. */
export function household(home,water,views,visit,selected,redraw,system){
  const panel=document.createElement('nav')
  panel.id='household'
  panel.setAttribute('aria-label','屋内互动')
  panel.innerHTML='<button id="dish">打开洗碗机</button><button id="closet">打开衣柜</button><button id="bot">看扫地机扫地</button><button id="life"></button>'
  document.body.append(panel)
  const el=id=>document.getElementById(id)
  const nodes=home.children.filter(o=>/^(DISH|RACK|LEAF|BOT|SPIN|SHIP|FAN|FIRE|RIPPLE|FLOW)_/.test(o.name))
  const moving=nodes.map(o=>({o,n:o.name,p:o.position.clone()}))
  const doors={dish:{goal:0,value:0,label:'洗碗机'},closet:{goal:0,value:0,label:'衣柜'}}
  const go=label=>{const v=views.find(p=>p.label===label);if(v&&v!==selected())visit(v)}
  for(const [id,d] of Object.entries(doors)){
    el(id).onclick=()=>{
      go(d.label);d.goal=1-d.goal
      el(id).textContent=(d.goal?'关闭':'打开')+d.label
      el(id).setAttribute('aria-pressed',String(!!d.goal))
      redraw()
    }
  }
  let seconds=0,live=!matchMedia('(prefers-reduced-motion: reduce)').matches
  const state=()=>{system.live=live;el('life').textContent=live?'暂停日常':'播放日常';el('life').setAttribute('aria-pressed',String(!live))}
  state()
  el('life').onclick=()=>{live=!live;state();redraw()}
  el('bot').onclick=()=>{seconds=0;live=true;state();go('扫拖机器人');redraw()}
  const smooth=x=>{const u=Math.min(1,Math.max(0,x));return u*u*(3-2*u)}
  let dock=0,brush=0,sweeping=false
  return dt=>{
    const parked=Number(Boolean(system.dock||system.quiet))
    const changing=Object.values(doors).some(d=>d.goal!==d.value)
    system.parking=dock
    if(!changing&&!live&&dock===parked&&!system.sweep&&!sweeping)return false
    for(const d of Object.values(doors))d.value+=Math.sign(d.goal-d.value)*Math.min(Math.abs(d.goal-d.value),dt/1.9)
    dock+=Math.sign(parked-dock)*Math.min(Math.abs(parked-dock),dt/6)
    system.parking=dock
    const home=smooth((dock-.39)/.61)
    if(live){
      seconds+=dt*(1-smooth(dock/.4))
      brush+=dt*(1-home)
    }
    const t=seconds,u=t*36/37%12
    let y=-3.354*(smooth(u/5)-smooth((u-6)/5))*(1-smooth(dock/.39))-.07*home
    let r=Math.PI*(smooth(u-5)+smooth(u-11))*(1-home)+Math.PI*.5*home
    let cx=.146+3.916*home
    sweeping=!!system.sweep
    if(sweeping){
      const [x,py,angle]=system.sweep
      cx=x;y=py-3.74;r=angle;brush+=dt
    }
    water.uniforms.time.value=t
    for(const {o,n,p} of moving){
      if(n.startsWith('DISH'))o.rotation.x=-Math.PI*.5*smooth(doors.dish.value*1.63)
      if(n.startsWith('RACK'))o.position.z=p.z-.435*smooth((doors.dish.value-.623)/.377)
      if(n.startsWith('LEAF'))o.rotation.y=(n.startsWith('LEAF_L')?-1:1)*1.489*smooth((doors.closet.value-.076*Number(n[6]))*1.21)
      if(n.startsWith('BOT')){o.position.x=cx;o.position.z=p.z-y;o.rotation.y=r}
      if(n.startsWith('SPIN')){
        const k=n.startsWith('SPIN_L')?-1:1,x=.151*k,z=.136
        o.position.set(cx+Math.cos(r)*x+Math.sin(r)*z,p.y,-3.74-y-Math.sin(r)*x+Math.cos(r)*z)
        o.rotation.y=r+k*brush*6.5
      }
      if(n.startsWith('SHIP')){
        const k=n.startsWith('SHIP_B')?1:-1
        o.position.z=p.z-k*.359*Math.sin(1.88*t)
        o.position.y=p.y+k*.167*Math.sin(3.1*t)
      }

      if(n.startsWith('FIRE'))o.scale.y=1+.14*Math.sin(8.3*t)+.09*Math.sin(13.49*t)
      if(n.startsWith('RIPPLE'))o.scale.x=o.scale.z=1+.49*Math.sin(t*5)
      if(n.startsWith('FLOW'))o.scale.x=o.scale.z=1+.135*Math.sin(t*15)
    }
    return true
  }
}
