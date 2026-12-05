# 마지막 장 — 실전 연습장 (practice/index.html) · build.py가 exec로 실행
import os
TABS = [
 dict(id='pareto', name='파레토 불량 공장', icon='🏭', title='파레토 불량 공장 — 개선 인력을 어디에 보낼까',
  scn='울산의 한 부품 공장에서 한 주 동안 불량 기록 20건(수량 55개)이 쌓였습니다. 개선 인력은 한정되어 있어 <b>불량 유형 몇 개만</b> 집중 개선할 수 있습니다. 집중한 유형은 다음 주에 절반으로 줄어든다고 가정합니다(예시).',
  green='데이터: 노션 챕터 6 불량 기록 20건 (수량 55개) · 집중 개선 효과 50% (예시)', blue='내 결정: 집계 기준(수량·건수), 보는 방법(유형·라인·작업자), 집중 개선할 유형',
  widget='<div class="chipset" id="pq_mode"><button type="button" class="bt" data-m="q" aria-pressed="true">수량 기준</button><button type="button" class="bt" data-m="c" aria-pressed="false">건수 기준</button></div>'
         '<div class="chipset" id="pq_by" style="margin-top:6px"><button type="button" class="bt" data-b="type" aria-pressed="true">유형별</button><button type="button" class="bt" data-b="line" aria-pressed="false">라인별</button><button type="button" class="bt" data-b="worker" aria-pressed="false">작업자별</button><button type="button" class="bt" data-b="scratch" aria-pressed="false">스크래치만 라인별</button></div>'
         '<p style="margin:10px 0 4px;font-size:14px"><b>집중 개선할 유형</b> (눌러서 고르기)</p><div class="chipset" id="pq_pick"></div>'
         '<div class="dash"><div class="two"><div class="dpanel"><h4>파레토 차트 (빨강 = 고른 유형)</h4><canvas class="dch" id="pq_c1"></canvas></div><div class="dpanel"><h4>이번 주 vs 다음 주 예상 (수량)</h4><canvas class="dch" id="pq_c2"></canvas></div></div></div>',
  missions=[('m1', '최적 찾기 — <b>수량 기준</b>으로 누적 80% 이상을 덮는 <b>가장 적은 수</b>의 유형을 고르세요.'), ('m2', '함정 관찰 — <b>건수 기준 · 유형별</b>로 바꿔, 2위가 동률(찍힘·치수불량 각 4건)이 되어 순위가 흔들리는 것을 확인하세요.'), ('m3', '조건 확인 — <b>스크래치만 라인별</b>로 쪼개 스크래치가 한 라인에 몰려 있는지(22/23) 확인하세요.')],
  back=[('챕터 6 단계 3 — 불량 20건 파레토', '../chapters/ch06_harness1.html#s3'), ('챕터 1 단계 4 — 현장 이슈 진단', '../chapters/ch01_orientation.html#s4')]),
 dict(id='harness', name='하네스 점검실', icon='🧰', title='하네스 점검실 — 무엇이 빠지면 어떤 사고가 나나',
  scn='AI에게 맡길 일 세 가지가 있습니다. 하네스의 다섯 요소(역할·맥락·제약·출력형식·검증)를 켜고 끄고, “조건 더 넣기”를 늘려 보세요. 점수는 이 연습장의 <b>교육용 채점 모형</b>입니다(요소별 가중치 + 조건이 너무 많으면 감점).',
  green='맡길 일: SOP 초안 · 경영환경 뉴스 브리핑 · 주간 불량 보고 (채점 모형은 교육용 예시)', blue='내 결정: 켤 요소, 덧붙일 세부 조건 수',
  widget='<div class="chipset" id="hn_task"><button type="button" class="bt" data-t="0" aria-pressed="true">SOP 초안</button><button type="button" class="bt" data-t="1" aria-pressed="false">뉴스 브리핑</button><button type="button" class="bt" data-t="2" aria-pressed="false">주간 불량 보고</button></div>'
         '<div class="chipset" id="hn_el" style="margin-top:8px"></div><div class="w-row"><label class="sl">세부 조건 더 넣기 <input type="range" id="hn_x" min="0" max="30" value="0"><b id="hn_xv">0개</b></label></div>'
         '<div class="dash"><div class="two"><div class="dpanel"><h4>지금 조립된 하네스</h4><div class="promptbox" id="hn_p"></div></div><div class="dpanel"><h4>조건 수에 따른 품질 (교육용 모형) · 점 = 지금</h4><canvas class="dch" id="hn_c"></canvas><div id="hn_risk" style="font-size:14px"></div></div></div></div>',
  missions=[('m1', '최적 찾기 — 품질 점수 <b>95점 이상</b>인 하네스를 만드세요.'), ('m2', '함정 관찰 — 다섯 요소를 다 켠 채 세부 조건을 <b>25개 이상</b> 넣어 품질이 70점 아래로 떨어지는 것을 보세요 (다다익선이 아니다).'), ('m3', '유지 확인 — 맡길 일 <b>세 가지 모두</b>에서 95점 이상을 만들어, 같은 틀이 재사용되는지 확인하세요.')],
  back=[('챕터 6 단계 2 — 개선 4요소', '../chapters/ch06_harness1.html#s2'), ('챕터 5 단계 4 — 안전 FAQ 전문가 검토', '../chapters/ch05_why_ax_fails.html#s4')]),
 dict(id='docs', name='문서 자동화 계산기', icon='📄', title='문서 자동화 계산기 — 무엇부터 자동화할까',
  scn='네 가지 현장 문서의 자동화 전·후 시간은 오리엔테이션 교안 값입니다. 한 달에 쓰는 횟수를 정하고, <b>자동화할 문서 두 개</b>를 고르세요. 사람의 검토 시간(문서당 5분)을 넣을지도 정할 수 있습니다.',
  green='전·후 시간: 운영보고서 60→15 · 작업지시서 40→10 · SOP 90→30 · 점검기록표 30→8분 (A01 교안)', blue='내 결정: 한 달 횟수, 자동화할 문서, 검토 시간 포함 여부',
  widget='<div id="dc_rows"></div><div class="w-row"><label class="sl"><input type="checkbox" id="dc_rev"> 문서당 사람 검토 5분 포함 (AI 안전 원칙 ①)</label></div>'
         '<div class="dash"><div class="dpanel"><h4>문서별 한 달 절감 시간 (분) · 진한 막대 = 자동화한 문서</h4><canvas class="dch" id="dc_c"></canvas></div></div>',
  missions=[('m1', '최적 찾기 — 기본 횟수(운영보고서 월 20 · 작업지시서 12 · SOP 2 · 점검기록표 20)에서 문서 <b>두 개</b>만 자동화해 월 <b>20시간 이상</b> 절감하세요.'), ('m2', '함정 관찰 — 한 번에 가장 많이 줄어드는 <b>SOP 하나만</b> 자동화해 월 절감이 3시간도 안 되는 것을 보세요.'), ('m3', '유지 확인 — <b>검토 5분을 포함</b>해도 문서 두 개로 월 <b>18시간 이상</b> 절감이 유지되는지 확인하세요.')],
  back=[('챕터 1 단계 2 — 문서 4종 자동화', '../chapters/ch01_orientation.html#s2'), ('챕터 5 단계 3 — 숫자에서 시작하라', '../chapters/ch05_why_ax_fails.html#s3')]),
]

