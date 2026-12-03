/* ---------- 공용: 도우미 ---------- */
var LAB=(function(){
  var NS='http://www.w3.org/2000/svg';
  function $(s,r){return (r||document).querySelector(s)}
  function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
  function el(tag,attrs,parent){var e=document.createElementNS(NS,tag);for(var k in attrs)e.setAttribute(k,attrs[k]);if(parent)parent.appendChild(e);return e}
  function svg(w,h,parent){var s=el('svg',{viewBox:'0 0 '+w+' '+h,role:'img'});if(parent){parent.innerHTML='';parent.appendChild(s)}return s}
  function txt(s,x,y,t,o){o=o||{};var e=el('text',{x:x,y:y,'font-size':o.size||12,fill:o.fill||'#5b6874','text-anchor':o.anchor||'start','font-weight':o.weight||400,'font-family':'IBM Plex Sans KR,Malgun Gothic,sans-serif'},s);e.textContent=t;return e}
  function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
  function fmt(v,d){return Number(v).toLocaleString('ko-KR',{minimumFractionDigits:d||0,maximumFractionDigits:d||0})}
  function reduce(){try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}}
  /* 캐릭터 그림 */
  var MOOD={doc:{front:'e08',point:'e07',think:'e09',ok:'e10',verdict:'e18'},
    asst:{spark:'e01',point:'e07',report:'e07',firm:'e12',smile:'e13',soft:'e16',shock:'e24'},
    fly:{look:'e07',point:'e08',clip:'e10',coffee:'e13',arms:'e16',cry:'e21'},
    robo:{alert:'e04',huh:'e07',calc:'e09',happy:'e12',smile:'e13',blush:'e14',coin:'e16',meh:'e18',sigh:'e20'},
    sia:{point:'e07',explain:'e08',think:'e09',smile:'e13',soft:'e16',yawn:'e17'},
    moa:{relax:'e01',point:'e07',think:'e09',ok:'e10',cheer:'e12',smile:'e13',wow:'e19',cry:'e21'},
    x1:{think:'e09',smile:'e13',soft:'e16'},x2:{think:'e09',smile:'e13',soft:'e16'},
    x3:{spark:'e01',wow:'e04',think:'e09',smile:'e13',soft:'e16'}};
  function key(spec){var p=spec.split('_'),w=p[0],m=p[1]||'smile';var M=MOOD[w]||{};return w+'_'+(M[m]||m)}
  function paint(){var S=window.SPRITE||{};$$('img[data-sp]').forEach(function(i){var k=key(i.getAttribute('data-sp'));if(S[k])i.src=S[k]})}
  /* 확인 퀴즈 */
  function quiz(){$$('.quiz').forEach(function(q){var a=+q.getAttribute('data-a');$$('.opts button',q).forEach(function(b,i){b.addEventListener('click',function(){if(q.classList.contains('done'))return;q.classList.add('done');b.classList.add(i===a?'ok':'no');if(i!==a)$$('.opts button',q)[a].classList.add('ok');var s=$('.res',q);if(s)s.textContent=i===a?'맞았어요.':'다시 보면 좋아요.'})})})}
  /* 진행률 */
  function prog(){var p=$('#prog');if(!p)return;function f(){var h=document.documentElement;var v=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);p.style.width=(v*100).toFixed(1)+'%'}addEventListener('scroll',f,{passive:true});f()}
  /* 꾸러미 내려받기 */
  function dl(name,text,type){try{var b=new Blob([text],{type:type||'text/plain'});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)}catch(e){}}
  function kg(){var raw=$('#kg-raw');if(!raw)return;var G;try{G=JSON.parse(raw.textContent)}catch(e){return}
    var m=$('#kg-mount');if(m){var lab={};G.nodes.forEach(function(n){lab[n.id]=n.label});
      var h='<div class="tbl"><table><thead><tr><th>개념</th><th>종류</th><th>관계</th></tr></thead><tbody>';
      G.nodes.forEach(function(n){var rel=G.edges.filter(function(e){return e.s===n.id}).map(function(e){return e.p+' → '+(lab[e.o]||e.o)}).join('<br>');h+='<tr><td><b>'+n.label+'</b>'+(n.def?'<br><span class="note">'+n.def+'</span>':'')+'</td><td>'+n.type+'</td><td>'+(rel||'—')+'</td></tr>'});
      m.innerHTML=h+'</tbody></table></div>'}
    var x=$('#export-mount');if(x){x.innerHTML='<div class="ex-btns"><button class="bt" data-x="json">지식 그래프 JSON</button><button class="bt" data-x="csv">노드·관계 CSV</button><button class="bt" data-x="ttl">온톨로지 Turtle</button><button class="bt" data-x="bib">서지 BibTeX</button></div><p class="note">Zotero(BibTeX)·Protégé(Turtle)·Neo4j·Gephi(CSV)에서 열 수 있습니다. 내려받기만 하고 저장 공간은 쓰지 않습니다.</p>';
      $$('button',x).forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-x'),id=G.page;
        if(k==='json')dl(id+'_kg.json',JSON.stringify(G,null,2),'application/json');
        if(k==='csv'){var c='id,label,type\n'+G.nodes.map(function(n){return n.id+',"'+n.label+'",'+n.type}).join('\n')+'\n\nsource,predicate,target\n'+G.edges.map(function(e){return e.s+','+e.p+','+e.o}).join('\n');dl(id+'_kg.csv',c,'text/csv')}
        if(k==='ttl'){var t='@prefix lab: <https://adminmrobo.github.io/ml_project_lab/onto#> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n\n';G.nodes.forEach(function(n){t+='<'+n.id+'> a lab:'+n.type+' ; rdfs:label "'+n.label+'"@ko .\n'});G.edges.forEach(function(e){t+='<'+e.s+'> lab:'+e.p.replace(/\s+/g,'_')+' <'+e.o+'> .\n'});dl(id+'.ttl',t,'text/turtle')}
        if(k==='bib'){var r=G.cite,b='@misc{'+id+',\n  author = {안상선},\n  title = {'+r.title+'},\n  year = {2026},\n  howpublished = {\\url{'+r.url+'}},\n  note = {기계학습 프로젝트 AI 소프트웨어 연구소, CC BY-NC 4.0}\n}\n';(G.refs||[]).forEach(function(x){b+='\n@misc{'+x.key+x.year+',\n  author = {'+x.author+'},\n  title = {'+x.title+'},\n  year = {'+x.year+'},\n  howpublished = {'+x.venue+'}\n}\n'});dl(id+'.bib',b,'text/plain')}})})}}
  function boot(){paint();quiz();prog();kg();var W=window.WIDGETS||{};$$('[data-w]').forEach(function(e){var f=W[e.getAttribute('data-w')];if(f){try{f(e)}catch(err){e.insertAdjacentHTML('beforeend','<p class="note">실험 패널을 불러오지 못했습니다.</p>')}}})}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
  return {$:$,$$:$$,el:el,svg:svg,txt:txt,rng:rng,fmt:fmt,reduce:reduce,key:key,paint:paint};
})();
