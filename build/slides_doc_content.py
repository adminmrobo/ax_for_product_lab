# -*- coding: utf-8 -*-
# 문서 자동화 실습 슬라이드 원고 — 챕터 12(생산일보·점검일지) · 13(품질보고서·시정조치) · 14(작업지시서·SOP)
# 모든 숫자는 실습용 가상 공장 「한빛금속」 H빔 라인의 예시값이다.
TITLE = '문서 자동화 실습 — 생산일보에서 SOP까지 생성형 AI로 만들기'
DESC = '스마트 제조 · 문서 자동화 실습 슬라이드(챕터 12~14). 생산일보·점검일지, 품질보고서·시정조치, 작업지시서·SOP를 생성형 AI로 직접 만들어 보는 학생용 강의 슬라이드.'
TC = {'all': '#1e55c8', '12': '#0b7a86', '13': '#9b3fb5', '14': '#a35c00'}
TAG = {'all': '문서 자동화 실습', '12': '챕터 12 · 생산일보·점검일지', '13': '챕터 13 · 품질보고서·시정조치', '14': '챕터 14 · 작업지시서·SOP'}


def slides(h):
    face, talk, copybox, outbox = h['face'], h['talk'], h['copybox'], h['outbox']
    S = []

    def add(ch, title, body, **kw):
        d = dict(tag=TAG[ch], tc=TC[ch], title=title, body=body); d.update(kw); S.append(d)

    # ── 1 표지 ───────────────────────────────
    crew = ''.join(face(w, m, 64) for w, m in (('doc', 'front'), ('asst', 'smile'), ('fly', 'clip'), ('robo', 'coin'), ('sia', 'smile'), ('moa', 'cheer')))
    S.append(dict(id='cover', bare=True, cls='cover', dash='line', jump='표지', title='', body=(
        '<div class="crew">%s</div>'
        '<div class="ttl"><div class="kick">문서 자동화 실습 · 챕터 12 · 13 · 14</div>'
        '<h1>생산일보에서 SOP까지<br>생성형 AI로 현장 문서 만들기</h1>'
        '<div class="ov">교대 메모와 검사 기록을 생성형 AI에 넣어 생산일보 · 점검일지, 품질보고서 · 시정조치, 작업지시서 · SOP 초안을 만들고, '
        '사람이 숫자와 안전 문장을 검수해 완성합니다.</div>'
        '<div class="subj">과목명 : 스마트 제조</div></div>'
        '<svg class="line" id="cvline" viewBox="0 0 1280 210" preserveAspectRatio="none" aria-hidden="true"></svg>') % crew))

    # ── 2 오늘의 개요 ─────────────────────────
    def chcard(n, col, ttl, make, how):
        return ('<div class="card" style="border-top:6px solid %s"><h3><span class="num" style="background:%s">%s</span>%s</h3>'
                '<p><b>손에 쥐는 결과물</b><br>%s</p><p class="mut">%s</p></div>') % (col, col, n, ttl, make, how)
    add('all', '오늘의 개요<small>세 챕터, 여섯 가지 현장 문서를 생성형 AI로 직접 만듭니다</small>', (
        '<div class="cols c3">%s%s%s</div>'
        '<p style="margin-top:22px">%s</p>') % (
        chcard('12', TC['12'], '생산일보 · 점검일지', '① 생산일보 1장<br>② 설비 점검일지 1장', '교대 메모 · 시간대별 실적 → 기준선과 비교한 일일 보고'),
        chcard('13', TC['13'], '품질보고서 · 시정조치', '③ 품질 주간보고 1장<br>④ 시정조치 보고서(8D 초안) 1장', '검사 기록 · 고객 클레임 → 파레토 요약과 근본 원인 정리'),
        chcard('14', TC['14'], '작업지시서 · SOP', '⑤ 작업지시서 1장<br>⑥ SOP 1부 + 현장 게시용 한 장', '생산계획 · 숙련자 구술 → 누가 · 무엇을 · 어떻게'),
        '<span class="pill">실습 도구</span> ChatGPT · Claude · Gemini 등 쓰고 있는 생성형 AI 대화창 하나면 됩니다. 슬라이드의 <b>[복사]</b> 버튼으로 자료와 프롬프트를 그대로 붙여 넣으세요.'),
        id='overview', jump='오늘의 개요')

    # ── 3 연구실 식구 ─────────────────────────
    def mem(w, m, name, role):
        return '<div class="card" style="display:flex;gap:14px;align-items:center">%s<div><h3>%s</h3><p>%s</p></div></div>' % (face(w, m, 84), name, role)
    add('all', '오늘 함께할 연구실 식구<small>어려운 개념은 이 여섯 명이 대화로 풀어 줍니다</small>', '<div class="cols c3">%s</div>' % ''.join([
        mem('doc', 'front', '박사', '개념을 설명하고, AI가 쓴 문서를 마지막에 판정합니다.'),
        mem('asst', 'smile', '조수 하루', '처음 배우는 사람의 눈높이로 “그게 무슨 뜻이에요?”를 대신 묻습니다.'),
        mem('robo', 'coin', '주판봇', '“AI가 알아서 하겠지!” 흔한 실수를 먼저 해 봅니다.'),
        mem('fly', 'clip', '초파리 연구원', '현장의 눈으로 그럴듯한 AI 답을 의심하고 바로잡습니다.'),
        mem('sia', 'smile', '인턴 시아', '실습을 차근차근 따라 하며 막히는 곳을 짚습니다.'),
        mem('moa', 'cheer', '인턴 모아', '기록을 모으고 결과물을 양식에 옮겨 정리합니다.')]), id='crew')

    # ── 4 실습 공통 흐름 ───────────────────────
    add('all', '모든 실습은 같은 다섯 단계로 진행합니다', (
        '<div class="flow">'
        '<div class="st"><div class="ic">📋</div><b>1 자료</b><span>메모 · 실적표 · 검사 기록을 그대로 복사</span></div>'
        '<div class="st"><div class="ic">🧭</div><b>2 프롬프트</b><span>역할 · 기준 · 양식 · 금지를 함께 준다</span></div>'
        '<div class="st"><div class="ic">🤖</div><b>3 AI 초안</b><span>생성형 AI가 문서 초안을 쓴다</span></div>'
        '<div class="st" style="border-color:#c9302c"><div class="ic">🔍</div><b>4 사람 검수</b><span>숫자 대조 · 추측 표시 · 안전 문장</span></div>'
        '<div class="st"><div class="ic">📄</div><b>5 양식 완성</b><span>회사 양식에 옮겨 결재</span></div></div>'
        '<div style="margin-top:26px">%s</div>') % talk([
            ('robo', 'happy', '3번에서 끝나는 거 아냐? AI가 썼으면 바로 결재 올리자!'),
            ('fly', 'arms', 'AI는 그럴듯하게 쓰는 데는 선수지만, 우리 공장 숫자가 맞는지는 몰라. 4번 검수가 오늘 실습의 절반이야.')]),
        id='flow')

    # ── 5 가상 공장 ────────────────────────────
    add('all', '오늘의 가상 공장 — 한빛금속 H빔 라인<small>세 챕터 모두 이 라인의 자료로 실습합니다 (모든 숫자는 실습용 예시)</small>', (
        '<div class="dash"><svg id="fline" viewBox="0 0 1120 200" aria-label="H빔 라인 다섯 공정이 이어진 움직이는 그림"></svg>'
        '<div class="kpis"><div class="kpi"><b id="f-n">0</b><span>오늘 생산(본)</span></div><div class="kpi"><b>240</b><span>하루 목표(본) · 2교대</span></div>'
        '<div class="kpi"><b id="f-t">176.5</b><span>건조 오븐(°C) · 정상 173.6~179.4</span></div><div class="kpi"><b id="f-q">0</b><span>검사 NG(본)</span></div></div></div>'
        '<div class="cols c3" style="margin-top:16px;font-size:17px">'
        '<div><b style="color:%s">챕터 12</b> 시간대별 실적 · 교대 메모 · 설비 점검표</div>'
        '<div><b style="color:%s">챕터 13</b> 일주일 검사 기록 · 고객 클레임 메일</div>'
        '<div><b style="color:%s">챕터 14</b> 내일 생산계획 · 숙련자 구술 녹취</div></div>') % (TC['12'], TC['13'], TC['14']),
        id='factory', dash='line')

    import slides_doc_ch as CH
    CH.ch12(S, add, h, TC); CH.ch13(S, add, h, TC); CH.ch14(S, add, h, TC); CH.closing(S, add, h, TC)
    return S