def tab_html(t):
    mis = ''.join('<li data-m="%s"><span class="mk">○</span> %s</li>' % m for m in t['missions'])
    back = ' · '.join('<a href="%s">%s</a>' % (b[1], b[0]) for b in t['back'])
    return ('<section class="ptab" id="tab-%s" hidden><div class="wrap"><h2>%s %s</h2><div class="pr-scn">%s</div>'
            '<div class="steps"><div style="border-left:4px solid #13733a"><b>초록 — 환경 조건</b>%s</div><div style="border-left:4px solid #1e55c8"><b>파랑 — 내 결정</b>%s</div></div>'
            '<div class="panel">%s</div><section class="kpis pk" aria-label="성적표"></section>'
            '<div class="ptalk">%s%s%s%s</div>'
            '<div class="pr-tasks"><h3>미션 (조작한 뒤에만 판정합니다)</h3><ol class="mis">%s</ol></div><p class="recap"><b>배운 곳 다시 보기 —</b> %s</p></div></section>') % (
        t['id'], t['icon'], t['title'], t['scn'], t['green'], t['blue'], t['widget'],
        say('doc', 'think', '<span class="t-doc">…</span>'), say('asst', 'report', '<span class="t-asst">…</span>'), say('fly', 'magnify', '<span class="t-fly">…</span>'), say('robo', 'coin', '<span class="t-robo">…</span>'), mis, back)

