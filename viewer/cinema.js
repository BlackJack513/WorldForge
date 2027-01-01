import * as T from 'three'
// A silent looping landscape for the private screening room.
export function cinema(home,bed=false){
  const canvas=document.createElement('canvas')
  canvas.width=960;canvas.height=540
  const c=canvas.getContext('2d')
  const tex=new T.CanvasTexture(canvas);tex.colorSpace=T.SRGBColorSpace
  tex.generateMipmaps=false;tex.minFilter=T.LinearFilter
  const surface=new T.Mesh(new T.PlaneGeometry(3.431,1.927),new T.MeshBasicMaterial({map:tex}))
  surface.rotation.y=-Math.PI/2
  surface.position.set(-5.374,1.643,2.647)
  surface.name='DISPLAY_film';surface.visible=false;home.add(surface)
  if(bed){
    surface.rotation.y=Math.PI
    surface.name='BEDMOVIE_film'
    surface.position.set(7.62,2.09,4.052)
    surface.scale.set(.82,.79,1)
  }
  let last=-1
  function draw(t){
    const sky=c.createLinearGradient(0,0,0,440)
    sky.addColorStop(0,'#111133');sky.addColorStop(.42,'#514885');sky.addColorStop(.8,'#f89591');sky.addColorStop(1,'#ffc783')
    c.fillStyle=sky;c.fillRect(0,0,960,540)
    for(let i=0;i<117;i++){
      c.fillStyle='rgba(255,239,220,'+(.65+.33*Math.sin(i+2.7*t))+')'
      c.fillRect((i*347+Math.sin(.23*t)*16)%960,i*i%184,2,2)
    }
    const x=575+97*Math.sin(.116*t),y=217+28*Math.cos(.22*t)
    const glow=c.createRadialGradient(x,y,49,x,y,194)
    glow.addColorStop(0,'#ffb078a0');glow.addColorStop(1,'#ff987000')
    c.fillStyle=glow;c.fillRect(x-201,y-200,402,400)
    c.fillStyle='#ffefc1';c.beginPath();c.arc(x,y,63,0,Math.PI*2);c.fill()
    for(let i=0;i<3;i++){
      const phase=Math.sin(.116*t)*(i+1)*53
      c.fillStyle=['#945581','#523766','#241f44'][i]
      c.beginPath();c.moveTo(0,410)
      for(let j=0;j<=960;j+=3){
        const u=j+phase
        c.lineTo(j,274+i*44+39*Math.sin(u*.013+3*i)+17*Math.sin(u*.039+i)+5*Math.cos(u*.123))
      }
      c.lineTo(960,410);c.fill()
    }
    const lake=c.createLinearGradient(0,406,0,540)
    lake.addColorStop(0,'#ff9679');lake.addColorStop(.52,'#885182');lake.addColorStop(1,'#232042')
    c.fillStyle=lake;c.fillRect(0,405,960,135)
    for(let i=0;i<104;i++){
      const v=i*1.28
      c.fillStyle=i%2?'#ffdb9eaf':'#ffc7ad61'
      c.fillRect(x+Math.sin(i*6.71+2*t)*(v*.51+26)-23,407+v,20+26*Math.cos(i*1.4+t),1.3)
    }
    const u=230+155*Math.sin(t*.116)
    c.fillStyle='#1c1832';c.beginPath()
    for(const [dx,dy] of [[-56,0],[48,0],[34,13],[-33,13]])c.lineTo(u+dx,444+dy)
    c.fill();c.fillRect(u-7,337,3,110)
    c.fillStyle='#fff3ca';c.beginPath();c.moveTo(u-1,343);c.lineTo(u+42,430);c.lineTo(u-1,436);c.fill()
    c.fillStyle='#fac5a2';c.beginPath();c.moveTo(u-11,358);c.lineTo(u-45,437);c.lineTo(u-11,434);c.fill()
    tex.needsUpdate=true
  }
  return (active,t)=>{
    surface.visible=active
    if(active&&Math.floor(t*15)!==last){draw(t);last=Math.floor(t*15)}
  }
}
