#version 330
in vec3 P,N;
in vec2 UV;
in vec3 albedo;
in vec3 properties;
out vec3 p,n,base,props;
out vec2 uv;
uniform mat4 vp;
uniform vec3 pose;
void main(){
    vec3 s=vec3(pose.zz,1);
    p=P*s+vec3(pose.xy,0);
    n=N*s; base=albedo; props=properties;uv=UV;
    gl_Position=vp*vec4(p,1);
}
// ----
#version 330
in vec3 p,n,base,props;
in vec2 uv;
out vec4 frag;
uniform vec3 eye,forward;
uniform mat4 lv;
uniform sampler2DShadow shade;
uniform sampler2D walnut,red,blue;
uniform float texel,focus,field;
uniform vec2 centres[32];
uniform int count;
float lobe(vec3 R,vec3 c,float sharp){
    return pow(max(0.,dot(R,normalize(c))),sharp);
}
vec3 silk(vec3 R,float rough){
    float sharp=1.0/(.011+.23*rough*rough);
    vec3 warm=vec3(1.,.91,.74),cool=vec3(.80,.90,1.);
    float t=clamp(.58+R.z*.55,.05,1.);
    vec3 env=mix(vec3(.030,.012,.006),vec3(.25,.27,.32),t*t);
    env+=warm*1.80*lobe(R,vec3(-.96,-.45,.99),sharp*.58);
    env+=cool*2.85*lobe(R,vec3(.76,.32,.48),sharp*1.06);
    env+=warm*1.82*lobe(R,vec3(-.22,1.,.40),sharp*1.7);
    env+=warm*.89*lobe(R,vec3(.15,-1.,.12),sharp*1.9);
    env+=vec3(1.8,1.48,1.05)*smoothstep(.60,.91,-R.x)*exp(-abs(R.z-.21)*9.);
    env+=vec3(1.1,1.23,1.55)*smoothstep(.62,.91,R.x)*exp(-abs(R.z+.13)*12.);
    env+=vec3(2.8,2.44,2.22)*lobe(R,vec3(-.4,-.65,.74),sharp*3.0);
    env+=vec3(2.5,2.16,1.8)*lobe(R,vec3(.58,-.84,.09),sharp*2.0);
    env+=vec3(.6,.51,.36)*smoothstep(.89,1.,R.z);
    return env;
}
float shadow(vec3 N){
    vec3 q=(lv*vec4(p+N*texel*1.1,1)).xyz*.5+.5;
    if(any(greaterThan(abs(q.xy-.5),vec2(.499)))) return 1.;
    float s=0.;
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
        s+=texture(shade,vec3(q.xy+vec2(i,j)*1.48/3072.,q.z-texel*.008));
    }
    return s/9.;
}
void main(){
    vec3 N=normalize(n),V=normalize(eye-p);
    if(dot(N,V)<0.)N=-N;
    vec3 L=normalize(vec3(-.63,-.46,1.));
    vec3 col=base;
    if(props.z>.5){
        vec3 c=props.z<1.5?texture(walnut,uv).rgb:(props.z<2.5?texture(red,uv).rgb:texture(blue,uv).rgb);
        col=pow(c,vec3(2.2));
    }
    float metallic=props.x,rough=props.y;
    float ao=1.,lit=shadow(N);
    if(p.z<.031){
        float d=99.;
        for(int i=0;i<32;i++){
            if(i==count)break;
            vec2 a=p.xy-centres[i];d=min(d,dot(a,a));
        }
        ao=1.-.83*exp(-max(0.,sqrt(d)-.77)*6.);
        lit=mix(.9,lit,.44);
    }
    vec3 R=reflect(-V,N);
    vec3 ambient=mix(vec3(.19,.10,.05),vec3(.32,.34,.37),.5+.5*N.z);
    vec3 diffuse=ambient+lit*max(dot(L,N),0.)*vec3(.88,.78,.64);
    diffuse+=vec3(.34,.38,.46)*max(dot(N,normalize(vec3(.71,.78,.44))),0.);
    float fres=pow(1.-max(dot(N,V),.0),5.);
    vec3 spec=mix(vec3(.043),col,metallic);
    vec3 env=silk(R,rough);
    float glint=p.z<.031?.025:1.;
    vec3 value=col*diffuse*(1.-.81*metallic)+glint*env*(spec+(.48-spec*.36)*fres)*(.28+.72*lit);
    value*=ao*(.70+.30*lit);
    if(props.z<1.5 && p.z<.031)value*=.86;
    if(p.z<-.481){
        value=vec3(.015,.026,.030)*(.38+1.0*exp(-length(p.xy)*.056));
        value*=1.-.65*exp(-length(max(abs(p.xy)-vec2(8.63,9.54),0.))*3.3);
    }
    value*=1.24;
    if(metallic>.45) value+=max(env-1.45,vec3(0))*col*.42*lit*glint;
    vec3 color=pow((value*(1.95*value+.125))/(value*(1.86*value+1.08)+.145),vec3(.475));
    frag=vec4(color,clamp((abs(dot(p-eye,forward)-focus)/field-.21)*.86,0.,1.));
}
