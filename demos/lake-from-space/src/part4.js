
/* ---------- 3. THE PICTURE: a pale relief map, with the pass drawn over it ---------- */
const cvs=$('#land'), gl=cvs.getContext('webgl2',{antialias:true,alpha:false,powerPreference:'high-performance'});
if(!gl)$('h1').textContent='This page needs WebGL 2.';
const lin=gl.getExtension('OES_texture_float_linear');
const HEAD=`#version 300 es
precision highp float;precision highp sampler2D;
const float N=${N}.,YS=${YS.toExponential(6)};const vec3 SUN=normalize(vec3(-.62,.62,-.48)),BG=${v3('bg')},LAKE=${v3('lake')},FILL=${v3('drop')},INK=${v3('ink')},LAND=${v3('land')},WOOD=${v3('wood')},CRAG=${v3('crag')},WHITE=${v3('panel')},WALL=${v3('wall')};
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f*=f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+1.),f.x),f.y);}
float fb(vec2 p){return no(p)*.5+no(p*2.1+5.)*.27+no(p*4.3+9.)*.15+no(p*8.7)*.08;}
`;
function prog(v,f){const p=gl.createProgram();
 [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]].forEach(([t,s])=>{const o=gl.createShader(t);gl.shaderSource(o,HEAD+s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(o));gl.attachShader(p,o)});
 gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))console.error(gl.getProgramInfoLog(p));
 const u={};for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){const w=gl.getActiveUniform(p,i);u[w.name]=gl.getUniformLocation(p,w.name)}
 return{p,u}}
const bake=prog(`out vec2 uv;void main(){uv=vec2(gl_VertexID&1,gl_VertexID>>1)*2.;gl_Position=vec4(uv*2.-1.,0,1);}`,
`in vec2 uv;uniform sampler2D H;out vec4 o;                // slope, cast shadow and sky openness, once per landscape; lit from the north-west, as maps are
float y(vec2 q){return texture(H,q).x*YS;}
void main(){float e=1./N,c=y(uv);
 vec2 g=vec2(y(uv+vec2(e,0))-y(uv-vec2(e,0)),y(uv+vec2(0,e))-y(uv-vec2(0,e)))*N/4.;vec3 n=normalize(vec3(-g.x,1,-g.y));
 float j=ha(gl_FragCoord.xy),ao=0.;
 for(int k=0;k<12;k++){float a=(float(k)+j)*.5236,m=0.;vec2 d=vec2(cos(a),sin(a));for(int i=1;i<8;i++){float s=float(i*i)*.0032;m=max(m,(y(uv+d*s*.5)-c)/s);}ao+=1.-m/sqrt(1.+m*m);}
 o=vec4(n.xz*.5+.5,1.,ao/12.);}`);
const VGRID=`uniform sampler2D H;uniform mat4 M;out vec3 p;out vec2 uv;
void main(){ivec2 g=ivec2(gl_VertexID%${N},gl_VertexID/${N});uv=(vec2(g)+.5)/N;p=vec3(uv.x*2.-1.,texelFetch(H,g,0).x*YS,uv.y*2.-1.);gl_Position=M*vec4(p,1);}`;
const landP=prog(VGRID,`in vec3 p;in vec2 uv;out vec4 o;uniform sampler2D H,B,Cc,R;uniform float fine,grid,sheet,sweep,tall,near;
void main(){vec4 t=texture(H,uv),b=texture(B,uv);float L=texelFetch(H,ivec2(uv*N),0).w;
 vec3 n=vec3(b.x*2.-1.,0,b.y*2.-1.);n.y=sqrt(max(.05,1.-dot(n.xz,n.xz)));
 float f=fb(uv*60.),g=fb(uv*260.+3.),slope=1.-n.y;
 vec3 a=mix(LAND,WOOD,smoothstep(.42,.60,f)*(1.-smoothstep(.05,.3,slope))*.75*(.75+.5*g));a=mix(a,CRAG,smoothstep(.08,.35,slope+g*.06-.03));
 float sun=max(dot(n,SUN),0.);vec3 c=a*(.76+.36*sun)*(.80+.20*b.w);
 float seen=smoothstep(fine-.06,fine+.06,L),px=fwidth(t.y)+1e-4,wet=clamp(t.y/px+.5,0.,1.)*seen;
 float s=texture(R,uv).r*(1.-wet);c=mix(c,LAKE,s*.75);
 vec3 w=mix(FILL,LAKE,.05+.16*smoothstep(1.,14.,t.y))*(.985+.03*fb(uv*900.));
 c=mix(c,w,wet);c=mix(c,LAKE,clamp(1.3-abs(t.y)/px*.75,0.,1.)*seen*.9);
 vec4 k=texture(Cc,uv);c=mix(c,c*vec3(.60,.64,.72),sheet*k.g*.9);c=mix(c,c*vec3(.50,.55,.66),sheet*texture(Cc,uv).b*.75);c=mix(c,WHITE,sheet*k.a*wet*.75);
 float z=p.z-sweep;c=mix(c,mix(c,WHITE,.6),exp(-z*z*900.)+.14*smoothstep(.0,.02,-z)*smoothstep(-.9,.0,z));
 vec2 q=abs(fract(uv*N-.5+.5)-.5),e=fwidth(uv*N);float ln=max(smoothstep(.5-e.x*1.1,.5,q.x),smoothstep(.5-e.y*1.1,.5,q.y));
 c=mix(c,mix(c,INK,.55),ln*grid*(1.-smoothstep(.10,.30,max(e.x,e.y))));
 o=vec4(c,clamp(t.z/max(fwidth(t.z),1e-3)+.5,0.,1.));}`);