JSP = r'''
(function(){var L=LAB,$=L.$,$$=L.$$;
var TABS=['pareto','harness','docs'];
function show(id){if(TABS.indexOf(id)<0)id='pareto';TABS.forEach(function(t){$('#tab-'+t).hidden=t!==id;var b=$('.tabbar [data-t="'+t+'"]');if(b)b.setAttribute('aria-pressed',t===id);});
 if(location.hash!=='#'+id)history.replaceState(null,'','#'+id);window.dispatchEvent(new Event('resize'));REDRAW[id]&&REDRAW[id]();}
var REDRAW={};
$$('.tabbar button').forEach(function(b){b.onclick=function(){show(b.dataset.t);};});
window.addEventListener('hashchange',function(){show(location.hash.slice(1));});
var touched={};TABS.forEach(function(t){var s=$('#tab-'+t);['input','click','change'].forEach(function(ev){s.addEventListener(ev,function(e){if(e.target.closest('.panel'))touched[t]=true;},true);});});
var PASS={};
function setM(t,m,ok){var li=$('#tab-'+t+' [data-m="'+m+'"]');if(!li)return;if(ok&&touched[t]){li.classList.add('pass');li.querySelector('.mk').textContent='●';PASS[t+':'+m]=1;}}
window.PRACTICE={pass:PASS,touch:function(t){touched[t]=true;}};
function talk(t,d,a,f,r){var s=$('#tab-'+t);s.querySelector('.t-doc').innerHTML=d;s.querySelector('.t-asst').innerHTML=a;s.querySelector('.t-fly').innerHTML=f;s.querySelector('.t-robo').innerHTML=r;}
function kp(t,items){L.kpis($('#tab-'+t+' .pk'),items);}
function bars(cv,labels,vals,cols,o){o=o||{};var F=L.fit(cv),c=F.c,W=F.W,H=F.H,Lm=40,R=10,T=14,B=30,n=labels.length,bw=(W-Lm-R)/n,mx=(o.max||Math.max.apply(null,vals.concat([1])))*1.12;
 c.clearRect(0,0,W,H);c.font='12px '+getComputedStyle(document.body).fontFamily;c.strokeStyle='#e3e8ee';c.fillStyle='#5b6874';c.textAlign='right';
 for(var g=0;g<=4;g++){var y=T+(H-T-B)*(1-g/4);c.beginPath();c.moveTo(Lm,y);c.lineTo(W-R,y);c.stroke();c.fillText(Math.round(mx*g/4),Lm-6,y+4);}
 c.textAlign='center';labels.forEach(function(l,i){var h=(H-T-B)*vals[i]/mx,x=Lm+bw*i+bw*.15;c.fillStyle=cols[i];c.fillRect(x,H-B-h,bw*.7,h);c.fillStyle='#16212b';c.fillText(Math.round(vals[i]*10)/10,x+bw*.35,H-B-h-4);c.fillStyle='#5b6874';c.fillText(l,x+bw*.35,H-B+16);});
 if(o.line){c.strokeStyle='#1e55c8';c.lineWidth=2;c.beginPath();o.line.forEach(function(p,i){var x=Lm+bw*(i+.5),y=T+(H-T-B)*(1-p);i?c.lineTo(x,y):c.moveTo(x,y);});c.stroke();c.lineWidth=1;c.setLineDash([4,4]);c.strokeStyle='#a35c00';var y8=T+(H-T-B)*.2;c.beginPath();c.moveTo(Lm,y8);c.lineTo(W-R,y8);c.stroke();c.setLineDash([]);}
 L.stamp(c,W,o.stamp||'교육용 예시');}

/* ① 파레토 불량 공장 */
var R=[['11/1','라인A','스크래치','외관','김',3],['11/1','라인B','찍힘','외관','이',2],['11/1','라인A','치수불량','치수','박',2],['11/2','라인A','스크래치','외관','김',4],['11/2','라인C','이물질','조립','최',2],['11/2','라인B','찍힘','외관','이',3],['11/3','라인A','스크래치','외관','정',3],['11/3','라인B','치수불량','치수','박',4],['11/3','라인C','미조립','조립','최',1],['11/4','라인A','스크래치','외관','김',5],['11/4','라인B','찍힘','외관','이',4],['11/4','라인C','이물질','조립','강',3],['11/5','라인A','스크래치','외관','정',3],['11/5','라인A','치수불량','치수','박',2],['11/5','라인B','찍힘','외관','이',3],['11/6','라인A','미조립','조립','강',2],['11/6','라인C','이물질','조립','최',2],['11/6','라인B','치수불량','치수','박',2],['11/7','라인A','스크래치','외관','김',4],['11/7','라인B','스크래치','외관','이',1]];
var TYPES=['스크래치','찍힘','치수불량','이물질','미조립'],pq={mode:'q',by:'type',pick:{},seen:{}};
var QT={};R.forEach(function(r){QT[r[2]]=(QT[r[2]]||0)+r[5];});var TOT=55;
$('#pq_pick').innerHTML=TYPES.map(function(t){return '<button type="button" class="bt" data-t="'+t+'" aria-pressed="false">☐ '+t+' ('+QT[t]+'개)</button>';}).join('');
function pqAgg(){var col={type:2,line:1,worker:4,scratch:1}[pq.by],m={};R.forEach(function(r){if(pq.by==='scratch'&&r[2]!=='스크래치')return;m[r[col]]=(m[r[col]]||0)+(pq.mode==='q'?r[5]:1);});return Object.keys(m).map(function(k){return [k,m[k]];}).sort(function(a,b){return b[1]-a[1];});}
function pqUpd(){var d=pqAgg(),T=d.reduce(function(a,b){return a+b[1];},0),cum=0,line=d.map(function(e){cum+=e[1];return cum/T;});
 pq.seen[pq.mode+':'+pq.by]=1;
 bars($('#pq_c1'),d.map(function(e){return e[0];}),d.map(function(e){return e[1];}),d.map(function(e){return pq.by==='type'&&pq.pick[e[0]]?'#c9302c':'#9aa5b1';}),{line:line,stamp:(pq.mode==='q'?'수량':'건수')+' 기준'});
 var picked=TYPES.filter(function(t){return pq.pick[t];}),cov=picked.reduce(function(a,t){return a+QT[t];},0),cut=cov*0.5,next=TYPES.map(function(t){return pq.pick[t]?QT[t]*0.5:QT[t];});
 bars($('#pq_c2'),TYPES,TYPES.map(function(t){return QT[t];}).concat([]),TYPES.map(function(){return '#c9d3da';}),{max:23,stamp:'다음 주 = 예시'});
 (function(){var cv=$('#pq_c2'),F=L.fit(cv),c=F.c,W=F.W,H=F.H,Lm=40,Rr=10,Tp=14,B=30,bw=(W-Lm-Rr)/5,mx=23*1.12;TYPES.forEach(function(t,i){var h=(H-Tp-B)*next[i]/mx,x=Lm+bw*i+bw*.3;c.fillStyle=pq.pick[t]?'#13733a':'#5b6874';c.fillRect(x,H-B-h,bw*.4,h);});})();
 var cp=Math.round(cov/TOT*1000)/10;
 kp('pareto',[['고른 유형',picked.length+'개',picked.join('·')||'없음',''],['덮는 비율',cp+'%','수량 55개 중 '+cov+'개',cp>=80?'good':''],['다음 주 감소',cut+'개','집중 효과 50% 가정',cut>=20?'good':''],['다음 주 예상 불량',(TOT-cut)+'개','이번 주 55개','']]);
 setM('pareto','m1',cp>=80&&picked.length===3);
 setM('pareto','m2',pq.mode==='c'&&pq.by==='type');
 setM('pareto','m3',pq.mode==='q'&&pq.by==='scratch');
 talk('pareto',cp>=80&&picked.length===3?'세 유형으로 81.8% — 핵심 소수를 찾았습니다. 보고서에는 “수량 기준”이라고 꼭 적으세요.':picked.length>3?'유형을 많이 고르면 덮는 비율은 오르지만 인력이 흩어집니다. 가장 적은 수로 80%를 넘겨 보세요.':'누적 선(파랑)이 80% 점선을 넘는 지점까지만 고르세요.',
  (pq.mode==='q'?'수량':'건수')+' 기준 합계 '+T+' · 1위 '+d[0][0]+' '+d[0][1]+'이에요.',
  pq.by==='scratch'?'스크래치 23개 중 라인A가 22개. 전 공장이 아니라 라인A 외관 공정을 봐야 해.':pq.mode==='c'?'건수로 세면 찍힘과 치수불량이 4건으로 같아져. 기준이 바뀌면 순위도 바뀐다고.':'수량이냐 건수냐부터 정하자. AI는 둘을 자주 섞어.',
  picked.length>=5?'다 고르면 100%! 이게 최고 아냐?':'상위 2개면 80%라던데? 파레토 법칙이잖아!');}
$$('#pq_mode .bt').forEach(function(b){b.onclick=function(){pq.mode=b.dataset.m;$$('#pq_mode .bt').forEach(function(x){x.setAttribute('aria-pressed',x===b);});pqUpd();};});
$$('#pq_by .bt').forEach(function(b){b.onclick=function(){pq.by=b.dataset.b;$$('#pq_by .bt').forEach(function(x){x.setAttribute('aria-pressed',x===b);});pqUpd();};});
$$('#pq_pick .bt').forEach(function(b){b.onclick=function(){var t=b.dataset.t;pq.pick[t]=!pq.pick[t];b.setAttribute('aria-pressed',!!pq.pick[t]);b.textContent=(pq.pick[t]?'☑ ':'☐ ')+t+' ('+QT[t]+'개)';pqUpd();};});
REDRAW.pareto=pqUpd;

/* ② 하네스 점검실 */
var EL=[['역할',12,'말투·관점이 제각각 — 독자에게 맞지 않는 글'],['맥락',14,'현장·법적 상황을 몰라 일반론만 나열'],['제약',22,'자료 밖 숫자를 지어내거나 분량이 넘침'],['출력형식',16,'표를 원했는데 줄글 — 매번 다시 정리'],['검증',20,'틀린 문장이 그대로 배포 (예: 가스 구역 촬영)']];
var TK=[{n:'SOP 초안',l:['[역할] 25년 경력 용접 반장','[맥락] 조선소 밀폐공간, 중대재해처벌법 이후','[제약] 표준서에 없는 내용은 표시, 법령 용어 사용','[출력형식] 단계 번호 + 주의 표 + 1페이지','[검증] 안전책임자·노무사 관점으로 재검토 후 수정표']},
 {n:'뉴스 브리핑',l:['[역할] 제조업 경영 브리핑 비서','[맥락] 고환율·고유가로 걱정이 많은 울산 자동차 부품사 대표','[제약] 자료 밖 수치 금지, 근거 문단 표기','[출력형식] 1페이지 헤드라인 + 본문 + 검색 결과 표','[검증] 숫자마다 출처 기사 날짜를 대조']},
 {n:'주간 불량 보고',l:['[역할] 제조 품질 분석가','[맥락] 라인 3개, 외관·치수·조립 검출 공정','[제약] 수량 기준 명시, 붙여 넣은 데이터만 사용','[출력형식] 라인/불량률/원인/조치 4열 표 5행','[검증] 누적 비율을 직접 다시 계산해 확인']}];
var hn={t:0,on:[0,0,0,0,0],x:0,ok:{}};
$('#hn_el').innerHTML=EL.map(function(e,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="false">☐ '+e[0]+'</button>';}).join('');
function score(on,x){var s=10;on.forEach(function(v,i){if(v)s+=EL[i][1];});s+=Math.min(x,6)-Math.max(0,x-10)*3;return Math.max(0,Math.min(100,s));}
function hnUpd(){$('#hn_xv').textContent=hn.x+'개';$$('#hn_el .bt').forEach(function(b,i){b.setAttribute('aria-pressed',!!hn.on[i]);b.textContent=(hn.on[i]?'☑ ':'☐ ')+EL[i][0];});
 var q=score(hn.on,hn.x),n=hn.on.reduce(function(a,b){return a+b;},0),tk=TK[hn.t];
 var lines=tk.l.filter(function(l,i){return hn.on[i];});for(var k=0;k<Math.min(hn.x,30);k++)lines.push('[세부 조건 '+(k+1)+'] …');
 $('#hn_p').textContent=(tk.n+' 만들어 줘.\n')+(lines.length?lines.slice(0,12).join('\n')+(lines.length>12?'\n… (총 '+lines.length+'줄)':''):'(아무 요소도 없음 — 한 줄 지시)');
 var risk=EL.filter(function(e,i){return !hn.on[i];}).map(function(e){return '<li><b>'+e[0]+' 없음</b> — '+e[2]+'</li>';});if(hn.x>10)risk.push('<li><b>조건 과부하</b> — 조건끼리 부딪히고 핵심이 묻힘</li>');
 $('#hn_risk').innerHTML=risk.length?'<b>예상 사고</b><ul>'+risk.join('')+'</ul>':'<b style="color:#13733a">빠진 요소 없음</b>';
 var cv=$('#hn_c'),F=L.fit(cv),c=F.c,W=F.W,H=F.H,Lm=36,Rr=10,Tp=14,B=30;c.clearRect(0,0,W,H);c.font='12px '+getComputedStyle(document.body).fontFamily;c.strokeStyle='#e3e8ee';c.fillStyle='#5b6874';c.textAlign='right';
 for(var g=0;g<=4;g++){var y=Tp+(H-Tp-B)*(1-g/4);c.beginPath();c.moveTo(Lm,y);c.lineTo(W-Rr,y);c.stroke();c.fillText(g*25,Lm-6,y+4);}
 c.textAlign='center';[0,10,20,30].forEach(function(v){c.fillText(v+'개',Lm+(W-Lm-Rr)*v/30,H-B+16);});
 c.strokeStyle='#0b7a86';c.lineWidth=2.5;c.beginPath();for(var xx=0;xx<=30;xx++){var px=Lm+(W-Lm-Rr)*xx/30,py=Tp+(H-Tp-B)*(1-score(hn.on,xx)/100);xx?c.lineTo(px,py):c.moveTo(px,py);}c.stroke();c.lineWidth=1;
 c.fillStyle='#c9302c';c.beginPath();c.arc(Lm+(W-Lm-Rr)*hn.x/30,Tp+(H-Tp-B)*(1-q/100),6,0,7);c.fill();L.stamp(c,W,'교육용 채점 모형');
 if(touched.harness&&q>=95)hn.ok[hn.t]=1;
 kp('harness',[['품질 점수',q+'점','100점 만점 (교육용 모형)',q>=95?'good':q<70?'bad':''],['켠 요소',n+'/5','',n===5?'good':''],['세부 조건',hn.x+'개',hn.x>10?'과부하':'적정 1~10개',hn.x>10?'bad':''],['95점 넘긴 일',Object.keys(hn.ok).length+'/3',Object.keys(hn.ok).map(function(k){return TK[k].n;}).join('·'),Object.keys(hn.ok).length===3?'good':'']]);
 setM('harness','m1',q>=95);setM('harness','m2',n===5&&hn.x>=25&&q<70);setM('harness','m3',Object.keys(hn.ok).length===3);
 talk('harness',q>=95?'좋습니다. 이 틀을 제목·태그·본문·입력형식으로 저장하면 스킬이 됩니다.':hn.x>10&&n===5?'요소는 다 있는데 조건이 너무 많습니다. 하네스는 다다익선이 아닙니다(챕터 11).':!hn.on[4]?'검증이 꺼져 있습니다. 안전·법무 문서라면 가장 먼저 켜야 할 요소입니다.':'빠진 요소가 어떤 사고로 이어지는지 오른쪽 목록을 보세요.',
  '지금 '+q+'점, 요소 '+n+'개, 세부 조건 '+hn.x+'개예요.',
  !hn.on[2]?'제약이 없으면 AI가 숫자를 지어내. 가중치가 제일 큰 이유야.':'점수는 교육용 모형이야. 진짜 품질은 결과를 3축으로 채점해서 확인해.',
  hn.x>=20?'조건 30개! 이렇게 꼼꼼하면 완벽하겠지?':'요소만 켜면 끝이지? 검증은 시간 아까운데…');}
$$('#hn_task .bt').forEach(function(b){b.onclick=function(){hn.t=+b.dataset.t;$$('#hn_task .bt').forEach(function(x){x.setAttribute('aria-pressed',x===b);});hnUpd();};});
$$('#hn_el .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;hn.on[i]=hn.on[i]?0:1;hnUpd();};});
$('#hn_x').oninput=function(){hn.x=+this.value;hnUpd();};
REDRAW.harness=hnUpd;

/* ③ 문서 자동화 계산기 */
var DC=[['운영보고서',60,15,20],['작업지시서',40,10,12],['SOP',90,30,2],['점검기록표',30,8,20]],dc={f:DC.map(function(d){return d[3];}),on:[0,0,0,0]};
$('#dc_rows').innerHTML=DC.map(function(d,i){return '<div class="w-row"><button type="button" class="bt" data-i="'+i+'" aria-pressed="false" style="min-width:150px">☐ '+d[0]+'</button><label class="sl">월 횟수 <input type="range" min="0" max="30" value="'+d[3]+'" data-f="'+i+'"><b id="dc_fv'+i+'">'+d[3]+'회</b></label><span style="font-size:13px;color:#5b6874">'+d[1]+'→'+d[2]+'분</span></div>';}).join('');
function dcUpd(){var rev=$('#dc_rev').checked?5:0,saved=DC.map(function(d,i){return Math.max(0,d[1]-d[2]-rev)*dc.f[i];}),tot=0,before=0,after=0,n=0;
 DC.forEach(function(d,i){$('#dc_fv'+i).textContent=dc.f[i]+'회';var b=$$('#dc_rows .bt')[i];b.setAttribute('aria-pressed',!!dc.on[i]);b.textContent=(dc.on[i]?'☑ ':'☐ ')+d[0];before+=d[1]*dc.f[i];
  if(dc.on[i]){tot+=saved[i];n++;after+=(d[2]+rev)*dc.f[i];}else after+=d[1]*dc.f[i];});
 var h=Math.round(tot/6)/10,rate=before?Math.round((before-after)/before*1000)/10:0;
 bars($('#dc_c'),DC.map(function(d){return d[0];}),saved,DC.map(function(d,i){return dc.on[i]?'#1e55c8':'#c9d3da';}),{stamp:'A01 교안 값 · 횟수는 예시'});
 var dflt=dc.f.every(function(v,i){return v===DC[i][3];});
 kp('docs',[['월 절감',h+'시간',tot+'분',h>=20?'good':h<3&&n?'bad':''],['자동화 문서',n+'개','',n===2?'good':''],['전체 시간 절감률',rate+'%','네 문서 합계 기준',''],['검토 시간',rev?'포함 (5분)':'빠짐','AI 안전 원칙 ①',rev?'good':'warn']]);
 setM('docs','m1',dflt&&n===2&&h>=20);setM('docs','m2',dflt&&n===1&&dc.on[2]&&h<3);setM('docs','m3',dflt&&rev&&n===2&&h>=18);
 talk('docs',h>=20&&n===2?'두 문서로 월 '+h+'시간. 자주 쓰는 문서를 고른 덕분입니다.':n===1&&dc.on[2]?'SOP 하나로는 월 '+h+'시간뿐입니다. 한 번에 많이 줄어도 횟수가 적으면 작습니다.':'문서 두 개를 골라 보세요. 횟수 × 한 번에 줄어드는 시간이 기준입니다.',
  '자동화 '+n+'개, 월 '+tot+'분 절감이에요.'+(rev?' 검토 5분 포함.':''),
  rev?'검토 시간을 넣어도 결론이 유지되는지가 진짜 시험이야.':'검토 시간을 빼면 숫자가 좋아 보여. 그래도 사람이 확인하는 시간은 꼭 넣자.',
  dc.on[2]?'SOP가 한 번에 60분이나 줄잖아! 무조건 SOP!':'네 개 다 자동화하면 되지 뭘 고민해?');}
$$('#dc_rows .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;dc.on[i]=dc.on[i]?0:1;dcUpd();};});
$$('#dc_rows input').forEach(function(r){r.oninput=function(){dc.f[+r.dataset.f]=+r.value;dcUpd();};});$('#dc_rev').onchange=dcUpd;
REDRAW.docs=dcUpd;
pqUpd();hnUpd();dcUpd();
show(location.hash.slice(1)||'pareto');
})();
'''

