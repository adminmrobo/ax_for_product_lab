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
/* ── 공통: 위젯 틀 ── */
function shell(el,badge,title){el.innerHTML='<div class="fx-top"><span class="ls-badge">'+esc(badge)+'</span><b class="fx-title">'+esc(title||'')+'</b><span class="fx-ctl"><button type="button" class="bt primary" data-k="play">▶ 돌리기</button><button type="button" class="bt" data-k="reset">처음으로</button></span></div><div class="fx-body"></div><p class="ls-say" data-k="say" aria-live="polite"></p>'; return el.querySelector('.fx-body');}
function runner(el,tick,reset,opt){ // tick(dt초) → true면 끝
  var run=false,vis=false,last=0,done=false; opt=opt||{};
  var pb=el.querySelector('[data-k=play]');
  function set(v){run=v; pb.textContent=v?'❚❚ 멈추기':'▶ 돌리기';}
  pb.onclick=function(){ if(done){reset();done=false;} set(!run);};
  el.querySelector('[data-k=reset]').onclick=function(){reset();done=false;set(false);};
  function loop(t){ if(run&&vis){var dt=Math.min(.1,(t-(last||t))/1000); if(tick(dt)){done=true;set(false); pb.textContent='↻ 다시';}} last=t; requestAnimationFrame(loop);}
  reset(); if(RM&&opt.finish){opt.finish();}
  seen(el,function(v){vis=v; if(v&&!run&&!done&&!RM&&!opt.manual)set(true);});
  requestAnimationFrame(loop);
  return {set:set};
}
function say(el,h){el.querySelector('[data-k=say]').innerHTML=h;}
var NARROW=function(){return window.innerWidth<640;};

/* ── 흐름도: 블록 사이로 꾸러미가 지나간다 ── */
function Flow(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,C.badge||'흐름 보기',C.title), N=C.nodes;
  B.innerHTML='<div class="fl-wrap"><svg class="fl-svg" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"></svg>'+
    N.map(function(n,i){return '<div class="fl-node" data-n="'+i+'"><span class="fl-i">'+esc(n.i||'')+'</span><b>'+esc(n.n)+'</b></div>';}).join('')+'<div class="fl-pk"></div></div><div class="fl-legend"></div>';
  var W=B.querySelector('.fl-wrap'), svg=B.querySelector('svg'), pk=B.querySelector('.fl-pk'), nodes=[].slice.call(B.querySelectorAll('.fl-node'));
  var edges={}; C.packets.forEach(function(p){for(var i=1;i<p.path.length;i++)edges[p.path[i-1]+'-'+p.path[i]]=1;});
  function pos(i){var n=N[i]; if(NARROW()){ if(n.m)return n.m; var c=i%2,r=Math.floor(i/2),rows=Math.ceil(N.length/2); return [c?72:28,(r+.5)/rows*100];} return [n.x,n.y];}
  function layout(){W.style.height=(NARROW()?(C.mh||Math.ceil(N.length/2)*86):(C.h||220))+'px';
    nodes.forEach(function(e,i){var p=pos(i); e.style.left=p[0]+'%'; e.style.top=p[1]+'%';});
    svg.innerHTML=Object.keys(edges).map(function(k){var a=pos(+k.split('-')[0]),b=pos(+k.split('-')[1]); return '<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" vector-effect="non-scaling-stroke"/>';}).join('');}
  layout(); window.addEventListener('resize',layout);
  var pi,seg,u,hold,count;
  B.querySelector('.fl-legend').innerHTML=C.packets.map(function(p){return '<span><i style="background:'+(p.c||'#1e55c8')+'"></i>'+esc(p.label)+'</span>';}).join('');
  function reset(){pi=0;seg=0;u=0;hold=.6;count=0; draw();}
  function draw(){var p=C.packets[pi], a=pos(p.path[seg]), b=pos(p.path[Math.min(seg+1,p.path.length-1)]);
    pk.style.left=(a[0]+(b[0]-a[0])*u)+'%'; pk.style.top=(a[1]+(b[1]-a[1])*u)+'%'; pk.style.background=p.c||'#1e55c8'; pk.textContent=p.tag||'';
    var cur=p.path[seg]; nodes.forEach(function(e,i){e.classList.toggle('on',i===cur&&u<.05); e.classList.toggle('seen',p.path.slice(0,seg+1).indexOf(i)>=0);});
    var note=(p.notes&&p.notes[seg])||N[cur].d||'';
    say(el,'<b>'+esc(p.label)+'</b> · '+esc(N[cur].n)+(note?' — '+esc(note):'')+(C.counter?' <span class="fl-cnt">'+esc(C.counter)+' '+count+'</span>':''));}
  runner(el,function(dt){ if(hold>0){hold-=dt; return false;}
    u+=dt*(C.speed||1.1); if(u>=1){u=0; seg++; count++; hold=C.hold||.9; var p=C.packets[pi]; if(seg>=p.path.length-1){ draw(); seg=0; pi++; hold=1.6; if(pi>=C.packets.length){pi=C.packets.length-1;seg=C.packets[pi].path.length-1;u=0;draw();return true;} } }
    draw(); return false;}, reset);
}

