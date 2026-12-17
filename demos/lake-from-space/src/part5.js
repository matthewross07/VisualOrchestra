
/* ---------- 6. THE STORY: everything is a function of t ---------- */
const END=162, beats=[                                     // [until, line, smaller line]
 [8,'1,102,446 lakes, read from space.','That is lakeSR. This lake district is invented, to show how it works.'],
 [17,'It goes down to very small lakes.','One hectare, about two football fields. LimnoSat-US, before it, stopped at ten.'],
 [27,'The pictures go back to 1982.','They come from five Landsat satellites, one after another. Landsat 6 never reached orbit.'],
 [36,'Each picture is a grid of 30-meter pixels.','A pixel holds six colors of light, three of them invisible to us, and a temperature.'],
 [46,'lakeSR reads each lake at one point.','The spot farthest from shore: its pole of inaccessibility.'],
 [54,'Around it goes a circle, 120 meters out.','About 50 pixels, as far as possible from mud, weeds and beach.'],
 [63,'A second dataset, siteSR, goes where people sample.','1,291,872 places. A satellite can see water at 421,075 of them.'],
 [71,'Close neighbors share one reading.','Within about 79 meters, on the same water. That leaves 246,112 places to read.'],
 [80,'Then a picture comes in, and not all of it is lake.','Clouds and their shadows go first. Then snow, ice and the shadows of hills.'],
 [89,'Every pixel has to pass as open water.','Shore, plants, haze and sun glint are dropped too.'],
 [97,'What is left becomes one number per color.','The median: the middle value of the pixels that passed.'],
 [107,'About half of all readings are kept.','144.6 of 294.0 million. Most of the rest had fewer than 8 good pixels.'],
 [116,'String them together, and a lake has a history.','One invented lake, in blue light. Each dot is one pass.'],
 [126,'In 2013 the lake seems to turn darker.','It didn’t. Landsat 8 arrived, and it reads the same water darker than Landsat 7.'],
 [136,'So find lakes that both saw, one day apart.','Neighboring paths overlap. lakeSR has 2,901,579 such pairs for these two satellites.'],
 [144,'One line through the pairs translates between them.','lakeSR calls this an intermission handoff.'],
 [154,'Now it is one record.','Without the handoff, a change of satellite looks like a change in the lake.'],
 [END,'Water is still hard to read from space.','It is dark, and the correction for air was built for land. So check hard, and always hand off.']];
const CHAP=[['Lakes',0,'s1'],['Satellites',17,'s2'],['One point',36,'s3'],['Field sites',54,'s4'],['Pixels',71,'s5'],['Records',97,'s6'],['Handoff',116,'s7'],['Using it',154,'s8']];
const shots=[ // t, azimuth, elevation, distance, how far to lean toward the story's lake
 [0,-.42,.62,4.5,0],[8,-.20,.80,4.2,0],[17,0,.95,4.1,0],[27,.14,.86,4.2,0],[31,.10,1.05,.62,1],[36,.04,1.12,.40,1],[46,0,1.18,.35,1],[54,0,1.22,.30,1],[58,.10,1.12,1.75,.8],[71,.24,1.10,1.60,.8],[74,.05,1.28,.30,1],[97,0,1.30,.29,1],[101,.12,1.0,4.1,0],[107,.20,.96,4.1,0],[111,.16,.95,1.3,1],[126,.02,.98,1.15,1],[129,0,.98,4.6,0],[144,-.06,.95,4.6,0],[148,.06,.92,1.2,1],[154,.10,.90,1.1,1],[162,.36,.78,4.5,0]];
