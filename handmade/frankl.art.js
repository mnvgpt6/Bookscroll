// Drawings for Man's Search for Meaning. 360x260 each, using the shared helpers in art.js.
// Quiet on purpose: places, objects and simple diagrams. No faces, and nobody shown suffering.
// The opening frame must make sense on its own: opener cards show it without the animation.
const D1='#26303b',D2='#55636f',D3='#8494a1',PK='#e8a79a';
const sheet=(x,y,w,h,n=4,f=W)=>r(x,y,w,h,f,2)+seq(n,i=>r(x+w*.15,y+h*.2+i*h*.17,w*(i%3===2?.45:.7),2.5,D3,1));
const sky=(...s)=>seq(s.length,i=>r(0,i*(200/s.length),360,200/s.length+1,s[i]));
const wire=(y,o=1)=>l(`M0 ${y}H360`,D1,2.5,`opacity="${o}"`)+seq(9,i=>l(`M${16+i*41} ${y-5}l8 10m0 -10l-8 10`,D1,2,`opacity="${o}"`));
const box=(x,y,w,h,s,f=W,k=K,z=16)=>r(x,y,w,h,f,8)+t(x+w/2,y+h/2+z*.35,s,k,z);
const tip=(x,y,a,s=W)=>at(x,y,l('M-9 -8L0 0L-9 8',s,5),1,a);
const house=(x,y,w,h,f=D1)=>r(x,y-h,w,h,f)+p(`M${x-5} ${y-h}L${x+w/2} ${y-h-w*.45}L${x+w+5} ${y-h}Z`,f);
const bird=(x,y,z=1)=>at(x,y,l('M-13 -5Q-6 -11 0 0Q6 -11 13 -5',K,3),z);

A.frPages=()=>seq(9,i=>{const x=62+(i%5)*50-(i>4?-25:0),y=i>4?138:40,s=sheet(x,y,38,54,4);return i?fi(s,.3+i*.22,.4):s})+t(180,232,'nine days',W,18);
A.frTarget=()=>c(268,104,58,W)+c(268,104,40,D2)+c(268,104,22,W)+c(268,104,8,R)
  +mv(l('M36 206L92 178',Y,5)+tip(92,178,-27,Y),'translate(150px,-140px)',.6,1.3)+t(268,196,'success',W,17);
A.frNumber=()=>r(70,84,220,92,W,6)+l('M82 96h196v68h-196Z',D3,2,'stroke-dasharray="7 6"')+fo(t(180,140,'Viktor Frankl',K,24),.8,1)+fi(t(180,142,'119,104',K,34),1.5,1);
A.frPhases=()=>l('M60 120H300',D3,5)+seq(3,i=>{const x=60+i*120,g=c(x,120,19,[W,D3,Y][i])+t(x,126,i+1,K,18)+t(x,170,['arrival','camp life','release'][i],W,17);return i?fi(g,.3+i*.6):g});
A.frPaper=()=>p('M92 30H268L290 260H70Z',D1)+l('M180 30V260',D2,3)+l('M200 128H264V206H200Z',D2,3)+mv(at(232,112,r(-20,-44,40,74,W,3)+seq(4,i=>r(-13,-34+i*11,i%2?18:26,2.5,D3))+c(0,-44,0,W)),'translateY(26px)',.5,1.3)+p('M200 140H264V206H200Z',D1)+l('M200 140H264V206H200Z',D2,3);
A.frWindow=()=>r(54,34,252,176,'#18222e',4)+c(258,68,13,W)+seq(5,i=>house(62+i*49,210,40,[72,96,64,104,78][i],D2)+r(76+i*49,210-[44,62,38,72,46][i],11,15,i===2?Y:D1))
  +seq(6,i=>r(84+i*37,34,7,176,D3))+l('M54 34H306V210H54Z',W,8);