const cloudP=prog(`uniform sampler2D H;uniform mat4 M;uniform float up;out vec2 uv;void main(){ivec2 g=ivec2(gl_VertexID%${N},gl_VertexID/${N});uv=(vec2(g)+.5)/N;gl_Position=M*vec4(uv.x*2.-1.,up,uv.y*2.-1.,1);}`,
`in vec2 uv;out vec4 o;uniform sampler2D H,Cc;uniform float sheet;
void main(){float c=texture(Cc,uv).r+(fb(uv*46.)-.5)*.16+(fb(uv*190.)-.5)*.05,a=smoothstep(.43,.62,c);
 float up=texture(Cc,uv-vec2(.006,.005)).r;vec3 k=mix(WHITE,INK,clamp((up-c)*.5+.04,0.,.16));o=vec4(k,a*.9*sheet*smoothstep(0.,3.,texture(H,uv).z));}`);
const wallP=prog(`layout(location=0)in vec3 a;uniform sampler2D H;uniform mat4 M;out vec3 p;
void main(){float y=texture(H,a.xy*.5+.5).x*YS;p=vec3(a.x,mix(-.10,y,a.z),a.y);gl_Position=M*vec4(p,1);}`,
`in vec3 p;out vec4 o;void main(){vec3 r=normalize(vec3(p.x,0,p.z));o=vec4(WALL*(.80+.34*max(dot(r,SUN),0.)),1);}`);
const floorP=prog(`uniform mat4 M;out vec2 q;void main(){q=(vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.)*5.;gl_Position=M*vec4(q.x,-.102,q.y,1);}`,
`in vec2 q;out vec4 o;void main(){vec2 d=max(abs(q-vec2(.04,.04))-.80,0.);float s=length(d);o=vec4(BG*(1.-.24*exp(-s*s*40.)-.06*exp(-s*5.)),1);}`);
const mkTex=(f,mip)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:f);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,f);
 for(const w of[gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,w,gl.CLAMP_TO_EDGE);return t};
const texH=mkTex(lin?gl.LINEAR:gl.NEAREST);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA32F,N,N,0,gl.RGBA,gl.FLOAT,null);
const texC=mkTex(gl.LINEAR);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,N,N,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
const BN=N*2, texB=mkTex(gl.LINEAR);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,BN,BN,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
const texR=mkTex(gl.LINEAR,1), RN=2048, riverPage=document.createElement('canvas');riverPage.width=riverPage.height=RN;
const fbB=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fbB);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,texB,0);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
const vao0=gl.createVertexArray(), vaoLand=gl.createVertexArray(), vaoWall=gl.createVertexArray(), bufI=gl.createBuffer(), bufW=gl.createBuffer(), WALL=900;
gl.bindVertexArray(vaoLand);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,bufI);
gl.bindVertexArray(vaoWall);gl.bindBuffer(gl.ARRAY_BUFFER,bufW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,3,gl.FLOAT,false,0,0);gl.bindVertexArray(null);
let nI=0;const tex=f32(NN*4);
{const w=[];for(let k=0;k<=WALL;k++){const t=k/WALL*2*PI,r=rim(t);w.push(sin(t)*r,cos(t)*r,1,sin(t)*r,cos(t)*r,0)}gl.bindBuffer(gl.ARRAY_BUFFER,bufW);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(w),gl.STATIC_DRAW)}
function upload(){                                         // send the land to the graphics card and light it
 if(!nI){const q=[];for(let z=0;z<N-1;z++)for(let x=0;x<N-1;x++){const i=z*N+x;if(max(D[i],D[i+1],D[i+N],D[i+N+1])>0)q.push(i,i+N,i+1,i+1,i+N,i+N+1)}
  gl.bindVertexArray(vaoLand);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint32Array(q),gl.STATIC_DRAW);nI=q.length;gl.bindVertexArray(null)}
 for(let i=0,j=0;i<NN;i++){tex[j++]=h[i];tex[j++]=sd[i];tex[j++]=D[i];tex[j++]=big[i]}
 gl.bindTexture(gl.TEXTURE_2D,texH);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,N,N,gl.RGBA,gl.FLOAT,tex);
 gl.activeTexture(gl.TEXTURE0);gl.bindFramebuffer(gl.FRAMEBUFFER,fbB);gl.viewport(0,0,BN,BN);gl.disable(gl.DEPTH_TEST);gl.useProgram(bake.p);gl.bindVertexArray(vao0);gl.drawArrays(gl.TRIANGLES,0,3);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
 const c=riverPage.getContext('2d'),k=RN/N,sx=f32(NN),sz=f32(NN);c.fillStyle='#000';c.fillRect(0,0,RN,RN);c.strokeStyle='#fff';c.lineCap='round';
 const big_=i=>A[i]*HA>40;for(let i=0;i<NN;i++){sx[i]=i%N+.5;sz[i]=floor(i/N)+.5}
 for(let r=0;r<3;r++)for(let j=0;j<n;j++){const i=ord[j],q=rcv[i],p=rcv[q];if(big_(i)&&q!=i&&p!=q){sx[q]=(sx[i]+2*sx[q]+sx[p])/4;sz[q]=(sz[i]+2*sz[q]+sz[p])/4}}   // ease the stair-steps
 for(let i=0;i<NN;i++)if(inside[i]&&big_(i)&&rcv[i]!=i&&!(lk[i]>=0&&lk[rcv[i]]>=0)){c.lineWidth=k*min(1.1,.16+.09*log10(A[i]*HA/10)**2);c.beginPath();c.moveTo(sx[i]*k,sz[i]*k);c.lineTo(sx[rcv[i]]*k,sz[rcv[i]]*k);c.stroke()}
 gl.bindTexture(gl.TEXTURE_2D,texR);gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,gl.RED,gl.UNSIGNED_BYTE,riverPage);gl.generateMipmap(gl.TEXTURE_2D)}