const acts=[[8,''],[17,'size'],[27,'miss'],[36,'bands'],[36.01,''],[54,'shape'],[71,'sites'],[89,'tally'],[97,'bands'],[107,'half'],[126,'record'],[144,'pairs'],[1e9,'record']];
function story(t){
 const s=beats.find(b=>t<b[0])||beats[beats.length-1];say(s[1],s[2]);
 const on=(a,b,c=1e9,d=1e9)=>ss(a,b,t)*(1-ss(c,d,t));Object.assign(S,ZERO);sel=hero;band=0;
 S.names=on(2,3.5,9,10)+on(155,157);
 S.fine=1.0*on(8.6,9.4,12.2,15);S.f1=t<17?on(9,13):t<54?on(44,45.5):on(55,56.6);S.poles=on(98,99.5,107.5,109)+on(155,157);
 S.life=(t-18)/8;const go=(t-18.2)%4.2;S.sat=mix(-1.3,1.3,go/4.2);S.satA=t>18.2&&t<26.6?ss(0,.4,go)*(1-ss(3.8,4.2,go)):0;
 S.grid=on(30,32,36.5,38)*.8+on(47,48.5,54,55)*.5+on(72.5,73.5,97,98)*.5;
 S.pole=on(43,44,54.2,55)+on(72.5,73.5,98,99.5)+on(109,110.5,126.5,127.5)+on(147,148.5,154.5,156);S.grow=t>37.5&&t<47?ss(37.5,43,t):0;S.circ=on(46.2,47.4,54.2,55)+on(72.5,73.5,97.5,98.5);S.px=on(48.5,50,54,55)+on(73,74,97,98);
 S.sites=on(56,57.5,70.5,71.8);S.dim=on(58.5,60);S.f2=on(59,60.8);S.join=on(64,67);S.f3=on(66,68);
 S.sheet=on(71.5,73,107,109);S.chk=t<74?0:t<80?mix(0,4,(t-74)/5.4)-(t>79.4?4*(t-79.4)/5.4:0):4+3*clamp((t-81)/5.4);if(t>79.4&&t<81)S.chk=4;
 S.med=t<98?on(89.6,92.5):on(101,103.5);S.verdict=on(99,100,108,109);S.half=on(98,101);
 S.show=clamp((t-108)/6);S.step=on(117,118,145,147);S.means=on(118.5,120);S.hand=on(146,149.5);
 S.strip=on(128,129.5,143.5,145);S.pairs=clamp((t-129.5)/4.5);S.fit=ss(137,139.5,t);
 const i=acts.findIndex(a=>t<a[0]),a0=i?acts[i-1][0]:0;pan=acts[i][1];panA=min(i?ss(a0+.5,a0+1.3,t):1,acts[i][0]>1e8?1:1-ss(acts[i][0]-.4,acts[i][0],t));fig.setAttribute('aria-label',ALT[pan]||'');
 let j=0;while(j<shots.length-2&&t>shots[j+1][0])j++;const a=shots[j],b=shots[j+1],k=ss(a[0],b[0],t),[az,el,d,l]=[1,2,3,4].map(q=>q==3?exp(mix(Math.log(a[3]),Math.log(b[3]),k)):mix(a[q],b[q],k));
 Object.assign(cam,{az,el,d,x:hero.x*l,y:mix(-.10,high(hero.x,hero.z),l),z:hero.z*l})}

/* ---------- 7. WORDS AND HANDS ---------- */
let mode='story', t=0, playing=true, shown='', aimAt=null, passN=0;
function say(a,b){const k=a+'|'+b;if(k==shown)return;const first=!shown;shown=k;const w=$('#words'),put=()=>{if(shown==k){$('h1').textContent=a;$('#words p').textContent=b;w.style.opacity=1}};
 if(frozen||first||mode!='story')put();else{w.style.opacity=0;setTimeout(put,380)}}
function btn(){$('#play').textContent=mode=='explore'?'Play the story':playing?'Pause':'Play';document.querySelectorAll('#chap button').forEach((b,i)=>b.classList.toggle('on',i==chapter()))}
const chapter=()=>mode=='explore'?7:CHAP.reduce((a,c,i)=>t>=c[1]?i:a,0);
$('#chap').innerHTML=CHAP.map(c=>`<button>${c[0]}</button>`).join('');
document.querySelectorAll('#chap button').forEach((b,i)=>b.onclick=()=>{t=CHAP[i][1]+(i?.02:0);home();playing=!still;if(still)t=min(END,(CHAP[i+1]||[0,END])[1]-.6);btn()});
function home(){if(mode=='explore'){mode='story';document.body.classList.remove('explore');rec=stack(hero);passN=0;expose(teach())}}
const tip=()=>say('Your turn.','Tap a lake to read it. Change the band or the scale. Send another pass over.');
function explore(){if(mode=='explore')return;const was=t;mode='explore';playing=false;document.body.classList.add('explore');sel=hero;const hand=was>146||was<1?1:0;
 Object.assign(S,ZERO,{names:1,poles:1,verdict:1,pole:1,circ:1,px:1,chk:7,sheet:1,show:1,hand,goal:hand,med:1,half:1});pan='explore';panA=1;fig.setAttribute('aria-label',ALT.explore);tip();marks();btn()}