/* ── 센서 추이: 값이 한 점씩 들어오고 기준선을 넘으면 알림 ── */
function Trend(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,C.badge||'실시간 추이',C.title), V=C.series, n=V.length;
  B.innerHTML='<div class="tr-row"><div class="tr-big"><span>지금 값</span><b data-k="v">–</b><small>'+esc(C.unit||'')+'</small><i class="tr-lamp" data-k="lamp"></i><span data-k="t"></span>'+(C.remain?'<span class="tr-rem" data-k="rem"></span>':'')+'</div>'+
    '<svg class="tr-svg" viewBox="0 0 400 160" preserveAspectRatio="none"></svg></div><ul class="tr-log" data-k="log"></ul>';
  var svg=B.querySelector('svg'), lo=C.ymin, hi=C.ymax, X=function(i){return i/(n-1)*400;}, Y=function(v){return 160-(v-lo)/(hi-lo)*150-5;};
  var base='';
  if(C.band)base+='<rect x="0" y="'+Y(C.band[1])+'" width="400" height="'+(Y(C.band[0])-Y(C.band[1]))+'" fill="#0b7a86" opacity=".1"/>';
  (C.lines||[]).forEach(function(l){base+='<line x1="0" x2="400" y1="'+Y(l[0])+'" y2="'+Y(l[0])+'" stroke="'+l[1]+'" stroke-dasharray="5 4" vector-effect="non-scaling-stroke"/>';});
  var lg=(C.band?'<span><i style="background:rgba(11,122,134,.25)"></i>'+esc(C.band[2]||'')+' ('+C.band[0]+' ~ '+C.band[1]+')</span>':'')+(C.lines||[]).map(function(l){return '<span><i style="background:'+l[1]+'"></i>'+esc(l[2])+'</span>';}).join('');
  B.querySelector('.tr-row').insertAdjacentHTML('afterend','<div class="fl-legend tr-lg">'+lg+'</div>');
  svg.innerHTML=base+'<polyline data-k="pl" fill="none" stroke="#1e55c8" stroke-width="2" vector-effect="non-scaling-stroke"/><circle data-k="dot" r="4" fill="#1e55c8"/>';
  var pl=svg.querySelector('[data-k=pl]'), dot=svg.querySelector('[data-k=dot]'), k, acc, logged;
  function lvl(v){var L=0; (C.levels||[]).forEach(function(r,j){ if(r[0]==='above'?v>=r[1]:v<r[1])L=Math.max(L,j+1);}); return L;}
  function reset(){k=0;acc=0;logged={}; B.querySelector('[data-k=log]').innerHTML=''; draw();}
  function draw(){var pts=[]; for(var i=0;i<=k;i++)pts.push(X(i).toFixed(1)+','+Y(V[i]).toFixed(1)); pl.setAttribute('points',pts.join(' '));
    dot.setAttribute('cx',X(k)); dot.setAttribute('cy',Y(V[k]));
    var v=V[k], L=lvl(v), col=['#1f8a4c','#d79b00','#c0392b'][L]; dot.setAttribute('fill',col);
    B.querySelector('[data-k=v]').textContent=fmt(v,C.dec==null?1:C.dec); B.querySelector('[data-k=lamp]').style.background=col;
    B.querySelector('[data-k=t]').textContent=C.xs?C.xs[k]:'';
    if(C.remain){var r=C.remain, left=(r.target-v)/r.slope; B.querySelector('[data-k=rem]').innerHTML=left>0?r.label+' <b>약 '+fmt(left)+r.unit+'</b>':'<b style="color:#c0392b">'+esc(r.over)+'</b>';}
    if(L>0&&!logged[L]){logged[L]=1; var li=document.createElement('li'); li.style.borderColor=col; li.innerHTML=(C.xs?'<b>'+esc(C.xs[k])+'</b> ':'')+esc(C.levels[L-1][2]); B.querySelector('[data-k=log]').appendChild(li);}
    say(el,(C.msgs&&C.msgs[L])||'');}
  runner(el,function(dt){acc+=dt*(C.speed||12); while(acc>=1&&k<n-1){acc-=1;k++;} draw(); return k>=n-1;}, reset, {finish:function(){k=n-1;draw();}});
}