let W=0,H=0,CW=0,CH=0,sharp=min(devicePixelRatio||1,2);const over=$('#over'), ox=over.getContext('2d');
function size(){const r=cvs.getBoundingClientRect(),w=max(2,r.width*sharp|0),hh=max(2,r.height*sharp|0);if(w==W&&hh==H)return;W=cvs.width=over.width=w;H=cvs.height=over.height=hh;CW=r.width;CH=r.height}
const cam={az:.5,el:.8,d:4.2,x:0,y:0,z:0}, FOV=tan(13*PI/180);
let eye,fw,rt,up3,M;
function aim(){
 const ce=cos(cam.el),dd=cam.d*max(1.07,1.06*H/W);fw=[-sin(cam.az)*ce,-sin(cam.el),-cos(cam.az)*ce];eye=[cam.x-fw[0]*dd,cam.y-fw[1]*dd,cam.z-fw[2]*dd];
 rt=[cos(cam.az),0,-sin(cam.az)];up3=[rt[1]*fw[2]-rt[2]*fw[1],rt[2]*fw[0]-rt[0]*fw[2],rt[0]*fw[1]-rt[1]*fw[0]];
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],f=1/FOV,a=W/H,nr=.03,fr=14,A=(fr+nr)/(nr-fr),B=2*fr*nr/(nr-fr),e=[-dot(rt,eye),-dot(up3,eye),-dot(fw,eye)];
 M=[0,1,2].flatMap(i=>[rt[i]*f/a,up3[i]*f,-fw[i]*A,fw[i]]);M.push(e[0]*f/a,e[1]*f,-e[2]*A+B,e[2])}
const proj=(x,y,z)=>{const w=M[3]*x+M[7]*y+M[11]*z+M[15];return[((M[0]*x+M[4]*y+M[8]*z+M[12])/w*.5+.5)*CW,(.5-(M[1]*x+M[5]*y+M[9]*z+M[13])/w*.5)*CH,w]};
const high=(x,z)=>{const i=at(clamp(x,-.999,.999),clamp(z,-.999,.999));return h[i]*YS}, pg=(x,z)=>proj(x,high(x,z)+.001,z);
function pick(x,y){const r=cvs.getBoundingClientRect(),u=((x-r.left)/r.width*2-1)*FOV*W/H,v=(1-(y-r.top)/r.height*2)*FOV,d=[0,1,2].map(i=>fw[i]+rt[i]*u+up3[i]*v);
 for(let s=.05;s<9;s+=.003){const a=eye[0]+d[0]*s,c=eye[2]+d[2]*s;if(abs(a)<.999&&abs(c)<.999&&eye[1]+d[1]*s<=h[at(a,c)]*YS)return[a,c]}return null}

const S={};                                                // every number the picture needs; story(t) writes them all
const ZERO={fine:0,sat:-9,satA:0,names:0,poles:0,verdict:0,grow:0,pole:0,circ:0,px:0,chk:0,grid:0,sheet:0,strip:0,sites:0,dim:0,join:0,f1:0,f2:0,f3:0,med:0,half:0,hand:0,step:0,means:0,show:0,pairs:0,fit:0,life:0};
let sel, rec=[], band=0;
function draw(){
 size();aim();gl.viewport(0,0,W,H);gl.clearColor(...C.bg.map(v=>v/255),1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.depthMask(true);
 [texH,texB,texC,texR].forEach((t,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t)});gl.activeTexture(gl.TEXTURE0);
 gl.useProgram(floorP.p);gl.uniformMatrix4fv(floorP.u.M,false,M);gl.bindVertexArray(vao0);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
 gl.useProgram(wallP.p);gl.uniformMatrix4fv(wallP.u.M,false,M);gl.bindVertexArray(vaoWall);gl.drawArrays(gl.TRIANGLE_STRIP,0,WALL*2+2);
 let u=landP.u;gl.useProgram(landP.p);gl.uniformMatrix4fv(u.M,false,M);gl.uniform1i(u.B,1);gl.uniform1i(u.Cc,2);gl.uniform1i(u.R,3);
 gl.uniform1f(u.fine,S.fine);gl.uniform1f(u.grid,S.grid);gl.uniform1f(u.sheet,S.sheet);gl.uniform1f(u.sweep,S.satA?S.sat:-9);
 gl.enable(gl.SAMPLE_ALPHA_TO_COVERAGE);gl.bindVertexArray(vaoLand);gl.drawElements(gl.TRIANGLES,nI,gl.UNSIGNED_INT,0);gl.disable(gl.SAMPLE_ALPHA_TO_COVERAGE);
 if(S.sheet>0){u=cloudP.u;gl.useProgram(cloudP.p);gl.uniformMatrix4fv(u.M,false,M);gl.uniform1i(u.Cc,2);gl.uniform1f(u.sheet,S.sheet*mix(.7,1,ss(.5,1.6,cam.d)));gl.uniform1f(u.up,tall*YS*mix(.35,1,ss(.4,2,cam.d))+.03);
  gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);gl.depthMask(false);gl.disable(gl.DEPTH_TEST);gl.drawElements(gl.TRIANGLES,nI,gl.UNSIGNED_INT,0);gl.disable(gl.BLEND);gl.depthMask(true)}
 overlay();figure()}

