import assets from '../works/004-our-courtyard/source/assets/records.js'
export const discs=['窗外正在下雨','星期六的下午','森林来信','壁炉旁的夜晚','她睡着了','两个人的家','Sunday']
export const channels=['唱片','窗外雨','滴水檐','远雷','溪水','林鸟','壁炉','翻页']
export const soundDefaults=[53,45,24,0,24,12,16,53]
export function player(camera,state,end){
  let ctx,main,eq,pan,analyser,master,noise,meters,started=false,loading=0,playing=false
  let t=0,next=[0,0,0,0,0,0,0],rain,flow,spin=0
  const el=new Audio()
  el.preload='auto'
  el.onended=()=>{playing=false;end()}
  const set=(param,val,d=.14)=>param.setTargetAtTime(val,ctx.currentTime,d)
  function filter(src,freq,type,output,q=.8){
    const f=ctx.createBiquadFilter();f.type=type;f.frequency.value=freq;f.Q.value=q;src.connect(f);f.connect(output);return f
  }
  function envelope(i,len,v,p){
    const g=ctx.createGain(),a=ctx.currentTime
    g.gain.setValueAtTime(0,a);g.gain.linearRampToValueAtTime(v,a+Math.min(.05,len*.11));g.gain.exponentialRampToValueAtTime(.00001,a+len)
    const st=ctx.createStereoPanner();st.pan.value=p;g.connect(st).connect(main[i]);return g
  }
  const rnd=()=>Math.random()*2-1
  function air(i,len,v,f,q=.65){
    if(!ctx)return
    const src=ctx.createBufferSource();src.buffer=noise;src.loop=true
    filter(src,f,'bandpass',envelope(i,len,v,rnd()*.75),q);src.start(0,Math.random()*2);src.stop(ctx.currentTime+len)
  }
  function drop(i,d,a,b,v,p){
    const src=ctx.createOscillator()
    src.frequency.setValueAtTime(a,ctx.currentTime);src.frequency.exponentialRampToValueAtTime(b,ctx.currentTime+d*.7)
    src.connect(envelope(i,d,v,p));src.start();src.stop(ctx.currentTime+d)
  }
  function enable(){
    if(ctx){ctx.resume();return}
    ctx=new AudioContext()
    master=ctx.createGain();const limit=ctx.createDynamicsCompressor();limit.threshold.value=-14;limit.ratio.value=5;master.connect(limit).connect(ctx.destination)
    eq=ctx.createBiquadFilter();eq.type='lowpass';eq.connect(master)
    main=channels.map((_,i)=>{const g=ctx.createGain();g.gain.value=0;g.connect(i>0&&i<6?eq:master);return g})
    analyser=ctx.createAnalyser();analyser.fftSize=256;meters=new Uint8Array(128)
    pan=ctx.createStereoPanner();ctx.createMediaElementSource(el).connect(analyser).connect(pan).connect(main[0])
    noise=ctx.createBuffer(2,ctx.sampleRate*5,ctx.sampleRate)
    for(let i=0;i<2;i++){const b=noise.getChannelData(i);for(let j=0;j<b.length;j++)b[j]=rnd()}
    flow=ctx.createBufferSource();flow.loop=true;flow.buffer=noise;filter(flow,760,'lowpass',main[4],.5);flow.start()
    const bytes=Uint8Array.from(atob(assets.Track6),c=>c.charCodeAt(0))
    ctx.decodeAudioData(bytes.buffer).then(b=>{
      const n=ctx.sampleRate
      for(let i=0;i<b.numberOfChannels;i++){
        const c=b.getChannelData(i)
        for(let j=0;j<n;j++)c[24*n+j]=c[24*n+j]*(1-j/n)+c[n+j]*j/n
      }
      rain=ctx.createBufferSource();rain.buffer=b;rain.loop=true;rain.loopStart=2;rain.loopEnd=25;rain.connect(main[1]);rain.start(0,2)
    })
    ctx.resume()
  }
  function request(i){
    enable();el.pause()
    el.src='data:audio/mpeg;base64,'+assets[i===6?'Sunday':'Track'+(i||6)]
    state.disc=i;state.muted=false;loading=2.8;started=false;playing=true;spin=0
  }
  function toggle(){
    enable()
    if(!el.src||el.ended){request(state.disc);return}
    playing=!playing
    if(playing){state.muted=false;if(started)el.play().catch(()=>{playing=false})}
    else el.pause()
  }
  function update(dt,win){
    if(!ctx)return 0
    if(playing){
      loading=Math.max(0,loading-dt)
      if(!loading&&!started){started=true;air(0,.15,.091,1243);el.play().catch(()=>{playing=false})}
      if(loading<.8)spin-=3.49*dt
    }
    const outside=camera.position.x< -13||camera.position.z>5||camera.position.z< -8.6
    const distance=Math.hypot(camera.position.x+10.66,camera.position.z+3.32)
    const zone=state.lounge
    const near=zone?Math.max(0,1-Math.hypot(camera.position.x-2.55,camera.position.z)/7):0
    set(eq.frequency,outside?15500:near>.24?700+4300*zone.window:1150+win*13500)
    set(master.gain,state.muted?0:.79)
    set(pan.pan,state.phones?0:Math.max(-.65,Math.min(.65,(camera.position.z+3.32)*-.16)))
    const v=state.vol.map(n=>n/100)
    const sound=state.phones?1:Math.min(1,4.5/(distance+.6))
    const garden=(outside?1:.59+.41*win)*(state.phones?.25:1)
    const gains=[sound,garden*.74,garden,garden,garden*.5,garden,.92*sound,1]
    if(near>0){
      const x=near*near
      const room=[sound*.16,zone.rain*.82,zone.rain*.45,zone.rain>.7?.18:0,zone.pool*.56,0,zone.fire]
      for(let i=0;i<room.length;i++)gains[i]=gains[i]*(1-x)+(i?1:sound*.16)*x
      for(let i=1;i<room.length;i++)v[i]=v[i]*(1-x)+room[i]*x
    }
    if(state.patio&&camera.position.z>4.81&&camera.position.z<15){
      const terrace=state.patio
      if(terrace.stereo)gains[0]=Math.max(gains[0],Math.min(1,2.7/(1+Math.hypot(camera.position.x-8.85,camera.position.z-9))))
      v[1]=[0,0,.45,.8,0,0,0,0][state.weather]
      v[2]=[2,3,4].includes(state.weather)?.27:0
      v[3]=state.weather===3?.13:0
      v[4]=terrace.splash?.63:terrace.cover?.04:.31
      v[5]=terrace.dark?0:.11
      if(terrace.grill&&Math.random()<dt*7)air(4,.25,.17,3100)
      if(terrace.dark&&Math.random()<dt*1.2)drop(4,.135,3040,3130,.043,.46)
    }
    main.forEach((g,i)=>set(g.gain,gains[i]*v[i]))
    t+=dt
    if(t>next[2]){next[2]=t+.09+Math.random()*.63;drop(2,.089,490+Math.random()*250,1030,.069,rnd()*.51);air(2,.124,.063,3460)}
    if(t>next[3]){next[3]=t+12+Math.random()*23;air(3,7,2.15,74,1.6);air(3,4,.92,133)}
    if(t>next[4]){next[4]=t+.045;air(4,.19,.12,1260+rnd()*425)}
    if(t>next[5]){next[5]=t+(Math.random()<.52?.162:3+Math.random()*7);drop(5,.24,2310+rnd()*340,3840+rnd()*720,.049,rnd()*.64)}
    if(t>next[6]){next[6]=t+.043+Math.random()*.36;air(6,.28,.32,213);air(6,.048,.123,2600)}
    analyser.getByteTimeDomainData(meters)
    return Math.min(1,Math.sqrt(meters.reduce((s,n)=>s+(n-128)**2,0)/128)/18)*v[0]*1.86
  }
  return {enable,request,toggle,update,flip(){enable();air(7,.61,.19,2450);air(7,.364,.21,670)},pour(){enable();air(7,2.5,.32,1290)},
    get play(){return playing},get spin(){return spin},get loading(){return loading},get progress(){return el.currentTime/(el.duration||1)},get enabled(){return !!ctx}}
}
