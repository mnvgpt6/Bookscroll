// Original illustrations, drawn in code so the reader stays one offline file.
// Every drawing is 360x260. Hook cards show the opening frame; cards between the text play the rest.
const ART=(()=>{
const W='#f6f3ea',Y='#ffc94d',R='#f2705b',B='#8fc7ee',K='#171b22',G='#7ccf9a',N='#a9683a',S1='#f0c39e',S2='#a86b43',S3='#d99a6c',X='#ffffff40';
const c=(x,y,r,f,e='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`;
const r=(x,y,w,h,f,q=0,e='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${f}" ${e}/>`;
const p=(d,f,e='')=>`<path d="${d}" fill="${f}" ${e}/>`;
const l=(d,s=W,w=4,e='')=>`<path d="${d}" fill="none" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${e}/>`;
const t=(x,y,s,f=W,z=16)=>`<text x="${x}" y="${y}" fill="${f}" font-size="${z}" font-weight="600" text-anchor="middle">${s}</text>`;
const at=(x,y,i,s=1,a=0)=>`<g transform="translate(${x} ${y}) rotate(${a}) scale(${s})">${i}</g>`;
const an=(k,i,d,s,v='')=>`<g class="${k}" style="--d:${d}s;--s:${s}s;${v}">${i}</g>`;
const mv=(i,T,d=.6,s=1)=>an('mv',i,d,s,`--t:${T}`);
const fi=(i,d=.6,s=.6)=>an('fi',i,d,s), fo=(i,d=.6,s=.6)=>an('fo',i,d,s);
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
// a head: o.hair colour, o.baby curl, o.look [x,y], o.then eye movement, o.mouth smile|flat|oh, o.grow mouth animation
const head=(x,y,s,skin,o={})=>{
  const [a,b]=o.look||[0,0],eyes=c(-14+a,b,4.5,K)+c(14+a,b,4.5,K);
  let m=o.mouth==='oh'?`<ellipse cx="0" cy="19" rx="5" ry="6" fill="${K}"/>`:l(o.mouth==='flat'?'M-9 18h18':'M-11 14q11 11 22 0',K,3.5);
  if(o.grow)m=mv(m,o.grow,.8,1.4);
  return at(x,y,c(-39,2,8,skin)+c(39,2,8,skin)+c(0,0,40,skin)+(o.hair?p('M-41 2C-44 -30 -22 -46 2 -45C28 -44 44 -26 41 2C34 -14 22 -22 4 -21C-14 -20 -32 -16 -41 2Z',o.hair):'')
    +(o.baby?l('M-2 -38c-6 -16 14 -20 13 -7c-1 6 -8 6 -8 1',K,3.5):'')+(o.then?mv(eyes,o.then,o.when||1.4,.4):eyes)+c(-25,13,5,R,'opacity=".35"')+c(25,13,5,R,'opacity=".35"')+m,s)};
const hand=(x,y,s,skin,a=0)=>at(x,y,seq(4,i=>r(-30+i*16,-58+[8,0,3,14][i],13,50,skin,6.5))+r(-30,-22,61,50,skin,18)+at(-30,6,r(-28,-7,36,14,skin,7),1,32)+r(-19,18,39,60,skin,10),s,a);
const glass=(x,y,w,h,f,col=B)=>p(`M${x+3} ${y+h-f}H${x+w-3}V${y+h-9}q0 6 -6 6H${x+9}q-6 0 -6 -6Z`,col)+l(`M${x} ${y}V${y+h-8}q0 8 8 8H${x+w-8}q8 0 8 -8V${y}`,W,4);
const floor=y=>l(`M20 ${y}H340`,X,4);
const cushion=(x,y,f)=>p(`M${x-52} ${y+30}C${x-62} ${y-8} ${x-50} ${y-28} ${x} ${y-26}C${x+50} ${y-28} ${x+62} ${y-8} ${x+52} ${y+30}C${x+20} ${y+38} ${x-20} ${y+38} ${x-52} ${y+30}Z`,f)+c(x,y+4,5,K,'opacity=".3"');
const cup=(x,y,s,f=W)=>at(x,y,p('M-16 -14L-7 -8L-2 -16L6 -7L16 -14L13 10q-2 6 -8 6H-5q-6 0 -8 -6Z',f)+l('M16 -6q10 0 8 8q-2 6 -10 5',f,4)+l('M-2 -14l3 9l-6 6',K,2),s);
const candle=(x,y)=>r(x-8,y,16,86,W,3)+l(`M${x} ${y}v-8`,K,2.5)+p(`M${x} ${y-30}q11 13 0 23q-11 -10 0 -23Z`,Y);
const gear=(x,y,q,f,n,s,back)=>at(x,y,`<g class="spin" style="--s:${s}s;--t:rotate(${back?-360:360}deg)">`+seq(n,i=>at(0,0,r(-5,-q-8,10,14,f,2),1,i*360/n))+c(0,0,q,f)+c(0,0,q*.36,'#234a8f')+'</g>');
const A={};

A.crayon=()=>floor(240)+mv(seq(5,i=>candle(176+i*24,142+(i%2)*8)),'translate(0,-78px)',.7,1.1)
  +r(158,134,132,106,Y,6)+r(158,134,132,14,'#e5a92a',6)+seq(3,i=>at(194+i*30,206,r(-8,-28,16,44,[R,B,G][i],2)+p('M-8 -28L0 -44L8 -28Z',[R,B,G][i])+r(-8,-18,16,5,K,0,'opacity=".25"')))
  +head(80,196,1.05,S2,{hair:K,look:[6,-4],mouth:'flat'});

A.jupiter=()=>`<clipPath id="jup"><circle cx="250" cy="92" r="66"/></clipPath>`+c(250,92,66,'#e9b27c')
  +`<g clip-path="url(#jup)">`+r(180,44,140,14,'#c77f4f')+r(180,74,140,9,W,0,'opacity=".6"')+r(180,96,140,18,'#c77f4f')+r(180,130,140,10,W,0,'opacity=".5"')+`<ellipse cx="272" cy="105" rx="17" ry="9" fill="${R}"/></g>`
  +seq(9,i=>c([24,70,120,40,150,330,96,342,16][i],[30,62,24,104,66,200,96,20,160][i],i%3?1.8:3,W))
  +fi(l('M172 118q-9 16 -2 34'),.4)+fi(l('M150 124q-12 23 -2 46'),.8)+fi(l('M128 132q-14 28 -2 56'),1.2)
  +floor(246)+l('M72 190L52 246M72 190L96 246',W,6)+at(76,178,p('M-44 0A44 44 0 0 0 44 0Z',B)+l('M0 0V-26',W,4)+c(0,-28,6,Y),1,38);

A.stones=()=>{const H=[[92,222,-14],[134,224,9],[178,221,-6],[220,224,15],[262,222,-9],[114,190,20],[156,188,-12],[200,190,8],[240,192,-18]];
  return floor(244)+H.map(([x,y,a],i)=>{const X2=136+(i%3)*44,Y2=224-Math.floor(i/3)*37;return mv(at(x,y,r(-20,-16.5,40,33,['#cfd6df',W,'#aeb8c5'][i%3],9),1,a),`translate(${X2-x}px,${Y2-y}px) rotate(${-a}deg)`,.5+i*.14,.7)}).join('')
  +fi(p('M98 130L180 66L262 130Z',R)+r(212,72,16,34,R),2.1)};

A.gears=()=>p('M92 250V206C64 190 52 160 54 128C58 70 108 30 170 30C234 30 282 70 284 126L306 164C310 172 304 178 296 178H284V204C284 220 272 226 258 226H226V250Z',W)
  +gear(142,104,32,R,10,9)+gear(203,136,24,Y,8,7.2,1)+gear(206,78,16,B,6,5.4,1);

A.tapestry=()=>{const q=['#35599b',R,'#e8b54a','#5fa88a',W];
  return r(52,22,256,8,N,4)+seq(8,j=>seq(12,i=>{const k=Math.abs(i-5.5)+Math.abs(j-3.5);return r(62+i*20,34+j*23,17,20,q[Math.floor(k)%5],4,`opacity="${(i+j)%2?1:.72}"`)}))
  +seq(12,i=>l(`M${70+i*20} 220v${14+(i%3)*5}`,W,3))
  +`<g class="dr" style="--d:.5s;--s:2.4s">`+l('M62 188C110 188 92 120 140 112S190 60 226 78S262 150 302 60',K,11,'pathLength="1"')+l('M62 188C110 188 92 120 140 112S190 60 226 78S262 150 302 60',Y,6,'pathLength="1"')+'</g>'};

A.butterfly=()=>l('M20 214C110 196 230 226 340 202',N,10)+p('M300 206q24 -40 46 -28q-6 30 -46 28Z',G)
  +fo(seq(5,i=>c(120+i*25,194-[0,12,18,12,0][i],17,i%2?G:'#a5e0ba'))+c(246,184,19,G)+c(252,180,3.5,K)+l('M248 166q4 -14 14 -14M240 166q0 -14 6 -18',K,3)+l('M248 190q6 4 10 -1',K,2.5),.8)
  +fi(fo(p('M180 200C152 180 154 112 180 92C206 112 208 180 180 200Z','#c9b48a')+l('M163 130q17 9 34 0M160 152q20 10 40 0M165 174q15 8 30 0',N,3),2.4),1.2)
  +fi(p('M180 110C130 20 60 40 84 96C92 118 140 122 180 118Z',Y)+p('M180 110C230 20 300 40 276 96C268 118 220 122 180 118Z',Y)+p('M180 118C130 118 100 150 126 172C148 186 172 150 180 128Z',R)+p('M180 118C230 118 260 150 234 172C212 186 188 150 180 128Z',R)+c(112,76,10,W)+c(248,76,10,W)+r(174,88,12,74,K,6)+l('M178 90q-6 -24 -18 -26M182 90q6 -24 18 -26',K,3),2.9,.8);

A.steps=()=>l('M40 30V226H330',X,4)+l('M48 214H116V168H184V108H252V54H322',W,7)
  +seq(24,i=>{const x=50+i*11.6,k=i/23;return fi(c(x,212-158*(k*k*(3-2*k)),5,Y),.5+i*.08,.2)})+t(96,158,'monthly',W,15)+fi(t(284,120,'daily',Y,15),2.4);

A.library=()=>{const h=[92,78,100,84,96,74,90,102,80],q=[R,B,W,G,Y,W,'#c79be0',B,R];let x=58;
  return r(40,206,280,12,N,3)+r(40,52,280,10,N,3)+h.map((k,i)=>{const w=[24,20,28,22,36,22,26,24,20][i],y=206-k;let b=r(x,y,w,k,q[i],3)+r(x,y+12,w,5,K,0,'opacity=".25"');
    if(i===4){const m=x+w/2;b=r(x,y,w,k,Y,3)+l(`M${m-8} ${y+16}q16 12 0 24t0 24M${m+8} ${y+16}q-16 12 0 24t0 24`,K,3)+l(`M${m-5} ${y+22}h10M${m-5} ${y+34}h10M${m-5} ${y+46}h10M${m-5} ${y+58}h10`,K,2)
      +fi(l(`M${m-40} ${y-2}l-12 -8M${m} ${y-18}v-14M${m+40} ${y-2}l12 -8`,Y,4),1.6);b=mv(b,'translate(0,-34px) scale(1.12)',.6,1)}
    x+=w+3;return b}).join('')};

A.prune=()=>{const n=[[70,70],[130,38],[200,52],[268,40],[312,96],[248,112],[176,118],[110,130],[52,158],[96,212],[164,190],[228,178],[296,172],[258,228],[188,236]];let o='',e=0;
  n.forEach((a,i)=>n.forEach((b,j)=>{if(j<=i)return;const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d>112)return;e++;const s=`M${a[0]} ${a[1]}L${b[0]} ${b[1]}`;o+=d>72&&e%4?fo(l(s,B,2.5),.6+(e%7)*.22):l(s,Y,d<78?5:4)}));
  return o+n.map(a=>c(a[0],a[1],10,W)+c(a[0],a[1],4,R)).join('')};

const duck=p('M-34 8C-34 -10 -14 -8 -4 -8C-12 -34 26 -38 26 -14C26 -4 20 0 20 6C20 26 -2 30 -10 30C-28 30 -34 22 -34 8Z',Y)+p('M25 -18l16 5l-16 6Z',R)+c(15,-18,3.2,K)+l('M-22 8q10 12 22 2','#d99a1c',3.5);
A.duck=()=>mv(at(112,138,duck,1.25),'translate(26px,100px)',.7,1)
  +p('M0 260V206C40 190 62 176 104 184C150 192 170 160 214 178C262 198 300 186 360 200V260Z',W)+l('M40 220q50 -22 100 -6M186 206q40 -14 70 10M90 244q60 -12 120 0','#cdd5de',4)
  +head(264,112,1.2,S1,{baby:1,look:[-8,4],then:'translate(13px,-9px)',when:1.9,mouth:'flat'});

A.sparrow=()=>l('M10 210C90 196 170 220 350 190',N,10)+p('M62 206q-26 -34 -44 -20q8 26 44 20Z',G)+mv(
  p('M128 150L62 176L70 154L52 150L122 124Z','#7b4a28')+p('M112 152C108 106 148 84 186 88C196 60 244 56 252 92C258 124 236 182 178 186C142 188 114 178 112 152Z',N)
  +p('M152 182C176 190 234 166 240 120C216 136 168 142 152 182Z',W)+p('M124 142C150 112 190 118 200 136C186 164 146 170 124 142Z','#7b4a28')+p('M146 138q18 -12 34 0q-14 14 -34 0Z',W)+p('M190 84q18 -18 40 -14q-6 18 -28 24Z',W)
  +p('M251 88l24 8l-24 9Z',Y)+c(234,90,5,K)+l('M170 186v20M194 182v20',Y,5),'translate(0,-12px)',.6,.35);

A.hand=()=>floor(244)+at(250,190,r(-52,-34,104,68,B,6)+r(-52,-34,18,68,W,4)+r(-22,-18,60,36,R,4)+c(8,0,10,Y))
  +mv(hand(190,160,1.35,S3,8),'translate(-78px,-66px) rotate(-52deg)',1,.5)+mv(hand(72,250,.75,S1,62),'translate(66px,-52px)',.4,.7);

const swan=p('M-30 10C-30 -8 -8 -4 2 0C10 -8 -2 -22 8 -32C18 -40 30 -30 26 -24L16 -22C12 -18 24 -6 20 10C14 26 -24 26 -30 10Z',W)+p('M26 -30l12 5l-12 4Z',R)+c(19,-28,2.4,K);
A.drop=()=>floor(240)+head(74,96,1.1,S1,{baby:1,look:[7,5]})+[0,1,2].map(i=>{const x=160+i*72;return l(`M${x} 70V200`,X,4,'stroke-dasharray="2 12"')+mv(at(x,[52,40,56][i],[swan,r(-22,-18,44,36,Y,4)+l('M-22 0H22','#d99a1c',4),c(0,0,20,R)+l('M-18 -6q18 12 36 0',W,4)][i]),`translate(0,${[166,182,164][i]}px) rotate(${[-24,90,180][i]}deg)`,.5+i*.55,.6)}).join('');

A.mouth=()=>at(240,104,r(-84,-48,168,96,B,8)+r(-84,-48,168,18,W,6)+r(-58,-8,116,34,R,5)+r(60,-40,10,80,K,5)+seq(4,i=>`<circle cx="${74+i*5}" cy="${8+i*9}" r="5" fill="none" stroke="${Y}" stroke-width="3.5"/>`))
  +head(92,166,1.55,S1,{baby:1,look:[8,-6],mouth:'oh',grow:'scale(2.4,2.5)'});

const parrot=p('M-8 20L-20 62L2 46L10 62L14 20Z',B)+p('M-24 0C-26 -38 26 -42 26 -4C26 24 8 34 -4 32C-18 30 -24 20 -24 0Z',G)+p('M-20 2C-6 -4 4 6 -2 26C-14 26 -22 18 -20 2Z',B)+p('M24 -16c16 0 14 18 4 20c0 -8 -4 -10 -8 -10Z',Y)+c(12,-14,7,W)+c(13,-14,3.4,K);
A.parrot=()=>floor(246)+fo(mv(at(284,120,parrot,1.05),'translate(0,78px)',.7,.8),1.25,.2)+cushion(76,212,R)+cushion(284,212,'#c79be0')
  +head(180,98,1.2,S1,{baby:1,look:[9,4],then:'translate(-19px,4px)',when:1.8,mouth:'flat'})+fi(t(76,166,'?',Y,52),2.1);

A.view=()=>head(88,206,1.05,S2,{hair:K,look:[5,-6]})+p('M226 258V200C226 140 318 140 318 200V258Z','#6b3d20')+head(272,206,1.05,S1,{hair:'#6b3d20',look:[-5,-6],mouth:'flat'})
  +r(28,24,120,104,W,10)+p('M78 126h22l-10 18Z',W)+r(42,36,92,80,B,4)+c(112,58,12,Y)+p('M42 116L72 72L94 98L106 84L134 116Z',G)
  +fi(r(212,24,120,104,W,10)+p('M260 126h22l-10 18Z',W)+r(226,36,92,80,R,4)+r(226,36,12,80,K,0,'opacity=".25"')+l('M254 66h46M254 80h30',W,5),.8);

A.glasses=()=>floor(240)+glass(46,140,84,96,62)+fo(glass(206,140,84,96,62),.8,.5)+fi(glass(224,36,44,200,150),1.2,.7)+fi(l('M140 174H214',Y,4,'stroke-dasharray="2 10"')+l('M300 168V92M288 104l12 -14l12 14',Y,6),2);

A.mask=()=>head(170,160,1.75,S3,{hair:K})+mv(at(170,158,p('M-76 6C-76 -60 76 -60 76 6C76 56 30 82 0 82C-30 82 -76 56 -76 6Z',G)+p('M-98 -42C-50 -62 50 -62 98 -42L60 -54L22 -136C14 -146 4 -142 4 -134L-52 -56Z',K)+p('M-50 -57Q0 -70 52 -57L46 -71Q0 -82 -42 -70Z',Y)+c(-26,0,13,W)+c(26,0,13,W)+c(-24,2,5,K)+c(28,2,5,K)+p('M-6 10L24 34L0 36Z','#4fa673')+l('M-30 52Q0 36 32 54',K,5)+c(20,24,4,'#4fa673')),'translate(112px,-14px) rotate(24deg) scale(.72)',.9,.9);

A.cups=()=>floor(220)+seq(15,i=>{const q=i<6?0:i<11?1:i<14?2:3,k=[i,i-6,i-11,i-14][q];return mv(cup(34+q*15+k*30,204-q*32,.95,[W,B,Y][i%3]),`translate(0,${i%2?2:4}px) rotate(${(i%5-2)*9}deg)`,.4+i*.04,.3)})+cup(292,204,1.1,R)+t(110,246,'while helping',W,15)+t(292,246,'while stealing',W,15);

A.beads=()=>l('M60 46C60 250 300 250 300 46',W,3)+seq(20,i=>{const u=(i+.5)/20,v=1-u,x=v*v*v*60+3*v*v*u*60+3*v*u*u*300+u*u*u*300,y=46*(v*v*v+u*u*u)+250*3*u*v;return c(x,y,12.5,[4,10,15].includes(i)?W:'#b5713f')+c(x-4,y-4,3,'#fff','opacity=".5"')})
  +fi(t(180,82,'17 brown',W,20),.6)+fi(t(180,112,'20 wooden',Y,20),1.4);

A.geneva=()=>c(230,132,98,R)+t(230,72,'Switzerland',K,20)+mv(c(66,150,48,Y)+t(66,156,'Geneva',K,18),'translate(164px,10px)',.8,1.1);

A.pendulum=()=>r(60,24,240,12,N,4)+[[120,96,1.15],[236,178,1.75]].map(([x,h,s])=>`<g class="sw" style="--s:${s}s;transform-origin:${x}px 34px">`+l(`M${x} 34V${34+h}`,W,4)+c(x,34+h,20,x>200?Y:R)+'</g>').join('');

A.sticks=()=>{const h=[90,170,60,140,200,75,185,110,155,125],o=[...h].sort((a,b)=>a-b);return floor(240)+h.map((k,i)=>mv(r(38+i*29,236-k,17,k,[Y,R,B,G,W][o.indexOf(k)%5],5),`translate(${(o.indexOf(k)-i)*29}px,0)`,.7+i*.06,.9)).join('')};

A.news=()=>head(180,168,1.6,S1,{baby:1,look:[0,-7],mouth:'oh'})+mv(at(180,62,p('M-96 -34L88 -42L98 34L-88 44Z',W)+l('M-74 -18L70 -24',K,9)+l('M-74 2L-14 0M-72 14L-12 12M-70 26L-10 24',  '#8a93a0',4)+p('M6 -4L74 -8L78 24L10 28Z','#b9c2cd')),'translate(6px,44px) rotate(-9deg)',.7,.5);

A.screen=()=>floor(236)+head(74,120,1.15,S1,{baby:1,look:[8,4],mouth:'oh',grow:'scale(1.6,1.7)'})
  +`<g class="fall" style="--d:.8s;--s:1.2s">`+r(176,70,140,166,B,4)+r(176,70,140,12,W,4)+'</g>'+r(216,166,62,68,'none',4,`stroke="${Y}" stroke-width="4" stroke-dasharray="8 8"`)+fi(t(248,146,'?!',Y,40),2);

A.slots=()=>seq(5,i=>r(22+i*65,104,56,56,X,10))+fo(seq(3,i=>r(95+i*65,112,40,40,R,8)),.8,.5)+r(30,112,40,40,R,8)+t(50,139,'123',W,15)
  +fi(c(115,132,20,Y),1.5)+fi(p('M180 112L202 152H158Z',G),1.8)+fi(r(227,114,36,36,B,18),2.1)+t(180,78,'counting',W,17)+fi(t(180,200,'room for more',Y,17),2.2);

const tiny=(x,y,f)=>glass(x,y,24,38,24,f);const O='#ff9d3c';
A.juice=()=>seq(4,i=>tiny(26+i*32,30,O)+tiny(26+i*32,82,B))+seq(3,i=>tiny(214+i*32,30,O))+seq(2,i=>tiny(214+i*32,82,B))
  +l('M180 30V230',X,4)+fi(glass(54,150,68,86,64,'#d7b277'),.8)+fi(glass(226,150,68,86,44,'#f0a75a'),1.2)+fi(l('M308 188l10 12l20 -28',Y,6),2);

// ---- Chapter 1, the remaining scenes ----
A.levels=()=>floor(240)+[[60,240,G,'what you can see'],[85,190,B,'patterns'],[110,140,Y,'hidden causes']].map(([x,w,f,s],i)=>{const g=r(x,186-i*54,w,50,f,8)+t(180,217-i*54,s,K,17);return i?fi(g,.3+i*.6):g}).join('')+fi(l('M326 226V44M315 58l11 -15l11 15',Y,5),2);

A.simple=()=>c(40,70,11,W)+c(320,70,11,R)+l('M52 70C110 10 150 130 190 70S130 0 120 70S210 140 240 60S180 10 210 90S280 110 306 72',B,5)
  +c(40,196,11,W)+c(320,196,11,R)+`<g class="dr" style="--d:.6s;--s:1s">`+l('M54 196H306',Y,8,'pathLength="1"')+'</g>'+fi(l('M160 226l14 14l28 -34',G,8),1.8);

A.lens=()=>{const tree=(f,g)=>r(-7,10,14,44,g,3)+c(0,-12,34,f)+c(-22,6,20,f)+c(22,6,20,f);
  return floor(240)+at(180,66,tree(G,N),.95)+[[70,'#f7a79a',R,S2,K],[180,'#bfe0f7',B,S1,'#6b3d20'],[290,'#ffe3a0',Y,S3,K]].map(([x,a,b,k,h],i)=>head(x,202,.85,k,{hair:h,look:[(1-i)*6,-5]})+l(`M${x-25} 196h50`,b,4)+c(x-12,198,11,b,'opacity=".75"')+c(x+12,198,11,b,'opacity=".75"')+(i===1?'':fi(c(x,78,44,W)+at(x,82,tree(b,K),.62)+c(x+(i?-12:12),134,6,W)+c(x+(i?-8:8),148,4,W),.6+i*.4))).join('')};

A.grow=()=>floor(240)+[[58,.62,{baby:1}],[158,.88,{hair:'#6b3d20'}],[282,1.2,{hair:'#6b3d20'}]].map(([x,z,o],i)=>{const g=r(x-27*z,236-70*z,54*z,70*z,[Y,R,B][i],16*z)+head(x,236-106*z,z,S1,o);return i?fi(g,.2+i*.8):g}).join('')+fi(l('M86 214h26M102 205l11 9l-11 9',W,5),.7)+fi(l('M200 214h26M216 205l11 9l-11 9',W,5),1.5);

A.base=()=>l('M20 240H340',X,4)+fi(r(84,206,192,32,N,4)+l('M132 206v32M180 206v32M228 206v32','#7b4a28',3),1.1,.5)
  +mv(r(100,92,160,96,W,4)+p('M88 94L180 34L272 94Z',R)+r(164,134,32,54,K,4)+r(116,112,32,28,B,3)+r(212,112,32,28,B,3),'translate(0,18px)',1.7,.4)+fo(l('M70 206q10 8 20 0t20 0M250 206q10 8 20 0t20 0',W,4),.9,.4);

A.same=()=>{const h=p('M0 14C-22 -2 -14 -20 0 -9C14 -20 22 -2 0 14Z',R);
  return floor(240)+r(38,170,52,68,Y,14)+head(64,138,.72,S3,{baby:1})+r(142,150,66,88,B,16)+head(175,110,.92,S3,{hair:K})+r(250,136,78,102,G,18)+head(289,88,1.1,S3,{hair:K})
  +fi(at(64,206,h,1.1),.6)+fi(at(175,194,h,1.1),1.1)+fi(at(289,186,h,1.1),1.6)+fi(l('M86 206H152M197 198L266 188',W,3,'stroke-dasharray="1 9"'),2.1)};

A.torch=()=>r(0,0,360,260,'#14264a',14)+fi(p('M92 146L356 30V236L92 168Z',Y,'opacity=".32"'),.6)
  +at(250,176,p('M-34 30C-34 -8 34 -8 34 30Z',R)+c(-12,12,4,W)+c(12,12,4,W)+l('M-20 32v8M0 32v8M20 32v8',R,5),.9)+[[296,92,Y],[222,102,G],[318,160,B]].map(([x,y,f],i)=>fi(c(x,y,15,f)+c(x-5,y-2,2.6,K)+c(x+5,y-2,2.6,K)+l(`M${x-5} ${y+5}q5 4 10 0`,K,2),1+i*.3)).join('')
  +`<g class="fo" style="--d:.6s;--s:.5s">`+r(196,70,150,150,'#14264a')+'</g>'+r(18,142,62,30,B,6)+p('M78 134L98 128V186L78 180Z',W)+r(38,138,16,8,R,3);

A.four=()=>[['Who are we,','deep down?',R],['Sudden leaps','or slow growth?',Y],['Born with it','or learned?',G],['What is it','that changes?',B]].map(([a,b,f],i)=>{const x=22+(i%2)*162,y=18+(i>>1)*114,g=r(x,y,154,104,f,12)+t(x+77,y+48,a,K,18)+t(x+77,y+72,b,K,18);return r(x,y,154,104,X,12)+t(x+77,y+70,'?',W,46)+fi(g,.5+i*.5,.35)}).join('');

A.race=()=>r(14,60,332,164,'#c9604a',10)+l('M14 114H346M14 170H346',W,3)+seq(6,i=>r(318,62+i*27,12,13.5,W)+r(330,75.5+i*27,12,13.5,W))
  +mv(head(54,88,.5,S3,{hair:'#6b3d20'}),'translate(218px,0)',.6,1.1)+mv(head(54,142,.5,S3,{baby:1,mouth:'flat'}),'translate(62px,0)',.6,1.1)+mv(head(54,197,.5,S3,{hair:'#d9dde3',mouth:'flat'}),'translate(96px,0)',.6,1.1);

A.slate=()=>r(70,18,220,176,N,10)+r(84,32,192,148,'#26303d',4)+l('M110 194L84 246M250 194L276 246',N,9)
  +`<g class="dr" style="--d:.6s;--s:2s">`+l('M108 92q10 -34 24 0t24 0t24 0t24 0t24 0',W,5,'pathLength="1"')+l('M108 136q14 -24 30 0t30 0t30 0',Y,5,'pathLength="1"')+'</g>'+fi(l('M240 120l7 13l14 2l-10 10l2 14l-13 -7l-13 7l2 -14l-10 -10l14 -2Z',Y,3.5),2.4);

A.soil=()=>{const pot=x=>p(`M${x-42} 190H${x+42}L${x+32} 244H${x-32}Z`,'#d9805f')+r(x-48,180,96,16,'#b9633f',4);const seed=x=>`<ellipse cx="${x}" cy="168" rx="9" ry="12" fill="${Y}"/>`;
  return c(96,44,22,Y)+fi(seq(8,i=>at(96,44,l('M30 0h9',Y,4),1,i*45)),.5)+p('M232 58a18 18 0 0 1 20 -24a24 24 0 0 1 44 6a16 16 0 0 1 4 32H244a14 14 0 0 1 -12 -14Z','#aeb8c5')
  +fo(seed(96)+seed(264),.6,.4)+fi(l('M96 180V88',G,7)+p('M96 150q-38 -4 -40 -34q36 2 40 34ZM96 130q38 -4 40 -34q-36 2 -40 34Z',G)+seq(6,i=>at(96,88,c(0,-15,9,R),1,i*60))+c(96,88,9,W),1,.8)+fi(l('M264 180q2 -16 -6 -26','#b9b27a',5)+p('M258 156q-18 2 -20 -12q18 -2 20 12Z','#b9b27a'),1,.8)+pot(96)+pot(264)};

A.zoom=()=>{const who=(x,y,k,f)=>c(x,y-9,8,k)+p(`M${x-13} ${y+18}q0 -18 13 -18t13 18Z`,f);
  return c(64,130,48,W)+c(64,130,38,'#f7c9bd')+c(70,126,14,R)+c(50,142,4,R)+c(56,112,4,R)
  +fi(l('M118 130h14',W,4)+c(184,130,48,W)+head(184,134,.82,S2,{hair:K}),.8)+fi(l('M238 130h10',W,4)+c(300,130,48,W)+who(300,108,S1,Y)+who(276,136,S2,R)+who(324,136,S3,B)+who(300,150,S1,G),1.6)
  +t(64,206,'cells')+fi(t(184,206,'a person'),.8)+fi(t(300,206,'a society'),1.6)};

A.frame=()=>r(72,16,216,200,N,6)+r(88,32,184,168,W,3)+l('M180 16V4',W,4)+[[134,74,S1,{baby:1}],[226,74,S2,{hair:K}],[134,158,S3,{hair:'#6b3d20'}],[226,158,S1,{hair:'#d9dde3'}]].map(([x,y,k,o],i)=>r(x-38,y-36,76,72,[B,Y,G,R][i],4,'opacity=".25"')+fi(r(x-38,y-36,76,72,[B,Y,G,R][i],4)+head(x,y+4,.68,k,o),.5+i*.4)).join('');

A.road=()=>{const P=[[46,222],[128,226],[212,220],[292,204],[270,154],[188,146],[104,138],[68,84],[150,60]];const d='M14 222C90 230 150 226 212 220C300 212 320 170 270 154C220 142 150 150 104 138C40 120 50 78 92 70C130 62 180 62 250 50';
  return l(d,'#14264a',24)+l(d,X,2,'stroke-dasharray="8 10"')+P.map(([x,y],i)=>fi(c(x,y,14,[Y,W][+(i>0)])+t(x,y+5.5,i+2,K,15),.3+i*.18,.25)).join('')+l('M290 64V14',W,5)+p('M290 14h44l-12 13l12 13h-44Z',R)+fi(r(8,150,76,30,Y,6)+p('M36 178h20l-10 18Z',Y)+t(46,171,'Piaget',K,17),2.1)};

const draw=(k,play,label)=>A[k]?`<svg class="art${play?' play':''}" viewBox="0 0 360 260" ${label?`role="img" aria-label="${label.replace(/"/g,'&quot;')}"`:'aria-hidden="true"'}>${A[k]()}</svg>`:'';
// a book brings its own drawings: handmade/<id>.art.js, handed the same helpers
draw.add=f=>f(A,{W,Y,R,B,K,G,N,S1,S2,S3,X,c,r,p,l,t,at,an,mv,fi,fo,seq,head,hand,glass,floor});
return draw;
})();
