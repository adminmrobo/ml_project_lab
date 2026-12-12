/* ---------- 실험실 대시보드 2차 (층마다 추가) ---------- */
(function(W){
var L=LAB,el=L.el,txt=L.txt,U=W._util,ro=U.ro,btns=U.btns,bindBtns=U.bindBtns,axes=U.axes,mean=U.mean;
function D(){return window.DATA||{}}
function H(e,h){e.innerHTML=h;return e}
function sl(id,lab,min,max,step,val){return '<label>'+lab+' <input type="range" data-k="'+id+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+val+'"><b data-o="'+id+'">'+val+'</b></label>'}
function bindSl(e,st,fn){L.$$('input[data-k]',e).forEach(function(i){i.addEventListener('input',function(){var k=i.getAttribute('data-k');st[k]=+i.value;var o=L.$('[data-o="'+k+'"]',e);if(o)o.textContent=i.value;fn()})})}
function path(pts){return pts.map(function(p,i){return (i?'L':'M')+p[0].toFixed(1)+' '+p[1].toFixed(1)}).join(' ')}
function solve(A,b){var n=b.length,M=A.map(function(r,i){return r.concat([b[i]])});for(var c=0;c<n;c++){var p=c;for(var r=c+1;r<n;r++)if(Math.abs(M[r][c])>Math.abs(M[p][c]))p=r;var t=M[c];M[c]=M[p];M[p]=t;var v=M[c][c]||1e-12;for(var r=c+1;r<n;r++){var f=M[r][c]/v;for(var k=c;k<=n;k++)M[r][k]-=f*M[c][k]}}var x=new Array(n);for(var i=n-1;i>=0;i--){var s=M[i][n];for(var k=i+1;k<n;k++)s-=M[i][k]*x[k];x[i]=s/(M[i][i]||1e-12)}return x}
function ridgeFit(X,y,lam){var d=X[0].length,A=[],b=[];for(var i=0;i<d;i++){A.push(new Array(d).fill(0));b.push(0)}X.forEach(function(r,n){for(var i=0;i<d;i++){b[i]+=r[i]*y[n];for(var j=0;j<d;j++)A[i][j]+=r[i]*r[j]}});for(var i=1;i<d;i++)A[i][i]+=lam;A[0][0]+=1e-9;return solve(A,b)}
function dot(a,b){var s=0;for(var i=0;i<a.length;i++)s+=a[i]*b[i];return s}
function r2(y,p){var m=mean(y),a=0,b=0;for(var i=0;i<y.length;i++){a+=(y[i]-p[i])*(y[i]-p[i]);b+=(y[i]-m)*(y[i]-m)}return 1-a/b}
function rmse(y,p){var s=0;for(var i=0;i<y.length;i++)s+=(y[i]-p[i])*(y[i]-p[i]);return Math.sqrt(s/y.length)}
function gauss(r){var u=1-r(),v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
function dev(p){var T=[5,20,12,45],S=[.15,.6,.4,1.5],s=0;for(var j=0;j<4;j++)s+=Math.pow((p[j]-T[j])/S[j],2);return Math.sqrt(s)}

/* 1F · 최적화 경로: SGD · 모멘텀 · Adam */
W.optim2d=function(e){var st={lr:0.06,steps:60},kind='SGD';
  H(e,'<div class="ctrl" role="group" aria-label="최적화 방법">'+btns([['SGD','SGD'],['모멘텀','모멘텀'],['Adam','Adam']],'SGD')+'</div><div class="ctrl">'+sl('lr','학습률',0.01,0.7,0.01,0.06)+sl('steps','걸음 수',5,150,5,60)+'</div><div class="viz"></div><div class="out"></div>');
  function g(p){return[0.12*p[0],3.2*p[1]]}function Lf(p){return 0.06*p[0]*p[0]+1.6*p[1]*p[1]}
  function run(k){var p=[-2.5,1.35],v=[0,0],m=[0,0],s=[0,0],P=[p.slice()];for(var t=1;t<=st.steps;t++){var gr=g(p);for(var j=0;j<2;j++){if(k==='SGD')p[j]-=st.lr*gr[j];else if(k==='모멘텀'){v[j]=0.9*v[j]-st.lr*gr[j];p[j]+=v[j]}else{m[j]=0.9*m[j]+0.1*gr[j];s[j]=0.999*s[j]+0.001*gr[j]*gr[j];p[j]-=st.lr*3*(m[j]/(1-Math.pow(0.9,t)))/(Math.sqrt(s[j]/(1-Math.pow(0.999,t)))+1e-8)}p[j]=Math.max(-9,Math.min(9,p[j]))}P.push(p.slice())}return P}
  function draw(){var s=L.svg(640,300,L.$('.viz',e)),A=axes(s,50,14,570,240,'w₁ (완만한 방향)','w₂ (가파른 방향)',[-3,1],[-1.6,1.6]);
    [0.02,0.08,0.2,0.45,0.8,1.3,2].forEach(function(c){var pts=[];for(var a=0;a<=64;a++){var th=a/64*2*Math.PI;pts.push([A.x(Math.sqrt(c/0.06)*Math.cos(th)),A.y(Math.sqrt(c/1.6)*Math.sin(th))])}el('path',{d:path(pts),fill:'none',stroke:'#d5dbe2'},s)});
    var col={SGD:'#c9302c','모멘텀':'#1e55c8',Adam:'#13733a'},res=[];
    ['SGD','모멘텀','Adam'].forEach(function(k){var P=run(k);res.push([k,Lf(P[P.length-1])]);el('path',{d:path(P.map(function(p){return[A.x(Math.max(-3,Math.min(1,p[0]))),A.y(Math.max(-1.6,Math.min(1.6,p[1])))]})),fill:'none',stroke:col[k],'stroke-width':k===kind?3:1.2,opacity:k===kind?1:.35},s)});
    el('circle',{cx:A.x(0),cy:A.y(0),r:5,fill:'#16212b'},s);txt(s,A.x(0)+8,A.y(0)-8,'바닥(최소)',{size:11});
    L.$('.out',e).innerHTML=ro(res.map(function(r){return[r[1]<1e-4?'≈ 0':r[1].toFixed(4),r[0]+' 끝 손실',r[0]===kind?(r[1]<0.01?'good':'bad'):'']}))}
  bindBtns(e,function(v){kind=v;draw()});bindSl(e,st,draw);draw()};

/* 2F · 직선과 곡선: 농어 무게 다항 회귀 */
W.polyfit=function(e){var st={deg:1,lam:0};
  var F=(D().FISH||[]).filter(function(r){return r[0]===4}),Xr=F.map(function(r){return r[2]}),Y=F.map(function(r){return r[1]});
  var idx=Xr.map(function(_,i){return i}),r=L.rng(7);idx.sort(function(){return r()-0.5});var te=idx.slice(0,14),tr=idx.slice(14);
  H(e,'<div class="ctrl">'+sl('deg','차수',1,9,1,1)+sl('lam','규제 세기 log₁₀α (−6은 사실상 없음)',-6,2,1,-6)+'</div><div class="viz"></div><div class="out"></div>');st.lam=-6;
  function feats(x,d){var z=(x-28)/10,r=[1];for(var k=1;k<=d;k++)r.push(Math.pow(z,k));return r}
  function draw(){var lam=Math.pow(10,st.lam),w=ridgeFit(tr.map(function(i){return feats(Xr[i],st.deg)}),tr.map(function(i){return Y[i]}),lam);
    var pf=function(x){return dot(feats(x,st.deg),w)};var s=L.svg(640,300,L.$('.viz',e)),A=axes(s,56,14,560,240,'길이(cm)','무게(g)',[5,46],[-200,1300]);
    tr.forEach(function(i){el('circle',{cx:A.x(Xr[i]),cy:A.y(Y[i]),r:4,fill:'#1e55c8',opacity:.75},s)});te.forEach(function(i){el('rect',{x:A.x(Xr[i])-4,y:A.y(Y[i])-4,width:8,height:8,fill:'#a35c00'},s)});
    var pts=[];for(var x=5;x<=46;x+=0.25){var v=pf(x);pts.push([A.x(x),A.y(Math.max(-200,Math.min(1300,v)))])}el('path',{d:path(pts),fill:'none',stroke:'#c9302c','stroke-width':2.5},s);
    txt(s,70,30,'● 훈련 42마리  ■ 시험 14마리',{size:11});
    var a=r2(tr.map(function(i){return Y[i]}),tr.map(function(i){return pf(Xr[i])})),b=r2(te.map(function(i){return Y[i]}),te.map(function(i){return pf(Xr[i])}));
    L.$('.out',e).innerHTML=ro([[a.toFixed(3),'훈련 R²'],[b.toFixed(3),'시험 R²',b>0.95?'good':'bad'],[Math.round(pf(15))+' g','길이 15cm 예측',pf(15)<0?'bad':''],[(a-b).toFixed(3),'훈련 − 시험 (클수록 과적합)',a-b>0.05?'bad':'good']])}
  bindSl(e,st,draw);draw()};

/* 3F · ROC 곡선과 문턱: 부품 이탈도 + 측정 잡음 */
W.roc=function(e){var st={noise:0.8,t:1.6};var P=(D().PARTS||[]);
  H(e,'<div class="ctrl">'+sl('noise','측정 잡음(편차 배수)',0,2,0.1,0.8)+sl('t','문턱',0.5,4,0.05,1.6)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var r=L.rng(11),sc=P.map(function(p){return dev(p)+st.noise*gauss(r)}),y=P.map(function(p){return p[4]});
    var pos=y.filter(function(v){return v}).length,neg=y.length-pos,ths=sc.slice().sort(function(a,b){return b-a}),pts=[[0,0]];
    ths.forEach(function(t){var tp=0,fp=0;sc.forEach(function(v,i){if(v>=t){if(y[i])tp++;else fp++}});pts.push([fp/neg,tp/pos])});pts.push([1,1]);
    var auc=0;for(var i=1;i<pts.length;i++)auc+=(pts[i][0]-pts[i-1][0])*(pts[i][1]+pts[i-1][1])/2;
    var tp=0,fp=0,fn=0,tn=0;sc.forEach(function(v,i){var p=v>st.t;if(p&&y[i])tp++;else if(p)fp++;else if(y[i])fn++;else tn++});
    var s=L.svg(640,300,L.$('.viz',e)),A=axes(s,50,14,250,250,'헛경보 비율(FPR)','적발 비율(TPR)',[0,1],[0,1]);
    el('path',{d:path([[A.x(0),A.y(0)],[A.x(1),A.y(1)]]),stroke:'#d5dbe2','stroke-dasharray':'4 4',fill:'none'},s);el('path',{d:path(pts.map(function(p){return[A.x(p[0]),A.y(p[1])]})),stroke:'#1e55c8','stroke-width':2.5,fill:'none'},s);
    el('circle',{cx:A.x(fp/neg),cy:A.y(tp/pos),r:6,fill:'#c9302c'},s);
    var B=axes(s,370,14,250,250,'점수(이탈도+잡음)','부품 수',[0,7],[0,30]);var hb=function(lbl,c,off){var bins=new Array(14).fill(0);sc.forEach(function(v,i){if(y[i]===lbl)bins[Math.max(0,Math.min(13,Math.floor(v/0.5)))]++});bins.forEach(function(n,k){el('rect',{x:B.x(k*0.5)+off,y:B.y(Math.min(30,n)),width:8,height:B.y(0)-B.y(Math.min(30,n)),fill:c,opacity:.8},s)})};
    hb(0,'#13733a',0);hb(1,'#c9302c',8);el('line',{x1:B.x(st.t),x2:B.x(st.t),y1:B.y(0),y2:B.y(30),stroke:'#16212b','stroke-width':2},s);txt(s,B.x(st.t)+4,30,'문턱',{size:11});
    var prec=tp/Math.max(1,tp+fp),rec=tp/pos;L.$('.out',e).innerHTML=ro([[auc.toFixed(3),'AUC (문턱과 무관)'],[prec.toFixed(3),'정밀도'],[rec.toFixed(3),'재현율',rec<0.9?'bad':'good'],[fn+'개 / '+fp+'개','놓친 불량 / 헛경보']])}
  bindSl(e,st,draw);draw()};

/* 4F · 차원의 저주 */
W.curse=function(e){var st={d:2};
  H(e,'<div class="ctrl">'+sl('d','차원(축 개수)',1,500,1,2)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var r=L.rng(3),d=st.d,q=[];for(var j=0;j<d;j++)q.push(r());var ds=[];for(var i=0;i<300;i++){var s=0;for(var j=0;j<d;j++){var v=r()-q[j];s+=v*v}ds.push(Math.sqrt(s))}
    var mx=Math.max.apply(null,ds),mn=Math.min.apply(null,ds),bins=new Array(30).fill(0);ds.forEach(function(v){bins[Math.min(29,Math.floor(v/mx*30))]++});var top=Math.max.apply(null,bins);
    var s=L.svg(640,260,L.$('.viz',e)),A=axes(s,50,14,570,200,'기준점까지 거리 ÷ 가장 먼 거리','점 개수',[0,1],[0,top]);
    bins.forEach(function(n,k){el('rect',{x:A.x(k/30)+1,y:A.y(n),width:570/30-2,height:A.y(0)-A.y(n),fill:'#0b7a86'},s)});
    L.$('.out',e).innerHTML=ro([[(mn/mx).toFixed(3),'가장 가까움 ÷ 가장 멂',mn/mx>0.6?'bad':'good'],[d+'개','축'],[(mean(ds)/mx).toFixed(3),'평균 거리 비율']])}
  bindSl(e,st,draw);draw()};

/* 5F · 2차원 결정나무: 두께·지름으로 나누기 */
W.tree2d=function(e){var st={depth:1},P=(D().PARTS||[]);
  H(e,'<div class="ctrl">'+sl('depth','나무 깊이',1,6,1,1)+'</div><div class="viz"></div><div class="out"></div>');
  function gini(ys){if(!ys.length)return 0;var p=ys.filter(function(v){return v}).length/ys.length;return 1-p*p-(1-p)*(1-p)}
  function grow(ix,d){var ys=ix.map(function(i){return P[i][4]}),pos=ys.filter(function(v){return v}).length,lab=pos*2>ys.length?1:0;
    if(d===0||pos===0||pos===ys.length)return{leaf:1,lab:lab,n:ys.length};var best=null;
    [0,1].forEach(function(f){var vs=ix.map(function(i){return P[i][f]}).sort(function(a,b){return a-b});for(var k=1;k<vs.length;k++){if(vs[k]===vs[k-1])continue;var t=(vs[k]+vs[k-1])/2,a=ix.filter(function(i){return P[i][f]<=t}),b=ix.filter(function(i){return P[i][f]>t});
      var g=(a.length*gini(a.map(function(i){return P[i][4]}))+b.length*gini(b.map(function(i){return P[i][4]})))/ix.length;if(!best||g<best.g-1e-12)best={g:g,f:f,t:t,a:a,b:b}}});
    if(!best||best.g>=gini(ys)-1e-12)return{leaf:1,lab:lab,n:ys.length};return{f:best.f,t:best.t,l:grow(best.a,d-1),r:grow(best.b,d-1)}}
  function pred(n,p){while(!n.leaf)n=p[n.f]<=n.t?n.l:n.r;return n.lab}
  function cnt(n){return n.leaf?1:cnt(n.l)+cnt(n.r)}
  function draw(){var T=grow(P.map(function(_,i){return i}),st.depth),s=L.svg(640,320,L.$('.viz',e)),A=axes(s,56,14,560,260,'두께(mm)','지름(mm)',[4.4,5.6],[18.6,21.4]);
    for(var gx=0;gx<56;gx++)for(var gy=0;gy<26;gy++){var x=4.4+(gx+.5)/56*1.2,y=18.6+(gy+.5)/26*2.8;el('rect',{x:A.x(4.4+gx/56*1.2),y:A.y(18.6+(gy+1)/26*2.8),width:10.1,height:10.1,fill:pred(T,[x,y])?'#fcebea':'#e7f5ec'},s)}
    var ok=0;P.forEach(function(p){var h=pred(T,p);if(h===p[4])ok++;el(p[4]?'rect':'circle',p[4]?{x:A.x(p[0])-4,y:A.y(p[1])-4,width:8,height:8,fill:'#c9302c'}:{cx:A.x(p[0]),cy:A.y(p[1]),r:4,fill:'#13733a'},s)});
    L.$('.out',e).innerHTML=ro([[(ok/P.length*100).toFixed(1)+'%','훈련 정확도'],[cnt(T)+'개','잎(규칙 개수)',cnt(T)>8?'bad':''],['깊이 '+st.depth,'질문을 거듭한 횟수']])}
  bindSl(e,st,draw);draw()};

/* 6F · 부스팅: 남은 오차를 나무로 한 단계씩 */
W.boost=function(e){var st={n:1,lr:0.3};var r=L.rng(5),X=[],Y=[];for(var i=0;i<80;i++){var x=r()*6;X.push(x);Y.push(Math.sin(x)+0.12*gauss(r))}
  var Xt=[],Yt=[];for(var i=0;i<60;i++){var x=r()*6;Xt.push(x);Yt.push(Math.sin(x)+0.12*gauss(r))}
  H(e,'<div class="ctrl">'+sl('n','나무 수',1,300,1,1)+sl('lr','학습률',0.05,1,0.05,0.3)+'</div><div class="viz"></div><div class="out"></div>');
  function stump(res){var best=null,o=X.map(function(_,i){return i}).sort(function(a,b){return X[a]-X[b]});for(var k=1;k<o.length;k++){var t=(X[o[k]]+X[o[k-1]])/2,a=[],b=[];o.forEach(function(i){(X[i]<=t?a:b).push(res[i])});var ma=mean(a),mb=mean(b),sse=0;a.forEach(function(v){sse+=(v-ma)*(v-ma)});b.forEach(function(v){sse+=(v-mb)*(v-mb)});if(!best||sse<best.s)best={s:sse,t:t,a:ma,b:mb}}return best}
  function draw(){var F=X.map(function(){return 0}),Ts=[];for(var m=0;m<st.n;m++){var res=Y.map(function(y,i){return y-F[i]}),s0=stump(res);Ts.push(s0);F=F.map(function(f,i){return f+st.lr*(X[i]<=s0.t?s0.a:s0.b)})}
    var pf=function(x){var v=0;Ts.forEach(function(t){v+=st.lr*(x<=t.t?t.a:t.b)});return v};
    var s=L.svg(640,280,L.$('.viz',e)),A=axes(s,50,14,570,220,'x','y',[0,6],[-1.6,1.6]);X.forEach(function(x,i){el('circle',{cx:A.x(x),cy:A.y(Y[i]),r:3.5,fill:'#1e55c8',opacity:.6},s)});
    var pts=[];for(var x=0;x<=6;x+=0.02)pts.push([A.x(x),A.y(Math.max(-1.6,Math.min(1.6,pf(x))))]);el('path',{d:path(pts),fill:'none',stroke:'#c9302c','stroke-width':2.5},s);
    var a=rmse(Y,X.map(pf)),b=rmse(Yt,Xt.map(pf));L.$('.out',e).innerHTML=ro([[a.toFixed(3),'훈련 RMSE'],[b.toFixed(3),'시험 RMSE',b<0.16?'good':''],[st.n+'개','이어 붙인 작은 나무']])}
  bindSl(e,st,draw);draw()};

/* 7F · 비용으로 문턱 고르기 (가상 점수) */
W.costthr=function(e){var st={ratio:19,t:0.5};var r=L.rng(21),S=[];for(var i=0;i<4000;i++){var y=r()<0.0146?1:0,z=y?0.9+1.0*gauss(r):-1.1+1.0*gauss(r);S.push([1/(1+Math.exp(-z+3)),y])}
  H(e,'<p class="note">점수는 이 실험판이 만든 <b>가상 모델 점수</b>입니다(청구 비율 1.46%만 과제 데이터와 같음). 과제 답이 아닙니다.</p><div class="ctrl">'+sl('ratio','놓침 비용 ÷ 헛경보 비용',1,100,1,19)+sl('t','문턱',0.01,0.6,0.01,0.5)+'</div><div class="viz"></div><div class="out"></div>');
  function cost(t){var fn=0,fp=0;S.forEach(function(p){if(p[0]>t&&!p[1])fp++;if(p[0]<=t&&p[1])fn++});return[fn*st.ratio+fp,fn,fp]}
  function draw(){var ts=[],best=null;for(var t=0.01;t<=0.6;t+=0.01){var c=cost(t);ts.push([t,c[0]]);if(!best||c[0]<best[1])best=[t,c[0]]}var mx=Math.max.apply(null,ts.map(function(p){return p[1]}));
    var s=L.svg(640,260,L.$('.viz',e)),A=axes(s,60,14,560,200,'문턱','총비용(헛경보 1건 = 1)',[0,0.6],[0,mx]);el('path',{d:path(ts.map(function(p){return[A.x(p[0]),A.y(p[1])]})),fill:'none',stroke:'#1e55c8','stroke-width':2.5},s);
    el('line',{x1:A.x(st.t),x2:A.x(st.t),y1:A.y(0),y2:A.y(mx),stroke:'#c9302c','stroke-width':2},s);el('line',{x1:A.x(best[0]),x2:A.x(best[0]),y1:A.y(0),y2:A.y(mx),stroke:'#13733a','stroke-dasharray':'5 4'},s);
    var c=cost(st.t),th=1/(1+st.ratio);L.$('.out',e).innerHTML=ro([[c[0],'내 문턱의 총비용',c[0]<=best[1]*1.05?'good':'bad'],[best[0].toFixed(2),'비용 최소 문턱(초록 점선)'],[th.toFixed(3),'이론 문턱 1/(1+비율)'],[c[1]+' / '+c[2],'놓침 / 헛경보']])}
  bindSl(e,st,draw);draw()};

/* 8F · PSI 감시판 */
W.psi=function(e){var st={shift:0.3,spread:1};var r=L.rng(8),ref=[];for(var i=0;i<2000;i++)ref.push(gauss(r));var q=ref.slice().sort(function(a,b){return a-b}),cut=[];for(var k=1;k<10;k++)cut.push(q[Math.floor(k*q.length/10)]);
  H(e,'<div class="ctrl">'+sl('shift','평균 이동(표준편차 배수)',-1.5,1.5,0.05,0.3)+sl('spread','퍼짐 배수',0.5,2,0.05,1)+'</div><div class="viz"></div><div class="out"></div>');
  function bin(v){var k=0;while(k<9&&v>cut[k])k++;return k}
  function draw(){var r2_=L.rng(9),nw=[];for(var i=0;i<2000;i++)nw.push(st.shift+st.spread*gauss(r2_));var a=new Array(10).fill(0),b=new Array(10).fill(0);ref.forEach(function(v){a[bin(v)]++});nw.forEach(function(v){b[bin(v)]++});
    var psi=0;for(var k=0;k<10;k++){var p=Math.max(a[k]/2000,1e-4),qq=Math.max(b[k]/2000,1e-4);psi+=(qq-p)*Math.log(qq/p)}
    var s=L.svg(640,250,L.$('.viz',e)),mx=Math.max.apply(null,a.concat(b))/2000,A=axes(s,50,14,570,190,'구간(학습 데이터 기준 10등분)','비율',[0,10],[0,mx]);
    for(var k=0;k<10;k++){el('rect',{x:A.x(k)+6,y:A.y(a[k]/2000),width:22,height:A.y(0)-A.y(a[k]/2000),fill:'#9fb0c2'},s);el('rect',{x:A.x(k)+28,y:A.y(b[k]/2000),width:22,height:A.y(0)-A.y(b[k]/2000),fill:psi<0.1?'#13733a':psi<0.25?'#a35c00':'#c9302c'},s)}
    txt(s,60,28,'회색 = 학습할 때 · 색 = 지금 들어오는 입력',{size:11});L.$('.out',e).innerHTML=ro([[psi.toFixed(3),'PSI',psi<0.1?'good':'bad'],[psi<0.1?'안정':psi<0.25?'주의':'큰 변화 — 재학습 검토','판정']])}
  bindSl(e,st,draw);draw()};

/* 9F · SMOTE가 만드는 점 — 값이 −1·0·1뿐인 단서 */
W.smote=function(e){var st={k:5,n:20};var r=L.rng(4),M=[];for(var i=0;i<12;i++)M.push([Math.round(r()*2-1),Math.round(r()*2-1)]);
  H(e,'<div class="ctrl">'+sl('n','만들 합성 점',0,60,5,20)+sl('k','이웃 수 k',1,8,1,5)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var r3=L.rng(12),S=[];for(var i=0;i<st.n;i++){var a=M[Math.floor(r3()*M.length)],nb=M.map(function(b){return[(a[0]-b[0])*(a[0]-b[0])+(a[1]-b[1])*(a[1]-b[1])+r3()*1e-6,b]}).sort(function(x,y){return x[0]-y[0]}).slice(1,st.k+1),b=nb[Math.floor(r3()*nb.length)][1],g=r3();S.push([a[0]+g*(b[0]-a[0]),a[1]+g*(b[1]-a[1])])}
    var s=L.svg(640,300,L.$('.viz',e)),A=axes(s,60,14,260,260,'단서 ① (예: SSL 상태)','단서 ② (예: 도메인 나이)',[-1.4,1.4],[-1.4,1.4]);
    var off=0;S.forEach(function(p){var on=[p[0],p[1]].every(function(v){return Math.abs(v-Math.round(v))<1e-9});if(!on)off++;el('circle',{cx:A.x(p[0]),cy:A.y(p[1]),r:4,fill:on?'#13733a':'#c9302c',opacity:.8},s)});
    M.forEach(function(p,i){el('rect',{x:A.x(p[0])-7+(i%3)*4-4,y:A.y(p[1])-7+Math.floor(i/3)%3*4-4,width:9,height:9,fill:'none',stroke:'#1e55c8','stroke-width':2},s)});
    txt(s,340,60,'□ 실제 소수 범주 사이트(값은 −1·0·1)',{size:12});txt(s,340,84,'● 빨강 = 설명서에 없는 값(예: 0.37)',{size:12,fill:'#c9302c'});txt(s,340,108,'● 초록 = 우연히 격자 위',{size:12,fill:'#13733a'});
    txt(s,340,150,'실제 페이지 실험: 피싱 데이터 합성 753행 중',{size:12});txt(s,340,170,'73.4%가 −1·0·1이 아닌 값을 가짐',{size:12,weight:700});
    L.$('.out',e).innerHTML=ro([[S.length?(off/S.length*100).toFixed(0)+'%':'—','설명서에 없는 값을 가진 합성 점',off?'bad':'good'],[S.length+'개','합성 점']])}
  bindSl(e,st,draw);draw()};

/* 10F · 축 돌리기로 PCA 찾기 */
W.pcarot=function(e){var st={ang:0};var F=(D().FISH||[]).map(function(r){return[r[2],r[3]]}),mx=[mean(F.map(function(p){return p[0]})),mean(F.map(function(p){return p[1]}))],sd=[0,1].map(function(j){return Math.sqrt(mean(F.map(function(p){return Math.pow(p[j]-mx[j],2)})))}),Z=F.map(function(p){return[(p[0]-mx[0])/sd[0],(p[1]-mx[1])/sd[1]]});
  H(e,'<div class="ctrl">'+sl('ang','축 각도(도)',0,180,1,0)+'</div><div class="viz"></div><div class="out"></div>');
  function varAt(a){var c=Math.cos(a*Math.PI/180),s_=Math.sin(a*Math.PI/180),p=Z.map(function(z){return z[0]*c+z[1]*s_}),m=mean(p);return mean(p.map(function(v){return(v-m)*(v-m)}))}
  var best=0;for(var a=0;a<180;a++)if(varAt(a)>varAt(best))best=a;
  function draw(){var s=L.svg(640,320,L.$('.viz',e)),A=axes(s,56,14,280,280,'길이(표준화)','높이(표준화)',[-3,3],[-3,3]),c=Math.cos(st.ang*Math.PI/180),sn=Math.sin(st.ang*Math.PI/180);
    Z.forEach(function(z){var t=z[0]*c+z[1]*sn;el('line',{x1:A.x(z[0]),y1:A.y(z[1]),x2:A.x(t*c),y2:A.y(t*sn),stroke:'#d5dbe2'},s);el('circle',{cx:A.x(z[0]),cy:A.y(z[1]),r:3,fill:'#1e55c8',opacity:.7},s)});
    el('line',{x1:A.x(-3*c),y1:A.y(-3*sn),x2:A.x(3*c),y2:A.y(3*sn),stroke:'#c9302c','stroke-width':2.5},s);
    var v=varAt(st.ang),tot=varAt(best)+varAt(best+90);var B=axes(s,400,14,220,280,'축 각도','이 축이 담은 분산',[0,180],[0,2]);var pts=[];for(var a=0;a<=180;a+=2)pts.push([B.x(a),B.y(varAt(a))]);el('path',{d:path(pts),fill:'none',stroke:'#0b7a86','stroke-width':2},s);el('circle',{cx:B.x(st.ang),cy:B.y(v),r:5,fill:'#c9302c'},s);
    L.$('.out',e).innerHTML=ro([[(v/tot*100).toFixed(1)+'%','빨간 축이 담은 정보',Math.abs(st.ang-best)<=2?'good':''],[best+'°','가장 많이 담는 각도(제1주성분)'],[(varAt(best)/tot*100).toFixed(1)+'%','최대값']])}
  bindSl(e,st,draw);draw()};

/* 11F · 4×4 격자 Q-러닝 */
W.gridq=function(e){var N=4,GOAL=[3,3],WEB=['1,1','2,3'],MV=[[-1,0],[1,0],[0,-1],[0,1]],AR='↑↓←→',Q,eps=0.2,ep=0,r=L.rng(42),rets=[];
  function reset(){Q=[];for(var i=0;i<N*N;i++)Q.push([0,0,0,0]);ep=0;rets=[]}reset();
  H(e,'<div class="ctrl"><button class="bt primary" data-a="10">10판 학습</button><button class="bt" data-a="200">200판 학습</button><button class="bt" data-a="0">처음부터</button>'+sl('eps','모험 확률 ε',0,1,0.05,0.2)+'</div><div class="viz"></div><div class="out"></div>');
  function step(s,a){var rr=Math.min(N-1,Math.max(0,s[0]+MV[a][0])),cc=Math.min(N-1,Math.max(0,s[1]+MV[a][1]));if(rr===GOAL[0]&&cc===GOAL[1])return[[rr,cc],1,1];if(WEB.indexOf(rr+','+cc)>=0)return[[rr,cc],-1,1];return[[rr,cc],-0.01,0]}
  function argmax(q){var b=0;for(var k=1;k<4;k++)if(q[k]>q[b])b=k;return b}
  function train(n){for(var t=0;t<n;t++){var s=[0,0],done=0,G=0,c=0;while(!done&&c<100){var i=s[0]*N+s[1],a=r()<eps?Math.floor(r()*4):argmax(Q[i]),o=step(s,a),j=o[0][0]*N+o[0][1],tgt=o[2]?o[1]:o[1]+0.9*Math.max.apply(null,Q[j]);Q[i][a]+=0.1*(tgt-Q[i][a]);G+=o[1];s=o[0];done=o[2];c++}ep++;rets.push(G)}draw()}
  function draw(){var s=L.svg(640,300,L.$('.viz',e)),sz=64;for(var rr=0;rr<N;rr++)for(var cc=0;cc<N;cc++){var i=rr*N+cc,v=Math.max.apply(null,Q[i]),isG=rr===3&&cc===3,isW=WEB.indexOf(rr+','+cc)>=0;
      el('rect',{x:20+cc*sz,y:20+rr*sz,width:sz-3,height:sz-3,rx:6,fill:isG?'#e7f5ec':isW?'#fcebea':'rgba(30,85,200,'+Math.max(0,Math.min(.6,v*.6))+')',stroke:'#d5dbe2'},s);
      txt(s,20+cc*sz+sz/2-1,20+rr*sz+sz/2+8,isG?'꿀':isW?'거미줄':(ep?AR[argmax(Q[i])]:'·'),{anchor:'middle',size:isG||isW?14:24,weight:700,fill:isW?'#c9302c':'#16212b'})}
    var A=axes(s,340,20,280,220,'학습한 판(최근 200판)','판마다 받은 보상',[0,Math.max(10,Math.min(200,rets.length))],[-1.2,1.1]);var R=rets.slice(-200);if(R.length>1)el('path',{d:path(R.map(function(v,k){return[A.x(k),A.y(v)]})),fill:'none',stroke:'#0b7a86','stroke-width':1.5},s);
    var last=R.slice(-20),m=last.length?mean(last):0;L.$('.out',e).innerHTML=ro([[ep+'판','학습한 판'],[m.toFixed(2),'최근 20판 평균 보상',m>0.8?'good':'bad'],[eps,'ε']])}
  L.$$('button[data-a]',e).forEach(function(b){b.addEventListener('click',function(){var n=+b.getAttribute('data-a');if(n)train(n);else{reset();draw()}})});bindSl(e,{},function(){eps=+L.$('input[data-k=eps]',e).value;draw()});draw()};

/* 12F · 베이즈 갱신 (Beta-Binomial) */
W.bayes=function(e){var st={a:1,b:1,n:100,k:3};
  H(e,'<div class="ctrl">'+sl('a','사전 믿음 a (청구 쪽)',1,30,1,1)+sl('b','사전 믿음 b (미청구 쪽)',1,300,1,1)+'</div><div class="ctrl">'+sl('n','관찰한 계약 수',0,1000,10,100)+sl('k','그중 청구',0,60,1,3)+'</div><div class="viz"></div><div class="out"></div>');
  function lbeta(a,b){return lg(a)+lg(b)-lg(a+b)}function lg(x){var c=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,0.1208650973866179e-2,-0.5395239384953e-5],y=x,t=x+5.5;t-=(x+0.5)*Math.log(t);var s=1.000000000190015;for(var j=0;j<6;j++)s+=c[j]/++y;return -t+Math.log(2.5066282746310005*s/x)}
  function pdf(x,a,b){return Math.exp((a-1)*Math.log(x)+(b-1)*Math.log(1-x)-lbeta(a,b))}
  function draw(){var k=Math.min(st.k,st.n),a2=st.a+k,b2=st.b+st.n-k,X=[],mx=0.2,ys=[],yp=[];for(var i=1;i<400;i++){var x=i/400*mx;X.push(x);ys.push(pdf(x,a2,b2));yp.push(pdf(x,st.a,st.b))}var top=Math.max.apply(null,ys.concat(yp.map(function(v){return Math.min(v,Math.max.apply(null,ys))})));
    var s=L.svg(640,260,L.$('.viz',e)),A=axes(s,50,14,570,200,'청구율','믿음의 세기(밀도)',[0,mx],[0,top]);el('path',{d:path(X.map(function(x,i){return[A.x(x),A.y(Math.min(top,yp[i]))]})),fill:'none',stroke:'#9fb0c2','stroke-width':2,'stroke-dasharray':'5 4'},s);el('path',{d:path(X.map(function(x,i){return[A.x(x),A.y(ys[i])]})),fill:'none',stroke:'#9b3fb5','stroke-width':2.5},s);
    var cdf=0,lo=null,hi=null,dx=1/20000;for(var x=dx/2;x<1;x+=dx){cdf+=pdf(x,a2,b2)*dx;if(lo===null&&cdf>=0.025)lo=x;if(hi===null&&cdf>=0.975){hi=x;break}}
    txt(s,60,30,'점선 = 보기 전 믿음 · 보라 = 본 뒤 믿음',{size:11});L.$('.out',e).innerHTML=ro([[(a2/(a2+b2)*100).toFixed(2)+'%','본 뒤 청구율 평균'],[(lo*100).toFixed(2)+' ~ '+(hi*100).toFixed(2)+'%','95% 믿음 구간',(hi-lo)<0.02?'good':''],[st.n?(k/st.n*100).toFixed(2)+'%':'—','관찰 비율(데이터만)']])}
  bindSl(e,st,draw);draw()};

/* 13F · 은닉층 크기와 결정 경계 (두 겹 원) */
W.mlp=function(e){var st={h:2},r=L.rng(13),P=[];for(var i=0;i<160;i++){var y=i%2,rad=y?1.6+0.35*gauss(r):0.6+0.3*gauss(r),th=r()*2*Math.PI;P.push([rad*Math.cos(th),rad*Math.sin(th),y])}
  var net=null,ep=0;H(e,'<div class="ctrl">'+sl('h','은닉 뉴런 수',1,8,1,2)+'<button class="bt primary" data-tr="1">300번 학습</button><button class="bt" data-tr="0">처음부터</button></div><div class="viz"></div><div class="out"></div>');
  function init(){var q=L.rng(st.h*7+1);net={W1:[],b1:[],W2:[],b2:0};for(var j=0;j<st.h;j++){net.W1.push([gauss(q),gauss(q)]);net.b1.push(0.1*gauss(q));net.W2.push(0.5*gauss(q))}ep=0}
  function fwd(x){var h=net.W1.map(function(w,j){return Math.tanh(w[0]*x[0]+w[1]*x[1]+net.b1[j])}),z=net.b2;h.forEach(function(v,j){z+=net.W2[j]*v});return[1/(1+Math.exp(-z)),h]}
  function train(n){for(var t=0;t<n;t++){P.forEach(function(p){var o=fwd(p),g=o[0]-p[2];for(var j=0;j<st.h;j++){var gh=g*net.W2[j]*(1-o[1][j]*o[1][j]);net.W2[j]-=0.05*g*o[1][j];net.W1[j][0]-=0.05*gh*p[0];net.W1[j][1]-=0.05*gh*p[1];net.b1[j]-=0.05*gh}net.b2-=0.05*g})}ep+=n}
  function draw(){var s=L.svg(640,320,L.$('.viz',e)),A=axes(s,56,14,280,280,'x₁','x₂',[-2.6,2.6],[-2.6,2.6]);for(var gx=0;gx<40;gx++)for(var gy=0;gy<40;gy++){var x=-2.6+(gx+.5)*5.2/40,y=-2.6+(gy+.5)*5.2/40,p=fwd([x,y])[0];el('rect',{x:A.x(-2.6+gx*5.2/40),y:A.y(-2.6+(gy+1)*5.2/40),width:7.1,height:7.1,fill:p>0.5?'rgba(201,48,44,'+(0.08+0.25*p)+')':'rgba(30,85,200,'+(0.08+0.25*(1-p))+')'},s)}
    var ok=0;P.forEach(function(p){if((fwd(p)[0]>0.5?1:0)===p[2])ok++;el('circle',{cx:A.x(p[0]),cy:A.y(p[1]),r:3,fill:p[2]?'#c9302c':'#1e55c8'},s)});
    txt(s,370,60,'은닉 뉴런 하나 = 직선 하나',{size:13,weight:700});txt(s,370,86,'직선을 몇 개 겹쳐야 원을 감쌀까?',{size:12});txt(s,370,120,'뉴런 1개: 직선 한 줄로 반쪽만',{size:12});txt(s,370,144,'뉴런이 늘수록 울타리가 둥글어짐',{size:12});
    L.$('.out',e).innerHTML=ro([[(ok/P.length*100).toFixed(1)+'%','훈련 정확도',ok/P.length>0.95?'good':'bad'],[ep+'번','학습한 바퀴'],[st.h+'개','은닉 뉴런']])}
  init();L.$$('button[data-tr]',e).forEach(function(b){b.addEventListener('click',function(){if(+b.getAttribute('data-tr'))train(300);else init();draw()})});bindSl(e,st,function(){init();draw()});draw()};

/* 14F · 창(lookback)으로 다음 달 맞히기 */
W.seqwin=function(e){var S=(D().AIR||[]),st={L:12},kind='linear';
  H(e,'<div class="ctrl" role="group">'+btns([['naive','지난달 그대로'],['seasonal','12개월 전 그대로'],['linear','창 선형 회귀']],'linear')+'</div><div class="ctrl">'+sl('L','창 크기(지난 몇 달을 보나)',1,24,1,12)+'</div><div class="viz"></div><div class="out"></div>');
  function preds(){var n=S.length,te=n-24,p=[];if(kind==='naive'){for(var i=te;i<n;i++)p.push(S[i-1])}else if(kind==='seasonal'){for(var i=te;i<n;i++)p.push(S[i-12])}else{var X=[],y=[];for(var i=st.L;i<te;i++){X.push([1].concat(S.slice(i-st.L,i).map(function(v){return v/100})));y.push(S[i])}var w=ridgeFit(X,y,1e-6);for(var i=te;i<n;i++)p.push(dot([1].concat(S.slice(i-st.L,i).map(function(v){return v/100})),w))}return p}
  function draw(){var p=preds(),n=S.length,te=n-24,s=L.svg(640,280,L.$('.viz',e)),A=axes(s,56,14,560,220,'월 (1949-01 = 0)','승객(천 명)',[0,n],[100,650]);
    el('rect',{x:A.x(te),y:14,width:A.x(n)-A.x(te),height:220,fill:'#fdf3e1'},s);txt(s,A.x(te)+6,30,'시험 24개월',{size:11,fill:'#a35c00'});
    el('path',{d:path(S.map(function(v,i){return[A.x(i),A.y(v)]})),fill:'none',stroke:'#16212b','stroke-width':1.6},s);el('path',{d:path(p.map(function(v,k){return[A.x(te+k),A.y(Math.max(100,Math.min(650,v)))]})),fill:'none',stroke:'#c9302c','stroke-width':2.5},s);
    var e2=rmse(S.slice(te),p);L.$('.out',e).innerHTML=ro([[e2.toFixed(1),'시험 RMSE(천 명)',e2<25?'good':'bad'],['51.8 · 50.0','나이브 · 계절 나이브(기준선)'],['48.8 · 25.2','LSTM · GRU (실험 노트 실행값)']])}
  bindBtns(e,function(v){kind=v;draw()});bindSl(e,st,draw);draw()};

/* 14F · LSTM 게이트: 기억은 얼마나 오래 가나 */
W.lstmgate=function(e){var st={f:0.9,i:1,o:1};
  H(e,'<div class="ctrl">'+sl('f','잊음 게이트 f',0,1,0.01,0.9)+sl('i','입력 게이트 i',0,1,0.05,1)+sl('o','출력 게이트 o',0,1,0.05,1)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var c=0,C=[],Hh=[],R=[];for(var t=0;t<40;t++){var x=(t===2||t===22)?1:0;c=st.f*c+st.i*x;C.push(c);Hh.push(st.o*Math.tanh(c))}var rn=0;for(var t=0;t<40;t++){var x=(t===2||t===22)?1:0;rn=Math.tanh(0.5*rn+x);R.push(rn)}
    var top=1.3*Math.max(1,Math.max.apply(null,C)),s=L.svg(640,260,L.$('.viz',e)),A=axes(s,50,14,570,200,'시점','값',[0,39],[0,top]);
    [2,22].forEach(function(t){el('line',{x1:A.x(t),x2:A.x(t),y1:A.y(0),y2:A.y(top),stroke:'#a35c00','stroke-dasharray':'3 3'},s)});txt(s,A.x(2)+4,30,'신호 입력',{size:11,fill:'#a35c00'});
    el('path',{d:path(C.map(function(v,t){return[A.x(t),A.y(v)]})),fill:'none',stroke:'#9b3fb5','stroke-width':2.5},s);el('path',{d:path(Hh.map(function(v,t){return[A.x(t),A.y(v)]})),fill:'none',stroke:'#0b7a86','stroke-width':2},s);el('path',{d:path(R.map(function(v,t){return[A.x(t),A.y(v)]})),fill:'none',stroke:'#9fb0c2','stroke-width':1.5,'stroke-dasharray':'5 4'},s);
    txt(s,300,30,'보라 = 세포 기억 c · 청록 = 출력 h · 회색 점선 = 단순 RNN',{size:11});var half=st.f>0&&st.f<1?Math.log(0.5)/Math.log(st.f):(st.f>=1?Infinity:0);
    L.$('.out',e).innerHTML=ro([[isFinite(half)?half.toFixed(1)+'걸음':'잊지 않음','기억이 절반으로 줄 때까지',half>10?'good':''],[C[21].toFixed(3),'19걸음 뒤 남은 기억'],[R[21].toFixed(3),'단순 RNN의 19걸음 뒤']])}
  bindSl(e,st,draw);draw()};

/* 15F · 앱 점검 레이더 (여섯 축) */
W.appradar=function(e){var AX=[['u','사용자','누가 어떤 결정을 내리나 한 문장으로'],['in','입력','학습 범위 밖 입력에 경고'],['sp','응답 속도','한 번 판정이 1초 안'],['ex','설명','판정 이유를 사람 말로'],['er','오류','틀렸을 때 비용과 되돌리기'],['mt','유지','데이터가 바뀌면 다시 학습하는 규칙']],st={u:3,in:2,sp:4,ex:2,er:2,mt:1};
  H(e,'<div class="ctrl">'+AX.map(function(a){return sl(a[0],a[1],0,5,1,st[a[0]])}).join('')+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var s=L.svg(640,300,L.$('.viz',e)),cx=160,cy=150,R=110;for(var k=1;k<=5;k++){var pts=AX.map(function(_,i){var th=-Math.PI/2+i*Math.PI/3;return[cx+R*k/5*Math.cos(th),cy+R*k/5*Math.sin(th)]});el('path',{d:path(pts)+'Z',fill:'none',stroke:'#d5dbe2'},s)}
    AX.forEach(function(a,i){var th=-Math.PI/2+i*Math.PI/3;txt(s,cx+(R+22)*Math.cos(th),cy+(R+22)*Math.sin(th)+4,a[1],{anchor:'middle',size:12,weight:700})});
    var pts=AX.map(function(a,i){var th=-Math.PI/2+i*Math.PI/3;return[cx+R*st[a[0]]/5*Math.cos(th),cy+R*st[a[0]]/5*Math.sin(th)]});el('path',{d:path(pts)+'Z',fill:'rgba(11,122,134,.25)',stroke:'#0b7a86','stroke-width':2.5},s);
    var w=AX.slice().sort(function(a,b){return st[a[0]]-st[b[0]]})[0],tot=AX.reduce(function(t,a){return t+st[a[0]]},0);
    txt(s,330,60,'가장 약한 축: '+w[1],{size:14,weight:700,fill:'#c9302c'});txt(s,330,86,'먼저 할 일 · '+w[2],{size:12});txt(s,330,120,'점수는 스스로 매기는 점검표입니다.',{size:11});txt(s,330,140,'실제 기말 채점 기준은 과제 안내를 따릅니다.',{size:11});
    L.$('.out',e).innerHTML=ro([[tot+' / 30','여섯 축 합계',tot>=20?'good':'bad'],[w[1],'가장 약한 축','bad']])}
  bindSl(e,st,draw);draw()};

/* 15F · 기말 과제: 계수 비율 이동 (w × (1 + δ)), Cost = MSE */
W.coefshift=function(e){var G=D().W15;if(!G)return;var S=G.shift,O=G.ols,st={d:0},NM=['Length1','Length2','Length3','Height','Width'];
  H(e,'<div class="ctrl">'+sl('d','δ (계수에 곱하는 1 + δ)',-0.1,0.1,0.01,0)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var i=Math.round((st.d+0.1)/0.01),cur=S[i],s=L.svg(660,340,L.$('.viz',e)),X0=60,Y0=46,Wd=560,Hh=230;
    var eq='Weight = '+O.b.toFixed(1)+' '+O.w.map(function(c,j){var v=c*(1+st.d);return (v<0?'− ':'+ ')+Math.abs(v).toFixed(1)+'·'+NM[j]}).join(' ');
    txt(s,10,18,eq,{size:11.5,weight:700,fill:'#16212b'});txt(s,10,34,'특성은 표준화한 값 · 절편은 그대로',{size:10.5});
    var all=S.map(function(r){return r[1]}).concat(S.map(function(r){return r[2]})),lo=Math.min.apply(null,all)*0.97,hi=Math.max.apply(null,all)*1.01;
    function X(d){return X0+(d+0.1)/0.2*Wd}function Y(v){return Y0+Hh-(v-lo)/(hi-lo)*Hh}
    el('rect',{x:X0,y:Y0,width:Wd,height:Hh,fill:'#fff',stroke:'#d5dbe2'},s);
    [-0.1,-0.05,0,0.05,0.1].forEach(function(d){txt(s,X(d),Y0+Hh+15,(d>0?'+':'')+d,{anchor:'middle',size:10})});
    for(var k=0;k<=4;k++){var v=lo+(hi-lo)*k/4;txt(s,X0-5,Y(v)+4,Math.round(v).toLocaleString('ko-KR'),{anchor:'end',size:10})}
    el('line',{x1:X(0),y1:Y0,x2:X(0),y2:Y0+Hh,stroke:'#5b6874','stroke-dasharray':'4 4'},s);txt(s,X(0)+4,Y0+12,'δ = 0 (LinearRegression)',{size:10});
    [[1,'학습 MSE','#1e55c8'],[2,'평가 MSE','#c9302c']].forEach(function(p){el('path',{d:path(S.map(function(r){return[X(r[0]),Y(r[p[0]])]})),fill:'none',stroke:p[2],'stroke-width':2.2},s);el('circle',{cx:X(cur[0]),cy:Y(cur[p[0]]),r:5.5,fill:p[2]},s);
      var lastv=S[20][p[0]];txt(s,X(0.1)-4,Y(lastv)+(p[0]===1?16:-8),p[1],{anchor:'end',size:11,weight:700,fill:p[2]})});
    txt(s,X0+Wd/2,Y0+Hh+32,'δ (−0.10 ~ +0.10, 0.01 간격 21개)',{anchor:'middle',size:10.5});
    var mt=S.reduce(function(a,r){return r[2]<a[2]?r:a});
    L.$('.out',e).innerHTML=ro([[Math.round(cur[1]).toLocaleString('ko-KR'),'학습 MSE (g²) · δ = '+st.d.toFixed(2),cur[1]<=S[10][1]+0.01?'good':'bad'],[Math.round(cur[2]).toLocaleString('ko-KR'),'평가 MSE (g²)',cur[2]<=mt[2]+0.01?'good':''],['δ = '+(mt[0]>0?'+':'')+mt[0].toFixed(2),'평가 MSE가 가장 작은 δ']])+'<p class="note">학습 MSE의 바닥은 δ = 0에 있습니다. 평가 MSE의 바닥은 0에서 조금 벗어날 수 있습니다. 왜 그런지는 과제 2번의 질문입니다.</p>'}
  bindSl(e,st,draw);draw()};

/* 15F · 기말 과제: 학습 곡선 — 학습률 5가지(전체 배치) / 배치 크기 3가지 */
W.gdcurve=function(e){var G=D().W15;if(!G)return;var COL=['#1e55c8','#a35c00','#13733a','#c9302c','#9b3fb5'],mode='lr',xa='epoch';
  H(e,'<div class="ctrl" role="group" aria-label="실험">'+btns([['lr','3-1 학습률 (전체 배치 · 200에포크)'],['batch','3-2 배치 (학습률 0.01 · 100에포크)']],'lr')+'</div><div class="ctrl xa" role="group" aria-label="x축">'+btns([['epoch','x축 = 에포크'],['iter','x축 = 반복 횟수']],'epoch')+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var s=L.svg(660,340,L.$('.viz',e)),X0=64,Y0=14,Wd=570,Hh=262,series=[],xmax,lo=1e4,hi=1e7,floor=G.ols.mse_tr;
    if(mode==='lr'){xmax=G.lr_curves.E;G.lr_curves.lrs.forEach(function(l,i){series.push({name:'학습률 '+l,c:COL[i],pts:G.lr_curves.mse[String(l)].map(function(v,t){return[t,v]})})})}
    else{var B=G.batch;[['1','배치 1 (SGD)'],['32','배치 32 (미니배치)'],['full','배치 전체']].forEach(function(b,i){var d=B[b[0]];series.push({name:b[1],c:COL[i],per:d.per_epoch,pts:xa==='epoch'?d.epoch.map(function(v,t){return[t,v]}):d.iter})});
      xmax=xa==='epoch'?100:Math.max.apply(null,series.map(function(q){return q.pts[q.pts.length-1][0]}));hi=1e6}
    var logx=mode==='batch'&&xa==='iter';
    function X(t){return logx?X0+Math.log10(Math.max(t,1))/Math.log10(xmax)*Wd:X0+t/xmax*Wd}function Y(v){var c=Math.max(lo,Math.min(hi,v));return Y0+Hh-(Math.log10(c)-Math.log10(lo))/(Math.log10(hi)-Math.log10(lo))*Hh}
    el('rect',{x:X0,y:Y0,width:Wd,height:Hh,fill:'#fff',stroke:'#d5dbe2'},s);
    for(var p=4;p<=Math.log10(hi);p++){el('line',{x1:X0,y1:Y(Math.pow(10,p)),x2:X0+Wd,y2:Y(Math.pow(10,p)),stroke:'#eef2f6'},s);txt(s,X0-5,Y(Math.pow(10,p))+4,'10^'+p,{anchor:'end',size:10})}
    var ticks=logx?[1,10,100,1000,10000,100000]:[0,0.25,0.5,0.75,1].map(function(f){return Math.round(f*xmax)});ticks.filter(function(t){return t<=xmax}).forEach(function(t){txt(s,X(t),Y0+Hh+15,t.toLocaleString('ko-KR'),{anchor:'middle',size:10})});
    el('line',{x1:X0,y1:Y(floor),x2:X0+Wd,y2:Y(floor),stroke:'#5b6874','stroke-dasharray':'5 4'},s);
    series.forEach(function(q){el('path',{d:path(q.pts.map(function(p){return[X(p[0]),Y(p[1])]})),fill:'none',stroke:q.c,'stroke-width':mode==='batch'&&q.per>1000?1:2},s)});
    series.forEach(function(q,i){txt(s,X0+Wd-8,Y0+16+i*15,q.name,{anchor:'end',size:11,weight:700,fill:q.c})});
    var xl=mode==='lr'?'x축 = 에포크 (전체 배치라 1에포크 = 가중치 1번 고침)':(xa==='epoch'?'x축 = 에포크 (학습 데이터 '+G.ntr.toLocaleString('ko-KR')+'행을 한 바퀴 본 횟수)':'x축 = 반복 횟수 (가중치를 고친 횟수, 로그 눈금)');
    txt(s,X0+Wd/2,Y0+Hh+32,xl,{anchor:'middle',size:11,weight:700});txt(s,16,Y0+Hh/2,'학습 MSE (g², 로그)',{size:10.5,anchor:'middle'}).setAttribute('transform','rotate(-90 16 '+(Y0+Hh/2)+')');
    L.$('.xa',e).style.display=mode==='batch'?'':'none';
    L.$('.out',e).innerHTML=ro(series.map(function(q){var v=q.pts[q.pts.length-1][1];return[v>=1e7?'발산':Math.round(v).toLocaleString('ko-KR'),q.name+' · 끝 값'+(q.per?' (1에포크 = '+q.per.toLocaleString('ko-KR')+'번)':''),v>=1e7?'bad':(v<floor*1.1?'good':'')]}))+'<p class="note">점선은 LinearRegression의 학습 MSE('+Math.round(floor).toLocaleString('ko-KR')+')입니다. 전체 배치에서 이 판의 학습률 한계(2 ÷ 가장 큰 곡률)는 약 '+G.lr_limit+'입니다.</p>'}
  bindBtns(L.$$('.ctrl',e)[0],function(v){mode=v;draw()});bindBtns(L.$('.xa',e),function(v){xa=v;draw()});draw()};

/* 15F · 기말 과제: 두 특성 비용 곡면의 등고선과 경사하강법 경로 (경우 A · B · C) */
W.costsurf=function(e){var G=D().W15;if(!G)return;var cs='B',st={ep:100};
  H(e,'<div class="ctrl" role="group" aria-label="경우">'+btns([['A','A · Length3·Height (중심화만)'],['B','B · 같은 두 특성 (표준화)'],['C','C · Length1·Length3 (표준화)']],'B')+'</div><div class="ctrl">'+sl('ep','에포크',0,100,1,100)+'</div><div class="viz"></div><div class="out"></div>');
  function draw(){var c=G.cases[cs],S=c.S,wo=c.wopt,P=c.path,s=L.svg(660,392,L.$('.viz',e)),X0=60,Y0=12,Wd=560,Hh=320;
    var xs=P.map(function(p){return p[0]}).concat([wo[0]]),ys=P.map(function(p){return p[1]}).concat([wo[1]]),x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs),y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys),px=(x1-x0)*0.3+1e-9,py=(y1-y0)*0.3+1e-9;x0-=px;x1+=px;y0-=py;y1+=py;
    function X(v){return X0+(v-x0)/(x1-x0)*Wd}function Y(v){return Y0+Hh-(v-y0)/(y1-y0)*Hh}
    el('rect',{x:X0,y:Y0,width:Wd,height:Hh,fill:'#fff',stroke:'#d5dbe2'},s);var cid='csclip'+Math.random().toString(36).slice(2,8),cp=el('clipPath',{id:cid},el('defs',{},s));el('rect',{x:X0,y:Y0,width:Wd,height:Hh},cp);var gg=el('g',{'clip-path':'url(#'+cid+')'},s);
    var a=S[0][0],b=S[0][1],d=S[1][1],tr=a+d,det=a*d-b*b,l1=tr/2+Math.sqrt(tr*tr/4-det),l2=tr/2-Math.sqrt(tr*tr/4-det),th=Math.atan2(l1-a,b);
    var J0=c.mse[0];[0.002,0.01,0.03,0.08,0.18,0.35,0.6,1,1.6].forEach(function(f,k){var dl=(J0-c.jopt)*f,r1=Math.sqrt(dl/l1),r2=Math.sqrt(dl/l2),pts=[];for(var t=0;t<=120;t++){var u=t/120*2*Math.PI,p1=r1*Math.cos(u),p2=r2*Math.sin(u);pts.push([X(wo[0]+p1*Math.cos(th)-p2*Math.sin(th)),Y(wo[1]+p1*Math.sin(th)+p2*Math.cos(th))])}
      el('path',{d:path(pts)+'Z',fill:'none',stroke:['#3b528b','#31688e','#26828e','#1f9e89','#35b779','#6ece58','#b5de2b','#d8e219','#fde725'][k],'stroke-width':1.3},gg)});
    var Q=P.slice(0,st.ep+1);el('path',{d:path(Q.map(function(p){return[X(p[0]),Y(p[1])]})),fill:'none',stroke:'#c9302c','stroke-width':1.8},gg);Q.forEach(function(p){el('circle',{cx:X(p[0]),cy:Y(p[1]),r:2.2,fill:'#c9302c'},gg)});
    el('circle',{cx:X(Q[Q.length-1][0]),cy:Y(Q[Q.length-1][1]),r:5,fill:'#c9302c'},s);
    var sx=X(wo[0]),sy=Y(wo[1]),sp=[];for(var k=0;k<10;k++){var r=k%2?5:12,u=-Math.PI/2+k*Math.PI/5;sp.push([sx+r*Math.cos(u),sy+r*Math.sin(u)])}el('path',{d:path(sp)+'Z',fill:'#f2c200',stroke:'#16212b'},s);
    txt(s,X0+Wd/2,Y0+Hh+36,'w1 ('+c.f1.replace('_cm','')+')',{anchor:'middle',size:11,weight:700});txt(s,16,Y0+Hh/2,'w2 ('+c.f2.replace('_cm','')+')',{anchor:'middle',size:11,weight:700}).setAttribute('transform','rotate(-90 16 '+(Y0+Hh/2)+')');
    [0,0.5,1].forEach(function(f){txt(s,X(x0+(x1-x0)*f),Y0+Hh+15,(x0+(x1-x0)*f).toFixed(cs==='A'?1:0),{anchor:'middle',size:9.5});txt(s,X0-4,Y(y0+(y1-y0)*f)+4,(y0+(y1-y0)*f).toFixed(cs==='A'?1:0),{anchor:'end',size:9.5})});
    var cur=Q[Q.length-1],gap=Math.hypot(cur[0]-wo[0],cur[1]-wo[1])/Math.hypot(wo[0],wo[1]);
    L.$('.out',e).innerHTML=ro([[c.lr,'학습률 (= 0.9 ÷ 가장 큰 곡률 · 한계 '+c.lr_limit+')'],[c.corr.toFixed(2),'두 특성의 상관계수'],[(gap*100).toFixed(1)+'%','최적점까지 남은 거리 · '+st.ep+'에포크',gap<0.01?'good':(gap>0.2?'bad':'')],[Math.round(c.mse[st.ep]).toLocaleString('ko-KR'),'학습 MSE (최적 '+Math.round(c.jopt).toLocaleString('ko-KR')+')']])+'<p class="note">빨간 점은 (0, 0)에서 출발한 경사하강법(전체 배치, b = 학습 무게 평균 고정), 별표는 LinearRegression의 최적점입니다. 등고선 타원이 길쭉할수록(곡률 비 '+(c.eig[1]/c.eig[0]).toFixed(1)+') 쓸 수 있는 학습률이 작아지고 바닥을 따라 천천히 갑니다.</p>'}
  bindBtns(L.$$('.ctrl',e)[0],function(v){cs=v;draw()});bindSl(e,st,draw);draw()};