body_tabs = ''.join(tab_html(t) for t in TABS)
bar = '<div class="tabbar ctrl" role="tablist">%s</div>' % ''.join('<button type="button" class="bt" data-t="%s" aria-pressed="false">%s %s</button>' % (t['id'], t['icon'], t['name']) for t in TABS)
cov = stage3d('practice', '흰 바닥 위에 파레토 불량 공장·하네스 점검실·문서 자동화 계산기 세 무대가 나란히 있고 앞에 박사·하루·초파리 연구원·주판봇이 서 있는 3D 장면',
              '<b>실전 연습장</b> · 무대를 누르면 그 장면으로', SERIES + ' · 마지막 장', (('doc', 'front'), ('asst', 'smile'), ('fly', 'point'), ('robo', 'coin')))
body = ('<nav class="top"><a class="brand" href="../index.html"><span class="hex">★</span>%s</a><div class="links"><a href="#pareto">파레토 불량 공장</a><a href="#harness">하네스 점검실</a><a href="#docs">문서 자동화</a><a href="../index.html">연구실 지도</a></div></nav>%s'
        '<main id="top"><header class="hero"><div class="wrap">' + pxcover('cover_practice', '실전 연습장 표지 그림. 생산 라인·검사 부스·관제실 세 무대의 조작판을 하루와 초파리 연구원이 돌리는 픽셀아트') + '<div class="kicker">마지막 장 · 실전 연습장</div><h1>실전 연습장<br><span style="font-size:.55em;color:#5b6874">세 개의 무대를 직접 운영해 보기</span></h1>'
        '<p>챕터 1~8의 핵심(파레토 · 하네스 · 문서 자동화)을 가상 현장에서 씁니다. 뒤 챕터의 분류 · 이상 탐지 · 대시보드도 같은 판단 습관 위에 있습니다. 장면마다 <b>초록</b>은 바꿀 수 없는 환경 조건, <b>파랑</b>은 여러분의 결정입니다. 버튼과 손잡이를 움직이면 성적표와 네 캐릭터의 말이 바뀌고, 미션은 조작한 뒤에만 판정합니다. 주소 끝에 <code>#harness</code>처럼 장면 이름을 붙이면 그 장면이 바로 열립니다.</p>'
        '<div class="talk">%s%s</div></div></header><div class="wrap">%s</div>%s'
        '<section class="level"><div class="wrap"><div class="slotbox"><h2>세 장면이 함께 묻는 질문</h2><p>파레토 공장의 수량·건수, 하네스 점검실의 조건 수, 문서 자동화의 횟수와 검토 시간 — 세 장면 모두 “숫자 하나가 좋아 보여도 <b>무엇을 기준으로 쟀는지</b> 밝히지 않으면 결론이 뒤집힌다”는 같은 질문을 던집니다. 여러분이 동료에게 이 결과를 가르친다면, 어떤 기준을 먼저 말하겠습니까?</p>'
        '<p style="font-size:14px;color:#5b6874">모형의 한계: 불량 데이터는 노션 챕터 6 실습 데이터, 문서 전·후 시간은 A01 교안 값이고, 집중 개선 효과 50%%·하네스 채점 가중치·월 횟수는 설명용 예시입니다. 숫자는 교육용이며 경영 판단의 권고가 아닙니다. 기록은 이 탭에만 있고 저장되지 않습니다.</p></div></div></section></main>') % (
    SERIES, cov,
    say('doc', 'front', '여기는 실전 연습장입니다. 정답 버튼은 없습니다 — 미션 판정만 있습니다.'), say('moa', 'cheer', '파레토 공장부터 해 보세요! 챕터 6에서 본 불량 20건이 그대로 나와요.'), bar, body_tabs)
