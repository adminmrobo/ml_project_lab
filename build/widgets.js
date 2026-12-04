/* ---------- 실험 패널 모음 (외부 라이브러리 없이 SVG로 그림) ---------- */
window.WIDGETS=(function(){
var L=LAB,el=L.el,txt=L.txt;
var SPN=['Bream','Roach','Whitefish','Parkki','Perch','Pike','Smelt'];
var SPK={Bream:'도미',Roach:'로치',Whitefish:'화이트피시',Parkki:'파르키',Perch:'농어',Pike:'강꼬치',Smelt:'빙어'};
var COL7=['#1e55c8','#a35c00','#9b3fb5','#13733a','#c9302c','#0b7a86','#5b6874'];
function D(){return window.DATA||{}}
function H(e,h){e.innerHTML=h;return e}
function ro(items){return '<div class="readout">'+items.map(function(i){return '<div class="'+(i[2]||'')+'"><b>'+i[0]+'</b><span>'+i[1]+'</span></div>'}).join('')+'</div>'}
function mean(a){var s=0;for(var i=0;i<a.length;i++)s+=a[i];return s/a.length}
function sdev(a){var m=mean(a),s=0;for(var i=0;i<a.length;i++)s+=(a[i]-m)*(a[i]-m);return Math.sqrt(s/a.length)}
function scaler(X){var d=X[0].length,mu=[],sd=[];for(var j=0;j<d;j++){var c=X.map(function(r){return r[j]});mu.push(mean(c));var s=sdev(c);sd.push(s||1)}return{mu:mu,sd:sd,t:function(r){return r.map(function(v,j){return (v-mu[j])/sd[j]})}}}
function nearest(X,q,k){var d=X.map(function(r,i){var s=0;for(var j=0;j<r.length;j++)s+=(r[j]-q[j])*(r[j]-q[j]);return[s,i]});d.sort(function(a,b){return a[0]-b[0]||a[1]-b[1]});return d.slice(0,k).map(function(x){return x[1]})}
function axes(s,X0,Y0,W,Hh,xl,yl,xr,yr){el('rect',{x:X0,y:Y0,width:W,height:Hh,fill:'#fff',stroke:'#d5dbe2'},s);
  for(var i=0;i<=4;i++){var xv=xr[0]+(xr[1]-xr[0])*i/4,yv=yr[0]+(yr[1]-yr[0])*i/4;txt(s,X0+W*i/4,Y0+Hh+16,(+xv.toFixed(1))+'',{anchor:'middle',size:11});txt(s,X0-6,Y0+Hh-Hh*i/4+4,(+yv.toFixed(1))+'',{anchor:'end',size:11});el('line',{x1:X0,x2:X0+W,y1:Y0+Hh-Hh*i/4,y2:Y0+Hh-Hh*i/4,stroke:'#eef2f6'},s)}
  txt(s,X0+W/2,Y0+Hh+32,xl,{anchor:'middle',size:12});var t=txt(s,Math.max(14,X0-40),Y0+Hh/2,yl,{anchor:'middle',size:12});t.setAttribute('transform','rotate(-90 '+Math.max(14,X0-40)+' '+(Y0+Hh/2)+')');
  return{x:function(v){return X0+(v-xr[0])/(xr[1]-xr[0])*W},y:function(v){return Y0+Hh-(v-yr[0])/(yr[1]-yr[0])*Hh}}}
function btns(list,cur,cls){return list.map(function(b){return '<button class="bt" data-v="'+b[0]+'" aria-pressed="'+(String(b[0])===String(cur))+'">'+b[1]+'</button>'}).join('')}
function bindBtns(wrap,fn){L.$$('button[data-v]',wrap).forEach(function(b){b.addEventListener('click',function(){L.$$('button[data-v]',wrap).forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});fn(b.getAttribute('data-v'))})})}
var W={};

/* 1F · 텐서 계급 */
W.rank=function(e){var R=[['0계 · 스칼라','축 0개','손실값 하나, 정확도 하나','예: 오늘 모델의 손실 2.31'],['1계 · 벡터','축 1개','물고기 한 마리의 측정값 묶음','예: [길이 25.4, 높이 11.5, 두께 4.0]'],['2계 · 행렬','축 2개','물고기 여러 마리 × 측정값 여러 개','예: 159마리 × 6개 측정값 표'],['3계 텐서','축 3개','문장 여러 개 × 글자 위치 × 숫자','예: 문장 32개 × 128글자 × 768개 숫자'],['4계 텐서','축 4개','사진 여러 장 × 색 × 세로 × 가로','예: 사진 32장 × 3색 × 224 × 224']],cur=0;
  H(e,'<div class="ctrl" role="group" aria-label="계급 고르기">'+btns(R.map(function(r,i){return[i,r[0]]}),0)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var s=L.svg(640,250,L.$('.viz',e)),r=rng0(),n=cur;
    function cell(x,y,sz,a){el('rect',{x:x,y:y,width:sz-2,height:sz-2,rx:3,fill:'rgba(11,122,134,'+(0.15+0.6*r())*(a||1)+')',stroke:'#9fb0c2'},s)}
    if(n===0)cell(290,80,62);
    if(n===1)for(var i=0;i<12;i++)cell(110+i*36,100,36);
    if(n===2)for(var i=0;i<12;i++)for(var j=0;j<5;j++)cell(110+i*36,40+j*36,36);
    if(n>=3){var L2=n===3?4:6;for(var k=L2-1;k>=0;k--)for(var i=0;i<9;i++)for(var j=0;j<4;j++)cell(140+k*16+i*30,40-k*10+j*30+40,30,k===0?1:.6)}
    txt(s,320,238,R[n][1]+' — '+R[n][2],{anchor:'middle',size:13,fill:'#16212b'});
    L.$('.out',e).innerHTML='<p><b>'+R[n][0]+'</b> · '+R[n][3]+'</p>'}
  function rng0(){return L.rng(7+cur)}
  bindBtns(e,function(v){cur=+v;draw()});draw()};