A.frScraps=()=>[[74,70,-9],[196,46,6],[120,148,5],[232,140,-7]].map(([x,y,a],i)=>{const s=at(x,y,p('M-4 2L30 -2L62 3L88 0L85 30L88 58L50 55L20 60L-2 56L2 28Z',W)+l('M10 18q6 -9 11 0t11 0M44 18l9 -8l5 10l9 -7M12 38l8 -7q4 11 11 1M42 37q8 -11 14 0l12 -5',K,2.5),1,a);return i?fi(s,.2+i*.6,.7):s}).join('');
A.frDawn=()=>sky('#1f2a3a','#33415a','#6b5f7c','#c98d92')+fo(seq(9,i=>c([30,84,128,176,214,262,306,338,56][i],[34,18,62,26,74,40,20,66,86][i],2.2,W)),.4,2)
  +mv(c(180,226,34,'#ffdf9a'),'translateY(-44px)',.4,2.2)+p('M0 150Q80 128 170 146T360 136V166Q260 158 170 168T0 172Z','#3a3f55','opacity=".7"')+r(0,200,360,60,D1);
A.frSunset=()=>sky('#4a5f7c','#8c6a80','#cf7565','#f0a65e')+c(176,172,30,'#ffe0a0')+p('M0 200L52 132L92 172L150 112L206 176L262 104L360 200Z','#3c3a4e')+p('M150 112L134 129L148 134L160 128L170 135ZM262 104L244 127L260 132L274 124L288 131Z',PK)
  +r(0,198,360,62,D1)+fi(`<ellipse cx="180" cy="228" rx="112" ry="13" fill="#d98066"/><ellipse cx="180" cy="228" rx="60" ry="6" fill="#ffd08a"/>`,.7,1.4);
A.frFarm=()=>sky('#6d7a86','#7f8b96','#929da6','#a5aeb5')+p('M0 184Q100 164 200 178T360 170V260H0Z','#c5ccd1')+house(226,178,46,26,'#46525d')+r(243,158,12,12,D1)+fi(r(243,158,12,12,Y)+c(249,164,34,Y,'opacity=".25"')+c(249,164,18,Y,'opacity=".3"'),.8,1.6);
A.frHills=()=>sky('#9fc3de','#b4d1e4','#c8dfeb','#dcebf0')+p('M0 150Q70 96 140 138T270 118T360 140V210H0Z','#6d93b8')+p('M0 190Q90 146 190 178T360 164V260H0Z','#6fa06c')+seq(12,i=>c(20+i*30,206+(i*17)%36,3.5,[W,Y,PK][i%3]))
  +r(34,0,9,260,D1)+r(318,0,9,260,D1)+wire(40)+wire(96)+wire(152)+wire(208);
A.frFlag=()=>sky('#56708a','#8fa0ad','#d8b7a6','#f0d3ad')+r(0,200,360,60,D1)+r(126,50,7,152,D2)+an('sw',p('M0 0Q36 -13 70 1T132 -3V62Q100 74 66 61T0 64Z',W),0,2.6,'transform-origin:0 0;animation-name:none')
  .replace('<g ','<g transform="translate(133 54)" ')+p('M40 202V150H52V202ZM214 202V150H226V202Z',D2)+fi(c(292,196,0,Y),.4);
A.frChoice=()=>l('M70 34H290V226H70Z',D3,12)+c(180,130,66,W)+c(180,130,57,D1)+seq(4,i=>at(180,130,r(-2,-52,4,10,W),1,i*90))
  +`<g class="mv" style="--d:.6s;--s:1.8s;--t:rotate(135deg);transform-box:view-box;transform-origin:180px 130px">`+p('M180 86L190 130H170Z',Y)+p('M180 174L190 130H170Z',D3)+'</g>'+c(180,130,6,W);
A.frBranch=()=>r(64,24,232,212,'#b9d3e2',3)+l('M296 176Q232 170 196 138T112 100',N,8)+l('M226 156Q222 124 238 104M168 122Q150 138 142 160',N,5)
  +[[238,100,0],[142,164,170],[108,98,-70]].map(([x,y,a])=>at(x,y,[-56,-28,0,28,56].map(b=>at(0,0,`<ellipse cx="0" cy="-20" rx="7" ry="20" fill="#5f9a62"/>`,1,b)).join(''),1,a)).join('')
  +[[196,128],[262,162]].map(([x,y],i)=>fi(at(x,y,seq(9,k=>c([0,-6,6,-9,9,-7,7,-3,4][k],[-42,-34,-34,-24,-24,-13,-13,-5,-3][k],6.5,k%3===1?PK:W))),.4+i*.7,.9)).join('')+l('M64 24H296V236H64ZM180 24V236',W,7);