$('#bands').insertAdjacentHTML('beforeend',BAND.map((b,i)=>`<button>${b}</button>`).join(''));$('#scales').insertAdjacentHTML('beforeend','<button>Each satellite’s own</button><button>Handed off</button>');
const marks=()=>{document.querySelectorAll('#bands button').forEach((b,i)=>b.setAttribute('aria-pressed',i==band));document.querySelectorAll('#scales button').forEach((b,i)=>b.setAttribute('aria-pressed',i==S.goal))};
document.querySelectorAll('#bands button').forEach((b,i)=>b.onclick=()=>{band=i;marks()});document.querySelectorAll('#scales button').forEach((b,i)=>b.onclick=()=>{S.goal=i;marks()});
function choose(L){explore();sel=L;rec=stack(L);const nOk=L.k>=8;say(nOk?`This pass gives ${L.name} a reading.`:`No reading for ${L.name} this time.`,`${L.k} of ${L.px.length} pixels passed. lakeSR asks for at least 8.`);aimAt={x:L.x,z:L.z,y:high(L.x,L.z),d:clamp(U(max(L.far,CIRC))*5.2*2,.30,1.4),el:1.1}}
function wideView(){aimAt={x:0,z:0,y:-.10,d:4.4,el:.9}}
$('#pass').onclick=()=>{explore();const r=gen(seed*91+(++passN)*7001),doy=15+r()*335,w=weather(r,0,2020+doy/365,doy);expose(w);const got=lakes.filter(l=>l.k>=8).length,mo=new Date(2021,0,doy).toLocaleString('en-US',{month:'long'});S.sheet=still?1:0;
 say(w.ice?`A pass in ${mo}: snow and ice.`:`A pass in ${mo}: ${got} of ${lakes.length} lakes get a reading.`,w.ice?'Every pixel is dropped. Most winters go unread here.':'Diamonds were read. Crosses had fewer than 8 good pixels.');if(cam.d<2&&!touches.size)wideView()};
$('#fresh').onclick=()=>{begin(1+floor(Math.random()*99999));if(mode=='explore'){sel=hero;wideView();tip()}};
$('#play').onclick=()=>{if(mode=='explore'){t=0;home();playing=true}else if(t>=END){t=0;playing=true}else playing=!playing;btn()};
const dlg=$('dialog');let held=false;
$('#more').onclick=()=>{held=playing;playing=false;btn();dlg.showModal();const s=$('#'+CHAP[chapter()][2]);dlg.scrollTop=max(0,s.offsetTop-52)};
$('#close').onclick=()=>dlg.close();dlg.onclose=()=>{if(held&&mode=='story'){playing=true;btn()}};dlg.onclick=e=>{if(e.target==dlg)dlg.close()};
addEventListener('keydown',e=>{if(dlg.open)return;if(e.key==' '&&e.target.tagName!='BUTTON'){e.preventDefault();$('#play').click()}
 if(mode=='story'&&(e.key=='ArrowRight'||e.key=='ArrowLeft')){const i=beats.findIndex(b=>t<b[0]),q=e.key=='ArrowRight'?(beats[i]||[END])[0]:(i>1?beats[i-2][0]:0);t=min(END,q+.02);btn()}});