/* 1F·6F · 학습률과 한 걸음 */
W.gd=function(e){var lr=+(e.getAttribute('data-lr')||0.6),land=0,w=2.6,hist=[];
  H(e,'<div class="ctrl"><label>학습률(한 걸음 크기) <input type="range" min="0.05" max="2.3" step="0.05" value="'+lr+'"> <b class="lv"></b></label>'+btns([[0,'매끈한 그릇'],[1,'울퉁불퉁한 땅']],0)+'<button class="bt primary step">한 걸음</button><button class="bt ten">열 걸음</button><button class="bt rs">처음으로</button></div><div class="viz"></div><div class="out"></div>');
  function f(v){return land?0.5*v*v+0.9*Math.sin(3*v):0.5*v*v}function df(v){return land?v+2.7*Math.cos(3*v):v}
  function reset(){w=land?2.9:2.6;hist=[w];draw()}
  function step(){if(Math.abs(w)>50)return;w=w-lr*df(w);hist.push(w);draw()}
  function draw(){var s=L.svg(640,280,L.$('.viz',e)),A=axes(s,50,16,570,220,'가중치 w (모델이 고치는 숫자)','손실 L',[-3.4,3.4],[-1,7]);
    var d='';for(var i=0;i<=200;i++){var v=-3.4+6.8*i/200;d+=(i?'L':'M')+A.x(v).toFixed(1)+' '+A.y(Math.min(7,f(v))).toFixed(1)}el('path',{d:d,fill:'none',stroke:'#16212b','stroke-width':2},s);
    for(var i=1;i<hist.length;i++){var a=hist[i-1],b=hist[i];if(Math.abs(b)>3.4)break;el('line',{x1:A.x(a),y1:A.y(Math.min(7,f(a))),x2:A.x(b),y2:A.y(Math.min(7,f(b))),stroke:'#c9302c','stroke-width':1.4,opacity:.7},s)}
    var gone=Math.abs(w)>3.4;if(!gone)el('circle',{cx:A.x(w),cy:A.y(Math.min(7,f(w))),r:8,fill:'#fff',stroke:'#c9302c','stroke-width':3},s);
    L.$('.lv',e).textContent=lr.toFixed(2);
    var msg=gone?'공이 지형 밖으로 튕겨 나갔습니다(발산). 한 걸음이 너무 커서 바닥을 매번 지나쳤어요.':lr>2&&!land?'학습률이 2를 넘었습니다. 걸음마다 바닥을 지나쳐 점점 멀어집니다.':lr<0.15?'걸음이 아주 작습니다. 내려가긴 하지만 한참 걸립니다.':'적당한 걸음입니다. 손실이 줄어드는 쪽으로 내려갑니다.';
    L.$('.out',e).innerHTML=ro([[hist.length-1+'번','지금까지 걸음'],[gone?'발산':f(w).toFixed(3),'지금 손실',gone?'bad':''],[gone?'—':w.toFixed(3),'지금 w']])+'<p class="note">'+msg+'</p>'}
  L.$('input',e).addEventListener('input',function(){lr=+this.value;reset()});bindBtns(e,function(v){land=+v;reset()});
  L.$('.step',e).addEventListener('click',step);L.$('.ten',e).addEventListener('click',function(){for(var i=0;i<10;i++)step()});L.$('.rs',e).addEventListener('click',reset);reset()};

/* 2F · 이웃에게 묻기 (도미·농어) */
W.knn=function(e){var F=D().FISH.filter(function(r){return r[0]===0||r[0]===4}),X=F.map(function(r){return[r[2],r[1]]}),y=F.map(function(r){return r[0]===0?1:0});
  var k=5,std=true,q=[26.5,330];
  H(e,'<div class="ctrl"><label>새 생선 길이 <input class="ql" type="range" min="15" max="45" step="0.5" value="26.5"> <b class="qlv"></b>cm</label><label>무게 <input class="qw" type="range" min="50" max="1000" step="10" value="330"> <b class="qwv"></b>g</label></div><div class="ctrl"><span class="note">물어볼 이웃 수 K</span><span class="kb">'+btns([[1,'K=1'],[3,'K=3'],[5,'K=5'],[9,'K=9']],5)+'</span><span class="sb">'+btns([['std','눈금 맞춤(표준화)'],['raw','원래 눈금']],'std')+'</span></div><div class="viz"></div><div class="out"></div>');
  function draw(){var S=scaler(X),Z=std?X.map(S.t):X,qq=std?S.t(q):q,idx=nearest(Z,qq,k),v=0;idx.forEach(function(i){v+=y[i]});
    var s=L.svg(640,330,L.$('.viz',e)),A=axes(s,56,14,560,262,'길이 (cm)','무게 (g)',[8,48],[0,1100]);
    X.forEach(function(r,i){var c=y[i]?'#1e55c8':'#c9302c';if(y[i])el('circle',{cx:A.x(r[0]),cy:A.y(r[1]),r:4.5,fill:c,opacity:.75},s);else el('rect',{x:A.x(r[0])-4,y:A.y(r[1])-4,width:8,height:8,fill:c,opacity:.7},s)});
    idx.forEach(function(i){el('line',{x1:A.x(q[0]),y1:A.y(q[1]),x2:A.x(X[i][0]),y2:A.y(X[i][1]),stroke:'#a35c00','stroke-width':1.6},s)});
    el('circle',{cx:A.x(q[0]),cy:A.y(q[1]),r:8,fill:'#fff',stroke:'#13733a','stroke-width':3},s);
    txt(s,600,30,'● 도미  ■ 농어  ◎ 새 생선',{anchor:'end',size:12,fill:'#16212b'});
    var lab=v*2>k?'도미':'농어';L.$('.qlv',e).textContent=q[0];L.$('.qwv',e).textContent=q[1];
    L.$('.out',e).innerHTML=ro([[lab,'판정'],['도미 '+v+' : 농어 '+(k-v),'이웃 '+k+'마리의 표'],[(std?'표준화':'원래 눈금'),'거리를 잰 눈금']])+'<p class="note">'+(std?'두 측정값을 같은 눈금(평균 0, 표준편차 1)으로 바꾼 뒤 거리를 잽니다.':'무게(수백 g)가 길이(수십 cm)보다 숫자가 커서 거리 대부분을 무게가 차지합니다.')+' 주황 선이 표를 던진 이웃입니다.</p>'}
  L.$('.ql',e).addEventListener('input',function(){q[0]=+this.value;draw()});L.$('.qw',e).addEventListener('input',function(){q[1]=+this.value;draw()});
  bindBtns(L.$('.kb',e),function(v){k=+v;draw()});bindBtns(L.$('.sb',e),function(v){std=v==='std';draw()});draw()};