/* ---------- 4. DRAWN ON THE MAP: the symbols the bookdown's own maps use ---------- */
function path(pts,close){ox.beginPath();pts.forEach((p,i)=>i?ox.lineTo(p[0],p[1]):ox.moveTo(p[0],p[1]));if(close)ox.closePath()}
const ringAt=(x,z,m,k=56)=>{const y=high(x,z)+.001;return Array.from({length:k},(_,i)=>proj(x+U(m)*cos(i/k*2*PI),y,z+U(m)*sin(i/k*2*PI)))};
const diamond=(x,y,r)=>path([[x,y-r],[x+r,y],[x,y+r],[x-r,y]],1);
function halo(s,x,y,c,f,al='left',a=1){ox.font=f;ox.textAlign=al;ox.lineJoin='round';ox.lineWidth=4;ox.strokeStyle=hx(C.bg,.85*a);ox.strokeText(s,x,y);ox.fillStyle=hx(c,a);ox.fillText(s,x,y)}
function overlay(){
 ox.setTransform(sharp,0,0,sharp,0,0);ox.clearRect(0,0,CW,CH);const u=clamp(CH/900,.62,1.25), L=sel||hero, fs=s=>`${round(s*max(.85,u))}px ${FONT}`;
 if(S.strip>0){                                            // two neighbouring paths and the strip they share
  const a=S.strip,quad=(x0,x1)=>[[x0,-.9],[x1,-.9],[x1,.9],[x0,.9]].flatMap(([x,z],i,q)=>{const[xx,zz]=q[(i+1)%4];return Array.from({length:24},(_,k)=>pg(mix(x,xx,k/24),mix(z,zz,k/24)))});
  path(quad(-EDGE,EDGE),1);ox.fillStyle=hx(C.ink3,.20*a);ox.fill();
  for(const[x0,x1,c,s,x]of[[-.9,EDGE,C.read,'Landsat 7',-.6],[-EDGE,.9,C.own,'Landsat 8, a day apart',.6]]){path(quad(x0,x1),1);ox.setLineDash([]);ox.strokeStyle=hx(c,a);ox.lineWidth=2.2*u;ox.stroke();const p=pg(x,.9);halo(s,p[0],p[1]+34*u,c,'600 '+fs(15),'center',a)}}
 if(S.satA>0){                                             // the satellite, and the strip of ground it is reading
  const z=S.sat,y=.95,s=proj(0,y,z),g=Array.from({length:40},(_,k)=>{const x=mix(-.93,.93,k/39);return abs(z)<.93?pg(x,z):proj(x,0,z)});
  if(abs(z)<1){path([s,...g],1);const gr=ox.createLinearGradient(0,s[1],0,g[20][1]);gr.addColorStop(0,hx(C.read,.30*S.satA));gr.addColorStop(1,hx(C.read,.05*S.satA));ox.fillStyle=gr;ox.fill();path(g);ox.strokeStyle=hx(C.read,S.satA);ox.lineWidth=2*u;ox.stroke()}
  ox.save();ox.translate(s[0],s[1]);ox.rotate(-.12);ox.scale(u*1.15,u*1.15);ox.globalAlpha=S.satA;ox.fillStyle=hx(C.ink);ox.fillRect(-7,-11,14,22);ox.fillRect(-5,11,10,5);ox.fillStyle=hx(C.lake);for(const k of[0,1,2])ox.fillRect(10+k*15,-8,13.5,16);ox.fillStyle=hx(C.ink);ox.fillRect(7,-1,4,2);ox.restore()}
 if(S.names>0)for(const q of[...lakes].sort((a,b)=>b.ha-a.ha).slice(0,7)){const p=proj(q.x,high(q.x,q.z),q.z);if(q!=L||cam.d>=2.4||mode=='story')halo(q.name,p[0],p[1]+mix(5,-11*u,S.poles),C.lake,'italic 600 '+fs(15),'center',S.names)}
 const cell=abs(proj(L.x+U(CELL),high(L.x,L.z),L.z)[0]-proj(L.x,high(L.x,L.z),L.z)[0]), y0=high(L.x,L.z)+.001;
 if(S.px>0)L.px.forEach((i,k)=>{                           // the pixels in the circle, each with its verdict so far
  const x=X(i),z=Z(i),d=1/N*.94,q=[[-d,-d],[d,-d],[d,d],[-d,d]].map(([a,b])=>proj(x+a,y0,z+b)),a=S.px,v=L.why[k],out=v>=0&&S.chk>v+.15+.7*((k*37%49)/49),done=S.chk>=7;
  path(q,1);if(out){ox.fillStyle=hx(C.ink3,.62*a);ox.fill();const m=proj(x,y0,z),r=cell*.2;ox.strokeStyle=hx(C.bg,.9*a);ox.lineWidth=max(1,cell*.06);ox.beginPath();ox.moveTo(m[0]-r,m[1]-r);ox.lineTo(m[0]+r,m[1]+r);ox.moveTo(m[0]+r,m[1]-r);ox.lineTo(m[0]-r,m[1]+r);ox.stroke()}
  else{ox.fillStyle=hx(C.read,(done?.62:.16)*a);ox.fill();ox.strokeStyle=hx(C.read,.9*a);ox.lineWidth=1.2;ox.stroke()}});
 if(S.grow>0&&S.grow<1.01&&S.circ<1){path(ringAt(L.x,L.z,L.far*S.grow),1);ox.strokeStyle=hx(C.read,1-S.circ);ox.lineWidth=2.4*u;ox.stroke();
  if(S.grow>.985){const c=ringAt(L.x,L.z,L.far,160),t=c.reduce((b,_,i)=>{const a=i/160*2*PI,j=at(L.x+U(L.far+12)*cos(a),L.z+U(L.far+12)*sin(a));return sd[j]<b[0]?[sd[j],i]:b},[9,0])[1];path([proj(L.x,y0,L.z),c[t]]);ox.setLineDash([5,5]);ox.stroke();ox.setLineDash([]);const m=proj(L.x+U(L.far*.5)*cos(t/160*2*PI),y0,L.z+U(L.far*.5)*sin(t/160*2*PI));halo(round(L.far/10)*10+' m to shore',m[0]+10,m[1]-8,C.read,'600 '+fs(15),'left',1-S.circ)}}
 if(S.circ>0){path(ringAt(L.x,L.z,CIRC),1);ox.setLineDash([7*u,6*u]);ox.strokeStyle=hx(C.read,S.circ);ox.lineWidth=2.4*u;ox.stroke();ox.setLineDash([]);if(S.px<.9||S.chk==0){const p=ringAt(L.x,L.z,CIRC,8)[0];halo('120 m',p[0]+8,p[1]+5,C.read,'600 '+fs(15),'left',S.circ*(mode=='story'?1:0))}}
 if(S.poles>0)for(const q of lakes){const p=proj(q.x,high(q.x,q.z),q.z),r=clamp(26/p[2],3.4,7)*u*1.15,ok=q.k>=8,v=S.verdict;if(q==L&&S.pole)continue;
  if(v>0&&!ok){ox.strokeStyle=hx(C.ink3,S.poles);ox.lineWidth=1.8;const e=r*.62;ox.beginPath();ox.moveTo(p[0]-e,p[1]-e);ox.lineTo(p[0]+e,p[1]+e);ox.moveTo(p[0]+e,p[1]-e);ox.lineTo(p[0]-e,p[1]+e);ox.stroke()}
  else{diamond(p[0],p[1],r);ox.fillStyle=hx(C.read,S.poles);ox.fill();ox.strokeStyle=hx(C.bg,S.poles);ox.lineWidth=1;ox.stroke()}}
 if(S.sites>0){
  for(const s of sites){const gone=s.see?0:S.dim,k=s.see?S.join:0,x=mix(s.x,s.to?s.to.x:s.x,k),z=mix(s.z,s.to?s.to.z:s.z,k),p=proj(x,high(x,z)+.001,z),a=S.sites*(1-gone*.72);if(k>=1&&s.to!=s)continue;
   if(!s.see){ox.beginPath();ox.arc(p[0],p[1],3.4*u*(1-.25*gone),0,7);ox.strokeStyle=hx(C.ink3,a);ox.lineWidth=1.4;ox.stroke()}
   else if(k<1){ox.beginPath();ox.arc(p[0],p[1],3.6*u,0,7);ox.fillStyle=hx(blend(C.ink2,C.read,S.dim),a);ox.fill();ox.strokeStyle=hx(C.bg,a);ox.lineWidth=.8;ox.stroke()}}
  if(S.join>=1)for(const g of groups){const p=pg(g.at.x,g.at.z);diamond(p[0],p[1],5.6*u);ox.fillStyle=hx(C.read,S.sites);ox.fill();ox.strokeStyle=hx(C.bg,S.sites);ox.lineWidth=1;ox.stroke();
   if(g.list.length>3){path(ringAt(g.at.x,g.at.z,SITEC,40),1);ox.setLineDash([4,4]);ox.strokeStyle=hx(C.read,S.sites*.8);ox.lineWidth=1.3;ox.stroke();ox.setLineDash([])}}}
 if(S.pole>0){const p=proj(L.x,y0,L.z),r=9*u*(S.px>.5&&S.chk<7?.75:1)*S.pole;diamond(p[0],p[1],r);ox.fillStyle=hx(mode=='explore'&&L.k<8?C.ink2:C.read);ox.fill();ox.strokeStyle=hx(C.bg);ox.lineWidth=1.6;ox.stroke()}
 if(mode=='explore'&&cam.d<2.4){const p=ringAt(L.x,L.z,max(L.far,CIRC)+60,8)[6],q=pg(L.x,L.z);halo(L.name,q[0],min(p[1],q[1]-22)-6,C.lake,'italic 600 '+fs(17),'center')}}

