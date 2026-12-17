'use strict';
const $=q=>document.querySelector(q), {min,max,abs,sin,cos,tan,hypot,floor,ceil,round,sqrt,log10,exp,PI}=Math;
const clamp=(x,a=0,b=1)=>min(b,max(a,x)), mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>(x=clamp((x-a)/(b-a)),x*x*(3-2*x));
const url=new URLSearchParams(location.search), frozen=url.has('t'), still=matchMedia('(prefers-reduced-motion:reduce)').matches;
if(frozen)document.documentElement.classList.add('frozen');
const tok=k=>getComputedStyle(document.documentElement).getPropertyValue('--'+k).trim();             // one token of the look
const rgb=k=>(tok(k).match(/[\d.]+/g)||[0,0,0]).slice(0,3).map(Number), v3=k=>`vec3(${rgb(k).map(v=>(v/255).toFixed(4))})`;
const C={};for(const k of['bg','ink','ink2','ink3','lake','read','own','drop','panel','land','wood','crag'])C[k]=rgb(k);
const hx=(c,a=1)=>'#'+[...c,a*255].map(v=>round(clamp(v,0,255)).toString(16).padStart(2,'0')).join(''), blend=(a,b,t)=>a.map((v,i)=>mix(v,b[i],t));
const FONT=tok('text'), num=x=>round(x).toLocaleString('en-US');

