import * as T from 'three'
export const climates=['晴空','阴天','细雨','大雨','雨后','晚霞','萤火夜','落雪']
export function weather({home,scene,sun,sky,rim,renderer,camera}){
  const cloud=[0,.87,.91,1,.72,.21,.36,.97]
  const drop=[0,0,.39,1,0,0,0,0]
  const shared={time:{value:0},gust:{value:.3},density:{value:0},snow:{value:0},flies:{value:0}}
  function field(count,eaves=false){
    const g=new T.BufferGeometry(),a=[]
    for(let j=0;j<count;j++){
      // Exclude the actual villa footprint. Patios and internal courts remain open.
      let x,z
      do{x=(Math.random()-.5)*41-1;z=(Math.random()-.5)*34+2}
      while(!eaves&&((x> -14.37&&x<13.8&&z> -9.17&&z<5.92&&(Math.abs(x)>5||z<3.16))||(x> -5.7&&x<5.7&&z> -9.3&&z<3.16)))
      if(eaves){x=-14.34;z=-3.26-4.87*Math.random()}
      a.push(x,Math.random(),z)
    }
    g.setAttribute('position',new T.Float32BufferAttribute(a,3))
    const m=new T.ShaderMaterial({uniforms:shared,transparent:true,depthWrite:false,vertexShader:`
      uniform float time,gust,density,snow,flies;
      varying float intensity,kind,wind;
      void main(){
        float r=fract(position.y*177.37),rs=fract(position.y*21.78);
        kind=flies*2.+snow;wind=gust;
        float cap=${eaves?'3.13':'12.'};
        vec3 p=position;
        float fall=mix(6.+r*2.5,.49+.24*r,snow);
        p.y=fract(position.y-time*fall/cap)*cap-.25;
        p.z+=gust*.24*p.y+${eaves?'0.':'.23'}*snow*sin(time+p.x);
        if(flies>.5){p.y=.81+.63*sin(time*.88+position.y*23.);p.x+=sin(time*.47+rs*4.)*.46;}
        vec4 mv=modelViewMatrix*vec4(p,1.);
        gl_Position=projectionMatrix*mv;
        float scale=clamp(1./max(.36,-mv.z),.012,1.);
        gl_PointSize=clamp(scale*mix(91.,24.,max(flies,snow)),2.,45.);
        intensity=step(r,density)*(.25+.28*rs)*smoothstep(.1,1.,-mv.z);
        if(flies>.5)intensity*=.91+.65*sin(time*2.+position.y*15.);
      }`,fragmentShader:`
      varying float intensity,kind,wind;
      void main(){
        vec2 p=gl_PointCoord-.5;
        if(kind<.5)p.x=(p.x+p.y*wind*.24)*7.;
        float v=1.-smoothstep(.047,.49,length(p));
        if(intensity*v<.01)discard;
        gl_FragColor=vec4(kind>1.5?vec3(1.,.84,.31):vec3(.87,.935,1.),intensity*v);
      }`})
    const mesh=new T.Points(g,m);mesh.frustumCulled=false;scene.add(mesh);return mesh
  }
  const air=field(21000),drip=field(149,true)
  const rainGlass=new T.ShaderMaterial({uniforms:shared,transparent:true,depthWrite:false,side:T.DoubleSide,vertexShader:`
      varying vec2 glass;
      void main(){vec4 p=modelMatrix*vec4(position,1.);glass=p.x< -10.?p.zy:p.xy;gl_Position=projectionMatrix*viewMatrix*p;}`,
    fragmentShader:`
      varying vec2 glass;uniform float time,density;
      float rand(vec2 p){return fract(sin(dot(p,vec2(21.3,33.2)))*3157.86);}
      void main(){
        vec2 g=glass*vec2(28.,2.9);float s=rand(vec2(floor(g.x),.53));
        g.y+=time*(.19+.71*s)+s*7.;
        vec2 p=fract(g)-.5;p.x+=.08*sin(7.*g.y)+.027*sin(17.*g.y);
        float v=length(p*vec2(1.,7.4));
        float a=(1.-smoothstep(.09,.186,v))*.56+
          .21*(1.-smoothstep(.01,.041,abs(p.x)))*smoothstep(.0,.12,p.y)*(1.-smoothstep(.13,.48,p.y));
        if(a<.01||s>density)discard;
        gl_FragColor=vec4(mix(vec3(.39,.55,.69),vec3(.96,1.,1.),smoothstep(-.03,.02,p.y)),a);
      }`})
  const panels=[-1,0,1].map(i=>{
    const pane=new T.Mesh(new T.PlaneGeometry(1.385,2.98),rainGlass)
    pane.rotation.y=Math.PI/2;pane.position.set(i?-12.88:-12.793,1.55,-5.69-i*1.394)
    scene.add(pane);return pane
  })
  for(const side of [-1,1]){
    const p=new T.Mesh(new T.PlaneGeometry(3.72,3.08),rainGlass)
    p.rotation.y=Math.PI;p.position.set(side*3.1,1.61,1.703);scene.add(p);panels.push(p)
  }
  const wet=[]
  for(let j=0;j<9;j++){
    const m=new T.Mesh(new T.CircleGeometry(1,28),new T.MeshStandardMaterial({color:0x86adbc,transparent:true,roughness:.08,metalness:.24,depthWrite:false}))
    m.rotation.x=-Math.PI/2;m.position.set(-14.15+.067*(j%3),-.009,-3.67-j*.489)
    m.scale.set(.11+.018*j,.163+.01*j,1);scene.add(m);wet.push(m)
  }
  const rings=[]
  for(let i=0;i<38;i++){
    const m=new T.Mesh(new T.RingGeometry(.916,1,30),new T.MeshBasicMaterial({color:0xd2e9de,transparent:true,depthWrite:false}))
    m.position.set(-16.56+1.51*Math.random(),-.218,-3.24-Math.random()*4.87);m.rotation.x=-Math.PI/2;scene.add(m);rings.push(m)
  }
  for(let i=0;i<64;i++){
    const m=rings[0].clone();m.material=m.material.clone()
    m.position.set(-6.25+12.5*Math.random(),-.158,7.39+Math.random()*3.28);scene.add(m);rings.push(m)
  }
  // Accumulation on upward-facing exterior surfaces only
  const snowMat=new T.MeshStandardMaterial({color:0xe6f3ff,roughness:.94,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1})
  const garden=new T.Group();scene.add(garden)
  const branches=[]
  for(const o of home.children){
    if(/鸡爪槭|庭树|苔岸|绿篱|临溪木廊/.test(o.name))branches.push([o,o.position.clone()])
    if(!/鸡爪槭|庭树|苔岸|绿篱|临溪木廊|池畔|木平台|ROOF|草丛|门前踏步/.test(o.name))continue
    o.traverse(m=>{
      if(!m.isMesh||m.material.transparent)return
      const g=m.geometry,n=g.attributes.normal,idx=g.index,indices=[]
      if(!idx||!n)return
      for(let j=0;j<idx.count;j+=3){
        const a=idx.getX(j),b=idx.getX(j+1),c=idx.getX(j+2)
        if(n.getY(a)+n.getY(b)+n.getY(c)>1.87)indices.push(a,b,c)
      }
      if(!indices.length)return
      const top=new T.BufferGeometry();top.setAttribute('position',g.attributes.position);top.setAttribute('normal',n);top.setIndex(indices)
      const cap=new T.Mesh(top,snowMat);m.getWorldPosition(cap.position);cap.position.y+=.005
      cap.userData.part=o;garden.add(cap)
    })
  }
  let last=-1,weatherLevel=0,depth=0,lightState=null,raining=0
  const fog=new T.FogExp2(0x9ab1bf,0)
  return (state,dt,t,win,minute,reset)=>{
    const w=state.weather
    if(!lightState||reset)lightState=[sun.intensity,sky.intensity,rim.intensity,sky.color.clone(),document.body.style.background]
    const [lux,level,rimLevel,hue,bg]=lightState
    const damp=Math.min(1,dt*1.36)
    weatherLevel+=(cloud[w]-weatherLevel)*damp
    raining+=((drop[w]*state.wet/70)-raining)*damp
    depth=Math.max(0,Math.min(.89,depth+dt*(w===7?.059:-.143)))
    const night=minute<360||minute>1140
    sun.intensity=lux*(1-.91*weatherLevel)
    sky.intensity=level*(1-.21*weatherLevel);sky.color.copy(hue).lerp(new T.Color(0xabc5dc),weatherLevel*.74)
    rim.intensity=rimLevel*(1+weatherLevel*.16)
    if(last!==w||reset){
      document.body.style.background=w===5?'linear-gradient(#674774,#ffac6b 54%,#635850)':cloud[w]>.5?(night?'linear-gradient(#0a1a34,#405571 66%,#143047)':'linear-gradient(#8eacbf,#d8e1e7 64%,#5e776c)'):bg
      last=w
    }
    fog.color.set(night?0x203049:w===5?0xe9a870:0xbbcfdb)
    fog.density=[0,.011,.019,.033,.045,.014,.014,.034][w]
    scene.fog=w?fog:null
    shared.time.value=t;shared.gust.value=state.wind/100
    shared.flies.value=+(w===6);shared.snow.value=+(w===7)
    shared.density.value=w===7?.71:w===6?.084:Math.min(1,raining)
    air.visible=shared.density.value>.025
    drip.visible=raining>.12&&w!==6&&w!==7
    panels.forEach(p=>p.visible=drip.visible);panels[1].position.z=-5.69-win*1.34
    wet.forEach((m,i)=>{m.visible=w===4||drip.visible;m.material.opacity=w===4?.38:raining*.34})
    for(const [j,m] of rings.entries()){
      const r=(j*.647+t*.986)%1;m.visible=raining>.03||w===4;m.scale.setScalar(.025+.123*r);m.material.opacity=(1-r)*.5
    }
    for(const [o,p] of branches)if(/鸡爪槭|庭树/.test(o.name))o.position.x=p.x+Math.sin(1.46*t+p.z)*.031*state.wind/100
    garden.visible=depth>.005;snowMat.opacity=depth
    if(garden.visible)for(const m of garden.children)m.visible=m.userData.part.visible
  }
}