const touches=new Map();let moved=0,pinch=0,vaz=0;
cvs.onpointerdown=e=>{touches.set(e.pointerId,[e.clientX,e.clientY]);cvs.setPointerCapture(e.pointerId);if(touches.size==1)moved=0;pinch=0;vaz=0};
cvs.onpointermove=e=>{const p=touches.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];touches.set(e.pointerId,[e.clientX,e.clientY]);moved+=abs(dx)+abs(dy);if(moved<6)return;explore();aimAt=null;
 if(touches.size==2){const[a,b]=[...touches.values()],w=hypot(a[0]-b[0],a[1]-b[1]);if(pinch)cam.d=clamp(cam.d*pinch/w,.25,6);pinch=w}else{vaz=-dx*.006;cam.az+=vaz;cam.el=clamp(cam.el+dy*.005,.2,1.5)}};
cvs.onpointerup=cvs.onpointercancel=e=>{touches.delete(e.pointerId);if(e.type!='pointerup'||moved>=6||!fw)return;const p=pick(e.clientX,e.clientY);if(!p)return;
 const L=lakes.reduce((b,q)=>{const d=max(0,hypot(q.x-p[0],q.z-p[1])-U(q.far));return d<b[0]?[d,q]:b},[.07,null]);const id=lk[at(p[0],p[1])],q=id>=0?lakes[id]:L[1];if(q)choose(q);else if(mode=='explore'){wideView();tip()}};
cvs.addEventListener('wheel',e=>{e.preventDefault();explore();aimAt=null;cam.d=clamp(cam.d*exp(e.deltaY*.0012),.25,6)},{passive:false});

/* ---------- 8. TIME ---------- */
function begin(s){let k=0;do{birth(s+1000*k)}while(hero.poor&&++k<6);sel=hero;upload();match();rec=stack(hero);passN=0;expose(teach())}
let last=0,slow=0,frames=0,ms=0;const stat=window.stat={get fits(){return fits},get lakes(){return lakes},get groups(){return groups},get sites(){return sites},get pairs(){return pairs},get hero(){return hero},get rec(){return rec},get t(){return t},set t(v){t=v},S,cam};
function act(dt){
 if(mode=='story'){const c=chapter();if(playing)t+=dt;if(t>=END&&!frozen){t=END;story(t);explore();return}story(t);if(chapter()!=c)btn()}
 else{S.hand=still||abs(S.goal-S.hand)<.004?S.goal:S.hand+(S.goal-S.hand)*(1-exp(-dt*5));S.sheet=min(1,S.sheet+dt*1.2);
  const near=1-ss(.9,1.8,cam.d);S.px=near;S.grid=near*.5;S.circ=1-ss(1.6,2.6,cam.d);
  if(aimAt){const q=still?1:1-exp(-dt*3.2);for(const k of['x','y','z','el'])cam[k]+=(aimAt[k]-cam[k])*q;cam.d*=(aimAt.d/cam.d)**q;if(abs(cam.d/aimAt.d-1)<.002)aimAt=null}
  if(!touches.size&&abs(vaz)>1e-4&&!still){cam.az+=vaz;vaz*=exp(-dt*5)}}}
function frame(now){requestAnimationFrame(frame);const dt=clamp((now-last)/1e3,.001,.05);
 if(last&&!document.hidden){ms+=now-last;if(++frames==60){stat.frame=ms/60;if(ms/60>21&&sharp>.8&&++slow>1){sharp*=.85;slow=0}frames=ms=0}}   // slow machine: draw fewer pixels
 last=now;act(dt);$('#prog').style.width=mode=='story'?t/END*100+'%':0;draw()}
begin(+url.get('seed')||8);
if(frozen){t=+url.get('t');playing=false;if(t>END){t=END;story(t);btn();explore();if(url.has('lake')){choose([...lakes].sort((a,b)=>b.ha-a.ha)[+url.get('lake')]);Object.assign(cam,aimAt);aimAt=null}if(url.has('band'))band=+url.get('band');if(url.has('own'))S.goal=S.hand=0;marks();act(0);S.sheet=1}else{story(t);btn()}
 const again=()=>{draw();requestAnimationFrame(again)};again();$('#prog').style.width=min(1,t/END)*100+'%'}
else{if(still){t=8-.01;story(t);playing=false}btn();requestAnimationFrame(frame)}