A.frFinis=()=>t(180,56,'finis',W,34)+l('M160 72L104 112M200 72L256 112',D3,4)+box(40,120,124,54,'the end')+fi(box(196,120,124,54,'the goal',Y),.8,.9);
A.frLecture=()=>r(50,30,260,130,D1,6)+c(180,34,0,Y)+fi(p('M180 26L262 160H98Z',Y,'opacity=".28"'),.5,1.5)+c(180,30,9,Y)+p('M152 116H208L200 160H160Z',N)+r(146,108,68,10,'#c98a4f',2)+r(168,100,24,9,W,1)
  +seq(3,j=>seq(6-j%2,i=>r(46+(j%2)*22+i*46,176+j*26,36,20,[D2,D3,D2][j],7)));
A.frWhy=()=>floor(226)+r(148,132,64,92,Y,5)+t(180,186,'why',K,24)+mv(r(70,56,220,54,D3,6)+t(180,91,'how',K,24),'translateY(22px)',.5,1);
A.frLamp=()=>r(0,0,360,260,'#1b232c')+l('M180 0V64',D3,3)+c(180,92,21,D2)+r(171,62,18,16,D3,2)+fi(c(180,96,118,Y,'opacity=".12"')+c(180,96,70,Y,'opacity=".2"')+c(180,92,21,'#ffe39a'),.6,.5)+floor(226);
A.frLine=()=>[[108,'guards'],[252,'prisoners']].map(([x,s])=>l(`M${x-60} 108a60 60 0 1 0 120 0a60 60 0 1 0 -120 0`,W,4)+t(x,204,s,W,18)).join('')
  +[108,252].map((x,k)=>[[-26,-22],[14,-32],[34,2],[-34,16],[2,6],[14,38],[-14,42]].map(([a,b],i)=>{const y=k?i!==2&&i!==5:i===1||i===4;return c(x+a,108+b,8.5,D3)+fi(c(x+a,108+b,8.5,y?Y:D1),.6,1)}).join('')).join('')+fi(c(100,240,7,Y)+t(140,246,'decent',W,15)+c(202,240,7,D1)+t(248,246,'indecent',W,15),.9);
A.frLark=()=>sky('#7fb2d8','#9ac4e0','#b8d7e8','#d6e8ec')+p('M0 196Q100 176 200 190T360 182V260H0Z','#6fa06c')+seq(16,i=>c(12+i*23,212+(i*19)%40,3.6,[W,Y,PK,W][i%4]))
  +[[96,176,-10,-96],[176,180,14,-128],[262,172,20,-84]].map(([x,y,a,b],i)=>mv(bird(x,y,1.1),`translate(${a}px,${b}px)`,.3+i*.35,2)).join('');

A.frLogos=()=>[['Freud','pleasure',W],['Adler','power',W],['Frankl','meaning',Y]].map(([n,g,f],i)=>{const y=34+i*70;return t(66,y+31,n,W,19)+l(`M114 ${y+25}H172`,D3,4)+tip(174,y+25,0,D3)+(i<2?box(192,y,132,50,g,f):fi(box(192,y,132,50,g,f),.7,.9))}).join('');
A.frPoll=()=>[['meaning and purpose',78,Y],['making a lot of money',16,W]].map(([s,v,f],i)=>{const y=62+i*92,w=v*2.7;return `<text x="36" y="${y-10}" fill="${W}" font-size="17" font-weight="600">${s}</text>`+r(36,y,270,34,X,4)+r(36,y,w,34,f,4)+t(36+w+(i?28:-28),y+23,v+'%',i?W:K,18)}).join('');
A.frArch=()=>{const n=9;return seq(n,i=>{const a=Math.PI*(1-i/n),b=Math.PI*(1-(i+1)/n),q=(R0,g)=>`${(180+R0*Math.cos(g)).toFixed(1)} ${(222-R0*Math.sin(g)).toFixed(1)}`;return p(`M${q(66,a)}L${q(108,a)}L${q(108,b)}L${q(66,b)}Z`,i===4?W:'#d3d9dc',`stroke="#2f5750" stroke-width="4"`)})+floor(224)
  +seq(3,i=>mv(r(122+i*40,24,36,30,Y,3),'translateY(56px)',.4+i*.25,.8))};
