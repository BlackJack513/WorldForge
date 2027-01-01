import * as T from 'three'

// An illustrative seasonal sky. Angles are artistic, no location or ephemeris.
export function nightSky(scene,camera){
  const shared={clock:{value:0},season:{value:1},planet:{value:0},aspect:{value:1}}
  const noise=`
    float hash(vec2 p){
      vec3 r=fract(p.xyx*vec3(.1031,.103,.0973));
      r+=dot(r,r.yzx+33.33);
      return fract((r.x+r.y)*r.z);
    }
    float grain(vec2 p){
      vec2 f=fract(p);f=f*f*(3.-2.*f);vec2 g=floor(p);
      return mix(mix(hash(g),hash(g+vec2(1,0)),f.x),mix(hash(g+vec2(0,1)),hash(g+1.),f.x),f.y);
    }`
  const globe=new T.Mesh(new T.SphereGeometry(113,48,32),new T.ShaderMaterial({
    side:T.BackSide,depthWrite:false,uniforms:shared,
    vertexShader:`varying vec3 dir;
    void main(){dir=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
    fragmentShader:noise+`
      varying vec3 dir;uniform float clock,season;
      void main(){
        vec3 n=normalize(dir);float y=n.y;
        vec2 p=vec2(atan(n.x,n.z),y*1.38);
        vec3 color=mix(vec3(.205,.214,.389),vec3(.017,.049,.15),smoothstep(-.08,.62,y));
        float band=exp(-6.4*abs(p.x-.48*p.y+.14+.41*(season-1.)));
        color+=band*vec3(.31,.21,.42)*(.37+.5*grain(p*8.)+.21*grain(p*96.))*smoothstep(.03,.4,y);
        for(int i=0;i<3;i++){
          vec2 g=(p+season*1.84)*(26.+float(i)*31.);
          vec2 id=floor(g);float h=hash(id);
          vec2 s=fract(g)-.18-.62*vec2(h,hash(id+4.));
          float star=exp(-length(s)*16.)*(.89+.11*sin(clock*1.7+435.*h));
          if(h>.78-.13*band)color+=mix(vec3(.64,.79,1.),vec3(1.,.88,.64),hash(id+7.))*star*smoothstep(.01,.21,y);
        }
        float f=mod(clock+9.,14.)-10.;
        vec2 tail=p-vec2(.54-.74*f,.94-.35*f);
        color+=vec3(.79,.86,1.)*exp(-330.*abs(tail.y-.473*tail.x)-10.*abs(tail.x))*step(0.,tail.x)*smoothstep(0.,.14,f)*(1.-smoothstep(.95,1.4,f));
        gl_FragColor=vec4(color,1.);
      }`
  }))
  globe.renderOrder=-5;scene.add(globe)
  // Low silhouettes across the lake, south only. The house occludes them normally.
  const ridges=[]
  for(let k=0;k<3;k++){
    const g=new T.BufferGeometry(),a=[],idx=[]
    for(let i=0;i<=270;i++){
      const angle=(i/270-.5)*3.12,r=96-k*8
      const x=r*Math.sin(angle),z=r*Math.cos(angle)
      const y=(.093-.033*k+.021*Math.sin(angle*9+k)+.013*Math.sin(angle*17+4*k)+.006*Math.cos(angle*42)+.002*Math.sin(angle*113))*r
      a.push(x,-1.91,z,x,y,z)
      const j=2*i
      if(i)idx.push(j-2,j-1,j,j,j-1,j+1)
    }
    g.setAttribute('position',new T.Float32BufferAttribute(a,3));g.setIndex(idx)
    const day=new T.Color([0xb3ced0,0x89b3ae,0x5c9189][k]),night=new T.Color([0x383968,0x292d56,0x21254b][k])
    const ridge=new T.Mesh(g,new T.MeshBasicMaterial({color:day,side:T.DoubleSide}))
    ridges.push({ridge,day,night});scene.add(ridge)
  }
  const view=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
    transparent:true,depthTest:false,depthWrite:false,uniforms:shared,
    vertexShader:`varying vec2 loc;void main(){loc=position.xy;gl_Position=vec4(position.xy,0.,1.);}`,
    fragmentShader:noise+`
    varying vec2 loc;uniform float planet,aspect;
    void main(){
      vec2 p=loc*vec2(max(1.,aspect),max(1.,1./aspect));
      float r=length(p);vec3 c=vec3(.016,.028,.067)+.16*step(.9987,hash(floor(p*317.)));
      if(planet<1.5){
        vec2 q=p/.61;
        if(length(q)<1.){
          float z=sqrt(1.-dot(q,q));vec2 u=q*vec2(.89,1.)+vec2(.46*z,0);
          float terrain=.62+.19*grain(5.*u)+.16*grain(14.*u)+.085*grain(163.*u);
          for(int j=0;j<3;j++){
            vec2 g=u*(7.+13.*float(j));float h=hash(floor(g));
            float d=length(fract(g)-.25-.43*vec2(h,hash(floor(g)+7.)))-h*.28;
            terrain+=.13*exp(-abs(d)*44.)-.14*(1.-smoothstep(-.12,0.,d));
          }
          c=vec3(.99,.931,.795)*terrain*(.09+.96*max(0.,dot(normalize(vec3(q,z)),normalize(vec3(-.7,.34,.64)))));
        }
      }else{
        vec2 q=mat2(.928,-.373,.373,.928)*p;
        float ring=length(q*vec2(1.,3.82));
        if(length(q)<.335){
          vec2 a=q/.335;float z=sqrt(1.-dot(a,a));
          float b=.09*sin(33.*a.y)+.028*sin(116.*a.y)+.15*grain(a*8.);
          c=(vec3(.89,.72,.51)+b)*(.16+.82*max(0.,dot(vec3(a,z),normalize(vec3(-.45,.61,.66)))));
        }
        if(ring>.41&&ring<.785&&(length(q)>.335||q.y<0.)){
          float gap=1.-.78*exp(-220.*abs(ring-.665));
          c=vec3(.88,.769,.602)*gap*(.68+.13*sin(ring*192.)+.1*sin(ring*465.));
        }
      }
      c*=1.-smoothstep(.77,.855,r);
      c+=vec3(.77,.584,.32)*(.71*exp(-440.*abs(r-.865))+.28*exp(-320.*abs(r-.881)));
      gl_FragColor=vec4(c,1.);
    }`
  }))
  view.frustumCulled=false;view.renderOrder=1100;scene.add(view)
  let planet=''
  return {observe(s){planet=s},update(enabled,s,t,shot,dim){
    for(const {ridge,day,night} of ridges)ridge.material.color.copy(day).lerp(night,dim)
    planet=shot;globe.visible=enabled;globe.position.copy(camera.position)
    shared.clock.value=t;shared.season.value=s;shared.aspect.value=camera.aspect
    view.visible=enabled&&!!planet;shared.planet.value=planet==='Moon'?1:2
  }}
}