/* 15F · 기말 과제: 비용 곡면을 3차원으로 돌려 보기 */
W.costsurf3d=function(e){var G=D().W15;if(!G)return;var cs='B',st={az:-40,tilt:30};
  H(e,'<div class="ctrl" role="group" aria-label="경우">'+btns([['A','경우 A'],['B','경우 B'],['C','경우 C']],'B')+'</div><div class="ctrl">'+sl('az','돌리기(°)',-180,180,5,-40)+sl('tilt','기울이기(°)',5,85,1,30)+'</div><div class="viz" style="touch-action:none"></div><div class="out"></div>');
  function draw(){var c=G.cases[cs],S=c.S,wo=c.wopt,P=c.path,s=L.svg(660,420,L.$('.viz',e));
    var xs=P.map(function(p){return p[0]}).concat([wo[0]]),ys=P.map(function(p){return p[1]}).concat([wo[1]]),x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs),y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys),px=(x1-x0)*0.35+1e-9,py=(y1-y0)*0.35+1e-9;x0-=px;x1+=px;y0-=py;y1+=py;
    function J(a,b){var d0=a-wo[0],d1=b-wo[1];return c.jopt+S[0][0]*d0*d0+2*S[0][1]*d0*d1+S[1][1]*d1*d1}
    var N=18,jmax=0,grid=[];for(var i=0;i<=N;i++){grid.push([]);for(var k=0;k<=N;k++){var a=x0+(x1-x0)*i/N,b=y0+(y1-y0)*k/N,v=J(a,b);grid[i].push([a,b,v]);if(v>jmax)jmax=v}}
    function nz(a,b,v){return[(a-x0)/(x1-x0)*2-1,(b-y0)/(y1-y0)*2-1,(v-c.jopt)/(jmax-c.jopt)*1.6-0.8]}
    function pr(q){var A=st.az*Math.PI/180,T=st.tilt*Math.PI/180,X1=q[0]*Math.cos(A)-q[1]*Math.sin(A),Y1=q[0]*Math.sin(A)+q[1]*Math.cos(A);return[330+140*X1,205-140*(q[2]*Math.cos(T)+Y1*Math.sin(T)*0.6)]}
    function col(v){var t=(v-c.jopt)/(jmax-c.jopt),C=[[68,1,84],[59,82,139],[33,145,140],[94,201,98],[253,231,37]],f=Math.min(3.999,t*4),i=Math.floor(f),g=f-i;return 'rgb('+[0,1,2].map(function(m){return Math.round(C[i][m]+(C[i+1][m]-C[i][m])*g)}).join(',')+')'}
    for(var i=0;i<=N;i++){el('path',{d:path(grid[i].map(function(p){return pr(nz(p[0],p[1],p[2]))})),fill:'none',stroke:col(grid[i][Math.round(N/2)][2]),'stroke-width':1,'stroke-opacity':.8},s);el('path',{d:path(grid.map(function(r){return pr(nz(r[i][0],r[i][1],r[i][2]))})),fill:'none',stroke:col(grid[Math.round(N/2)][i][2]),'stroke-width':1,'stroke-opacity':.8},s)}
    var pp=P.map(function(p){return pr(nz(p[0],p[1],J(p[0],p[1])))});el('path',{d:path(pp),fill:'none',stroke:'#c9302c','stroke-width':2.2},s);pp.forEach(function(q){el('circle',{cx:q[0],cy:q[1],r:2.2,fill:'#c9302c'},s)});
    var o=pr(nz(wo[0],wo[1],c.jopt)),sp=[];for(var k=0;k<10;k++){var r=k%2?5:12,u=-Math.PI/2+k*Math.PI/5;sp.push([o[0]+r*Math.cos(u),o[1]+r*Math.sin(u)])}el('path',{d:path(sp)+'Z',fill:'#f2c200',stroke:'#16212b'},s);
    var ax1=pr([0,-1.35,-0.8]),ax2=pr([1.35,0,-0.8]),ax3=pr([-1,-1,1.05]);txt(s,ax1[0],ax1[1],'w1 '+c.f1.replace('_cm',''),{anchor:'middle',size:11,weight:700,fill:'#16212b'});txt(s,ax2[0],ax2[1],'w2 '+c.f2.replace('_cm',''),{anchor:'middle',size:11,weight:700,fill:'#16212b'});txt(s,ax3[0],ax3[1],'MSE',{anchor:'middle',size:11,weight:700,fill:'#16212b'});
    L.$('.out',e).innerHTML=ro([['('+wo[0].toFixed(1)+', '+wo[1].toFixed(1)+')','최적점 (w1, w2) · 별표'],[Math.round(c.jopt).toLocaleString('ko-KR'),'최저 MSE (g²)'],['1개','최저점 개수 — 아래로 볼록한 그릇']])+'<p class="note">그림을 끌어서 돌릴 수 있습니다. C는 바닥이 한 방향으로 길고 평평한 골짜기라 경로가 골짜기 바닥에서 천천히 움직입니다.</p>'}
  bindBtns(L.$$('.ctrl',e)[0],function(v){cs=v;draw()});bindSl(e,st,draw);
  var vz=L.$('.viz',e),drag=null;vz.addEventListener('pointerdown',function(ev){drag=[ev.clientX,ev.clientY,st.az,st.tilt]});window.addEventListener('pointerup',function(){drag=null});
  vz.addEventListener('pointermove',function(ev){if(!drag)return;st.az=Math.round(drag[2]+(ev.clientX-drag[0])*0.5);st.tilt=Math.max(5,Math.min(85,Math.round(drag[3]-(ev.clientY-drag[1])*0.3)));if(st.az>180)st.az-=360;if(st.az<-180)st.az+=360;
    ['az','tilt'].forEach(function(k){var i=L.$('input[data-k="'+k+'"]',e),o=L.$('[data-o="'+k+'"]',e);if(i)i.value=st[k];if(o)o.textContent=st[k]});draw()});
  draw()};