/* 부품 이탈도 공통 */
var T=[5.00,20.00,12.00,45.0],TOL=[0.15,0.60,0.40,1.50];
function devOf(r){var s=0;for(var j=0;j<4;j++)s+=Math.pow((r[j]-T[j])/TOL[j],2);return Math.sqrt(s)}
function partsXY(){var P=D().PARTS;return{P:P,dev:P.map(devOf),y:P.map(function(r){return r[4]})}}

/* 3F · 문턱값과 성적표 */
W.thr=function(e){var Q=partsXY(),t=+(e.getAttribute('data-t')||2.5),cost=e.hasAttribute('data-cost');
  H(e,'<div class="ctrl"><label>불량 판정 문턱(이탈도) <input type="range" min="0.3" max="4" step="0.02" value="'+t+'"> <b class="tv"></b></label><button class="bt all">전부 정상이라고 찍기</button></div><div class="viz"></div><div class="out"></div>');
  var lazy=false;
  function draw(){var s=L.svg(640,200,L.$('.viz',e)),A={x:function(v){return 60+v/7*560}};
    el('rect',{x:60,y:20,width:560,height:140,fill:'#fff',stroke:'#d5dbe2'},s);
    [0,1,2,3,4,5,6,7].forEach(function(v){txt(s,A.x(v),178,v+'',{anchor:'middle',size:11})});txt(s,340,196,'규격 이탈도 (허용 편차의 몇 배 벗어났나)',{anchor:'middle',size:12});
    txt(s,54,60,'정상',{anchor:'end',size:12,fill:'#13733a'});txt(s,54,124,'불량',{anchor:'end',size:12,fill:'#c9302c'});
    var r=L.rng(3);Q.dev.forEach(function(d,i){var yy=Q.y[i]?118:54;el('circle',{cx:A.x(Math.min(d,7)),cy:yy+(r()-.5)*26,r:4,fill:Q.y[i]?'#c9302c':'#13733a',opacity:.75},s)});
    if(!lazy){el('line',{x1:A.x(t),x2:A.x(t),y1:20,y2:160,stroke:'#a35c00','stroke-width':2.5,'stroke-dasharray':'6 4'},s);txt(s,A.x(t)+5,34,'문턱 '+t.toFixed(2),{size:12,fill:'#a35c00',weight:700})}
    var tp=0,fp=0,fn=0,tn=0;Q.dev.forEach(function(d,i){var p=lazy?0:(d>t?1:0);if(p&&Q.y[i])tp++;else if(p)fp++;else if(Q.y[i])fn++;else tn++});
    var n=tp+fp+fn+tn,acc=(tp+tn)/n,pr=tp+fp?tp/(tp+fp):0,rc=tp/(tp+fn),f1=pr+rc?2*pr*rc/(pr+rc):0;
    L.$('.tv',e).textContent=t.toFixed(2);
    var cm='<div class="tbl"><table><tr><th></th><th>불량이라고 판정</th><th>정상이라고 판정</th></tr><tr><th>실제 불량 '+(tp+fn)+'개</th><td><b>'+tp+'</b> 잡음(진양성)</td><td><b style="color:#c9302c">'+fn+'</b> 놓침(위음성)</td></tr><tr><th>실제 정상 '+(fp+tn)+'개</th><td><b style="color:#a35c00">'+fp+'</b> 헛경보(위양성)</td><td><b>'+tn+'</b> 통과(진음성)</td></tr></table></div>';
    var c=fn*10+fp;
    L.$('.out',e).innerHTML=ro([[(acc*100).toFixed(1)+'%','정확도'],[(pr*100).toFixed(1)+'%','정밀도 (불량이라 한 것 중 진짜)'],[(rc*100).toFixed(1)+'%','재현율 (진짜 불량 중 잡은 것)',rc<0.5?'bad':''],[f1.toFixed(3),'F1']].concat(cost?[[c+'점','손실 점수 (놓침 10점·헛경보 1점)',c===0?'good':'bad']]:[]))+cm+(lazy?'<p class="note">모델이 하는 일 없이 전부 정상이라고만 해도 정확도가 '+(acc*100).toFixed(1)+'%입니다. 불량은 한 개도 못 잡았습니다.</p>':'');
    lazy=false}
  L.$('input',e).addEventListener('input',function(){t=+this.value;draw()});L.$('.all',e).addEventListener('click',function(){lazy=true;draw()});draw();
  e._get=function(){return t}};