/* ---------- 5. FIGURES: drawn the way the bookdown draws them, white panel and grey grid ---------- */
const fig=$('#fig'), g2=fig.getContext('2d');let fw_=0,fh_=0,F=15,pan='',panA=0;
const T=(s,x,y,o={})=>{g2.font=`${o.i?'italic ':''}${o.b?600:400} ${(o.s||1)*F}px ${FONT}`;g2.textAlign=o.al||'left';g2.textBaseline=o.base||'alphabetic';if(o.k){g2.lineJoin='round';g2.lineWidth=5;g2.strokeStyle=hx(C.panel,.92*(o.a??1));g2.strokeText(s,x,y)}g2.fillStyle=hx(o.c||C.ink2,o.a??1);g2.fillText(s,x,y);return g2.measureText(s).width};
const wide=(s,o={})=>{g2.font=`${o.b?600:400} ${(o.s||1)*F}px ${FONT}`;return g2.measureText(s).width};
const bar=(x,y,w,hh,c,a=1)=>{g2.fillStyle=hx(c,a);g2.fillRect(x,y,w,hh)};
const dot=(x,y,r,c,a=1,full=1)=>{g2.beginPath();g2.arc(x,y,r,0,7);if(full){g2.fillStyle=hx(c,a);g2.fill()}else{g2.strokeStyle=hx(c,a);g2.lineWidth=1.3;g2.stroke()}};
const seg=(x0,y0,x1,y1,c,w=1,a=1,dash)=>{g2.beginPath();g2.moveTo(x0,y0);g2.lineTo(x1,y1);g2.strokeStyle=hx(c,a);g2.lineWidth=w;g2.setLineDash(dash||[]);g2.stroke();g2.setLineDash([])};
function plot(x,y,w,hh,xr,yr,xt,yt,o={}){                  // theme_bw
 const px=v=>x+(v-xr[0])/(xr[1]-xr[0])*w,py=v=>y+hh-(v-yr[0])/(yr[1]-yr[0])*hh;bar(x,y,w,hh,C.panel);
 for(const v of xt){seg(px(v),y,px(v),y+hh,C.ink3,1,.18);T(o.xf?o.xf(v):v,px(v),y+hh+F*1.2,{al:'center',c:C.ink3,s:.88})}
 for(const v of yt){seg(x,py(v),x+w,py(v),C.ink3,1,.18);T(o.yf?o.yf(v):v,x-6,py(v)+F*.32,{al:'right',c:C.ink3,s:.88})}
 g2.strokeStyle=hx(C.ink3,.7);g2.lineWidth=1;g2.strokeRect(x,y,w,hh);return{px,py}}
const P_={};
P_.size=(W,H)=>{const rows=[['LimnoSat-US','10 hectares or larger, lower 48 states',56792,C.ink3],['lakeSR','1 hectare or larger, all states and territories',1102446,C.read]],gap=min(H*.36,F*7.5);let y=max(F*1.4,(H-2*gap)/2);
 for(const[a,b,v,c]of rows){const k=S.f1;T(a,0,y,{b:1,c:C.ink,s:1.15});T(b,0,y+F*1.35,{c:C.ink3,s:.95});bar(0,y+F*2,W,F*1.5,C.ink3,.12);bar(0,y+F*2,W*v/1102446*k,F*1.5,c);T(num(v)+' lakes',v<3e5?W*v/1102446+8:W-8,y+F*3.12,{b:1,al:v<3e5?'left':'right',c:v<3e5?C.ink2:C.bg,a:ss(.6,1,k)});y+=gap}};