A.frSunday=()=>['M','T','W','T','F','S','S'].map((d,i)=>{const x=22+i*46;return t(x+20,62,d,i===6?Y:W,18)+r(x,76,40,124,i===6?'none':X,4,i===6?`stroke="${Y}" stroke-width="3" stroke-dasharray="7 6"`:'')+(i<6?seq(4,k=>r(x+5,83+k*29,30,24,[W,B,D3,PK][(i+k)%4],3)):'')}).join('')+t(180,236,'a full week, then this',W,16);
A.frChess=()=>seq(5,j=>seq(5,i=>r(80+i*40,30+j*40,40,40,(i+j)%2?'#5f7f78':W)))+mv(at(140,182,p('M-13 34H13L9 24Q5 6 4 -4H-4Q-5 6 -9 24Z',K)+c(0,-10,10,K)+r(-9,-3,18,4,K,2)),'translateY(-40px)',.7,.9)
  +at(220,98,p('M-14 36H14L10 26L8 -4H-8L-10 26Z',R)+p('M-13 -4V-18H-7V-12H-3V-18H3V-12H7V-18H13V-4Z',R));
A.frEye=()=>r(28,54,120,96,N,3)+r(38,64,100,76,'#9cc6e0')+p('M38 140V118L70 92L96 120L112 106L138 126V140Z','#6fa06c')+c(118,82,8,Y)+t(88,186,'a painter',W,16)
  +fi(l('M210 100a30 30 0 1 0 60 0a30 30 0 1 0 -60 0M276 100a30 30 0 1 0 60 0a30 30 0 1 0 -60 0M270 96q3 -5 6 0',Y,6)+t(273,186,'an eye doctor',W,16),.7,.9);
A.frPage=()=>p('M40 40H320V260H40Z',D1)+l('M106 130H254V260',D2,4)+l('M106 130V260',D2,4)+mv(at(180,176,r(-40,-62,80,104,'#efe6cf',2)+seq(6,i=>r(i%2?-22:-30,-48+i*14,i%2?52:60,3,'#7c6f58',1))),'translateY(-44px)',.6,1.5)+p('M108 152H252V260H108Z',D1)+l('M106 150H254',D2,4);
A.frCalendar=()=>seq(4,i=>r(48+i*3,58+i*3,96,112,i===3?W:'#d3d9dc',4))+r(57,67,96,24,R,4)+t(105,142,'14',K,38)+seq(3,i=>r(214,204-i*9,104,7,W,2))+seq(3,i=>fi(r(214+(i%2)*4,177-i*9,104,7,i===2?Y:W,2),.7+i*.4,.4))+t(98,226,'to come',W,16)+t(266,238,'lived',W,16)+l('M168 120Q220 96 256 138',D3,4,'stroke-dasharray="8 8"')+tip(256,138,58,D3);
A.frLoop=()=>box(118,28,124,50,'fear',PK)+box(204,166,124,50,'blushing')+box(32,166,124,50,'more fear',PK)+l('M250 60Q296 88 284 152',Y,5)+tip(284,154,98,Y)+fi(l('M196 200H166',Y,5)+tip(164,200,180,Y),.6)+fi(l('M76 156Q64 88 108 60',Y,5)+tip(110,58,-32,Y),1.2);
A.frScrawl=()=>r(50,34,260,178,W,4)+seq(4,i=>l(`M72 ${78+i*36}H288`,'#c9d2d6',2))+l('M78 72q10 -26 18 -4t18 -2q8 -20 16 2t18 0q10 -18 18 2t20 -2',K,3)+fi(l('M78 108q10 -26 18 -4t18 -2q8 -20 16 2t18 0q10 -18 18 2t20 -2t22 0',K,3),.5,1)
  +mv(at(214,68,p('M0 0L10 -22L62 -74L76 -60L24 -8Z',Y)+p('M0 0L10 -22L24 -8Z',K)),'translate(16px,36px)',.5,1.1);