/* 4F · 축을 바꾸면 · 5겹 교차검증 */
W.cv=function(e){var Q=partsXY(),fs='f2',k=5;
  var FS={f2:['두께·지름 2개',function(r,d){return[r[0],r[1]]}],f3:['두께·지름 + 이탈도',function(r,d){return[r[0],r[1],d]}],f4:['원자료 4개',function(r,d){return[r[0],r[1],r[2],r[3]]}],f1:['이탈도 하나',function(r,d){return[d]}]};
  H(e,'<div class="ctrl">'+btns(Object.keys(FS).map(function(x){return[x,FS[x][0]]}),fs)+'</div><div class="ctrl"><label>KNN의 K <input type="range" min="1" max="15" step="2" value="5"> <b class="kv"></b></label></div><div class="viz"></div><div class="out"></div>');
  function run(){var F=Q.P.map(function(r,i){return FS[fs][1](r,Q.dev[i])}),acc=[];
    for(var f=0;f<5;f++){var tr=[],te=[];F.forEach(function(r,i){(i%5===f?te:tr).push(i)});var S=scaler(tr.map(function(i){return F[i]})),Z=tr.map(function(i){return S.t(F[i])}),yt=tr.map(function(i){return Q.y[i]}),c=0;
      te.forEach(function(i){var nb=nearest(Z,S.t(F[i]),k),v=0;nb.forEach(function(j){v+=yt[j]});if((v*2>k?1:0)===Q.y[i])c++});acc.push(c/te.length)}
    return acc}
  function draw(){var a=run(),m=mean(a),sd=sdev(a),s=L.svg(640,220,L.$('.viz',e));
    el('rect',{x:60,y:14,width:560,height:160,fill:'#fff',stroke:'#d5dbe2'},s);
    a.forEach(function(v,i){var x=80+i*108,h=160*v;el('rect',{x:x,y:174-h,width:70,height:h,fill:v>=.99?'#13733a':v>=.85?'#1e55c8':'#a35c00',opacity:.85},s);txt(s,x+35,168-h,(v*100).toFixed(0)+'%',{anchor:'middle',size:12,fill:'#16212b',weight:700});txt(s,x+35,192,(i+1)+'번째 시험지',{anchor:'middle',size:11.5})});
    el('line',{x1:60,x2:620,y1:174-160*m,y2:174-160*m,stroke:'#c42a6e','stroke-dasharray':'5 4','stroke-width':2},s);txt(s,616,170-160*m,'평균',{anchor:'end',size:11,fill:'#c42a6e'});
    txt(s,340,212,'부품 90개를 5묶음으로 나눠, 한 묶음씩 시험지로 돌려 씀',{anchor:'middle',size:12});
    L.$('.kv',e).textContent=k;
    L.$('.out',e).innerHTML=ro([[(m*100).toFixed(1)+'%','5겹 교차검증 평균 정확도',m>=.99?'good':m<.85?'bad':''],['± '+(sd*100).toFixed(1)+'%p','묶음마다 흔들린 정도(표준편차)'],[FS[fs][0],'모델이 본 측정값']])}
  bindBtns(e.querySelector('.ctrl'),function(v){fs=v;draw()});L.$('input',e).addEventListener('input',function(){k=+this.value;draw()});draw()};

/* 5F · 시그모이드와 나무의 첫 질문 */
W.sig=function(e){var Q=partsXY(),a=3,c=1.5;
  H(e,'<div class="ctrl"><label>기울기 a <input class="ia" type="range" min="0.5" max="10" step="0.5" value="3"> <b class="av"></b></label><label>가운데 c <input class="ic" type="range" min="0.5" max="3.5" step="0.05" value="1.5"> <b class="cv"></b></label></div><div class="viz"></div><div class="out"></div>');
  function draw(){var s=L.svg(640,280,L.$('.viz',e)),A=axes(s,56,14,560,220,'규격 이탈도','불량일 확률',[0,7],[0,1]),d='';
    for(var i=0;i<=200;i++){var v=7*i/200,p=1/(1+Math.exp(-a*(v-c)));d+=(i?'L':'M')+A.x(v).toFixed(1)+' '+A.y(p).toFixed(1)}
    el('line',{x1:A.x(0),x2:A.x(7),y1:A.y(.5),y2:A.y(.5),stroke:'#a35c00','stroke-dasharray':'5 4'},s);txt(s,A.x(7)-4,A.y(.5)-5,'0.5',{anchor:'end',size:11,fill:'#a35c00'});
    el('path',{d:d,fill:'none',stroke:'#9b3fb5','stroke-width':3},s);
    var ok=0,ll=0;Q.dev.forEach(function(v,i){var p=1/(1+Math.exp(-a*(v-c)));el('circle',{cx:A.x(Math.min(v,7)),cy:A.y(Q.y[i]),r:4,fill:Q.y[i]?'#c9302c':'#13733a',opacity:.6},s);if((p>.5?1:0)===Q.y[i])ok++;var pp=Math.min(1-1e-9,Math.max(1e-9,Q.y[i]?p:1-p));ll-=Math.log(pp)});
    L.$('.av',e).textContent=a;L.$('.cv',e).textContent=c.toFixed(2);
    L.$('.out',e).innerHTML=ro([[(ok/Q.dev.length*100).toFixed(1)+'%','확률 0.5로 자른 정확도'],[(ll/Q.dev.length).toFixed(3),'평균 로그 손실 (작을수록 좋음)'],[(1/(1+Math.exp(-a*(2-c)))).toFixed(3),'이탈도 2.0인 부품의 불량 확률']])+'<p class="note">위쪽 줄 빨간 점이 실제 불량, 아래쪽 초록 점이 실제 정상입니다. 곡선이 빨간 점 근처에서 1, 초록 점 근처에서 0에 가까울수록 손실이 줄어듭니다.</p>'}
  L.$('.ia',e).addEventListener('input',function(){a=+this.value;draw()});L.$('.ic',e).addEventListener('input',function(){c=+this.value;draw()});draw()};