P_.miss=(W,H)=>{const x0=F*5.4,hh=min(H-F*5,F*15),y0=(H-hh)/2-F,{px}=plot(x0,y0,W-x0-6,hh,[1981,2028],[0,1],[1990,2000,2010,2020],[]),yr=d=>1970+d/365.2425;
 MISS.forEach((m,i)=>{const y=y0+hh*(i+.5)/5,a=px(yr(m.a)),b=px(yr(m.b)),e=min(b,mix(px(1981),px(2028),S.life));T('Landsat '+m.n,x0-8,y+F*.35,{al:'right',c:C.ink,b:1,s:.95});if(e>a)bar(a,y-F*.55,e-a,F*1.1,C.ink2)});
 T('Dates that lakeSR uses',x0,y0+hh+F*2.8,{c:C.ink3,s:.95})};
P_.bands=(W,H)=>{const L=hero,x0=F*2.9,hh=min(H-F*7,F*18),y0=(H-hh)/2-F*1.2,w=W-x0-4,cw=w/7,{py}=plot(x0,y0,w,hh,[0,7],[0,.08],[],[0,.02,.04,.06,.08],{yf:v=>v?v.toFixed(2):'0'}),
  nm=['Blue','Green','Red','NIR','SWIR1','SWIR2','Temp'],q=gen(seed+77),kt=v=>(v-263.15)/30*.08,temp=k=>276.9+k;
 seg(x0+cw*6,y0,x0+cw*6,y0+hh,C.ink3,1,.6);T(F<13||cw<44?'Light reflected':'Share of light reflected',x0,y0-F*.7,{c:C.ink3,s:.95});T((W<420?'':'water ')+'°C',x0+w,y0-F*.7,{c:C.ink3,s:.95,al:'right'});
 L.px.forEach((_,k)=>{const ok=L.why[k]<0,show=k==24?1:S.med>0;for(let b=0;b<7;b++){const e=gauss(q),j=q()-.5;if(!show||S.med>0&&!ok)continue;const v=b<6?L.base[b]*(1+.16*e):kt(temp(.5*e)),one=S.med>0?0:1;
   const x=x0+cw*(b+.5)+(one?0:j*cw*.5);dot(x,py(v),one?F*.36:F*.22,one?C.ink2:C.read,one?1:.42*ss(0,.4,S.med))}});
 if(S.med>.4)for(let b=0;b<7;b++){const v=b<6?L.base[b]:kt(temp(0));seg(x0+cw*(b+.14),py(v),x0+cw*(b+.86),py(v),C.read,3.4,ss(.4,.8,S.med));T(b<6?v.toFixed(3):(temp(0)-273.15).toFixed(0)+'°',x0+cw*(b+.5),py(v*(b<6?1.32:1.04))-F*.8,{al:'center',b:1,c:C.read,s:.95,k:1,a:ss(.6,1,S.med)})}
 nm.forEach((s,b)=>T(s,x0+cw*(b+.5),y0+hh+F*1.3,{al:'center',b:1,c:C.ink,s:min(1,cw/F/3.5)}));
 const br=(a,b,s)=>{const y=y0+hh+F*2;seg(x0+cw*(a+.1),y,x0+cw*(b-.1),y,C.ink3,1);T(s,x0+cw*(a+b)/2,y+F*1.2,{al:'center',c:C.ink3,s:.92})};br(0,3,'we can see');br(3,6,'infrared');br(6,7,'heat')};
P_.sites=(W,H)=>{const r=[['Places people sample water',1291872,C.ink2,S.f1],['Water that Landsat can see there',421075,C.read,S.f2],['After close neighbors share',246112,C.read,S.f3]],gap=min(H*.28,F*5.8);let y=max(F*1.4,(H-3*gap)/2);
 for(const[a,v,c,k]of r){T(a,0,y,{b:1,c:C.ink,a:.25+.75*ss(0,.2,k),s:1.05});bar(0,y+F*.7,W,F*1.5,C.ink3,.12);bar(0,y+F*.7,W*v/1291872*k,F*1.5,c);const o=v>9e5;T(num(v),o?W-8:W*v/1291872+8,y+F*1.82,{b:1,al:o?'right':'left',c:o?C.bg:C.ink2,a:ss(.6,1,k)});y+=gap}};
function tally(L,x,y,W,gap,chk){const r=min(F*.34,(W-F*8.6-F*1.8)/49/2.05),dx=r*2.05,nmW=F*7.6;let left=L.px.length;
 WHY.forEach((s,i)=>{const c=L.why.filter(v=>v==i).length,on=ss(i,i+1,chk),m=round(c*on);left-=m;const yy=y+i*gap;T(s[0].toUpperCase()+s.slice(1),x,yy,{c:C.ink2,a:.3+.7*ss(i,i+.3,chk)});T(m,x+nmW+F*1.2,yy,{al:'right',b:1,c:C.ink2,a:chk>i?1:.0});for(let k=0;k<m;k++)bar(x+nmW+F*1.9+k*dx,yy-F*.62,dx*.82,F*.72,C.ink3,.75)});
 const yy=y+7*gap+F*.5;seg(x,yy-gap*.72,x+W,yy-gap*.72,C.ink3,1,.5);T(chk>=7?'Pixels kept':'Pixels left',x,yy,{b:1,c:C.ink});T(left,x+nmW+F*1.2,yy,{al:'right',b:1,c:C.read});for(let k=0;k<left;k++)bar(x+nmW+F*1.9+k*dx,yy-F*.66,dx*.82,F*.8,C.read);return yy}
