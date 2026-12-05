/* ══ 움직이는 화면 모듈 ══
   LineSim — 공정 라인 동적 대시보드(재공 쌓임 · 처리량 · 가동률 게이지)
   AIDemo  — 생성형 AI 예시 출력 화면(픽셀 창 · 타자 애니메이션 · 비교 탭)
   둘 다 data-cfg(JSON)로 설정하고, 화면에 보일 때만 움직인다. */
(function(){'use strict';
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var esc=function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
function seen(el,cb){if(!('IntersectionObserver' in window)){cb(true);return;} new IntersectionObserver(function(es){es.forEach(function(e){cb(e.isIntersecting);});},{threshold:.15}).observe(el);}
function fmt(n,d){return (Math.round(n*Math.pow(10,d||0))/Math.pow(10,d||0)).toLocaleString('ko-KR');}

/* ── 공정 라인 시뮬레이션 ── */
function LineSim(el){
  var C=JSON.parse(el.dataset.cfg), N=C.st.length, base=C.st.map(function(s){return {ct:s.ct,up:s.up==null?100:s.up};});
  var WARM=C.warm||900, S, simT, out, hist, running=false, vis=false, speed=C.speed||60, lastOut=[];
  var h=['<div class="ls-top"><span class="ls-badge">공정 라인 시뮬레이터</span><span class="ls-clock" data-k="clock">0분</span>',
    '<div class="ls-ctl"><button type="button" class="bt primary" data-k="play">▶ 돌리기</button><button type="button" class="bt" data-k="reset">처음으로</button>',
    '<label class="ls-spd">빠르기 <select data-k="spd"><option value="30">×30</option><option value="60">×60</option><option value="180">×180</option></select></label></div></div>',
    '<div class="ls-line">'];
  C.st.forEach(function(s,i){
    if(i>0)h.push('<div class="ls-buf" data-b="'+i+'"><div class="ls-stack"></div><b>0</b><small>재공</small></div>');
    h.push('<div class="ls-st" data-s="'+i+'"><div class="ls-name">'+esc(s.name)+'</div><div class="ls-mach"><i class="ls-item"></i><div class="ls-prog"><s></s></div></div>',
      '<label>사이클 타임 <b data-v="ct">'+s.ct+'초</b><input type="range" min="'+Math.max(5,Math.round(s.ct*.3))+'" max="'+Math.round(Math.max(s.ct*1.6,60))+'" value="'+s.ct+'" data-c="ct"></label>',
      (C.uptime?'<label>가동률 <b data-v="up">'+base[i].up+'%</b><input type="range" min="50" max="100" value="'+base[i].up+'" data-c="up"></label>':''),
      '<div class="ls-util"><span>바쁨</span><i><s></s></i><b>0%</b></div></div>');
  });
  h.push('<div class="ls-sink"><div class="ls-box">📦</div><b data-k="out">0</b><small>완성</small></div></div>');
  h.push('<div class="ls-kpi"><div><span>시간당 생산(측정)</span><b data-k="tph">–</b></div><div><span>시간당 생산(계산 상한)</span><b data-k="cap">–</b></div><div><span>라인 안 재공 합계</span><b data-k="wip">0</b></div><div><span>지금 병목</span><b data-k="bn">–</b></div></div>');
  h.push('<div class="ls-chart"><svg viewBox="0 0 300 70" preserveAspectRatio="none" aria-hidden="true"><polyline data-k="pl" fill="none" stroke="#1e55c8" stroke-width="2" points=""/><line data-k="capl" x1="0" x2="300" stroke="#c0392b" stroke-dasharray="4 3" stroke-width="1"/></svg><span>시간당 생산 추이 · 빨간 점선 = 계산 상한</span></div>');
  if(C.presets)h.push('<div class="ls-pre">'+C.presets.map(function(p,i){return '<button type="button" class="bt" data-p="'+i+'">'+esc(p.label)+'</button>';}).join('')+'</div>');
  h.push('<p class="ls-say" data-k="say" aria-live="polite"></p>');
  el.innerHTML=h.join('');
  var q=function(s){return el.querySelector(s);}, st=[].slice.call(el.querySelectorAll('.ls-st')), bf=[].slice.call(el.querySelectorAll('.ls-buf'));
  function eff(i){return S[i].ct/(S[i].up/100);}
  function reset(keep){
    if(!keep)S=base.map(function(b){return {ct:b.ct,up:b.up};});
    S.forEach(function(s,i){s.rem=0;s.busy=false;s.busyT=0;s.down=0;s.q=(i===0)?Infinity:(C.wip&&C.wip[i]||0);});
    simT=0;out=0;hist=[];lastOut=[];
    st.forEach(function(e,i){e.querySelector('[data-c=ct]').value=S[i].ct; e.querySelector('[data-v=ct]').textContent=S[i].ct+'초'; var u=e.querySelector('[data-c=up]'); if(u){u.value=S[i].up; e.querySelector('[data-v=up]').textContent=S[i].up+'%';}});
    draw();
  }
  function step(dt){ // dt: 시뮬레이션 초
    var k=0;
    while(dt>0&&k<4000){k++; var d=Math.min(dt,1); dt-=d; simT+=d;
      for(var i=N-1;i>=0;i--){var s=S[i];
        if(s.down>0){s.down-=d; s.busyT+=d; continue;}
        if(!s.busy&&s.q>0){s.busy=true; s.q-=1; s.rem=s.ct*(0.9+Math.random()*0.2);}
        if(s.busy){s.busyT+=d; s.rem-=d;
          if(s.rem<=0){s.busy=false; if(i<N-1)S[i+1].q+=1; else {out+=1; if(simT>WARM)lastOut.push(simT);}
            if(s.up<100&&Math.random()<0.3)s.down=s.ct*(100/s.up-1)/0.3*(0.7+Math.random()*0.6);}}
      }
    }
    while(lastOut.length&&lastOut[0]<simT-1800)lastOut.shift();
  }
  function tph(){var w=Math.min(simT-WARM,1800); return w<300?null:lastOut.length*3600/w;}
  function draw(){
    var bi=0; for(var i=1;i<N;i++)if(eff(i)>eff(bi))bi=i;
    var cap=3600/eff(bi);
    st.forEach(function(e,i){var s=S[i]; e.classList.toggle('bn',i===bi); e.classList.toggle('down',s.down>0);
      e.querySelector('.ls-prog s').style.width=(s.busy?Math.max(0,Math.min(100,100*(1-s.rem/s.ct))):0)+'%';
      e.querySelector('.ls-item').style.opacity=s.busy?1:.15;
      var u=simT>0?s.busyT/simT:0; e.querySelector('.ls-util s').style.width=Math.round(u*100)+'%'; e.querySelector('.ls-util b').textContent=Math.round(u*100)+'%';
      e.querySelector('.ls-util s').style.background=u>.9?'#c0392b':(u>.7?'#a35c00':'#0b7a86');});
    var wip=0;
    bf.forEach(function(b,j){var n=Math.round(S[j+1].q); wip+=n; b.querySelector('b').textContent=n; b.classList.toggle('hot',n>=8);
      var m=Math.min(n,24),t=''; for(var x=0;x<m;x++)t+='<i></i>'; b.querySelector('.ls-stack').innerHTML=t+(n>24?'<em>+'+(n-24)+'</em>':'');});
    var r=tph();
    q('[data-k=clock]').textContent='공장 시간 '+fmt(simT/60)+'분';
    q('[data-k=out]').textContent=out; q('[data-k=wip]').textContent=wip+'개';
    q('[data-k=tph]').textContent=r==null?'라인 데우는 중…':fmt(r,1)+'개';
    q('[data-k=cap]').textContent=fmt(cap,1)+'개'; q('[data-k=bn]').textContent=C.st[bi].name;
    if(simT>0&&Math.floor(simT/60)!==(hist.length?hist[hist.length-1][0]:-1)&&r!=null)hist.push([Math.floor(simT/60),r]);
    if(hist.length>120)hist.shift();
    var mx=Math.max(cap*1.4,10), pts=hist.map(function(p,i){return (i/(Math.max(hist.length-1,1))*300).toFixed(1)+','+(70-p[1]/mx*66).toFixed(1);}).join(' ');
    q('[data-k=pl]').setAttribute('points',pts); var cy=(70-cap/mx*66).toFixed(1); q('[data-k=capl]').setAttribute('y1',cy); q('[data-k=capl]').setAttribute('y2',cy);
    var sayt=('지금 병목은 <b>'+esc(C.st[bi].name)+'</b>입니다. 그 앞에 재공이 쌓이고, 라인 전체는 시간당 약 '+fmt(cap,1)+'개를 넘지 못합니다.');
    var big=0,bj=-1; bf.forEach(function(b,j){var n=S[j+1].q; if(n>big){big=n;bj=j;}});
    if(big>=8)sayt+=' 재공이 가장 많이 쌓인 곳은 <b>'+esc(C.st[bj+1].name)+'</b> 앞('+Math.round(big)+'개)입니다.';
    q('[data-k=say]').innerHTML=sayt;
  }
  var last=0;
  function loop(t){ if(running&&vis){var dt=Math.min(.1,(t-(last||t))/1000); step(dt*speed); draw();} last=t; requestAnimationFrame(loop);}
  function setRun(v){running=v; q('[data-k=play]').textContent=v?'❚❚ 멈추기':'▶ 돌리기';}
  q('[data-k=play]').onclick=function(){setRun(!running);};
  q('[data-k=reset]').onclick=function(){reset(); setRun(false);};
  q('[data-k=spd]').value=String(speed); q('[data-k=spd]').onchange=function(){speed=+this.value;};
  st.forEach(function(e,i){[].forEach.call(e.querySelectorAll('input'),function(inp){inp.oninput=function(){S[i][inp.dataset.c]=+inp.value; e.querySelector('[data-v='+inp.dataset.c+']').textContent=inp.value+(inp.dataset.c==='ct'?'초':'%'); hist=[]; lastOut=[]; draw();};});});
  if(C.presets)[].forEach.call(el.querySelectorAll('[data-p]'),function(b){b.onclick=function(){var p=C.presets[+b.dataset.p]; S=base.map(function(x,i){return {ct:Math.round(x.ct*(p.ct&&p.ct[i]!=null?p.ct[i]:1)),up:Math.min(100,Math.round(x.up+(p.up&&p.up[i]||0)))};}); reset(true); setRun(true);};});
  S=base.map(function(b){return {ct:b.ct,up:b.up};}); reset(true);
  if(RM){step(3600); draw();}
  seen(el,function(v){vis=v; if(v&&!running&&!RM&&simT===0)setRun(true);});
  requestAnimationFrame(loop);
  el._sim={step:function(s){step(s);draw();},state:function(){return {S:S,out:out,simT:simT,tph:tph()};}};
}

/* ── 생성형 AI 예시 출력 ── */
function md(t){ // 아주 작은 표기: **굵게**, - 목록, | 표 |, 빈 줄 = 문단
  var L=String(t).split('\n'),o=[],ul=false,tb=false;
  function inl(s){return esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/`(.+?)`/g,'<code>$1</code>');}
  L.forEach(function(l){
    if(/^\|/.test(l)){ if(/^\|[\s:|-]+$/.test(l))return;
      if(!tb){o.push('<table>');tb=true;} var c=l.replace(/^\||\|$/g,'').split('|'); o.push('<tr>'+c.map(function(x){return '<td>'+inl(x.trim())+'</td>';}).join('')+'</tr>'); return;}
    if(tb){o.push('</table>');tb=false;}
    if(/^[-•] /.test(l)){if(!ul){o.push('<ul>');ul=true;} o.push('<li>'+inl(l.slice(2))+'</li>'); return;}
    if(ul){o.push('</ul>');ul=false;}
    if(/^#+ /.test(l)){o.push('<p class="ad-h">'+inl(l.replace(/^#+ /,''))+'</p>');return;}
    if(l.trim())o.push('<p>'+inl(l)+'</p>');
  });
  if(ul)o.push('</ul>'); if(tb)o.push('</table>'); return o.join('');
}
function turnHTML(t){
  if(t.role==='user')return '<div class="ad-u"><span class="ad-who">나</span><div class="ad-b">'+md(t.text)+'</div></div>';
  var inner=t.text?md(t.text):'';
  if(t.slides)inner+='<div class="ad-slides">'+t.slides.map(function(s,i){return '<div class="ad-slide"><small>'+(i+1)+'</small><b>'+esc(s[0])+'</b><p>'+esc(s[1])+'</p></div>';}).join('')+'</div>';
  if(t.img)inner+='<figure class="ad-img"><img src="'+esc(t.img)+'" alt="'+esc(t.alt||'')+'" loading="lazy"></figure>';
  return '<div class="ad-a"><span class="ad-who">AI</span><div class="ad-b">'+inner+'</div></div>';
}
function AIDemo(el){
  var C=JSON.parse(el.dataset.cfg), runs=C.runs||[{label:'',turns:C.turns}], cur=0, played={}, vis=false, timer=null;
  var tabs=runs.length>1?'<div class="ad-tabs" role="tablist">'+runs.map(function(r,i){return '<button type="button" role="tab" class="ad-tab" data-i="'+i+'" aria-selected="'+(i===0)+'">'+esc(r.label)+'</button>';}).join('')+'</div>':'';
  el.innerHTML='<div class="ad-win"><div class="ad-bar"><i></i><i></i><i></i><span>'+esc(C.title||'생성형 AI 대화')+'</span><em class="ad-tag">예시 출력</em></div>'+tabs+'<div class="ad-body" aria-live="polite"></div>'+
    '<div class="ad-foot"><button type="button" class="bt" data-k="replay">↻ 다시 보기</button><span>'+esc(C.note||'예시 출력입니다. 같은 지시문이라도 도구와 실행마다 결과가 달라집니다.')+'</span></div></div>';
  var body=el.querySelector('.ad-body');
  function show(i,anim){
    cur=i; clearTimeout(timer); [].forEach.call(el.querySelectorAll('.ad-tab'),function(b){b.setAttribute('aria-selected',String(+b.dataset.i===i));});
    var T=runs[i].turns; body.innerHTML='';
    if(!anim||RM){body.innerHTML=T.map(turnHTML).join(''); played[i]=true; return;}
    var k=0;
    (function next(){ if(k>=T.length){played[i]=true;return;}
      var t=T[k++], d=document.createElement('div'); d.innerHTML=turnHTML(t); var node=d.firstChild; body.appendChild(node);
      if(t.role==='user'){node.classList.add('ad-in'); timer=setTimeout(next,700); return;}
      var b=node.querySelector('.ad-b'), full=b.innerHTML; b.innerHTML='<span class="ad-dots"><i></i><i></i><i></i></span>';
      timer=setTimeout(function(){ b.innerHTML=full; var kids=[].slice.call(b.children); kids.forEach(function(c){c.style.opacity=0;});
        var j=0; (function rev(){ if(j>=kids.length){timer=setTimeout(next,500);return;} kids[j].style.transition='opacity .35s'; kids[j].style.opacity=1; j++; timer=setTimeout(rev,260);})();
      },900);
    })();
  }
  [].forEach.call(el.querySelectorAll('.ad-tab'),function(b){b.onclick=function(){show(+b.dataset.i,!played[+b.dataset.i]);};});
  el.querySelector('[data-k=replay]').onclick=function(){show(cur,true);};
  seen(el,function(v){ if(v&&!vis&&!played[0]){vis=true; show(0,true);} });
  if(RM)show(0,false);
}
function boot(){[].forEach.call(document.querySelectorAll('.linesim[data-cfg]'),LineSim); [].forEach.call(document.querySelectorAll('.aidemo[data-cfg]'),AIDemo);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot); else boot();
})();