W.gini=function(e){var Q=partsXY(),t=2.5;
  H(e,'<div class="ctrl"><label>질문: "이탈도가 몇 이하인가?" <input type="range" min="0.2" max="5" step="0.02" value="2.5"> <b class="tv"></b></label></div><div class="viz"></div><div class="out"></div>');
  function g(a){if(!a.length)return 0;var p=mean(a);return 1-p*p-(1-p)*(1-p)}
  function draw(){var Lf=[],R=[];Q.dev.forEach(function(d,i){(d<=t?Lf:R).push(Q.y[i])});var n=Q.dev.length,wg=Lf.length/n*g(Lf)+R.length/n*g(R),root=g(Q.y);
    var s=L.svg(640,200,L.$('.viz',e));
    function box(x,y,w,title,arr,col){el('rect',{x:x,y:y,width:w,height:62,rx:10,fill:'#fff',stroke:col,'stroke-width':2},s);txt(s,x+w/2,y+22,title,{anchor:'middle',size:13,fill:'#16212b',weight:700});var nb=arr.filter(function(v){return v}).length;txt(s,x+w/2,y+44,'정상 '+(arr.length-nb)+' · 불량 '+nb+' · 지니 '+g(arr).toFixed(3),{anchor:'middle',size:12})}
    box(200,8,240,'부품 90개',Q.y,'#5b6874');el('line',{x1:320,y1:70,x2:150,y2:120,stroke:'#9fb0c2'},s);el('line',{x1:320,y1:70,x2:490,y2:120,stroke:'#9fb0c2'},s);
    txt(s,320,96,'이탈도 ≤ '+t.toFixed(2)+' ?',{anchor:'middle',size:12.5,fill:'#a35c00',weight:700});
    box(30,120,240,'예 → 정상 쪽',Lf,'#13733a');box(370,120,240,'아니오 → 불량 쪽',R,'#c9302c');
    L.$('.tv',e).textContent=t.toFixed(2);
    L.$('.out',e).innerHTML=ro([[root.toFixed(3),'나누기 전 지니(섞인 정도)'],[wg.toFixed(3),'나눈 뒤 가중 지니',wg<0.03?'good':''],[(root-wg).toFixed(3),'줄어든 양(이 질문의 쓸모)']])}
  L.$('input',e).addEventListener('input',function(){t=+this.value;draw()});draw()};

/* 6F · 다수결 앙상블 */
W.ens=function(e){var n=3,p=0.7,same=false;
  H(e,'<div class="ctrl"><span class="nb">'+btns([[1,'모델 1개'],[3,'3개'],[5,'5개'],[7,'7개'],[9,'9개']],3)+'</span></div><div class="ctrl"><label>모델 하나의 정확도 <input type="range" min="0.5" max="0.95" step="0.01" value="0.7"> <b class="pv"></b></label><span class="sb">'+btns([['ind','서로 다른 실수'],['same','같은 실수(복사본)']],'ind')+'</span></div><div class="viz"></div><div class="out"></div>');
  function C(n,k){var r=1;for(var i=1;i<=k;i++)r=r*(n-k+i)/i;return r}
  function maj(n,p){var s=0;for(var i=Math.floor(n/2)+1;i<=n;i++)s+=C(n,i)*Math.pow(p,i)*Math.pow(1-p,n-i);return s}
  function draw(){var acc=same?p:maj(n,p),s=L.svg(640,170,L.$('.viz',e)),r=L.rng(11),win=0;
    for(var t=0;t<40;t++){var x=24+(t%20)*30,y=24+Math.floor(t/20)*70,v=0,base=r();for(var m=0;m<n;m++){var ok=same?base<p:r()<p;if(ok)v++;el('rect',{x:x,y:y+m*5,width:22,height:4,fill:ok?'#13733a':'#c9302c'},s)}var good=v*2>n;if(good)win++;el('circle',{cx:x+11,cy:y+n*5+10,r:6,fill:good?'#13733a':'#c9302c'},s)}
    L.$('.pv',e).textContent=(p*100).toFixed(0)+'%';
    L.$('.out',e).innerHTML=ro([[(acc*100).toFixed(1)+'%','다수결 정확도(계산값)',acc>p+0.001?'good':''],[win+' / 40','아래 그림 40문제 중 맞힌 수'],[(p*100).toFixed(0)+'%','모델 하나의 정확도']])+'<p class="note">막대 하나가 모델 하나의 답(초록=맞음), 동그라미가 다수결 결과입니다. '+(same?'복사본끼리는 같이 틀리므로 투표해도 나아지지 않습니다.':'모델끼리 실수가 겹치지 않을 때만 투표가 도움이 됩니다.')+'</p>'}
  bindBtns(L.$('.nb',e),function(v){n=+v;draw()});bindBtns(L.$('.sb',e),function(v){same=v==='same';draw()});L.$('input',e).addEventListener('input',function(){p=+this.value;draw()});draw()};

/* 7F · 불균형 성적표 (보험 청구 63,326건) */
W.imb=function(e){var P=927,N=62399,rc=0,fa=0;
  H(e,'<div class="ctrl"><button class="bt pre0">전부 미청구로 찍기</button><button class="bt pre1">예시 모델 A (재현율 70%, 헛경보 25%)</button></div><div class="ctrl"><label>청구 고객 중 잡아낸 비율 <input class="ir" type="range" min="0" max="100" step="1" value="0"> <b class="rv"></b></label><label>미청구 고객 중 잘못 의심한 비율 <input class="if" type="range" min="0" max="40" step="0.5" value="0"> <b class="fv"></b></label></div><div class="out"></div><p class="note">숫자는 여러분이 손잡이로 정한 가상 모델의 결과입니다. 실제 모델 점수는 과제 노트북에서 직접 확인합니다.</p>');
  function draw(){var tp=Math.round(P*rc/100),fn=P-tp,fp=Math.round(N*fa/100),tn=N-fp,acc=(tp+tn)/(P+N),pr=tp+fp?tp/(tp+fp):0,f1=pr+rc?2*pr*(rc/100)/(pr+rc/100):0;
    L.$('.rv',e).textContent=rc+'%';L.$('.fv',e).textContent=fa+'%';
    L.$('.out',e).innerHTML=ro([[(acc*100).toFixed(2)+'%','전체 정확도'],[(rc).toFixed(0)+'%','청구자만 놓고 본 정확도(재현율)',rc<50?'bad':'good'],[(100-fa).toFixed(1)+'%','미청구자만 놓고 본 정확도(특이도)'],[(pr*100).toFixed(1)+'%','청구라고 한 것 중 진짜(정밀도)'],[f1.toFixed(3),'F1']])+'<div class="tbl"><table><tr><th></th><th>청구라고 예측</th><th>미청구라고 예측</th></tr><tr><th>실제 청구 927명</th><td>'+L.fmt(tp)+'</td><td>'+L.fmt(fn)+'</td></tr><tr><th>실제 미청구 62,399명</th><td>'+L.fmt(fp)+'</td><td>'+L.fmt(tn)+'</td></tr></table></div>'}
  L.$('.ir',e).addEventListener('input',function(){rc=+this.value;draw()});L.$('.if',e).addEventListener('input',function(){fa=+this.value;draw()});
  L.$('.pre0',e).addEventListener('click',function(){rc=0;fa=0;L.$('.ir',e).value=0;L.$('.if',e).value=0;draw()});L.$('.pre1',e).addEventListener('click',function(){rc=70;fa=25;L.$('.ir',e).value=70;L.$('.if',e).value=25;draw()});draw()};