/* ── OEE: 한 교대를 돌리며 시간 · 성능 · 품질 게이지가 찬다 ── */
function OEE(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,'OEE 교대 시뮬레이터',C.title);
  B.innerHTML='<div class="oe-tl"><div class="oe-bar" data-k="bar"></div><span data-k="clk"></span></div>'+
   '<div class="oe-ctl"><label>정지 시간 <b data-v="down"></b><input type="range" min="0" max="150" step="5" data-c="down"></label><label>생산 수량 <b data-v="count"></b><input type="range" min="500" max="1000" step="10" data-c="count"></label><label>불량 <b data-v="bad"></b><input type="range" min="0" max="90" data-c="bad"></label></div>'+
   '<div class="oe-g">'+['시간 가동률','성능 가동률','양품률','OEE'].map(function(t,i){return '<div class="oe-k'+(i===3?' oe-all':'')+'"><span>'+t+'</span><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15.9" fill="none" stroke="#e6edf3" stroke-width="3.5"/><circle data-g="'+i+'" cx="18" cy="18" r="15.9" fill="none" stroke-width="3.5" stroke-dasharray="0 100" transform="rotate(-90 18 18)"/></svg><b data-gv="'+i+'">–</b></div>';}).join('')+'</div>'+
   '<div class="oe-cnt"><span>🔩 만든 수 <b data-k="made">0</b></span><span>✅ 양품 <b data-k="good">0</b></span><span>❌ 불량 <b data-k="nb">0</b></span></div>';
  var P={down:C.down,count:C.count,bad:C.bad}, t;
  [].forEach.call(B.querySelectorAll('[data-c]'),function(i){i.value=P[i.dataset.c]; i.oninput=function(){P[i.dataset.c]=+i.value; reset();};});
  function stops(){var d=P.down; return [[C.plan*.3,C.plan*.3+d*.6],[C.plan*.72,C.plan*.72+d*.4]];}
  function runAt(x){var r=x; stops().forEach(function(s){r-=Math.max(0,Math.min(x,s[1])-s[0]);}); return r;}
  function reset(){t=0; [].forEach.call(B.querySelectorAll('[data-v]'),function(b){var k=b.dataset.v; b.textContent=P[k]+(k==='down'?'분':'개');});
    var s=stops(); B.querySelector('[data-k=bar]').innerHTML='<i data-k="fill"></i>'+s.map(function(z){return '<em style="left:'+(z[0]/C.plan*100)+'%;width:'+((z[1]-z[0])/C.plan*100)+'%"></em>';}).join(''); draw();}
  function ring(i,v){var c=B.querySelector('[data-g="'+i+'"]'); c.setAttribute('stroke-dasharray',(Math.max(0,Math.min(1,v))*100).toFixed(1)+' 100'); c.setAttribute('stroke',v>=.85?'#1f8a4c':(v>=.6?'#d79b00':'#c0392b')); B.querySelector('[data-gv="'+i+'"]').textContent=t>0?(v*100).toFixed(1)+'%':'–';}
  function draw(){var run=runAt(t), runT=C.plan-P.down, made=runT>0?Math.round(P.count*run/runT):0, bad=Math.round(P.bad*(P.count?made/P.count:0)), good=made-bad;
    B.querySelector('[data-k=fill]').style.width=(t/C.plan*100)+'%'; B.querySelector('[data-k=clk]').textContent='계획 '+C.plan+'분 중 '+Math.round(t)+'분';
    var A=t?run/t:0, Pf=run?made*C.ict/(run*60):0, Q=made?good/made:0; ring(0,A);ring(1,Pf);ring(2,Q);ring(3,A*Pf*Q);
    B.querySelector('[data-k=made]').textContent=made; B.querySelector('[data-k=good]').textContent=good; B.querySelector('[data-k=nb]').textContent=bad;
    var stop=stops().some(function(s){return t>=s[0]&&t<s[1];});
    say(el,t>=C.plan?'교대 끝 — OEE = 시간 '+(A*100).toFixed(1)+'% × 성능 '+(Pf*100).toFixed(1)+'% × 양품 '+(Q*100).toFixed(1)+'% = <b>'+(A*Pf*Q*100).toFixed(1)+'%</b>. 셋 중 가장 낮은 게이지가 먼저 고칠 곳입니다.'+(Pf>1?' (성능이 100%를 넘으면 기준 사이클 타임이나 수량 입력을 의심하세요.)':''):(stop?'<b style="color:#c0392b">설비 정지 중</b> — 시간 가동률 게이지가 내려갑니다.':'가동 중 — 이상적 사이클 '+C.ict+'초 기준으로 성능을 셉니다.'));}
  runner(el,function(dt){t=Math.min(C.plan,t+dt*(C.speed||40)); draw(); return t>=C.plan;}, reset, {finish:function(){t=C.plan;draw();}});
}

