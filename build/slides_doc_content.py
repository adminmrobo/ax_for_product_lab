# -*- coding: utf-8 -*-
# 문서 자동화 실습 슬라이드 원고 — 챕터 12(생산일보·점검일지) · 13(품질보고서·시정조치) · 14(작업지시서·SOP)
# 모든 숫자는 실습용 가상 공장 「한빛금속」 H빔 라인의 예시값이다.
TITLE = '문서 자동화 실습 — 생산일보에서 SOP까지 생성형 AI로 만들기'
DESC = '스마트 제조 · 문서 자동화 실습 슬라이드(챕터 12~14). 생산일보·점검일지, 품질보고서·시정조치, 작업지시서·SOP를 생성형 AI로 직접 만들어 보는 학생용 강의 슬라이드.'
ART = '''<svg class="cv-art" viewBox="0 0 470 390" aria-hidden="true">
<circle cx="250" cy="200" r="190" fill="#e7f2f2"/>
<circle cx="250" cy="200" r="130" fill="none" stroke="#d9822b" stroke-width="2.5" stroke-dasharray="7 7"/>
<g><animateTransform attributeName="transform" type="rotate" from="0 250 200" to="360 250 200" dur="14s" repeatCount="indefinite"/><circle cx="250" cy="70" r="8" fill="#d9822b"/></g>
<g transform="translate(205,150)"><rect x="0" y="20" width="90" height="62" rx="4" fill="#fff" stroke="#1f7a80" stroke-width="3"/><path d="M0 20 L22 2 L22 20 L44 2 L44 20 L66 2 L66 20" fill="#fff" stroke="#1f7a80" stroke-width="3" stroke-linejoin="round"/><rect x="72" y="-8" width="12" height="28" fill="#1f7a80"/><rect x="14" y="44" width="18" height="38" fill="#1f7a80"/><rect x="44" y="38" width="30" height="16" rx="2" fill="#f6c27a"/></g>
<g transform="translate(215,30)"><rect width="70" height="80" rx="5" fill="#fff" stroke="#1f7a80" stroke-width="2.5"/><rect x="12" y="16" width="46" height="5" rx="2" fill="#1f7a80"/><rect x="12" y="30" width="38" height="4" fill="#9cc7c7"/><rect x="12" y="40" width="42" height="4" fill="#9cc7c7"/><rect x="12" y="50" width="30" height="4" fill="#9cc7c7"/><text x="35" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#1f7a80">생산일보</text></g>
<g transform="translate(345,220)"><rect width="70" height="80" rx="5" fill="#fff" stroke="#1f7a80" stroke-width="2.5"/><rect x="12" y="16" width="46" height="5" rx="2" fill="#1f7a80"/><rect x="12" y="30" width="20" height="26" fill="#9cc7c7"/><rect x="36" y="40" width="20" height="16" fill="#d9822b"/><text x="35" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#1f7a80">품질보고</text></g>
<g transform="translate(85,220)"><rect width="70" height="80" rx="5" fill="#fff" stroke="#d9822b" stroke-width="2.5"/><rect x="12" y="16" width="46" height="5" rx="2" fill="#d9822b"/><rect x="12" y="30" width="42" height="4" fill="#f0c99c"/><rect x="12" y="40" width="42" height="4" fill="#f0c99c"/><rect x="12" y="50" width="42" height="4" fill="#f0c99c"/><text x="35" y="73" text-anchor="middle" font-size="11" font-weight="700" fill="#b8651a">SOP</text></g>
</svg>'''
TC = {'all': '#1f7a80', '12': '#1f7a80', '13': '#1f7a80', '14': '#1f7a80'}
TAG = {'all': '문서 자동화 실습', '12': '챕터 12 · 생산일보·점검일지', '13': '챕터 13 · 품질보고서·시정조치', '14': '챕터 14 · 작업지시서·SOP'}