/* ---------- 1. THE LAND: noise, hollows, then water fills every hollow to its lip. One cell is one Landsat pixel. ---------- */
const N=384, CELL=30, NN=N*N, HA=CELL*CELL/1e4;           // 384 x 384 cells, each 30 m across; hectares in one cell
const YS=2.5/(N*CELL/2);                                  // metres to world height, drawn 2.5 x steeper
const U=m=>m/(N*CELL/2);                                  // metres on the ground to world units
const CIRC=120, SITEC=200, NEAR=79, EDGE=.24;             // lakeSR circle, siteSR circle, grouping distance (m); half-width of the path overlap (world units)
const nb=[-1,1,-N,N,-N-1,-N+1,N-1,N+1], dl=[1,1,1,1,2**.5,2**.5,2**.5,2**.5];
const f32=n=>new Float32Array(n), i32=n=>new Int32Array(n);
const h=f32(NN), w0=f32(NN), D=f32(NN), sd=f32(NN), big=f32(NN), A=i32(NN), rcv=i32(NN), ord=i32(NN), heap=i32(NN), lk=i32(NN), inside=new Uint8Array(NN), seen=new Uint8Array(NN);
let seed, rnd, lakes, sites, groups, hero, n, tall;
const gen=s=>{let q=s|0;return()=>{q=q+0x6D2B79F5|0;let t=Math.imul(q^q>>>15,1|q);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const hash=(x,y)=>{let k=Math.imul(x,374761393)+Math.imul(y,668265263)^Math.imul(seed,1442695041);k=Math.imul(k^k>>>13,1274126177);return(k^k>>>16)>>>0};
const GC=f32(64).map((_,i)=>cos(i*PI/32)), GS=f32(64).map((_,i)=>sin(i*PI/32));
function noise(x,y){                                       // gradient noise, about -0.7..0.7
 const i=floor(x),j=floor(y);x-=i;y-=j;
 const g=(a,b)=>{const t=hash(i+a,j+b)&63;return GC[t]*(x-a)+GS[t]*(y-b)}, u=x*x*x*(x*(x*6-15)+10), v=y*y*y*(y*(y*6-15)+10);
 return mix(mix(g(0,0),g(1,0),u),mix(g(0,1),g(1,1),u),v)}
const fbm=(x,y,o)=>{let s=0,a=1;while(o--){s+=a*noise(x,y);a*=.5;x=x*2.03+7;y=y*2.03-3}return s};
const rim=th=>.93/(abs(sin(th))**9+abs(cos(th))**9)**(1/9); // the block: a map sheet with rounded corners
const X=i=>(i%N+.5)/N*2-1, Z=i=>(floor(i/N)+.5)/N*2-1, P=i=>[X(i),h[i]*YS,Z(i)];
const at=(x,z)=>floor((z+1)*N/2)*N+floor((x+1)*N/2);
const NAMES='Otter,Long,Heron,Spider,Birch,Moon,Crooked,Pine,Mud,Trout,Bass,Stone,Round,Deer,Clear,Cedar,Turtle,Island,Swan,Beaver,Lost,Horseshoe,Blue,Fish,Bear,Sand,Rice,Eagle,Silver,Twin,Mill,Snow,Fox,Elbow,Perch,Arrow,Duck,Maple,Half Moon,Wolf,Star,Willow,Rock,Goose,Bell,Moss,Finger,Owl,Reed'.split(',');

function birth(s){
 seed=s;rnd=gen(s);n=0;
 for(let i=0;i<NN;i++){const x=X(i),z=Z(i),r=hypot(x,z);D[i]=(rim(Math.atan2(x,z))-r)*N/2;inside[i]=D[i]>0?1:0;n+=inside[i];
  const wx=fbm(x*1.5+3,z*1.5,3),wz=fbm(x*1.5,z*1.5+9,3),m=ss(-.18,-.82,z+.35*wx-.25*abs(x+.1));              // hills along the far side
  const ridge=1-abs(fbm(x*3.1+wx*.6,z*3.1+wz*.6,5))*1.9;
  h[i]=260-45*z+34*fbm(x*2.2+wx,z*2.2+wz,4)+9*fbm(x*9,z*9+4,3)+m*(90+230*max(0,ridge)**1.4)}
 // hollows left by ice: many small, few large
 const dig=(cx,cz,r,asp,ang,wob,deep,isl)=>{const ca=cos(ang),sa=sin(ang),R=ceil(r*1.9),gx=floor((cx+1)*N/2),gz=floor((cz+1)*N/2),ph=rnd()*90;
  const dist=(x,z)=>{const u=(x*ca+z*sa)/r,v=(-x*sa+z*ca)/(r*asp);return hypot(u,v)*(1+wob*fbm(x/r*1.25+ph,z/r*1.25-ph,3))};
  let L=1e9;for(let z=-R;z<=R;z++)for(let x=-R;x<=R;x++){const i=(gz+z)*N+gx+x,d=dist(x,z);if(D[i]<5)return 0;if(d>1&&d<1.22)L=min(L,h[i])}
  L-=1;for(let z=-R;z<=R;z++)for(let x=-R;x<=R;x++){const i=(gz+z)*N+gx+x,d=dist(x,z);if(d<1)h[i]=min(h[i],L)-deep*(1-d*d)-.8;else if(d<1.5)h[i]=mix(max(L+1.2,min(h[i],L+3+(d-1)*26)),h[i],ss(1,1.5,d))}
  for(let k=0;k<isl;k++){const a=rnd()*6.28,q=r*(.25+rnd()*.35),ix=gx+cos(a)*q*ca,iz=gz+sin(a)*q*asp,ir=1.6+rnd()*r*.11;
   for(let z=-12;z<=12;z++)for(let x=-12;x<=12;x++){const i=floor(iz+z)*N+floor(ix+x),e=hypot(x,z)/ir*(1+.5*noise(x*.3+ph,z*.3));if(e<2&&i>0&&i<NN)h[i]+=(deep+9)*exp(-e*e*1.1)}}
  return 1};
 const placed=[];
 const free=(x,z,r)=>placed.every(([a,b,c])=>hypot(a-x,b-z)>(c+r)*2/N*1.12);
 const put=(x,z,r,...q)=>{if(abs(x)<.9&&abs(z)<.9&&free(x,z,r)&&dig(x,z,r,...q))placed.push([x,z,r])};
 {const hx0=.02+U(230),hz0=.07+U(420);for(let i=0;i<NN;i++){const u=X(i)-hx0,v=Z(i)-hz0,a=(u*.94+v*.34)/U(430),b=(v*.94-u*.34)/U(170),d=hypot(a,b)*(1+.35*fbm(X(i)*9,Z(i)*9+5,2));if(d<3)h[i]+=165*exp(-d*d*1.1)*(1+.35*fbm(X(i)*16,Z(i)*16,3))}}   // a hill to shade the story's lake
 put(.02,.07,6.5,.86,.5,.22,9,0);                          // the lake the story follows, in the overlap of the two paths
 placed.push([.02+U(250),.07+U(430),9],[.02,.07,17]);
 for(const[r0,r1,k]of[[26,36,4],[14,24,10],[8,13,24],[4.5,8,60],[2.6,4.5,110]])for(let j=0;j<k;j++){
  const x=rnd()*1.8-.9,z=mix(.9,-.5,rnd()**.9),r=mix(r0,r1,rnd()**1.6);put(x,z,r,.45+rnd()*.5,rnd()*PI,.75,3+r*.7,r>14?floor(rnd()*4):0)}
 flood();gather();tall=0;for(let i=0;i<NN;i++)if(inside[i]&&h[i]>tall)tall=h[i]}

function flood(){                                          // priority flood from the sheet's edge: fills hollows, then gives every cell a way out
 seen.fill(0);let m=0,c=0;w0.set(h);
 const push=c=>{let i=m++;const v=w0[c];while(i){const p=i-1>>1;if(w0[heap[p]]<=v)break;heap[i]=heap[p];i=p}heap[i]=c};
 const pop=()=>{const r=heap[0],c=heap[--m],v=w0[c];let i=0;for(;;){let k=2*i+1;if(k>=m)break;if(k+1<m&&w0[heap[k+1]]<w0[heap[k]])k++;if(w0[heap[k]]>=v)break;heap[i]=heap[k];i=k}heap[i]=c;return r};
 for(let i=0;i<NN;i++)if(inside[i]&&nb.some(k=>!inside[i+k])){seen[i]=1;rcv[i]=i;push(i)}
 while(m){const p=pop();ord[c++]=p;A[p]=1;for(let k=0;k<8;k++){const q=p+nb[k];if(inside[q]&&!seen[q]){seen[q]=1;rcv[q]=p;if(w0[q]<w0[p]+.002)w0[q]=w0[p]+.002;push(q)}}}
 for(let i=0;i<c;i++){const p=ord[i];let best=1e-5;if(rcv[p]==p)continue;for(let k=0;k<8;k++){const q=p+nb[k];if(inside[q]){const s=(w0[p]-w0[q])/dl[k];if(s>best){best=s;rcv[p]=q}}}}
 for(let i=c-1;i>=0;i--){const p=ord[i];if(rcv[p]!=p)A[rcv[p]]+=A[p]}}

function edt(mask){                                        // exact distance, in cells, to the nearest cell where mask is 0 (Felzenszwalb and Huttenlocher)
 const g=new Float64Array(NN),v=i32(N),zz=new Float64Array(N+1),f=new Float64Array(N);
 for(let i=0;i<NN;i++)g[i]=mask[i]?1e9:0;
 const line=(o,st)=>{for(let i=0;i<N;i++)f[i]=g[o+i*st];let k=0;v[0]=0;zz[0]=-1e20;zz[1]=1e20;
  for(let q=1;q<N;q++){let s;do{const r=v[k];s=(f[q]+q*q-f[r]-r*r)/(2*q-2*r)}while(s<=zz[k]&&--k>-1);k++;v[k]=q;zz[k]=s;zz[k+1]=1e20}
  for(let q=0,j=0;q<N;q++){while(zz[j+1]<q)j++;g[o+q*st]=(q-v[j])**2+f[v[j]]}};
 for(let x=0;x<N;x++)line(x,N);for(let z=0;z<N;z++)line(z*N,1);return g}

function gather(){                                         // name the lakes, and find each one's pole of inaccessibility
 lk.fill(-1);lakes=[];const st=[],wet=new Uint8Array(NN);
 for(let i=0;i<NN;i++)if(inside[i]&&w0[i]-h[i]>.6&&lk[i]<0){
  const cells=[];let lev=0,rimy=0;st.push(i);lk[i]=-2;
  while(st.length){const p=st.pop();cells.push(p);lev=max(lev,w0[p]);if(D[p]<3)rimy=1;for(let k=0;k<4;k++){const q=p+nb[k];if(inside[q]&&lk[q]==-1&&w0[q]-h[q]>.6&&abs(w0[q]-w0[p])<.5){lk[q]=-2;st.push(q)}}}
  if(cells.length*HA>=1&&!rimy){const id=lakes.length;lakes.push({id,cells,ha:cells.length*HA,lev});for(const p of cells){lk[p]=id;wet[p]=1}}}
 for(const L of lakes)for(const p of L.cells)h[p]=L.lev;
 const ins=edt(wet),dry=wet.map(v=>1-v),outs=edt(dry);
 for(let i=0;i<NN;i++){sd[i]=wet[i]?sqrt(ins[i])-.5:.5-sqrt(outs[i]);big[i]=wet[i]?log10(lakes[lk[i]].ha):-9}
 for(let k=0;k<3;k++){const b=big.slice();for(let i=N;i<NN-N;i++)if(b[i]<-8)for(const d of nb)if(b[i+d]>big[i])big[i]=b[i+d]}
 const bag=NAMES.slice();for(let i=bag.length-1;i>0;i--){const j=floor(rnd()*(i+1));[bag[i],bag[j]]=[bag[j],bag[i]]}
 [...lakes].sort((a,b)=>b.ha-a.ha).forEach((L,k)=>{
  L.name=k<bag.length?bag[k]+' Lake':'Pond '+(k-bag.length+1);let b=L.cells[0];for(const p of L.cells)if(sd[p]>sd[b])b=p;
  L.pole=b;L.far=sd[b]*CELL;L.x=X(b);L.z=Z(b);
  L.px=[];const r=CIRC/CELL;for(let z=-4;z<=4;z++)for(let x=-4;x<=4;x++)if(hypot(x,z)<=r+.01)L.px.push(b+z*N+x);
  const q=gen(seed*977+L.id*131),sed=q()**2.2,alg=q()**1.6;                        // muddy? green? Reflectance on the Landsat 7 scale
  L.base=[.024+.05*sed+.008*q(),.034+.07*sed+.028*alg,.02+.075*sed,.013+.035*sed+.018*alg,.0065+.011*sed,.0045+.007*sed,273.6];
  L.steep=[138,144,150,156,162].some(a=>[0,24,48].some(j=>shade(L.px[j],{el:22*PI/180,sx:sin(a*PI/180),sz:-cos(a*PI/180)})));
  L.drift=(q()-.5)*.22;L.wave=q()*6.28;L.green=.14+.2*alg});
 hero=lakes.reduce((b,L)=>hypot(L.x-.02,L.z-.07)<hypot(b.x-.02,b.z-.07)?L:b);hero.poor=hero.far<125||hero.ha>40;if(/^Pond/.test(hero.name))hero.name='Loon Lake';
 hero.base=[.030,.044,.026,.016,.008,.005,273.6];hero.drift=.02;hero.green=.13;   // clear, steady water, so the only step in its record is the satellite's
 sampleSites()}

function sampleSites(){                                    // places people sample, then siteSR's two rules: can a satellite see water there, and who shares a reading
 sites=[];const R=gen(seed*31+5),near=(i,feat)=>{const k=R()<.5?1:2+floor(R()*4),x=X(i),z=Z(i);for(let j=0;j<k;j++){const s=R()<.54?0:R()*110,a=R()*6.28;sites.push({x:x+U(cos(a)*s),z:z+U(sin(a)*s),feat})}};
 for(const L of lakes){const k=min(7,floor(R()*1.5+sqrt(L.ha)*.28));for(let j=0;j<k;j++)near(j?L.cells[floor(R()*L.cells.length)]:L.pole,'w'+L.id)}
 const riv=[];for(let i=0;i<NN;i++)if(inside[i]&&lk[i]<0&&D[i]>8&&A[i]*HA>55)riv.push(i);
 for(let j=0;j<260&&riv.length;j++){const i=riv[floor(R()*riv.length)];near(i,'f'+floor(i/N/24)+'.'+floor(i%N/24))}
 for(const s of sites){const i=at(s.x,s.z);s.i=i;s.see=sd[i]>-SITEC/CELL+.5}
 groups=[];for(const s of sites.filter(s=>s.see).sort((a,b)=>a.i-b.i)){
  const g=groups.find(g=>g.feat==s.feat&&g.list.every(q=>hypot(q.x-s.x,q.z-s.z)<=U(NEAR)));if(g){g.list.push(s)}else groups.push({feat:s.feat,list:[s]})}
 for(const g of groups){let b=1e9;for(const s of g.list){const d=g.list.reduce((a,q)=>a+hypot(q.x-s.x,q.z-s.z),0);if(d<b){b=d;g.at=s}}for(const s of g.list)s.to=g.at}}

/* ---------- 2. THE SKY AND THE READINGS: what each pass sees, pixel by pixel ---------- */
const day=(y,m,d)=>Date.UTC(y,m-1,d)/864e5, DAY0=day(1982,1,1);
const MISS=[                                               // dates lakeSR uses (bookdown 5.2), decimals it keeps, key of its handoff
 {n:4,a:day(1982,7,16),b:day(1993,12,14),ph:3,dec:3,key:5,p:.06},{n:5,a:day(1984,3,1),b:day(2011,11,18),ph:8,dec:3,key:5,p:1},
 {n:7,a:day(1999,5,28),b:day(2019,12,31),ph:0,dec:3,key:7,p:1},{n:8,a:day(2013,2,11),b:day(2026,10,15),ph:8,dec:4,key:8,p:1},{n:9,a:day(2021,9,27),b:day(2026,10,15),ph:0,dec:5,key:8,p:1}];
const BAND=['Blue','Green','Red','NIR','SWIR1','SWIR2','Temp'];
// Published handoffs, Roy method, Deming regression, DSWE1: [intercept, slope] for Blue, Green, Red, NIR, SWIR1, SWIR2, surface temperature
const HAND={'5>7':[[-.00142,1.02116],[-.00335,.98690],[-.00443,1.02825],[-.00427,.97357],[.00029,.91581],[0,.96857],[1.2294,.99649]],
 '8>7':[[.01138,.98944],[.00860,.94663],[.00672,.98001],[.00831,1.21692],[-.00030,1.55380],[-.00058,1.48310],[10.3179,.96113]],
 '7>8':[[-.01150,1.01067],[-.00909,1.05641],[-.00686,1.02040],[-.00683,.82176],[.00019,.64358],[.00039,.67428],[-10.7385,1.04045]]};
const NOISE=[.0042,.0045,.0040,.0026,.0011,.0009,1.3];
const WHY=['cloud','cloud shadow','snow or ice','hill shadow','not open water','haze','glint'];
function sky(s,path,cyc){                                  // the weather of one pass, the same for every lake under it
 const r=gen(seed*7919+s*104729+path*1299+cyc*15485863),d=MISS[s].a-(MISS[s].a%16)+cyc*16+MISS[s].ph+(path?7:0),yr=1970+d/365.2425,doy=(yr%1)*365;
 return weather(r,d,yr,doy)}
function weather(r,d,yr,doy){
 const el=(43+21*cos((doy-172)/365*2*PI))*PI/180,az=(150-12*cos((doy-172)/365*2*PI))*PI/180,c=r();
 return{d,yr,doy,el,sx:sin(az),sz:-cos(az),ox:r()*400,oz:r()*400,thr:c<.3?.9:mix(.62,-.62,(c-.3)/.7),ice:doy<84+r()*26||doy>338+r()*20,haze:r()<.12?.1:.75,glint:r()<.06&&doy>120&&doy<240?.05:.9,iq:r()>.012,r}}
const cloud=(x,z,w)=>fbm(x*2.6+w.ox,z*2.6+w.oz,3)-w.thr;
function shade(i,w){                                       // does terrain within 100 pixels toward the sun block it?
 const t=tan(w.el)*CELL;let x=i%N+.5,z=floor(i/N)+.5;for(let k=1;k<=100;k+=k<12?1:3){const X1=floor(x+w.sx*k),Z1=floor(z+w.sz*k);if(X1<0||Z1<0||X1>=N||Z1>=N)return 0;const q=Z1*N+X1;if(inside[q]&&h[q]>h[i]+t*k)return 1}return 0}
function why(i,w){                                         // -1 if the pixel passes, or the first check that drops it
 const x=X(i),z=Z(i),lift=U(1300)/tan(w.el);
 if(cloud(x,z,w)>-.05)return 0;if(cloud(x+w.sx*lift,z+w.sz*lift,w)>0)return 1;if(w.ice)return 2;if((!w.L||w.L.steep)&&shade(i,w))return 3;
 if(sd[i]<1.2||sd[i]<2.6&&noise(x*70,z*70)>.2)return 4;if(noise(x*24+w.oz,z*24)>w.haze)return 5;if(noise(x*90+w.ox,z*90)>w.glint)return 6;return-1}
const truth=(L,b,w)=>b==6?273.9+25*max(0,sin((w.doy-82)/365*2*PI))**.8:L.base[b]*(1+L.green*sin((w.doy-110)/365*2*PI)+L.drift*(w.yr-2004)/20+.10*sin(w.yr*1.9+L.wave)+.07*sin(w.yr*5.3+L.wave*2));
const gauss=r=>sqrt(-2*Math.log(r()+1e-9))*cos(6.28318*r());
function read(L,s,path,cyc){                               // one line of the table, or nothing
 const w=sky(s,path,cyc),m=MISS[s];if(w.d<m.a||w.d>m.b||w.r()>m.p)return null;
 let k=0;w.L=L;const c0=cloud(L.x,L.z,w);if(c0<.35&&!w.ice)for(const i of L.px)if(why(i,w)<0)k++;
 const out={s,d:w.d,yr:w.yr,k,ok:w.iq&&k>=8,v:null};if(!out.ok)return out;
 const e=gauss(w.r),q=gen(L.id*7+cyc*13+s*101+path),cf=HAND[m.key+'>7'];
 out.v=BAND.map((_,b)=>{const x=truth(L,b,w)*(b<6?1+.10*e:1)+NOISE[b]*gauss(q),y=cf?(x-cf[b][0])/cf[b][1]:x;return+y.toFixed(b<6?m.dec:2)});return out}
const paths=L=>[L.x<EDGE?0:-1,L.x>-EDGE?1:-1].filter(p=>p>=0);
function stack(L,from=0,to=1e9){                         // the full Landsat stack for one lake
 const all=[];MISS.forEach((m,s)=>{for(const p of paths(L))for(let c=max(0,floor((from-m.a)/16)-1);c<=(min(to,m.b)-m.a)/16+1;c++){const r=read(L,s,p,c);if(r&&r.d>=from&&r.d<=to)all.push(r)}});return all}
let pairs, fits;
function match(){                                          // Roy's idea: the same lake, two satellites, one day apart; then a Deming line
 pairs=[];for(const L of lakes)if(abs(L.x)<EDGE-U(CIRC)&&L.far>=150){const a=stack(L,day(2013,2,11),day(2019,12,31)).filter(r=>r.ok),e=a.filter(r=>r.s==3);
  for(const s of a)if(s.s==2){const q=e.find(r=>abs(r.d-s.d)==1);if(q)pairs.push({x:q.v,y:s.v,L})}}
 fits=BAND.map((_,b)=>{let m=pairs.length,mx=0,my=0,xx=0,yy=0,xy=0;for(const p of pairs){mx+=p.x[b]/m;my+=p.y[b]/m}for(const p of pairs){const u=p.x[b]-mx,v=p.y[b]-my;xx+=u*u;yy+=v*v;xy+=u*v}
  const k=(yy-xx+sqrt((yy-xx)**2+4*xy*xy))/(2*xy);return[my-k*mx,k]})}
let scene, scan=new Uint8Array(NN*4);                      // the pass now overhead, and what it does to every cell
function expose(w){scene=w;const lift=U(1300)/tan(w.el);
 for(let i=0;i<NN;i++){const x=X(i),z=Z(i),j=i*4;if(D[i]<-3){scan[j]=scan[j+1]=scan[j+2]=scan[j+3]=0;continue}
  scan[j]=255*clamp(.5+cloud(x,z,w)*1.6);scan[j+1]=255*ss(-.06,.12,cloud(x+w.sx*lift,z+w.sz*lift,w));scan[j+2]=255*shade(i,w);scan[j+3]=w.ice?255:0}
 for(const L of lakes){L.why=L.px.map(i=>why(i,w));L.k=L.why.filter(v=>v<0).length}
 if(gl){gl.bindTexture(gl.TEXTURE_2D,texC);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,N,N,gl.RGBA,gl.UNSIGNED_BYTE,scan)}}
function teach(){                                          // pick a late-autumn pass that shows the story's lake several kinds of trouble at once
 let best=-1,pick;for(let k=0;k<260;k++){const w=weather(gen(seed*3+k*7717),day(2017,11,26),2017.9,330);w.ice=false;w.iq=true;w.thr=.12;w.haze=.22;w.glint=.40;
  const c=Array(8).fill(0);for(const i of hero.px)c[why(i,w)+1]++;const q=min(c[1],8)+min(c[2],5)+3*min(c[4],5)+min(c[5],4)+2*min(c[6],3)+2*min(c[7],2)+(c[0]>=15?16:c[0]);if(q>best){best=q;pick=w}}
 return pick}
