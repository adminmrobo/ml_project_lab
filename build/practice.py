# -*- coding: utf-8 -*-
# B1 지하 실전 연습장 — 생선가게 · 부품 공장 · 어장
import os, json
import gen
from gen import head, footer, talk, img, esc, collect_specs, sprite_js, data_js, CORE, WJS, WJS2, kg_block, jsonld, BASE, ROOT, make_cover

PJS = r'''
/* ---------- 실전 연습장 장면 ---------- */
(function(){
var L=LAB,U=WIDGETS._util,el=L.el,txt=L.txt;
function say(spec,name,cls,t){return '<div class="say"><img data-sp="'+spec+'" alt="'+name+'" width="56" height="56"><div class="bub"><span class="who '+cls+'">'+name+'</span><p>'+t+'</p></div></div>'}
function mission(list){return '<div class="tbl"><table><tr><th>미션</th><th>판정</th></tr>'+list.map(function(m){return '<tr><td>'+m[0]+'</td><td>'+(m[2]?(m[1]?'<b style="color:#13733a">통과</b>':'<span style="color:#5b6874">아직</span>'):'<span style="color:#5b6874">조작 전</span>')+'</td></tr>'}).join('')+'</table></div>'}
var W=window.WIDGETS;
var LOO={};
/* 생선가게: K 고르기 */
W.p_fish=function(e){var F=D().FISH.filter(function(r){return r[0]===0||r[0]===4}),X=F.map(function(r){return[r[2],r[1]]}),y=F.map(function(r){return r[0]===0?1:0}),S=U.scaler(X),Z=X.map(S.t),k=5,touched=false,seen={};
  function D(){return window.DATA}
  function acc(k,train){var c=0;Z.forEach(function(z,i){var nb;if(train){nb=U.nearest(Z,z,k)}else{var Zo=Z.filter(function(_,j){return j!==i}),yo=y.filter(function(_,j){return j!==i});nb=U.nearest(Zo,z,k).map(function(j){return yo[j]});var v=0;nb.forEach(function(t){v+=t});if((v*2>k?1:0)===y[i])c++;return}var v=0;nb.forEach(function(j){v+=y[j]});if((v*2>k?1:0)===y[i])c++});return c/Z.length}
  var ks=[1,3,5,7,9,11,15,21,31,45],tr=ks.map(function(k){return acc(k,true)}),lo=ks.map(function(k){return acc(k,false)});
  e.innerHTML='<div class="ctrl"><label>물어볼 이웃 수 K <input type="range" min="0" max="9" step="1" value="2"> <b class="kv"></b></label></div><div class="viz"></div><div class="out"></div>';
  function draw(){var s=L.svg(640,260,L.$('.viz',e)),X0=56,Y0=14,Wd=560,Hd=190,ax=function(i){return X0+20+i*(Wd-40)/9},ay=function(v){return Y0+Hd-(v-0.6)/(1.02-0.6)*Hd};
    el('rect',{x:X0,y:Y0,width:Wd,height:Hd,fill:'#fff',stroke:'#d5dbe2'},s);[0.6,0.7,0.8,0.9,1.0].forEach(function(v){el('line',{x1:X0,x2:X0+Wd,y1:ay(v),y2:ay(v),stroke:'#eef2f6'},s);txt(s,X0-6,ay(v)+4,(v*100).toFixed(0)+'%',{anchor:'end',size:11})});
    ks.forEach(function(v,i){txt(s,ax(i),Y0+Hd+16,'K='+v,{anchor:'middle',size:11})});txt(s,X0+Wd/2,Y0+Hd+34,'K (물어볼 이웃 수)',{anchor:'middle',size:12});
    ['#a35c00','#1e55c8'].forEach(function(c,j){var arr=j?lo:tr,d='';arr.forEach(function(v,i){d+=(i?'L':'M')+ax(i)+' '+ay(v);el('circle',{cx:ax(i),cy:ay(v),r:ks[i]===k?6:3.5,fill:c},s)});el('path',{d:d,fill:'none',stroke:c,'stroke-width':2,'stroke-dasharray':j?'':'5 4'},s)});
    txt(s,612,30,'점선 = 훈련 데이터로 채점 · 실선 = 하나 빼고 채점(처음 보는 생선)',{anchor:'end',size:11.5,fill:'#16212b'});
    var i=ks.indexOf(k),best=ks[lo.indexOf(Math.max.apply(null,lo))];seen[k]=1;
    var m1=touched&&k===best,m2=touched&&seen[1]===1,m3=touched&&Object.keys(seen).length>=4;
    L.$('.kv',e).textContent=k;
    L.$('.out',e).innerHTML=U.ro([[(tr[i]*100).toFixed(1)+'%','훈련 데이터로 채점'],[(lo[i]*100).toFixed(1)+'%','하나 빼고 채점(처음 보는 생선)',k===best?'good':''],[((1-35/91)*100).toFixed(1)+'%','전부 농어라고 찍기']])
      +'<div class="talk">'+(k===1?say('robo_happy','주판봇','w-robo','K=1, 훈련 점수 100%! 완벽한 판별기입니다!'):say('robo_calc','주판봇','w-robo','K='+k+'로 가 볼까요? 숫자가 꽤 좋아 보입니다.'))
      +say('fly_point','초파리 연구원','w-fly',k===1?'훈련 점수 100%는 자기 자신을 이웃으로 센 거야. 실선을 봐.':'실선(처음 보는 생선) 기준으로 비교해.')
      +say('asst_report','조수 하루','w-asst','처음 보는 생선 기준 정확도는 '+(lo[i]*100).toFixed(1)+'%예요.')
      +say('doc_think','박사','w-doc',k===best?'좋습니다. 처음 보는 데이터 기준으로 가장 높은 K를 골랐어요.':'K를 바꿔 가며 실선이 가장 높은 곳을 찾아보세요.')+'</div>'
      +mission([['① 처음 보는 생선 기준 정확도가 가장 높은 K를 찾기',m1,touched],['② K=1의 함정 보기: 훈련 100% vs 처음 보는 생선',m2,touched],['③ K를 네 가지 이상 바꿔 보고 결론이 유지되는지 확인',m3,touched]]);L.paint()}
  L.$('input',e).addEventListener('input',function(){touched=true;k=ks[+this.value];draw()});draw()};
/* 부품 공장: 문턱값과 손실 */
W.p_factory=function(e){var Q=U.partsXY(),t=2.5,touched=false,seen={};
  e.innerHTML='<div class="ctrl"><label>불량 판정 문턱(이탈도) <input type="range" min="0.3" max="4" step="0.02" value="2.5"> <b class="tv"></b></label></div><div class="viz"></div><div class="out"></div>';
  function cost(t){var m=0,o=0;Q.dev.forEach(function(d,i){if(Q.y[i]&&d<=t)m++;if(!Q.y[i]&&d>t)o++});return[m,o,m*10+o]}
  function draw(){var s=L.svg(640,240,L.$('.viz',e)),A=U.axes(s,56,14,560,170,'문턱 (이탈도)','부품 건수',[0.3,4],[0,40]),dm='',dov='';
    for(var v=0.3;v<=4.0001;v+=0.02){var c=cost(v);dm+=(v<0.31?'M':'L')+A.x(v)+' '+A.y(c[0]);dov+=(v<0.31?'M':'L')+A.x(v)+' '+A.y(c[1])}
    el('path',{d:dm,fill:'none',stroke:'#c9302c','stroke-width':2.5},s);el('path',{d:dov,fill:'none',stroke:'#a35c00','stroke-width':2.5},s);
    el('line',{x1:A.x(t),x2:A.x(t),y1:14,y2:184,stroke:'#1e55c8','stroke-width':2,'stroke-dasharray':'5 4'},s);
    txt(s,612,30,'빨강 = 놓친 불량 · 주황 = 과잉 폐기',{anchor:'end',size:12,fill:'#16212b'});
    var c=cost(t);seen[c[0]>0?'miss':c[1]>0?'over':'zero']=1;
    var m1=touched&&c[2]===0,m2=touched&&seen.miss&&seen.over,m3=touched&&seen.zero&&Object.keys(seen).length===3;
    L.$('.tv',e).textContent=t.toFixed(2);
    L.$('.out',e).innerHTML=U.ro([[c[0]+'건','놓친 불량 (1건 = 10점)',c[0]?'bad':'good'],[c[1]+'건','과잉 폐기 (1건 = 1점)',c[1]?'bad':''],[c[2]+'점','손실 점수',c[2]?'bad':'good']])
      +'<div class="talk">'+say(c[0]?'robo_coin':'robo_smile','주판봇','w-robo',c[0]?'문턱을 높이면 멀쩡한 부품을 덜 버립니다! 이익!':'놓친 불량이 0이네요. 이제 버리는 부품만 줄이면 되겠어요.')
      +say(c[0]?'fly_cry':'fly_clip','초파리 연구원','w-fly',c[0]?'놓친 불량 '+c[0]+'건이 고객에게 갔어. 한 건이 10점이야.':'과잉 폐기 '+c[1]+'건. 정상 무리의 최댓값 위로 문턱을 올려 봐.')
      +say('asst_report','조수 하루','w-asst','지금 손실 점수는 '+c[2]+'점이에요.')
      +say('doc_think','박사','w-doc',c[2]===0?'손실 0. 정상 무리 최댓값(1.08)과 불량 무리 최솟값(2.00) 사이 어디에 두어도 결과가 같습니다.':'놓침과 과잉 폐기의 값이 다르다는 점을 기억하세요.')+'</div>'
      +mission([['① 손실 점수 0점인 문턱 찾기',m1,touched],['② 함정 관찰: 놓친 불량이 생기는 문턱과 과잉 폐기가 생기는 문턱을 모두 보기',m2,touched],['③ 0점 구간 안에서 문턱을 옮겨도 결과가 유지되는지 확인',m3,touched]]);L.paint()}
  L.$('input',e).addEventListener('input',function(){touched=true;t=+this.value;draw()});draw()};
/* 어장: 무리 수 고르기 */
W.p_sea=function(e){var Q=U.fishZ(),k=2,touched=false,seen={},R={};for(var kk=2;kk<=7;kk++){var r=U.kmFit(Q.Z,kk);R[kk]={r:r,s:U.silh(Q.Z,r.a)}}
  var best=2;for(var kk=3;kk<=7;kk++)if(R[kk].s>R[best].s)best=kk;
  e.innerHTML='<div class="ctrl"><label>무리 수 k <input type="range" min="2" max="7" step="1" value="2"> <b class="kv"></b></label></div><div class="viz"></div><div class="out"></div>';
  function draw(){var r=R[k].r,s=L.svg(640,280,L.$('.viz',e)),A=U.axes(s,56,14,560,210,'길이 (표준화)','높이 (표준화)',[-2.2,3.2],[-2,2.6]);
    var C=['#1e55c8','#c9302c','#13733a','#a35c00','#9b3fb5','#0b7a86','#5b6874'];Q.Z.forEach(function(z,i){el('circle',{cx:A.x(z[0]),cy:A.y(z[1]),r:4,fill:C[r.a[i]],opacity:.8},s)});
    seen[k]=1;var m1=touched&&k===best,m2=touched&&seen[7]&&seen[best],m3=touched&&Object.keys(seen).length>=5;
    L.$('.kv',e).textContent=k;
    L.$('.out',e).innerHTML=U.ro([[r.sse.toFixed(1),'무리 안 흩어짐(SSE)'],[R[k].s.toFixed(3),'실루엣 점수',k===best?'good':'']])
      +'<div class="talk">'+say(k>=6?'robo_happy':'robo_calc','주판봇','w-robo',k>=6?'무리를 늘리니 SSE가 '+r.sse.toFixed(1)+'까지 줄었어요! 최고!':'무리를 더 늘리면 SSE가 더 줄 텐데요?')
      +say('x2_think','X2','w-x2','실루엣 점수를 같이 봐. 지금 '+R[k].s.toFixed(3)+'이야.')
      +say('doc_think','박사','w-doc',k===best?'이 축과 이 방법에서는 실루엣이 가장 높은 k입니다. 다만 k=2·7과 차이가 작아요. 업무에서 몇 무리가 쓸모 있는지도 함께 정합니다.':'SSE는 k를 늘리면 늘 줄어듭니다. 갈림 정도를 함께 보세요.')+'</div>'
      +mission([['① 실루엣 점수가 가장 높은 k 찾기',m1,touched],['② 함정 관찰: SSE가 가장 작은 k=7과 비교하기',m2,touched],['③ k를 다섯 가지 이상 바꿔 보고 결론 확인',m3,touched]]);L.paint()}
  L.$('input',e).addEventListener('input',function(){touched=true;k=+this.value;draw()});draw()};
})();
'''