/* ── 학습: 경계선이 반복마다 조금씩 움직인다 ── */
function Train(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,'학습 과정 보기',C.title), D=C.pts;
  B.innerHTML='<div class="tn-row"><svg class="tn-svg" viewBox="0 0 300 220"></svg><div class="tn-side"><div><span>반복</span><b data-k="ep">0</b></div><div><span>손실(틀린 정도)</span><b data-k="loss">–</b></div><div><span>고장 잡음 / 전체 고장</span><b data-k="tp">–</b></div><div><span>헛경보</span><b data-k="fp">–</b></div><svg class="tn-loss" viewBox="0 0 120 50" preserveAspectRatio="none"><polyline data-k="lc" fill="none" stroke="#a35c00" stroke-width="2" vector-effect="non-scaling-stroke"/></svg><small>손실 곡선 — 내려갈수록 잘 맞춤</small></div></div>';
  var svg=B.querySelector('.tn-svg'), xr=C.xr, yr=C.yr, X=function(v){return 30+(v-xr[0])/(xr[1]-xr[0])*262;}, Y=function(v){return 200-(v-yr[0])/(yr[1]-yr[0])*190;};
  var mx=[0,0],sd=[0,0]; D.forEach(function(p){mx[0]+=p[0];mx[1]+=p[1];}); mx[0]/=D.length; mx[1]/=D.length; D.forEach(function(p){sd[0]+=Math.pow(p[0]-mx[0],2);sd[1]+=Math.pow(p[1]-mx[1],2);}); sd=sd.map(function(s){return Math.sqrt(s/D.length);});
  var npos=D.filter(function(p){return p[2];}).length, wpos=(D.length-npos)/Math.max(1,npos);
  var g='<line x1="30" y1="200" x2="292" y2="200" stroke="#9aa7b4"/><line x1="30" y1="10" x2="30" y2="200" stroke="#9aa7b4"/><text x="292" y="214" text-anchor="end" class="tr-tx">'+esc(C.xl)+'</text><text x="34" y="18" class="tr-tx">'+esc(C.yl)+'</text>';
  (C.rules||[]).forEach(function(r){g+=r[0]==='x'?'<line x1="'+X(r[1])+'" x2="'+X(r[1])+'" y1="10" y2="200" stroke="#7b2cbf" stroke-dasharray="3 3"/>':'<line x1="30" x2="292" y1="'+Y(r[1])+'" y2="'+Y(r[1])+'" stroke="#7b2cbf" stroke-dasharray="3 3"/>';});
  g+=D.map(function(p){return '<circle cx="'+X(p[0]).toFixed(1)+'" cy="'+Y(p[1]).toFixed(1)+'" r="'+(p[2]?5:3.2)+'" fill="'+(p[2]?'#c0392b':'#1e55c8')+'" fill-opacity="'+(p[2]?1:.45)+'"/>';}).join('');
  svg.innerHTML=g+'<line data-k="bd" stroke="#16212b" stroke-width="2.5"/><path data-k="side" fill="#c0392b" opacity=".08"/>';
  var w,ep,hist;
  function reset(){w=[0,-1,-1.5];ep=0;hist=[];draw();}
  function step(){var gr=[0,0,0],L=0; D.forEach(function(p){var a=(p[0]-mx[0])/sd[0],b=(p[1]-mx[1])/sd[1],z=w[0]+w[1]*a+w[2]*b,s=1/(1+Math.exp(-z)),y=p[2],wt=y?wpos:1; L+=-wt*(y*Math.log(s+1e-9)+(1-y)*Math.log(1-s+1e-9)); var e=wt*(s-y); gr[0]+=e;gr[1]+=e*a;gr[2]+=e*b;});
    for(var i=0;i<3;i++)w[i]-=(C.lr||.6)*gr[i]/D.length; ep++; hist.push(L/D.length);}
  function draw(){ // 경계: w0 + w1 a + w2 b = 0
    var pts=[]; [xr[0],xr[1]].forEach(function(xv){var a=(xv-mx[0])/sd[0]; if(Math.abs(w[2])>1e-6){var b=-(w[0]+w[1]*a)/w[2]; pts.push([X(xv),Y(b*sd[1]+mx[1])]);}});
    var bd=svg.querySelector('[data-k=bd]'); if(pts.length===2){bd.setAttribute('x1',pts[0][0]);bd.setAttribute('y1',pts[0][1]);bd.setAttribute('x2',pts[1][0]);bd.setAttribute('y2',pts[1][1]);}
    var tp=0,fp=0; D.forEach(function(p){var a=(p[0]-mx[0])/sd[0],b=(p[1]-mx[1])/sd[1],z=w[0]+w[1]*a+w[2]*b; if(z>0){if(p[2])tp++;else fp++;}});
    B.querySelector('[data-k=ep]').textContent=ep; B.querySelector('[data-k=loss]').textContent=hist.length?hist[hist.length-1].toFixed(3):'–';
    B.querySelector('[data-k=tp]').textContent=tp+' / '+npos; B.querySelector('[data-k=fp]').textContent=fp+'건';
    var m=Math.max.apply(null,hist.concat([1e-6])); B.querySelector('[data-k=lc]').setAttribute('points',hist.map(function(h,i){return (i/Math.max(1,(C.epochs||120)-1)*120).toFixed(1)+','+(48-h/m*44).toFixed(1);}).join(' '));
    say(el,ep===0?'처음 경계선은 아무렇게나 놓여 있습니다. ▶을 누르면 AI가 틀린 정도(손실)를 줄이는 쪽으로 선을 조금씩 옮깁니다.':(ep>=(C.epochs||120)?'학습 끝 — 경계선 위쪽(빨간 점 쪽)을 “고장 위험”으로 판정합니다. 보라 점선은 교안의 사람 규칙(토크 45 · 공구 220분)입니다. 둘을 비교해 보세요.':'반복 '+ep+'번째 — 손실이 줄어드는 만큼 선이 빨간 점(고장) 쪽으로 자리를 잡아 갑니다.'));}
  var acc=0; runner(el,function(dt){acc+=dt*(C.speed||30); while(acc>=1&&ep<(C.epochs||120)){acc-=1;step();} draw(); return ep>=(C.epochs||120);}, reset, {finish:function(){while(ep<(C.epochs||120))step();draw();}});
}