P_.tally=(W,H)=>{const gap=min(H/9.6,F*2.1),y=max(F*1.6,(H-gap*8.2)/2);T(`The ${hero.px.length} pixels in the circle`,0,y,{c:C.ink3});tally(hero,0,y+gap*1.15,W,gap,S.chk)};
P_.half=(W,H)=>{const d=[[4,1.049754,.446517],[5,108.753485,53.914881],[7,101.469754,50.725065],[8,61.182898,29.225529],[9,21.555781,10.260806]],x0=F*5.4,gap=min(H/6.6,F*3.2),y0=max(F*1.5,(H-gap*6)/2);
 T('Lake readings, in millions',0,y0,{c:C.ink3});d.forEach(([m,a,b],i)=>{const y=y0+gap*(i+.62),w=W-x0-F*5;T('Landsat '+m,x0-8,y+F*.95,{al:'right',b:1,c:C.ink,s:.95});bar(x0,y,w*a/108.753485*S.half,F*1.4,C.ink3,.35);bar(x0,y,w*b/108.753485*S.med,F*1.4,C.read);
  T((m==4?b.toFixed(1):b.toFixed(0))+' of '+(m==4?a.toFixed(1):a.toFixed(0)),max(x0+w*a/108.753485+6,0),y+F*1.02,{c:C.ink2,s:.9,a:S.med})});
 const y=y0+gap*5.75+F*.5;bar(0,y-F*.7,F*.8,F*.8,C.read);let x=F*1.2+T('kept',F*1.2,y,{c:C.ink2})+F*1.2;bar(x,y-F*.7,F*.8,F*.8,C.ink3,.35);T('not kept',x+F*1.2,y,{c:C.ink2})};
const NICE=(a,b)=>{const s=10**floor(log10(b-a)),k=[.1,.2,.5,1].map(v=>v*s).find(v=>(b-a)/v<=5.2)||s,o=[];for(let v=ceil(a/k-1e-6)*k;v<=b+k*1e-6;v+=k)o.push(+v.toFixed(6));return o};
const span=(b)=>{const v=[];for(const r of rec)if(r.ok){const c=HAND[MISS[r.s].key+'>7'];v.push(r.v[b]);if(c)v.push(c[b][0]+c[b][1]*r.v[b])}v.sort((a,c)=>a-c);const a=v[floor(v.length*.004)]||0,z=v[floor(v.length*.996)]||.1,p=(z-a)*.1;return[b<6?max(0,a-p):a-p,z+p]};
function record(x,y,W,H,b,k){const x0=x+F*(b<6?3.2:2.4),yr=span(b),un=b<6?v=>v==0?'0':v.toFixed(yr[1]<.03?3:2):v=>round(v-273.15),yt=b<6?NICE(...yr):[0,10,20,30].map(v=>v+273.15).filter(v=>v>yr[0]&&v<yr[1]),yrs=W<360?[1990,2005,2020]:[1990,2000,2010,2020],
  {px,py}=plot(x0,y,W-x0+x-2,H,[1982,2027.5],yr,yrs,yt,{yf:un});
 g2.save();g2.beginPath();g2.rect(x0,y,W-x0+x-2,H);g2.clip();const lim=1982+46*S.show,avg=[[],[]];
 for(const r of rec){if(!r.ok||r.yr>lim)continue;const c=HAND[MISS[r.s].key+'>7'],v=c?mix(r.v[b],c[b][0]+c[b][1]*r.v[b],k):r.v[b],late=r.s>2;avg[+late].push(v);const own=c&&k<1;dot(px(r.yr),py(v),max(1.5,F*.135),own?blend(late?C.own:C.read,C.read,late?k:1):C.read,own&&late?.55:.42,1)}
 if(S.step>0)seg(px(2013.11),y,px(2013.11),y+H,C.ink,1.4,S.step,[5,4]);
 if(S.means>0){const med=a=>{a.sort((p,q)=>p-q);return a[a.length>>1]};[[avg[0],1984.5,2019.9,C.read],[avg[1],2013.2,2026.8,blend(C.own,C.read,k)]].forEach(([a,p,q,c])=>{if(a.length>5){const v=py(med(a));seg(px(p),v,px(q),v,C.panel,6,S.means);seg(px(p),v,px(q),v,c,3,S.means)}})}
 g2.restore();
 if(S.step>0)T('Landsat 8 arrives',px(2013.11)-6,y+F*1.3,{al:'right',c:C.ink,b:1,k:1,s:.95,a:S.step});return{px,py}}
const key=(x,y,k,W)=>{dot(x+5,y-F*.32,F*.28,C.read);let q=x+F*1.1;if(k<1){q+=T('Landsat 5 and 7',q,y,{c:C.ink2,s:.95})+F*1.2;dot(q,y-F*.32,F*.28,C.own,1-k);T('Landsat 8 and 9',q+F*.7,y,{c:C.ink2,s:.95,a:1-k})}else T('All on the Landsat 7 scale',q,y,{c:C.ink2,s:.95})};
P_.record=(W,H)=>{const hh=min(H-F*6.4,F*20),y=(H-hh)/2+F*.2;T(`${hero.name}, blue light reflected`,0,y-F*.9,{c:C.ink3});record(0,y,W,hh,0,S.hand);key(F*3.2,y+hh+F*2.9,S.hand,W)};
P_.pairs=(W,H)=>{const x0=F*3.4,s=min(W-x0-F*1.6,H-F*6),y=(H-s-F*3)/2+F*.6,xr=[0,.12],t=[0,.04,.08,.12],{px,py}=plot(x0,y,s,s,xr,xr,t,t,{xf:v=>v||'0',yf:v=>v||'0'});T('Landsat 7, blue light',x0,y-F*.7,{c:C.read,b:1,s:.95});T('Landsat 8, a day apart',x0+s,y+s+F*2.6,{c:C.own,b:1,al:'right',s:.95});
 g2.save();g2.beginPath();g2.rect(x0,y,s,s);g2.clip();seg(px(0),py(0),px(.12),py(.12),C.ink3,1.4,.8,[5,5]);const m=pairs.length*S.pairs;pairs.forEach((p,i)=>{if((i*97%pairs.length)<m)dot(px(p.x[0]),py(p.y[0]),F*.2,C.ink2,.38)});
 const[c,k]=HAND['8>7'][0];if(S.fit>0)seg(px(0),py(c),px(.12*S.fit),py(c+k*.12*S.fit),C.read,3.4);g2.restore();
 T('same reading',px(.118),py(.118)+F*2.4,{al:'right',c:C.ink3,s:.92,k:1});T('lakeSR’s line',px(.058),py(c+k*.058)-F*2.6,{al:'right',b:1,k:1,c:C.read,a:ss(.8,1,S.fit)})};