SCENES = [
 ('fish', '생선가게 — 판별기의 K 고르기', '도미 35마리와 농어 56마리. 손님이 가져온 생선을 판별기가 맞혀야 합니다. 몇 마리 이웃에게 물어볼지(K)를 정하세요. 훈련 점수와 “하나 빼고 채점(처음 보는 생선)” 점수를 함께 봅니다.', 'p_fish', [('2F 지도학습: KNN', '../floors/f02_supervised_classification_regression.html'), ('4F 교차검증', '../floors/f04_features_cross_validation.html')]),
 ('factory', '부품 공장 — 불량 판정 문턱과 손실', '부품 90개(불량 36개). 놓친 불량은 고객에게 가서 1건에 10점, 멀쩡한 부품을 버리면 1건에 1점의 손실입니다. 이탈도 문턱을 정해 손실 점수를 최소로 만드세요.', 'p_factory', [('3F 성적표 읽기', '../floors/f03_model_evaluation.html'), ('5F 나무의 첫 질문', '../floors/f05_logistic_decision_tree.html')]),
 ('sea', '어장 — 이름표 없이 몇 무리로 묶을까', '생선 159마리의 이름표를 덮었습니다. 길이·높이(표준화)로 무리를 나눕니다. 흩어짐(SSE)과 실루엣 점수를 함께 보고 k를 정하세요.', 'p_sea', [('10F 비지도 학습', '../floors/f10_unsupervised_kmeans_pca.html'), ('13F 총정리', '../floors/f13_supervised_unsupervised_perceptron.html')]),
]