DASH_JS = r'''
window.DASH=window.DASH||{};
(function(){
var NS='http://www.w3.org/2000/svg';
function el(t,a,p){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}
var ST=[['절단','#5b86c9'],['용접','#e07b39'],['도장·건조','#c9302c'],['검사','#13733a'],['포장','#7a3fd6']];
/* H빔 라인: 표지(cvline)와 가상 공장(fline) 공용 */
DASH.line=function(s){
 var sv=s.querySelector('#cvline')||s.querySelector('#fline');if(!sv)return null;
 var cover=sv.id==='cvline',W=cover?1280:1120,H=cover?210:200,y=cover?150:118;sv.innerHTML='';
 el('rect',{x:0,y:y+18,width:W,height:10,fill:cover?'#c9d6e3':'#27425a',rx:5},sv);
 var gap=W/5,boxes=[];
 ST.forEach(function(t,i){var x=gap*i+gap/2;var g=el('g',{},sv);
  var b=el('rect',{x:x-62,y:y-58,width:124,height:66,rx:10,fill:cover?'#fff':'#172838',stroke:t[1],'stroke-width':3},g);
  el('rect',{x:x-62,y:y-58,width:124,height:8,rx:4,fill:t[1]},g);
  var tx=el('text',{x:x,y:y-20,'text-anchor':'middle','font-size':18,'font-weight':700,fill:cover?'#16212b':'#dfe8f1'},g);tx.textContent=t[0];
  var lamp=el('circle',{cx:x+48,cy:y-36,r:6,fill:'#3ecf6e'},g);boxes.push({x:x,lamp:lamp});});
 var items=[],t0=performance.now(),last=t0,made=0,ng=0,raf,spawn=0;
 var fn=s.querySelector('#f-n'),ft=s.querySelector('#f-t'),fq=s.querySelector('#f-q');
 if(cover){var doc=el('g',{opacity:0},sv);el('rect',{x:W-70,y:y-120,width:40,height:52,rx:4,fill:'#fff',stroke:'#1e55c8','stroke-width':2},doc);
  for(var k=0;k<4;k++)el('rect',{x:W-63,y:y-110+k*10,width:26,height:3,fill:'#9fb3c6'},doc);}
 function tick(now){var dt=Math.min(50,now-last)/1000;last=now;spawn-=dt;
  if(spawn<=0){spawn=cover?1.3:0.9;items.push({x:-30,g:el('rect',{y:y+4,width:36,height:12,rx:2,fill:'#8aa0b4',stroke:'#4b5d6e'},sv),bad:Math.random()<0.06});}
  items.forEach(function(it){it.x+=dt*(cover?110:140);
   var near=boxes.some(function(b){return Math.abs(it.x+18-b.x)<10;});if(near)it.x-=dt*60;
   it.g.setAttribute('x',it.x);
   if(it.x>boxes[3].x&&!it.ck){it.ck=1;if(it.bad){it.g.setAttribute('fill','#ff6b6b');ng++;boxes[3].lamp.setAttribute('fill','#ffb347');setTimeout(function(){boxes[3].lamp.setAttribute('fill','#3ecf6e');},600);}}
   if(it.x>W+10){it.dead=1;it.g.remove();made++;if(cover&&made%3===0){doc.setAttribute('opacity',1);setTimeout(function(){doc.setAttribute('opacity',0);},700);}}});
  items=items.filter(function(i){return !i.dead;});
  if(fn){fn.textContent=made;fq.textContent=ng;var tt=176.5+Math.sin(now/900)*1.1+(Math.random()-.5)*.6;ft.textContent=tt.toFixed(1);}
  raf=requestAnimationFrame(tick);}
 raf=requestAnimationFrame(tick);
 return {stop:function(){cancelAnimationFrame(raf);}};
};
})();
'''

from slides_doc_ch import DASH_JS as _DJ
DASH_JS += _DJ