A.frSleep=()=>r(46,26,116,112,'#18222e',4)+mv(p('M116 52A28 28 0 1 0 128 102A34 34 0 0 1 116 52Z',Y),'translate(-6px,-8px)',.4,2.4)+c(70,54,2,W)+c(78,112,2,W)+l('M46 26H162V138H46Z',W,6)
  +floor(236)+r(180,118,10,114,N,3)+r(320,160,10,72,N,3)+r(186,186,138,24,W,4)+p('M226 186Q232 156 268 158T322 186V208H226Z',B)+r(192,168,36,20,W,8);
A.frStatues=()=>floor(226)+[[96,'Liberty',W],[264,'Responsibility',Y]].map(([x,s,f],i)=>{const g=p(`M${x-34} 224L${x-26} 168H${x+26}L${x+34} 224Z`,D3)+p(`M${x-16} 168L${x-10} 104H${x+10}L${x+16} 168Z`,f)+c(x,92,11,f)+(i?l(`M${x-9} 112L${x-24} 134L${x+2} 140M${x+9} 112L${x+24} 134L${x-2} 140`,f,7)+r(x-13,122,26,18,D1,2):l(`M${x+8} 110L${x+24} 66`,f,7)+p(`M${x+25} 34q11 14 0 26q-11 -12 0 -26Z`,Y))+t(x,250,s,W,16);return i?fi(g,.7,1.1):g}).join('');

A.frTriad=()=>[['pain','achievement'],['guilt','change'],['death','action']].map(([a,b],i)=>{const y=34+i*70;return box(30,y,96,50,a,D3)+fi(l(`M140 ${y+25}H190`,Y,4)+tip(192,y+25,0,Y)+box(206,y,128,50,b,Y),.5+i*.6)}).join('');
A.frFilm=()=>r(0,74,360,112,D1)+seq(15,i=>r(8+i*24,80,12,9,D3,2)+r(8+i*24,171,12,9,D3,2))+seq(4,i=>{const x=12+i*86,g=r(x,96,78,68,['#5f7c96','#8c7a94','#cf8a72','#f0b673'][i],2)+c(x+[14,30,48,62][i],[150,134,122,116][i],8,'#ffe39a')+r(x,150,78,14,D2,1);return i?fi(g,.3+i*.55):g});
A.frRoads=()=>c(294,130,30,Y)+t(294,136,'meaning',K,13)+[['work',58,'M122 58Q200 60 262 112'],['love',130,'M122 130H254'],['attitude',202,'M122 202Q200 200 262 148']].map(([s,y,d],i)=>{const g=box(22,y-22,98,44,s)+l(d,D3,5,'stroke-dasharray="2 11"');return i?fi(g,.2+i*.6):g}).join('');
A.frBarn=()=>sky('#8fb0c4','#b4c8d0','#dccfae','#ecd9a4')+r(0,196,360,64,'#a58a4c')+seq(3,j=>seq(8,i=>l(`M${14+i*22+j*9} ${218+j*16}v-9m-4 9l-2 -7m10 7l2 -7`,'#6f5a2c',2.5)))+p('M212 210V118L272 78L332 118V210Z','#9c5146')+p('M204 122L272 74L340 122',D1).replace(D1,'none')+l('M204 122L272 76L340 122',D1,7)+r(244,140,56,70,D1)
  +seq(3,j=>seq(3-j,i=>fi(`<ellipse cx="${254+i*18+j*9}" cy="${202-j*15}" rx="9" ry="8" fill="${Y}"/>`,.4+(j*3+i)*.18,.4))).toString();
A.frTorch=()=>{const f=(x,y)=>c(x,y+6,34,Y,'opacity=".18"')+p(`M${x} ${y-26}Q${x+22} ${y} ${x+10} ${y+18}Q${x} ${y+26} ${x-10} ${y+18}Q${x-22} ${y} ${x} ${y-26}Z`,Y)+p(`M${x} ${y-4}Q${x+9} ${y+8} ${x} ${y+18}Q${x-9} ${y+8} ${x} ${y-4}Z`,R),s=x=>p(`M${x-15} 110H${x+15}L${x+6} 226H${x-6}Z`,N)+r(x-18,102,36,12,'#c98a4f',3);return seq(3,i=>s(80+i*100))+f(80,80)+fi(f(180,80),.6)+fi(f(280,80),1.4)};