def build():
    os.makedirs(ROOT + '/practice', exist_ok=True)
    url = BASE + 'practice/index.html'
    title = 'B1 지하 실전 연습장 · 기계학습 프로젝트 AI 소프트웨어 연구소'
    desc = '배운 것을 가상 사업장(생선가게·부품 공장·어장)에서 직접 운영해 보는 연습장. K 고르기, 문턱값과 손실, 무리 수 고르기 미션을 자동 판정합니다.'
    h = head(title, desc, url, BASE + 'assets/img/og/cover_practice.png', jsonld(title, url, desc, ['KNN', '문턱값', 'K-평균']))
    h += '<body><div id="prog"></div><nav class="top"><a class="brand" href="../index.html"><span class="hex">B1</span>기계학습 프로젝트 연구소</a><div class="links">%s<a href="#wrap">마무리</a></div></nav>' % ''.join('<a href="#%s">%s</a>' % (k, t.split(' — ')[0]) for k, t, *_ in SCENES)
    h += '<figure class="cover"><img class="cv" src="../assets/img/cover_practice.webp" alt="지하 실전 연습장 — 생선가게·부품 공장·어장에서 연구소 식구들이 미션을 푸는 표지" width="1600" height="900"><figcaption class="cover-chip">B1 · 마지막 장 · 실전 연습장</figcaption></figure>'
    h += '<main class="wrap"><header class="hero"><div class="kicker">마지막 장 · 실전 연습장</div><h1>지하 실전 연습장</h1><p class="question">손잡이를 직접 돌려, 배운 판단을 가상 사업장에서 운영해 봅니다.</p>'
    h += talk([('doc_front', '지하 연습장입니다. 장면마다 미션이 셋, 조작하면 자동으로 판정됩니다.'), ('x3_wow', '버튼부터 눌러 볼게요! 아, 이번엔 손잡이네요.'), ('fly_clip', '미션 ②는 늘 함정이야. 함정을 직접 밟아 봐야 기억에 남아.')])
    h += '<div class="first"><h3>처음 오신 분께 — 이 연습장을 3줄로</h3><ol><li><b>무엇을</b> · 생선가게·부품 공장·어장 세 장면에서 K, 문턱값, 무리 수를 직접 정합니다.</li><li><b>왜 중요한가</b> · 같은 데이터에서도 “무엇을 기준으로 고르나”에 따라 결론이 바뀝니다.</li><li><b>업무에서는</b> · 고른 값을 “처음 보는 데이터 기준”으로 설명할 수 있어야 보고서가 됩니다.</li></ol><p class="note">숫자는 강의 데이터로 브라우저에서 계산한 교육용 결과이며, 경영·투자 권고가 아닙니다. 기록은 저장하지 않습니다.</p></div></header>'
    for k, t, d, w, back in SCENES:
        h += '<section class="level" id="%s"><h2>%s</h2><div class="solve"><b class="t">상황</b><p>%s</p></div><div class="panel"><p class="ptitle">조작판 · 성적표 · 대사 · 미션</p><div data-w="%s"></div></div><p class="note">배운 곳 다시 보기 · %s</p></section>' % (k, esc(t), esc(d), w, ' · '.join('<a href="%s">%s</a>' % (u, esc(n)) for n, u in back))
    h += '<section class="level" id="wrap"><h2>마무리 — 세 장면이 함께 묻는 질문</h2><p>K, 문턱, 무리 수는 모두 “사람이 정하는 값”입니다. 세 장면 모두 <b>보기 좋은 숫자(훈련 점수, 정확도, SSE)</b>와 <b>처음 보는 데이터·업무 비용·갈림 정도</b> 사이에서 무엇을 기준으로 고를지를 물었습니다. 기준을 먼저 정하고, 그 기준으로 고른 값을 보고서에 씁니다.</p><div class="limit"><b class="t">모형의 한계</b><p>세 장면은 작은 강의 데이터와 단순한 규칙(하나 빼고 채점, 단순한 첫 중심)을 썼습니다. 실제 업무에서는 층화 교차검증, 여러 번의 초기화, 실제 비용 자료가 필요합니다.</p></div>'
    h += '<div class="navfl"><a href="../floors/f13_supervised_unsupervised_perceptron.html">← 13F 총정리</a><a href="../index.html">건물 안내도</a><span></span></div></section></main>'
    G = {'version': '1.0', 'page': 'mlproj_practice', 'domain': ['ml'], 'nodes': [{'id': 'lab:practice/ml-project-b1', 'label': 'B1 지하 실전 연습장', 'type': 'Practice', 'def': '세 장면 미션'}, {'id': 'lab:concept/KNN', 'label': 'KNN', 'type': 'Model', 'def': '가까운 K개 이웃의 다수결'}, {'id': 'lab:concept/문턱값', 'label': '문턱값', 'type': 'Concept', 'def': '판정을 가르는 기준값'}, {'id': 'lab:concept/K-평균', 'label': 'K-평균', 'type': 'Model', 'def': '중심을 옮겨 가며 묶는 군집'}],
         'edges': [{'s': 'lab:practice/ml-project-b1', 'p': '연습', 'o': x} for x in ('lab:concept/KNN', 'lab:concept/문턱값', 'lab:concept/K-평균')], 'cite': {'title': 'B1 지하 실전 연습장', 'url': url}}
    h += '<div class="wrap">' + kg_block(G) + '</div>' + footer()
    specs = collect_specs(h) | {'robo_happy', 'robo_calc', 'robo_coin', 'robo_smile', 'fly_point', 'fly_cry', 'fly_clip', 'asst_report', 'doc_think', 'x2_think'}
    h += '<script>%s\n%s\n%s\n%s\n%s</script></body></html>' % (sprite_js(specs), data_js(['knn', 'thr']), CORE, WJS + WJS2, PJS)
    open(ROOT + '/practice/index.html', 'w', encoding='utf-8').write(h)
    make_cover(0, '지하 실전 연습장 — 생선가게 · 부품 공장 · 어장', '미션 · 자동 판정', ['robo_happy', 'fly_clip', 'asst_report', 'x3_wow'], ROOT + '/assets/img/cover_practice.webp', ROOT + '/assets/img/og/cover_practice.png')
    print('practice built')


if __name__ == '__main__':
    gen.build(); build()