/* ── 분류 컨베이어: 하나씩 판정해 상자에 넣고 표를 채운다 ── */
function Sorter(el){
  var C=JSON.parse(el.dataset.cfg), runs=C.runs, ri=0, B=shell(el,C.badge||'판정 컨베이어',C.title), K=C.classes, col=C.colors||['#1f8a4c','#c0392b','#d79b00','#7b2cbf','#5b6874'];
  B.innerHTML=(runs.length>1?'<div class="ad-tabs sr-tabs">'+runs.map(function(r,i){return '<button type="button" class="ad-tab" data-r="'+i+'" aria-selected="'+(i===0)+'">'+esc(r.label)+'</button>';}).join('')+'</div>':'')+
   '<div class="sr-belt"><div class="sr-item" data-k="it"></div></div><div class="sr-bins">'+K.map(function(k,i){return '<div class="sr-bin" data-b="'+i+'"><b style="color:'+col[i]+'">'+esc(k)+'</b><div class="sr-pile"></div><span>0</span></div>';}).join('')+'</div>'+
   (C.matrix?'<div class="tbl"><table class="sr-m"><thead><tr><th>실제 ↓ · 판정 →</th>'+K.map(function(k){return '<th>'+esc(k)+'</th>';}).join('')+'</tr></thead><tbody>'+K.map(function(k,i){return '<tr><th>'+esc(k)+'</th>'+K.map(function(_,j){return '<td data-m="'+i+'-'+j+'" class="'+(i===j?'ok':'')+'">0</td>';}).join('')+'</tr>';}).join('')+'</tbody></table></div>':'')+'<div class="sr-sum" data-k="sum"></div>';
  var items,k,acc,M;
  function build(){var R=runs[ri], m=R.m, L=[]; for(var i=0;i<m.length;i++)for(var j=0;j<m[i].length;j++)for(var c=0;c<m[i][j];c++)L.push([i,j]); var r=rng0(17); for(var x=L.length-1;x>0;x--){var y=Math.floor(r()*(x+1)),t=L[x];L[x]=L[y];L[y]=t;} return L;}
  function rng0(s){return function(){s=(s*9301+49297)%233280;return s/233280;};}
  function reset(){items=build();k=0;acc=0;cnt={};M=K.map(function(){return K.map(function(){return 0;});}); [].forEach.call(B.querySelectorAll('.sr-pile'),function(p){p.innerHTML='';}); draw(null);}
  function draw(last){var tot=items.length, per=Math.max(1,Math.ceil(tot/60));
    [].forEach.call(B.querySelectorAll('.sr-bin'),function(b,j){var n=0;M.forEach(function(r){n+=r[j];}); b.querySelector('span').textContent=n+'건';});
    if(C.matrix)M.forEach(function(r,i){r.forEach(function(v,j){B.querySelector('[data-m="'+i+'-'+j+'"]').textContent=v;});});
    var it=B.querySelector('[data-k=it]'); if(last){it.style.background=col[last[0]]; it.textContent=C.truthTag?K[last[0]].slice(0,2):''; it.classList.remove('go'); void it.offsetWidth; it.classList.add('go'); it.style.setProperty('--x',((last[1]+.5)/K.length*100)+'%');}
    var s=runs[ri].sum?runs[ri].sum(M):'', diag=0; M.forEach(function(r,i){diag+=r[i];});
    B.querySelector('[data-k=sum]').innerHTML='<span>판정 '+k+' / '+tot+'</span>'+(C.matrix?'<span>맞힘 '+diag+' ('+(k?(diag/k*100).toFixed(1):'0')+'%)</span>':'')+(C.focus?C.focus.map(function(f){var v=0; f[0].forEach(function(c){v+=M[c[0]][c[1]];}); return '<span style="color:#c0392b">'+esc(f[1])+' <b>'+v+'</b></span>';}).join(''):'');
    say(el,k>=tot?(runs[ri].end||''):(runs[ri].note||''));}
  var cnt; function pile(j,i){cnt[j]=(cnt[j]||0)+1; var per=Math.max(1,Math.ceil(items.length/(C.pileMax||80))); if((cnt[j]-1)%per)return; var d=document.createElement('i'); d.style.background=col[i]; if(i!==j&&C.matrix)d.className='bad'; B.querySelectorAll('.sr-pile')[j].appendChild(d);}
  [].forEach.call(B.querySelectorAll('[data-r]'),function(b){b.onclick=function(){ri=+b.dataset.r; [].forEach.call(B.querySelectorAll('[data-r]'),function(x){x.setAttribute('aria-selected',String(x===b));}); ctl.set(false); reset(); ctl.set(true);};});
  var ctl=runner(el,function(dt){var rate=Math.max(C.rate||6,items.length/(C.secs||14)); acc+=dt*rate; var last=null; while(acc>=1&&k<items.length){acc-=1; var p=items[k++]; M[p[0]][p[1]]++; pile(p[1],p[0]); last=p;} draw(last); return k>=items.length;}, reset, {finish:function(){while(k<items.length){var p=items[k++];M[p[0]][p[1]]++;pile(p[1],p[0]);} draw(null);}});
}

