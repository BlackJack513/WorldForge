import * as T from 'three'
// Two players share the actual projection surface in the room.
export function stars(scene,camera,ctrl,pose,restore){
  const board=document.createElement('canvas')
  board.width=1280;board.height=720
  const c=board.getContext('2d'),tex=new T.CanvasTexture(board)
  tex.colorSpace=T.SRGBColorSpace
  tex.generateMipmaps=false;tex.minFilter=T.LinearFilter
  const panel=new T.Mesh(new T.PlaneGeometry(3.436,1.933),new T.MeshBasicMaterial({map:tex}))
  panel.rotation.y=-Math.PI/2;panel.position.set(-5.51,1.64,2.647)
  panel.visible=false;scene.add(panel)
  const ui=document.createElement('div')
  ui.id='playroom';ui.hidden=true
  ui.innerHTML='<button data-key="KeyA">A ◀</button><button data-key="KeyD">D ▶</button><button id="again">重来</button><button id="leave">退出</button><button data-key="ArrowLeft">◀</button><button data-key="ArrowRight">▶</button>'
  // Project the same canvas over the screen between camera changes. Only the game
  // needs a new frame on each tick, even with software WebGL.
  Object.assign(board.style,{position:'fixed',left:'50%',top:'50%',transform:'translate(-50%,-50%)',pointerEvents:'none',display:'none'})
  board.id='projection'
  document.body.append(board,ui)
  const keys=new Set(),colors=['#6aefef','#ff94bb']
  let players,drops,t,next,total,burst
  function reset(){
    keys.clear();players=[320,960].map(x=>({x,score:0}))
    drops=[];t=next=total=0;burst=[]
  }
  function fit(){
    camera.fov=2*Math.atan(Math.max(1.48,1.86/camera.aspect)/3.99)*180/Math.PI
    camera.updateProjectionMatrix()
    board.style.width=innerHeight*3.436/(2*Math.tan(camera.fov*Math.PI/360)*3.99)+'px'
  }
  function start(){
    reset()
    board.style.display="block"
    pose({target:[-5.51,1.64,2.647],offset:[-3.99,0,0],fov:42})
    ctrl.enabled=false;panel.visible=true;ui.hidden=false
    document.body.classList.add('arcade');fit()
  }
  function exit(){
    board.style.display="none";ctrl.enabled=true;panel.visible=false;ui.hidden=true
    document.body.classList.remove('arcade');restore()
  }
  ui.querySelector('#again').onclick=reset;ui.querySelector('#leave').onclick=exit
  for(const button of ui.querySelectorAll('[data-key]')){
    button.onpointerdown=e=>{button.setPointerCapture(e.pointerId);keys.add(button.dataset.key)}
    button.onlostpointercapture=()=>keys.delete(button.dataset.key)
  }
  addEventListener('keydown',e=>{
    if(!panel.visible||e.metaKey||e.ctrlKey)return
    if(e.code==='Escape')exit()
    if(e.code==='KeyR')reset()
    if(['KeyA','KeyD','ArrowLeft','ArrowRight'].includes(e.code)){keys.add(e.code);e.preventDefault()}
  })
  addEventListener('keyup',e=>keys.delete(e.code));addEventListener('blur',()=>keys.clear())
  addEventListener('resize',()=>{if(panel.visible)fit()})
  const field=c.createLinearGradient(0,0,0,720)
  field.addColorStop(0,'#101335');field.addColorStop(.73,'#39204f');field.addColorStop(1,'#982e5a')
  function label(txt,x,y,size,color='#fffbeb'){
    c.fillStyle=color;c.font='bold '+size+'px system-ui';c.textAlign='center';c.fillText(txt,x,y)
  }
  function tick(dt){
    if(!panel.visible||t>=30)return false
    dt=Math.min(dt,.12);t+=dt
    c.fillStyle=field;c.fillRect(0,0,1280,720)
    c.fillStyle='#fff8'
    for(let i=0;i<170;i++)c.fillRect(i*337%1280,(i*51+t*(i%3+1)*20)%720,2,2)
    c.fillStyle='#f1edff48';c.fillRect(638,124,4,535)
    if(t>=next){
      const offset=65+Math.random()*510,rock=Math.random()<.23&&next>2
      for(let i=0;i<2;i++)drops.push({id:i,x:i?1280-offset:offset,y:108,rock})
      next+=.77-t*.01
    }
    for(const [i,p] of players.entries()){
      const dir=+keys.has(i?'ArrowRight':'KeyD')-keys.has(i?'ArrowLeft':'KeyA')
      p.x=T.MathUtils.clamp(p.x+dir*dt*535,640*i+48,640*i+592)
      c.fillStyle=colors[i];c.beginPath()
      for(const [x,y] of [[-57,22],[0,-39],[57,22],[0,9]])c.lineTo(p.x+x,603+y)
      c.fill();c.fillStyle='#fff';c.fillRect(p.x-7,600,14,30+Math.sin(t*22)*8)
      label((i?'02':'01')+'   '+p.score,i?1105:175,73,46,colors[i])
    }
    for(const d of drops){
      const p=players[d.id]
      d.y+=dt*(207+t*6)
      label(d.rock?'✹':'★',d.x,d.y+16,53,d.rock?'#ff514a':'#ffe196')
      if(Math.abs(d.y-594)<44&&Math.abs(d.x-p.x)<67){
        const v=d.rock?-1:1;p.score+=v;total+=v
        burst.push({x:d.x,y:d.y,v,t});d.y=800
      }
    }
    drops=drops.filter(d=>d.y<756)
    burst=burst.filter(d=>t-d.t<.55)
    for(const d of burst)label(d.v>0?'+1':'−1',d.x,d.y-130*(t-d.t),36,d.v>0?'#ffda68':'#ff7f68')
    label('双星同行    '+Math.ceil(30-t)+' s',640,68,42)
    label('A / D    ·    接金星，加 1 分         红刺球，扣 1 分    ·    ← / →',640,695,28)
    if(t>=30){
      c.fillStyle='#111332dd';c.fillRect(0,224,1280,230)
      label('一起拿到 '+total+' 分',640,324,62)
      label('上次最高  '+(tick.high??'—')+'    ·    按 R 再来一局',640,402,35)
      tick.high=Math.max(tick.high??-Infinity,total)
    }
    board.dataset.seconds=Math.max(0,Math.ceil(30-t));board.dataset.points=total;board.dataset.positions=players.map(p=>Math.round(p.x)).join(',')
    tex.needsUpdate=true;return true
  }
  return {start,tick,get active(){return panel.visible}}
}