/* 8F · 배포 방식 고르기 */
W.deploy=function(e){var Qs=[['인터넷이 끊겨도 판정이 돌아가야 하나요?','yes','no'],['판정마다 "왜 불량인지" 근거를 화면에 보여 줘야 하나요?','yes','no'],['가장 좋은 모델이 SVM·부스팅처럼 규칙으로 옮기기 어려운 모델인가요?','yes','no']],ans=[null,null,null];
  H(e,Qs.map(function(q,i){return '<div class="ctrl" data-q="'+i+'"><span style="min-width:min(100%,380px)">'+(i+1)+'. '+q[0]+'</span>'+btns([['yes','예'],['no','아니오']],'x')+'</div>'}).join('')+'<div class="out"></div>');
  L.$$('[data-q]',e).forEach(function(r){bindBtns(r,function(v){ans[+r.getAttribute('data-q')]=v;draw()})});
  function draw(){if(ans.indexOf(null)>=0){L.$('.out',e).innerHTML='<p class="note">세 질문에 모두 답하면 연구소 배포 회의의 결론이 나옵니다.</p>';return}
    var off=ans[0]==='yes',why=ans[1]==='yes',hard=ans[2]==='yes',r;
    if(!off&&!hard&&!why)r=['B안 · 서버 API','모델을 서버에 올리고 앱은 결과만 받아 옵니다. 가장 표준적이지만 서버 비용과 인터넷이 필요합니다.'];
    else if(!hard)r=['A안 · 규칙을 앱에 심기','로지스틱·얕은 나무처럼 규칙으로 옮길 수 있는 모델이면, 기준서와 앱의 판정이 똑같아지고 파일 하나로 배포됩니다.'];
    else if(why)r=['대리모델 + A안','어려운 모델을 직접 옮기지 않고, 그 모델의 답을 흉내 내는 의사결정나무(대리모델)를 만들어 규칙으로 옮깁니다. 원래 모델과 얼마나 같은 답을 내는지(충실도)를 꼭 잽니다.'];
    else r=['C안 · 브라우저 안에서 실행','모델을 자바스크립트로 번역하거나 브라우저에서 파이썬을 돌립니다. 서버 없이 정확도를 지키지만, 파일이 무겁고 근거 설명은 따로 붙여야 합니다.'];
    L.$('.out',e).innerHTML='<div class="solve"><b class="t">배포 회의 결론 · '+r[0]+'</b><p>'+r[1]+'</p></div>'}
  draw()};

/* 9F·12F · 값이 0과 1뿐인 변수의 이상치 */
W.iqr=function(e){var n=1353,ones=155,m='iqr';
  H(e,'<div class="ctrl">'+btns([['iqr','상자그림(IQR) 규칙'],['z','Z점수 3 규칙'],['mean','의미로 판단']],'iqr')+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var p=ones/n,sd=Math.sqrt(p*(1-p)),z=(1-p)/sd,flag=m==='iqr'?ones:0,s=L.svg(640,150,L.$('.viz',e));
    var w=560/n;el('rect',{x:40,y:30,width:(n-ones)*w,height:40,fill:'#9fb0c2'},s);el('rect',{x:40+(n-ones)*w,y:30,width:ones*w,height:40,fill:flag?'#c9302c':'#13733a'},s);
    txt(s,40,22,'IP 주소로 접속하는가? 아니오(0) '+(n-ones)+'곳',{size:12});txt(s,600,22,'예(1) '+ones+'곳',{anchor:'end',size:12,fill:flag?'#c9302c':'#13733a',weight:700});
    txt(s,320,100,m==='iqr'?'1사분위 = 3사분위 = 0 → 상자 폭(IQR) 0 → 0이 아닌 값은 전부 이상치':m==='z'?'값 1의 Z점수 = (1 − '+p.toFixed(3)+') ÷ '+sd.toFixed(3)+' = '+z.toFixed(2)+' → 3보다 작아 정상':'IP 주소 접속은 입력 오류가 아니라 피싱의 신호(의미 있는 범주)',{anchor:'middle',size:12.5,fill:'#16212b'});
    L.$('.out',e).innerHTML=ro([[flag+'곳','이상치로 걸린 사이트',flag?'bad':'good'],[(p*100).toFixed(1)+'%','값이 1인 비율'],[z.toFixed(2),'값 1의 Z점수']])+'<p class="note">같은 데이터인데 규칙마다 답이 다릅니다. 값이 몇 종류뿐인 변수는 숫자 규칙보다 "그 값이 무슨 뜻인가"를 먼저 봅니다.</p>'}
  bindBtns(e,function(v){m=v;draw()});draw()};
W.leak=function(e){var R=[['GradientBoosting',0.9313,0.9188],['RandomForest',0.9431,0.8967],['AdaBoost',0.7370,null]],mode='bad';
  H(e,'<div class="ctrl">'+btns([['bad','SMOTE 먼저 → 나누기 (원본 노트북)'],['good','나누기 먼저 → 학습용에만 SMOTE']],'bad')+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var s=L.svg(640,170,L.$('.viz',e));R.forEach(function(r,i){var v=mode==='bad'?r[1]:r[2];txt(s,150,40+i*46,r[0],{anchor:'end',size:13,fill:'#16212b'});if(v==null){txt(s,160,40+i*46,'강의안 표에 올바른 방식 값 없음',{size:12});return}var w=440*v;el('rect',{x:160,y:24+i*46,width:w,height:24,fill:mode==='bad'?'#a35c00':'#13733a',opacity:.85},s);txt(s,166+w,41+i*46,v.toFixed(4),{size:12,fill:'#16212b',weight:700})});
    var top=mode==='bad'?'RandomForest':'GradientBoosting';L.$('.out',e).innerHTML='<p>'+(mode==='bad'?'평가용 데이터에 합성 표본이 섞여 점수가 부풀었습니다. 1위는 ':'평가용 271행은 손대지 않은 실제 데이터입니다. 1위는 ')+'<b>'+top+'</b>입니다.</p>'}
  bindBtns(e,function(v){mode=v;draw()});draw()};