/* ── 파레토: 막대가 큰 순서로 서고 누적선이 80%를 넘는 곳을 찾는다 ── */
function Pareto(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,'파레토 차트',C.title), it=C.items.slice().sort(function(a,b){return b[1]-a[1];}), tot=it.reduce(function(a,b){return a+b[1];},0), n=it.length;
  B.innerHTML='<svg class="pa-svg" viewBox="0 0 320 200"></svg>';
  var svg=B.querySelector('svg'), mx=it[0][1], bw=260/n, cum=0, cp=it.map(function(x){cum+=x[1];return cum/tot;}), t;
  var cut=cp.findIndex(function(c){return c>=(C.cut||.8);});
  function reset(){t=0;draw();}
  function draw(){var h='<line x1="30" y1="180" x2="300" y2="180" stroke="#9aa7b4"/><line x1="30" x2="300" y1="'+(180-.8*170)+'" y2="'+(180-.8*170)+'" stroke="#c0392b" stroke-dasharray="4 3"/><text x="300" y="'+(180-.8*170-3)+'" text-anchor="end" class="tr-tx" fill="#c0392b">누적 80%</text>';
    var pts=[];
    it.forEach(function(x,i){var g=Math.max(0,Math.min(1,t-i)), bh=x[1]/mx*150*g, xx=34+i*bw;
      h+='<rect x="'+xx+'" y="'+(180-bh)+'" width="'+(bw-8)+'" height="'+bh+'" fill="'+(i<=cut?'#c0392b':'#9aa7b4')+'" rx="2"/><text x="'+(xx+(bw-8)/2)+'" y="194" text-anchor="middle" class="tr-tx">'+esc(x[0])+'</text>'+(g>.9?'<text x="'+(xx+(bw-8)/2)+'" y="'+(176-bh)+'" text-anchor="middle" class="tr-tx">'+x[1]+'</text>':'');
      if(g>=1)pts.push((xx+(bw-8)/2)+','+(180-cp[i]*170));});
    h+='<polyline points="'+pts.join(' ')+'" fill="none" stroke="#1e55c8" stroke-width="2"/>'+pts.map(function(p){var q=p.split(',');return '<circle cx="'+q[0]+'" cy="'+q[1]+'" r="3" fill="#1e55c8"/>';}).join('');
    svg.innerHTML=h;
    var shown=Math.min(n,Math.floor(t)); say(el,shown<n?'큰 원인부터 차례로 세우는 중 — 파란 선은 앞에서부터 더한 누적 비율입니다.':'상위 <b>'+(cut+1)+'개</b>('+it.slice(0,cut+1).map(function(x){return esc(x[0]);}).join(' · ')+')가 전체의 <b>'+Math.round(cp[cut]*100)+'%</b>입니다. 여기부터 고치면 같은 힘으로 가장 많이 줄어듭니다.');}
  runner(el,function(dt){t+=dt*1.6; draw(); return t>=n+.5;}, reset, {finish:function(){t=n+1;draw();}});
}
/* ── 막대 비교: 탭마다 막대가 자라고 가장 큰 값이 표시된다 ── */
function Bars(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,C.badge||'막대 비교',C.title), runs=C.runs, ri=0, t=0;
  B.innerHTML=(runs.length>1?'<div class="ad-tabs sr-tabs">'+runs.map(function(r,i){return '<button type="button" class="ad-tab" data-r="'+i+'" aria-selected="'+(i===0)+'">'+esc(r.label)+'</button>';}).join('')+'</div>':'')+'<div class="bx-list"></div><div class="fl-legend bx-lg"></div>';
  var L=B.querySelector('.bx-list');
  function reset(){t=0; var R=runs[ri]; B.querySelector('.bx-lg').innerHTML=R.series.map(function(s){return '<span><i style="background:'+s.c+'"></i>'+esc(s.n)+'</span>';}).join(''); draw();}
  function draw(){var R=runs[ri], mx=R.max||Math.max.apply(null,R.series.reduce(function(a,s){return a.concat(s.v);},[])), h='';
    R.groups.forEach(function(g,i){var gr=Math.max(0,Math.min(1,t-i*.35)); h+='<div class="bx-row"><span class="bx-g">'+esc(g)+'</span><div class="bx-bars">'+R.series.map(function(s){var v=s.v[i]; return '<div class="bx-b"><i style="width:'+(v/mx*100*gr).toFixed(1)+'%;background:'+s.c+'"></i><b>'+(gr>.95?fmt(v,R.dec||0)+(R.unit||''):'')+'</b></div>';}).join('')+'</div></div>';});
    L.innerHTML=h; say(el,t>=R.groups.length*.35+1?(R.end||''):(R.note||''));}
  [].forEach.call(B.querySelectorAll('[data-r]'),function(b){b.onclick=function(){ri=+b.dataset.r; [].forEach.call(B.querySelectorAll('[data-r]'),function(x){x.setAttribute('aria-selected',String(x===b));}); ctl.set(false); reset(); ctl.set(true);};});
  var ctl=runner(el,function(dt){t+=dt*1.2; draw(); return t>=runs[ri].groups.length*.35+1;}, reset, {finish:function(){t=99;draw();}});
}