/* 공통 · 지식 그래프 보기 */
W.kgviz=function(e){var raw=document.getElementById(e.getAttribute('data-src')||'kg-raw');if(!raw)return;var G=JSON.parse(raw.textContent);var N=G.nodes,E=G.edges,ix={};N.forEach(function(n,i){ix[n.id]=i});
  var col={Topic:'#16212b',Concept:'#1e55c8',Method:'#13733a',Model:'#9b3fb5',Dataset:'#a35c00',Metric:'#c9302c',Tool:'#0b7a86'};
  var Wd=900,Hd=560,cx=Wd/2,cy=Hd/2,P=N.map(function(){return[cx,cy]}),nT=N.filter(function(n){return n.type==='Topic'}).length,idxMode=nT>=8;
  var order=['Topic','Concept','Method','Metric','Model','Tool','Dataset'],rest=N.map(function(n,i){return i}).filter(function(i){return i>0});
  rest.sort(function(a,b){return (order.indexOf(N[a].type)+1||9)-(order.indexOf(N[b].type)+1||9)||a-b});
  function ring(list,rx,ry,stagger){list.forEach(function(i,k){var th=-Math.PI/2+2*Math.PI*k/list.length,f=stagger&&k%2?0.74:1;P[i]=[cx+rx*f*Math.cos(th),cy+ry*f*Math.sin(th)]})}
  if(idxMode){ring(rest.filter(function(i){return N[i].type==='Topic'}),370,235,false);ring(rest.filter(function(i){return N[i].type!=='Topic'}),190,118,false)}
  else ring(rest,360,232,rest.length>11);
  var types=[];N.forEach(function(n){if(types.indexOf(n.type)<0)types.push(n.type)});
  H(e,'<div class="ctrl" role="group" aria-label="종류로 거르기"><button class="bt" data-t="" aria-pressed="true">전체</button>'+types.map(function(t){return '<button class="bt" data-t="'+t+'" aria-pressed="false"><span style="color:'+(col[t]||'#5b6874')+'">●</span> '+t+'</button>'}).join('')+'</div><div class="viz"></div><div class="out"><p class="note">노드를 누르면 정의와 연결이 여기에 나옵니다.</p></div>');
  var sel=null,ft='';
  function draw(){var s=L.svg(Wd,Hd,L.$('.viz',e)),nb={};if(sel!==null){nb[sel]=1;E.forEach(function(x){if(ix[x.s]===sel)nb[ix[x.o]]=1;if(ix[x.o]===sel)nb[ix[x.s]]=1})}
    E.forEach(function(x){var a=ix[x.s],b=ix[x.o];if(a===undefined||b===undefined)return;var on=sel===null||a===sel||b===sel;el('line',{x1:P[a][0],y1:P[a][1],x2:P[b][0],y2:P[b][1],stroke:on?'#9fb0c2':'#eef2f6','stroke-width':on?1.5:1},s);if(sel!==null&&on)txt(s,(P[a][0]+P[b][0])/2,(P[a][1]+P[b][1])/2-3,x.p,{anchor:'middle',size:10,fill:'#5b6874'})});
    N.forEach(function(n,i){var dim=(ft&&n.type!==ft&&i)||(sel!==null&&!nb[i]),g=el('g',{tabindex:0,role:'button','aria-label':n.label,style:'cursor:pointer',opacity:dim?.18:1},s);
      var w=Math.min(168,n.label.length*12.5+20);el('rect',{x:P[i][0]-w/2,y:P[i][1]-13,width:w,height:26,rx:13,fill:i?'#fff':'#16212b',stroke:col[n.type]||'#5b6874','stroke-width':i===sel?3:1.6},g);
      txt(g,P[i][0],P[i][1]+4,n.label.length>13?n.label.slice(0,12)+'…':n.label,{anchor:'middle',size:11.5,weight:700,fill:i?(col[n.type]||'#16212b'):'#fff'});
      function pick(){sel=sel===i?null:i;show();draw()}g.addEventListener('click',pick);g.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();pick()}})})}
  function show(){var o=L.$('.out',e);if(sel===null){o.innerHTML='<p class="note">노드를 누르면 정의와 연결이 여기에 나옵니다.</p>';return}var n=N[sel],rel=E.filter(function(x){return ix[x.s]===sel||ix[x.o]===sel}).map(function(x){return(N[ix[x.s]]||{}).label+' —'+x.p+'→ '+(N[ix[x.o]]||{}).label});
    o.innerHTML='<div class="solve"><b class="t">'+n.label+' · '+n.type+'</b><p>'+(n.def||'')+'</p><p class="note">'+rel.join('<br>')+'</p></div>'}
  L.$$('button[data-t]',e).forEach(function(b){b.addEventListener('click',function(){ft=b.getAttribute('data-t');L.$$('button[data-t]',e).forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});draw()})});draw()};
})(window.WIDGETS);