P = {'refs': [dict(id='notion6', title='06 챕터 : 하네스 엔지니어링 ① — 불량 데이터 20건 (노션)', by='안상선', URL='https://app.notion.com/p/58217a4520ed827180df8174c2d71a72'), dict(id='a01', title='A01 오리엔테이션 — 문서 자동화 전·후 시간', by='안상선')],
     'models': ['집중 개선 효과 50%, 하네스 채점 가중치, 문서 월 횟수는 설명용 예시입니다.']}
full = body + footer(P, None, None, '../')
sp, exmap = collect_sprites(full)
doc = head('실전 연습장 · ' + SERIES, '제조 AX 연구실 실전 연습장 — 불량 파레토 공장, 하네스 점검실, 문서 자동화 계산기를 미션으로 운영하는 대시보드.', '실전 연습장', SITE + 'practice/index.html', og='cover_practice')
doc += ('<body data-root="../"><div id="prog"></div><div id="tip"></div>%s<script>var SPRITE=%s;var EXMAP=%s;</script><script>%s</script>'
        '<script>window.addEventListener("DOMContentLoaded",function(){setTimeout(function(){%s},0);});</script>%s</body></html>') % (full, esc_json(sp), esc_json(exmap), JS, JSP, stage_script('../'))
os.makedirs(os.path.join(ROOT, 'practice'), exist_ok=True)
open(os.path.join(ROOT, 'practice', 'index.html'), 'w', encoding='utf-8').write(doc)
OK = check('practice/index.html', doc)
print('practice/index.html %.0f KB' % (len(doc.encode()) / 1024))