/* ── 투자 회수 계산기 ── */
function ROI(el){
  var C=JSON.parse(el.dataset.cfg), B=shell(el,'투자 회수 계산기',C.title);
  el.querySelector('.fx-ctl').style.display='none';
  B.innerHTML='<div class="roi-in">'+C.inputs.map(function(x){return '<label>'+esc(x[1])+' <b data-v="'+x[0]+'"></b><input type="range" data-c="'+x[0]+'" min="'+x[3]+'" max="'+x[4]+'" step="'+x[5]+'" value="'+x[2]+'"></label>';}).join('')+'</div>'+
   '<div class="ls-kpi"><div><span>한 달에 줄어드는 시간</span><b data-k="h">–</b></div><div><span>한 달 절감액</span><b data-k="won">–</b></div><div><span>한 달 순효과(운영비 뺀 값)</span><b data-k="net">–</b></div><div><span>초기 비용 회수</span><b data-k="pb">–</b></div></div>'+
   '<svg class="roi-svg" viewBox="0 0 300 90" preserveAspectRatio="none"><line x1="0" x2="300" y1="45" y2="45" stroke="#9aa7b4"/><polyline data-k="cum" fill="none" stroke="#1f8a4c" stroke-width="2" vector-effect="non-scaling-stroke"/></svg><small class="roi-cap">초록 선: 누적 순효과(12개월). 가운데 회색 선 위로 올라가는 달이 회수 시점입니다.</small>';
  var P={}; C.inputs.forEach(function(x){P[x[0]]=x[2];});
  function draw(){ C.inputs.forEach(function(x){B.querySelector('[data-v='+x[0]+']').textContent=fmt(P[x[0]])+x[6];});
    var h=P.hours*P.save/100, won=h*P.wage, net=won-P.run, pb=net>0?P.init/net:Infinity;
    B.querySelector('[data-k=h]').textContent=fmt(h,1)+'시간'; B.querySelector('[data-k=won]').textContent=fmt(won/10000,1)+'만 원';
    B.querySelector('[data-k=net]').textContent=fmt(net/10000,1)+'만 원'; B.querySelector('[data-k=pb]').textContent=isFinite(pb)?fmt(pb,1)+'개월':'회수 안 됨';
    var pts=[],mn=-P.init,mxv=Math.max(net*12-P.init,1); for(var m=0;m<=12;m++){var v=net*m-P.init; pts.push((m/12*300).toFixed(1)+','+(45-v/Math.max(Math.abs(mn),Math.abs(mxv))*40).toFixed(1));}
    B.querySelector('[data-k=cum]').setAttribute('points',pts.join(' '));
    say(el,isFinite(pb)?'이 조건이면 <b>'+fmt(pb,1)+'개월</b>에 초기 비용을 회수합니다. 절감률은 파일럿에서 잰 값으로 바꿔 넣으세요.':'운영비가 절감액보다 커서 회수되지 않습니다. 대상 업무를 더 반복적인 일로 바꾸거나 운영비를 줄여야 합니다.');}
  [].forEach.call(B.querySelectorAll('[data-c]'),function(i){i.oninput=function(){P[i.dataset.c]=+i.value; draw();};});
  draw();
}

function quick(){var b=document.querySelectorAll('.quickbt'); if(!b.length)return; var on=false; try{on=localStorage.getItem('axq')==='1';}catch(e){}
  function set(v){on=v; document.body.classList.toggle('quick',v); [].forEach.call(b,function(x){x.setAttribute('aria-pressed',String(v)); x.textContent=v?'📖 전체 보기':'⚡ 핵심만 보기';}); try{localStorage.setItem('axq',v?'1':'0');}catch(e){}}
  [].forEach.call(b,function(x){x.onclick=function(){set(!on);};}); set(on);}
function boot(){quick();var M={fxbars:Bars,fxroi:ROI,linesim:LineSim,aidemo:AIDemo,fxflow:Flow,fxtrend:Trend,fxoee:OEE,fxtrain:Train,fxsort:Sorter,fxpareto:Pareto}; Object.keys(M).forEach(function(c){[].forEach.call(document.querySelectorAll('.'+c+'[data-cfg]'),function(e){try{M[c](e);}catch(err){console.warn(c,err);}});});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot); else boot();
})();