def slides(h):
    face, talk, copybox, outbox, pts = h['face'], h['talk'], h['copybox'], h['outbox'], h['pts']
    S = []

    def add(ch, title, body, **kw):
        d = dict(tag=TAG[ch], tc=TC[ch], title=title, body=body); d.update(kw); S.append(d)

    # ── 1 표지 ───────────────────────────────
    S.append(dict(id='cover', bare=True, cls='cover', jump='표지', title='', body=(
        ART +
        '<div class="ttl"><div class="kick">스마트 제조 · 문서 자동화 실습 (챕터 12 · 13 · 14)</div>'
        '<h1>생성형 AI로 쓰는<br><em>현장 문서</em>, 사람이 <em class="a">검수</em>한다</h1>'
        '<div class="ov">생산일보 · 점검일지, 품질보고서 · 시정조치, 작업지시서 · SOP를 생성형 AI로 작성하고, '
        '기준 대조와 사람 검수로 현장에서 쓸 수 있는 문서로 완성합니다.</div>'
        '<div class="subj">과목명 : 스마트 제조</div></div>'
        '<div class="cv-cards"><div><b>12 · 생산일보 · 점검일지</b>교대 메모와 실적을 기준선과 비교해 일일 보고로</div>'
        '<div><b>13 · 품질보고서 · 시정조치</b>검사 기록과 클레임을 파레토와 8D로</div>'
        '<div class="hl"><b>14 · 작업지시서 · SOP</b>생산계획과 숙련자 구술을 표준 문서로</div></div>')))

    # ── 2 개요 ─────────────────────────────────
    def chcard(n, col, ttl, rows):
        return ('<div class="card fill" style="border-top:6px solid %s"><h3><span class="num" style="background:%s">%s</span>%s</h3>'
                '<table class="kv">%s</table></div>') % (col, col, n, ttl, ''.join('<tr><th>%s</th><td>%s</td></tr>' % r for r in rows))
    add('all', '과정 개요<small>세 챕터에서 여섯 종의 현장 문서를 생성형 AI로 작성합니다</small>', (
        '<div class="cols c3 grow">%s%s%s</div>'
        '<div class="strip"><b>실습 환경</b> ChatGPT · Claude · Gemini 등 생성형 AI 대화창 1개 &nbsp;|&nbsp; <b>자료</b> 슬라이드의 [복사] 버튼 &nbsp;|&nbsp; <b>공통 데이터</b> 가상 공장 「한빛금속」 H빔 라인</div>') % (
        chcard('12', TC['12'], '생산일보 · 점검일지', [('입력', '교대 메모, 시간대별 실적표, 설비 점검 메모'), ('산출', '① 생산일보 ② 설비 점검일지'), ('핵심 개념', '정상 기준선, 프롬프트 5요소, 환각 검수'), ('검수 포인트', '합계 · 비율 재계산, 미점검 표기')]),
        chcard('13', TC['13'], '품질보고서 · 시정조치', [('입력', '주간 검사 기록, 고객 클레임, 현장 조사 메모'), ('산출', '③ 품질 주간보고 ④ 시정조치 보고서(8D)'), ('핵심 개념', '판정 기준, 파레토, 8D, 5 Why'), ('검수 포인트', '[확인] · [추정] 구분, 근본 원인 깊이')]),
        chcard('14', TC['14'], '작업지시서 · SOP', [('입력', '생산계획표, 설비 상태, 숙련자 구술 녹취'), ('산출', '⑤ 작업지시서 ⑥ SOP + 현장 게시용 요약'), ('핵심 개념', '템플릿 고정, 생산 능력 계산, SOP 7요소'), ('검수 포인트', '능력 초과 경고, 안전 문장 보존')])),
        id='overview', jump='과정 개요')

    # ── 3 학습 목표 ────────────────────────────
    add('all', '학습 목표와 진행 방식', (
        '<div class="cols w64 grow"><div class="card fill"><h3>학습 목표</h3><ol class="big-ol">'
        '<li>현장 자료와 판정 기준을 함께 제공하는 <b>문서 자동화 프롬프트</b>를 작성할 수 있다.</li>'
        '<li>생성형 AI 초안에서 <b>계산 오류 · 근거 없는 내용 · 누락 항목</b>을 찾아낼 수 있다.</li>'
        '<li>품질 문서에서 <b>확인된 사실과 추정</b>을 구분하고 근본 원인을 절차 수준까지 분석할 수 있다.</li>'
        '<li>숙련자 지식을 <b>안전 문장을 보존한 SOP</b>로 표준화할 수 있다.</li></ol></div>'
        '<div class="card fill"><h3>챕터 진행 구성</h3><table class="kv">'
        '<tr><th>현황</th><td>움직이는 라인 대시보드로 오늘의 데이터 확인</td></tr>'
        '<tr><th>개념</th><td>문서 작성에 필요한 기준 · 양식 · 분석 기법</td></tr>'
        '<tr><th>실습</th><td>자료 → 프롬프트 → 예시 출력 비교 (2~3회)</td></tr>'
        '<tr><th>검수</th><td>체크리스트로 AI 초안 검증</td></tr>'
        '<tr><th>정리</th><td>요약 · 현장 적용 과제 · 확인 문제</td></tr></table>'
        '<div class="crewline">%s%s<span>어려운 개념은 연구실의 <b>박사</b>와 <b>조수 하루</b>가 짧은 대화로 설명합니다.</span></div></div></div>') % (
        face('doc', 'front', 56), face('asst', 'smile', 56)), id='goals')

    # ── 4 실습 공통 흐름 ───────────────────────
    def st(n, t, d, red=False):
        return '<div class="st"%s><span class="num" style="background:%s;margin:0 auto">%d</span><b>%s</b><span>%s</span></div>' % (' style="border-color:#c9302c"' if red else '', '#c9302c' if red else '#1e55c8', n, t, d)
    add('all', '실습 공통 절차 — 다섯 단계로 문서를 완성한다', (
        '<div class="flow">%s%s%s%s%s</div>'
        '<div class="cols grow" style="margin-top:18px"><div class="card fill"><h3>단계별 책임</h3><table class="kv">'
        '<tr><th>1 · 2</th><td>사람 — 원자료를 가공하지 않고 제공, 기준은 숫자로</td></tr>'
        '<tr><th>3</th><td>AI — 계산 · 구조화 · 문장 작성</td></tr>'
        '<tr><th>4 · 5</th><td>사람 — 숫자 대조, 근거 확인, 안전 문장 확인, 결재</td></tr></table></div>'
        '%s</div>') % (st(1, '자료 준비', '메모 · 실적표 · 검사 기록 원문 그대로'), st(2, '프롬프트', '역할 · 자료 · 기준 · 양식 · 금지'),
                        st(3, 'AI 초안', '생성형 AI가 양식에 맞춰 작성'), st(4, '사람 검수', '숫자 대조 · [추정] 확인 · 안전 문장', True), st(5, '양식 완성', '회사 양식 반영 · 결재'),
                        pts(['AI는 문장은 만들지만 공장 데이터의 정합성은 보장하지 않는다', '4단계 검수가 실습의 핵심이며, 결재 책임은 작성자에게 있다', '같은 프롬프트를 표준으로 관리하면 매일 [자료]만 교체하면 된다'])),
        id='flow')

    # ── 5 가상 공장 ────────────────────────────
    add('all', '실습 대상 — 가상 공장 「한빛금속」 H빔 라인<small>세 챕터 모두 이 라인의 자료를 사용합니다 (모든 수치는 실습용 예시)</small>', (
        '<div class="dash"><svg id="fline" viewBox="0 0 1120 170" aria-label="H빔 라인 다섯 공정이 이어진 움직이는 그림"></svg>'
        '<div class="kpis"><div class="kpi"><b id="f-n">0</b><span>오늘 생산(본)</span></div><div class="kpi"><b>240</b><span>일 생산 능력(본) · 2교대</span></div>'
        '<div class="kpi"><b id="f-t">176.5</b><span>건조 오븐(°C) · 정상 173.6~179.4</span></div><div class="kpi"><b id="f-q">0</b><span>검사 NG(본)</span></div></div></div>'
        '<div class="tbl" style="margin-top:12px"><table><tr><th>공정</th><th>절단</th><th>용접</th><th>도장 · 건조</th><th>검사</th><th>포장</th></tr>'
        '<tr><th>핵심 관리 항목</th><td>절삭유 · 톱날</td><td>와이어 · 송급 롤러</td><td>오븐 온도 · 도막 두께 80µm</td><td>불량률 목표 3%</td><td>로트 번호</td></tr>'
        '<tr><th>관련 문서</th><td colspan="2">생산일보 · 점검일지 (ch12)</td><td>SOP-07 노즐 청소 (ch14)</td><td>품질보고서 · 8D (ch13)</td><td>작업지시서 (ch14)</td></tr></table></div>'),
        id='factory', dash='line')

    import slides_doc_ch as CH
    CH.ch12(S, add, h, TC); CH.ch13(S, add, h, TC); CH.ch14(S, add, h, TC); CH.closing(S, add, h, TC)
    CH.enrich(S); CH.enrich2(S)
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