/* 10F · K-평균 (이름표를 덮고 무리 짓기) */
function kmFit(Z,k,maxIt){var C=[Z[0]];while(C.length<k){var best=-1,bi=0;Z.forEach(function(z,i){var d=Infinity;C.forEach(function(c){var s=(z[0]-c[0])*(z[0]-c[0])+(z[1]-c[1])*(z[1]-c[1]);if(s<d)d=s});if(d>best){best=d;bi=i}});C.push(Z[bi])}
  C=C.map(function(c){return c.slice()});var a=[],it=0;
  for(;it<(maxIt||50);it++){a=Z.map(function(z){var b=0,bd=Infinity;C.forEach(function(c,j){var s=(z[0]-c[0])*(z[0]-c[0])+(z[1]-c[1])*(z[1]-c[1]);if(s<bd){bd=s;b=j}});return b});
    var moved=false;C=C.map(function(c,j){var m=Z.filter(function(z,i){return a[i]===j});if(!m.length)return c;var nc=[mean(m.map(function(z){return z[0]})),mean(m.map(function(z){return z[1]}))];if(Math.abs(nc[0]-c[0])>1e-9||Math.abs(nc[1]-c[1])>1e-9)moved=true;return nc});if(!moved)break}
  var sse=0;Z.forEach(function(z,i){var c=C[a[i]];sse+=(z[0]-c[0])*(z[0]-c[0])+(z[1]-c[1])*(z[1]-c[1])});return{a:a,C:C,sse:sse,it:it+1}}
function silh(Z,a){var n=Z.length,S=0;for(var i=0;i<n;i++){var sum={},cnt={};for(var j=0;j<n;j++){if(i===j)continue;var d=Math.sqrt(Math.pow(Z[i][0]-Z[j][0],2)+Math.pow(Z[i][1]-Z[j][1],2));sum[a[j]]=(sum[a[j]]||0)+d;cnt[a[j]]=(cnt[a[j]]||0)+1}
  if(!cnt[a[i]]){continue}var ai=sum[a[i]]/cnt[a[i]],bi=Infinity;for(var c in cnt){if(+c===a[i])continue;bi=Math.min(bi,sum[c]/cnt[c])}S+=(bi-ai)/Math.max(ai,bi)}return S/n}
function fishZ(){var F=D().FISH,X=F.map(function(r){return[r[2],r[3]]}),S=scaler(X);return{F:F,X:X,Z:X.map(S.t)}}
W.kmeans=function(e){var Q=fishZ(),k=3,show=false,curve=[];for(var kk=2;kk<=7;kk++){var r=kmFit(Q.Z,kk);curve.push([kk,r.sse,silh(Q.Z,r.a)])}
  H(e,'<div class="ctrl"><label>무리 수 k <input type="range" min="2" max="7" step="1" value="3"> <b class="kv"></b></label>'+btns([['off','이름표 덮기'],['on','이름표 보기']],'off')+'</div><div class="viz"></div><div class="viz2" style="margin-top:8px"></div><div class="out"></div>');
  function draw(){var r=kmFit(Q.Z,k),s=L.svg(640,320,L.$('.viz',e)),A=axes(s,56,14,560,250,'길이 (표준화)','높이 (표준화)',[-2.2,3.2],[-2,2.6]);
    Q.Z.forEach(function(z,i){var col=show?COL7[Q.F[i][0]]:['#1e55c8','#c9302c','#13733a','#a35c00','#9b3fb5','#0b7a86','#5b6874'][r.a[i]];el('circle',{cx:A.x(z[0]),cy:A.y(z[1]),r:4.2,fill:col,opacity:.8},s)});
    if(!show)r.C.forEach(function(c){el('path',{d:'M'+(A.x(c[0])-8)+' '+A.y(c[1])+'h16M'+A.x(c[0])+' '+(A.y(c[1])-8)+'v16',stroke:'#16212b','stroke-width':3},s)});
    if(show)SPN.forEach(function(n,i){txt(s,610,32+i*16,SPK[n],{anchor:'end',size:11.5,fill:COL7[i],weight:700})});
    var s2=L.svg(640,120,L.$('.viz2',e));el('rect',{x:56,y:8,width:560,height:84,fill:'#fff',stroke:'#d5dbe2'},s2);var mx=curve[0][1];
    var d='';curve.forEach(function(c,i){var x=86+i*96,y=88-76*c[1]/mx;d+=(i?'L':'M')+x+' '+y;el('circle',{cx:x,cy:y,r:c[0]===k?6:4,fill:c[0]===k?'#c42a6e':'#1e55c8'},s2);txt(s2,x,108,'k='+c[0]+' · 실루엣 '+c[2].toFixed(3),{anchor:'middle',size:10.5})});el('path',{d:d,fill:'none',stroke:'#1e55c8'},s2);txt(s2,62,20,'무리 안 흩어짐(SSE) — 꺾이는 곳이 엘보',{size:11});
    L.$('.kv',e).textContent=k;var sz={};r.a.forEach(function(v){sz[v]=(sz[v]||0)+1});
    L.$('.out',e).innerHTML=ro([[r.sse.toFixed(1),'무리 안 흩어짐(SSE)'],[curve[k-2][2].toFixed(3),'실루엣 점수(1에 가까울수록 잘 갈림)'],[Object.keys(sz).map(function(j){return sz[j]}).join(' · '),'무리별 마리 수']])}
  L.$('input',e).addEventListener('input',function(){k=+this.value;draw()});bindBtns(e,function(v){show=v==='on';draw()});draw()};