P_.explore=(W,H)=>{const L=sel||hero,b=band,k=S.hand,low=F*6.4,hh=H-low-F*4.4,y=F*1.7;                        // the record above, this pass below
 const nOk=rec.reduce((a,r)=>a+r.ok,0);T(L.name,0,F*.9,{b:1,i:1,c:C.lake,s:1.08});T(`${L.ha<10?L.ha.toFixed(1):round(L.ha)} ha · ${num(nOk)} of ${num(rec.length)} passes kept`,W,F*.9,{al:'right',c:C.ink3,s:.95});
 if(nOk<5){bar(0,y,W,hh,C.panel);T('Never 8 good pixels: too little',W/2,y+hh/2-F*.3,{al:'center',c:C.ink2});T('open water for a record.',W/2,y+hh/2+F*1.1,{al:'center',c:C.ink2})}else{record(0,y,W,hh,b,k);key(F*3.2,y+hh+F*2.5,k,W)}
 const z=H-low+F*1.6,r=min(F,W/49/1.0),why_=WHY.map((s,i)=>[L.why.filter(v=>v==i).length,s]).filter(v=>v[0]);T('This pass',0,z,{b:1,c:C.ink});T(L.k>=8?'one reading':'no reading, 8 needed',W,z,{al:'right',b:1,c:L.k>=8?C.read:C.ink2});
 [...L.why].sort((a,b)=>a-b).forEach((v,i)=>bar(i*W/49,z+F*.6,W/49*.84,F*1.1,v<0?C.read:C.ink3,v<0?1:.6));
 let x=T(`${L.k} kept`,0,z+F*3,{c:C.read,b:1,s:.95})+F*.9,yy=z+F*3;for(const[c,s]of why_){const q=`${c} ${s}`;if(x+wide(q,{s:.95})>W){x=0;yy+=F*1.35}x+=T(q,x,yy,{c:C.ink2,s:.95})+F*.9}};
P_.shape=(W,H)=>{const pick_=[hero,...[...lakes].filter(l=>l!=hero&&l.ha>12&&l.ha<120).sort((a,b)=>a.far/sqrt(a.ha)-b.far/sqrt(b.ha)).slice(0,3)],cw=W/2,ch=min((H-F*2)/2,cw*.95),y0=(H-ch*2)/2+F*.6;
 pick_.forEach((L,q)=>{let x0=N,x1=0,z0=N,z1=0;for(const i of L.cells){const x=i%N,z=floor(i/N);x0=min(x0,x);x1=max(x1,x);z0=min(z0,z);z1=max(z1,z)}
  const s=min(cw*.82/(x1-x0+1),ch*.70/(z1-z0+1)),ax=cw*(q%2)+(cw-(x1-x0+1)*s)/2,ay=y0+ch*(q>>1)+(ch*.86-(z1-z0+1)*s)/2,k=q?S.f1:S.grow>.98||S.circ>0?1:0;
  for(const i of L.cells){const x=ax+(i%N-x0)*s,z=ay+(floor(i/N)-z0)*s,rimy=nb.slice(0,4).some(d=>lk[i+d]!=L.id);bar(x,z,s+.5,s+.5,rimy?C.lake:C.drop,rimy?.85:1)}
  const cx=ax+(L.pole%N-x0+.5)*s,cz=ay+(floor(L.pole/N)-z0+.5)*s;if(k>0){dot(cx,cz,L.far/CELL*s,C.read,k,0);g2.beginPath();const r=F*.42*k;g2.moveTo(cx,cz-r);g2.lineTo(cx+r,cz);g2.lineTo(cx,cz+r);g2.lineTo(cx-r,cz);g2.closePath();g2.fillStyle=hx(C.read);g2.fill()}
  T(L.name,cw*(q%2)+cw/2,y0+ch*((q>>1)+1)-F*.5,{al:'center',i:1,b:1,c:C.lake,s:.95})})};
function figure(){
 const r=fig.getBoundingClientRect(),k=min(devicePixelRatio||1,2);if(fig.width!=(r.width*k|0)||fig.height!=(r.height*k|0)){fig.width=r.width*k|0;fig.height=r.height*k|0}
 fw_=r.width;fh_=r.height;F=clamp(min(fw_/31,fh_/27),10.5,19);g2.setTransform(k,0,0,k,0,0);g2.clearRect(0,0,fw_,fh_);if(pan&&panA>0&&fh_>60){g2.globalAlpha=panA;P_[pan](fw_,fh_);g2.globalAlpha=1}}
const ALT={size:'Two bars: 56,792 lakes in LimnoSat-US, 1,102,446 in lakeSR',miss:'The years each Landsat satellite is used',bands:'Reflected light in six bands, and temperature',sites:'1,291,872 sampling places, 421,075 visible, 246,112 after sharing',shape:'Four invented lakes, each with the largest circle that fits inside it, and the point at its center',tally:'How many of the pixels in the circle fail each check',half:'Readings kept, satellite by satellite',record:'One lake’s blue light since 1984',pairs:'Landsat 7 against Landsat 8 for the same lakes a day apart',explore:'The record of the lake you chose, and what this pass saw there'};
