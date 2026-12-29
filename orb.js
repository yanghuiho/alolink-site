/* 알로링크 구슬 — 알로링크 공통 구슬을 바탕으로, 크게 보일 때 맞게 빛의 방향·가장자리 빛·작은 별을 더한 것. 화면에 보일 때만 그리고, 움직임 줄이기면 멈춘 그림을 쓴다 */
{const box=document.querySelector('.orb'),cv=box&&box.querySelector('canvas');
if(cv&&(window.ORB_FORCE||!matchMedia('(prefers-reduced-motion: reduce)').matches))try{
const gl=cv.getContext('webgl',{premultipliedAlpha:false,alpha:true,preserveDrawingBuffer:!!window.ORB_FORCE});
if(gl){const fs=`precision highp float;uniform vec2 R;uniform float T,P;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}
void main(){vec2 uv=(gl_FragCoord.xy-.5*R)/R.y;float r=.30;float d=length(uv);
vec3 lav=vec3(.62,.52,1.);vec3 gold=vec3(1.,.84,.55);vec3 tint=mix(lav,gold,smoothstep(.7,1.,P));
vec3 col=vec3(0.);float a=0.;
float halo=exp(-max(d-r,0.)*mix(16.,6.,P))*mix(.18,.6,P);col+=tint*halo;a+=halo;
float ring=smoothstep(.012,0.,abs(d-r*1.16))*smoothstep(.72,1.,P)*(.55+.25*sin(T*1.3));col+=gold*ring*.7;a+=ring*.7;
for(int k=0;k<14;k++){float fk=float(k);float on=step(fk/14.,P*1.05-.25);vec2 sp=vec2(sin(T*.13+fk*2.4),cos(T*.11+fk*1.7))*(r*1.33+.04*sin(fk));float sd=length(uv-sp);float g=step(fk,4.)*.000012/(sd*sd+.000006)*(.7+.3*sin(T*1.1+fk))*smoothstep(.12,.0,sd);col+=gold*g;a+=g;}
if(d<r){float z=sqrt(1.-(d/r)*(d/r));vec3 nn=vec3(uv/r,z);float fr=pow(1.-z,2.2);
vec2 q=uv*3.2/r*.3+vec2(T*.03,-T*.02)+nn.xy*.4;float neb=fb(q*2.+fb(q*3.+T*.05));
vec3 glass=mix(vec3(.20,.16,.38),vec3(.28,.22,.52),P);
vec3 inner=glass+tint*neb*mix(.12,.75,P);
float core=exp(-d*d/(r*r*mix(.03,.22,P)))*mix(.35,1.35,P);inner+=mix(lav,vec3(1.,.95,.85),P)*core;
vec2 g2=uv*mix(10.,22.,P)/r*.3;vec2 gi=floor(g2*3.);vec2 gf=fract(g2*3.)-.5;float hs=h(gi);
float st=step(1.-max(P,.08)*.42,hs)*smoothstep(.12,0.,length(gf-(vec2(h(gi+3.),h(gi+7.))-.5)*.6))*(.55+.45*sin(T*2.+hs*40.));inner+=vec3(1.)*st*z;
inner+=mix(lav*.6,gold,smoothstep(.7,1.,P))*fr*mix(.5,1.1,P);
vec2 hl=uv-vec2(-.1,.11);inner+=vec3(1.)*exp(-dot(hl,hl)*180.)*.55;
vec3 L=normalize(vec3(-.62,.55,.42));float df=dot(nn,L);float lit=smoothstep(-.55,.95,df);
inner*=mix(vec3(.10,.08,.26),vec3(1.02,.98,1.06),lit);inner+=vec3(1.,.80,.74)*pow(1.-z,3.2)*smoothstep(.0,.8,df+.18)*1.5;inner+=vec3(.46,.36,1.)*pow(1.-z,4.)*.55*(1.-lit);
float e=smoothstep(r,r-2.5/R.y,d);col=mix(col,inner,e);a=mix(a,1.,e);}
col=1.-exp(-col*1.25);a=clamp(a,0.,1.);gl_FragColor=vec4(col,a);}`;
const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},pr=gl.createProgram();
gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
if(gl.getProgramParameter(pr,gl.LINK_STATUS)){gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);
const al=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(al);gl.vertexAttribPointer(al,2,gl.FLOAT,false,0,0);
const U=n=>gl.getUniformLocation(pr,n),R=U('R'),T=U('T'),P=U('P');let see=true,last=0,slow=0;
new IntersectionObserver(e=>{see=e[0].isIntersecting}).observe(box);
const draw=t=>{const s=Math.min(900,Math.round(cv.clientWidth*Math.min(1.5,devicePixelRatio||1)));if(cv.width!==s){cv.width=cv.height=s;gl.viewport(0,0,s,s)}
gl.uniform2f(R,s,s);gl.uniform1f(T,t/1000+3);gl.uniform1f(P,.44);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
const loop=t=>{const gap=t-last;if(see&&!document.hidden&&gap>40){if(last&&gap>160&&gap<2000&&++slow>25){box.classList.remove('on');return}last=t;draw(t);box.classList.add('on')}requestAnimationFrame(loop)};
window.orbDraw=draw;requestAnimationFrame(loop)}}}catch(e){}}