/* 11F · 꽃밭의 꿀 찾기 (탐험과 활용) */
W.bandit=function(e){var M=[0.3,0.5,0.4,0.75],NAME=['민들레','튤립','데이지','라벤더'],eps=0.1,opt=false;
  H(e,'<div class="ctrl"><label>모험 확률 ε <input type="range" min="0" max="0.5" step="0.05" value="0.1"> <b class="ev"></b></label>'+btns([['zero','기대 0에서 시작'],['opt','기대를 높게 시작(낙관)']],'zero')+'</div><div class="viz"></div><div class="out"></div><p class="note">꽃마다 꿀이 나올 확률은 초파리가 모릅니다(실험용 설정: 0.30 · 0.50 · 0.40 · 0.75). 300번 날아가며 같은 씨앗의 난수로 실험합니다.</p>');
  function run(){var r=L.rng(42),Qv=[0,0,0,0].map(function(){return opt?1:0}),Nn=[0,0,0,0],tot=0;
    for(var t=0;t<300;t++){var a;if(r()<eps)a=Math.floor(r()*4);else{a=0;for(var i=1;i<4;i++)if(Qv[i]>Qv[a])a=i}var rew=r()<M[a]?1:0;tot+=rew;Nn[a]++;Qv[a]+=(rew-Qv[a])/Nn[a]}return{Q:Qv,N:Nn,tot:tot}}
  function draw(){var R=run(),s=L.svg(640,210,L.$('.viz',e));
    NAME.forEach(function(n,i){var x=40+i*150;txt(s,x+55,198,n,{anchor:'middle',size:13,fill:'#16212b',weight:700});var h=150*R.N[i]/300;el('rect',{x:x+10,y:180-h,width:40,height:h,fill:'#1e55c8',opacity:.8},s);txt(s,x+30,174-h,R.N[i]+'번',{anchor:'middle',size:11});
      var h2=150*Math.min(1,R.Q[i]);el('rect',{x:x+60,y:180-h2,width:40,height:h2,fill:'#a35c00',opacity:.8},s);txt(s,x+80,174-h2,R.Q[i].toFixed(2),{anchor:'middle',size:11})});
    txt(s,630,16,'파랑 = 간 횟수 · 주황 = 초파리가 짐작한 꿀 확률',{anchor:'end',size:11.5});
    L.$('.ev',e).textContent=eps.toFixed(2);var best=R.N.indexOf(Math.max.apply(null,R.N));
    L.$('.out',e).innerHTML=ro([[R.tot+'방울','300번 비행으로 얻은 꿀'],[NAME[best],'가장 자주 간 꽃',best===3?'good':'bad'],[(R.N[3]/3).toFixed(0)+'%','가장 좋은 꽃(라벤더)에 간 비율']])}
  L.$('input',e).addEventListener('input',function(){eps=+this.value;draw()});bindBtns(e,function(v){opt=v==='opt';draw()});draw()};

/* 13F · 퍼셉트론 */
W.perc=function(e){var pair='easy',E=1;var P={easy:[0,6,'도미','빙어'],hard:[4,1,'농어','로치']};
  H(e,'<div class="ctrl">'+btns([['easy','쉬운 짝: 도미 vs 빙어'],['hard','어려운 짝: 농어 vs 로치']],'easy')+'<label>연습 바퀴(에포크) <input type="range" min="1" max="20" step="1" value="1"> <b class="ev"></b></label></div><div class="viz"></div><div class="out"></div>');
  function draw(){var p=P[pair],F=D().FISH.filter(function(r){return r[0]===p[0]||r[0]===p[1]}),X=F.map(function(r){return[r[2],r[1]]}),y=F.map(function(r){return r[0]===p[0]?1:-1}),S=scaler(X),Z=X.map(S.t),w=[0,0],b=0,upd=0;
    for(var ep=0;ep<E;ep++)Z.forEach(function(z,i){if(y[i]*(w[0]*z[0]+w[1]*z[1]+b)<=0){w[0]+=0.1*y[i]*z[0];w[1]+=0.1*y[i]*z[1];b+=0.1*y[i];upd++}});
    var ok=0;Z.forEach(function(z,i){if(((w[0]*z[0]+w[1]*z[1]+b)>0?1:-1)===y[i])ok++});var base=Math.max(y.filter(function(v){return v>0}).length,y.filter(function(v){return v<0}).length)/y.length;
    var s=L.svg(640,300,L.$('.viz',e)),A=axes(s,56,14,560,232,'길이 (표준화)','무게 (표준화)',[-2.5,2.5],[-2,3]);
    Z.forEach(function(z,i){if(y[i]>0)el('circle',{cx:A.x(z[0]),cy:A.y(z[1]),r:4.5,fill:'#1e55c8',opacity:.8},s);else el('rect',{x:A.x(z[0])-4,y:A.y(z[1])-4,width:8,height:8,fill:'#c9302c',opacity:.75},s)});
    if(Math.abs(w[1])>1e-9){var x1=-2.5,x2=2.5;el('line',{x1:A.x(x1),y1:A.y((-b-w[0]*x1)/w[1]),x2:A.x(x2),y2:A.y((-b-w[0]*x2)/w[1]),stroke:'#13733a','stroke-width':3},s)}
    txt(s,610,30,'● '+p[2]+'  ■ '+p[3]+'  ─ 퍼셉트론의 직선',{anchor:'end',size:12,fill:'#16212b'});
    L.$('.ev',e).textContent=E;L.$('.out',e).innerHTML=ro([[(ok/y.length*100).toFixed(1)+'%','정확도',ok/y.length>base+0.01?'good':'bad'],[(base*100).toFixed(1)+'%','많은 쪽으로 전부 찍기'],[upd+'번','틀려서 고친 횟수']])}
  bindBtns(e,function(v){pair=v;draw()});L.$('input',e).addEventListener('input',function(){E=+this.value;draw()});draw()};

W._util={kmFit:kmFit,silh:silh,fishZ:fishZ,partsXY:partsXY,scaler:scaler,nearest:nearest,axes:axes,ro:ro,btns:btns,bindBtns:bindBtns,mean:mean};
return W;})();
