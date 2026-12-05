# 챕터 31 · 시각화 · 대시보드 — 강좌 노션 「작업지시서 카드 앱」(3 · 4회차) + 혼동행렬 대시보드(confusion_matrix_dashboard) + AI4I 실습 100행
import os
_D = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'ai4i_mini.json'), encoding='utf-8'))
PAGE = dict(
num='31', slug='dashboard', short='대시보드', scene='ch31',
title='시각화 · 대시보드', title_en='Visualization and dashboards for the shop floor', subtitle='질문에 맞는 그래프 고르기 → 현장 공유용 KPI 화면 → 놓친 고장을 맨 앞에 두는 혼동행렬 대시보드',
kicker='챕터 31 · 실습 단계 · 실습',
question='“분석 결과를 현장 사람들이 매일 함께 보게 하려면, 어떤 그래프를 어떤 순서로 한 화면에 놓아야 할까?”',
desc='AI 활용 제조현장 AX 실무 전문강사 양성과정 챕터 31 해설 — 질문마다 맞는 그래프(막대 · 선 · 산점도 · 누적 막대 · 막대 분포)를 고르고 AI에게 자연어로 그래프를 부탁하는 법, AI4I 100행으로 정상 · 주의 · 위험 KPI 화면과 작업지시서 카드 목록을 만들고, 혼동행렬 대시보드에서 정확도 대신 놓친 고장을 맨 앞에 두는 배치를 비교합니다.',
cover_alt='흰 작업대 위에 큰 화면 하나가 서 있고, 화면 맨 위에 빨간 숫자 카드 하나와 그 아래 막대 · 선 그래프가 놓인 3D 장면',
hud='<b>대시보드</b> · 질문 → 그래프 → KPI 화면 · 작업지시서 카드 → 놓친 고장 먼저 배치',
intro='<p>챕터 24~30에서 분류 · 원인 · 이상 탐지 · 외관검사 결과를 만들었습니다. 결과가 분석한 사람 노트북에만 있으면 현장은 바뀌지 않습니다. 이번 챕터는 그 결과를 현장 사람들이 함께 보는 화면으로 옮깁니다. 강좌 실습의 작업지시서 카드 앱과 혼동행렬 대시보드가 바탕입니다. 그래프 고르기, KPI 화면, 무엇을 맨 앞에 둘지 세 가지를 봅니다.</p>',
kpis=[('5가지', '막대 · 선 · 산점도 · 누적 막대 · 막대 분포'), ('3구간', '정상 48 · 주의 39 · 위험 13 (AI4I 100행)'), ('맨 앞', '놓친 고장(FN) 카드'), ('1화면', '현장용은 스크롤 없이')],
hero_talk=[('doc', 'front', '대시보드는 예쁜 그림이 아니라, 아침 회의에서 “오늘 무엇부터 할지”를 정하게 하는 화면입니다.'),
           ('robo', 'coin', '정확도 95%를 제일 크게 띄우자! 보기만 해도 기분 좋게!'),
           ('fly', 'clip', '그 화면에서 놓친 고장 네 대는 맨 아래 작은 글씨야. 아무도 안 봐.')],
first3=('질문에 맞는 그래프를 고르고, 현장과 관리자에게 필요한 숫자를 한 화면에 순서대로 놓는 법을 배웁니다.',
        '그래프 종류가 질문과 맞지 않으면 잘못 읽히고, 보기 좋은 숫자(정확도)를 앞에 두면 위험한 숫자(놓친 고장)가 묻힙니다.',
        '아침 회의 화면 맨 위에 “위험 설비 수 · 놓친 고장”, 그 아래 추세, 맨 아래 상세 카드를 두는 대시보드를 만듭니다.'),
abbr=[('KPI', '핵심 성과 지표(Key Performance Indicator) — 매일 확인할 몇 개의 숫자'), ('대시보드', '여러 지표와 그래프를 한 화면에 모은 것. 자동차 계기판에서 온 말'), ('FN', '놓친 고장 · 놓친 불량(False Negative)')],
recap='챕터 26에서 막대 분포와 산점도를 그렸고, 챕터 28에서 정상 · 주의 · 위험 구간과 담당을, 챕터 30에서 주간 점검 그래프를 봤습니다. 이번에는 그것들을 한 화면에 놓습니다.',
links=[('노션 챕터 31 페이지', 'https://app.notion.com/p/mrobo2016/AI-AX-3cd17a4520ed808b9db7c788d2d7c33c', '강좌 안내에서 챕터 31로 이동 — 작업지시서 카드 앱과 혼동행렬 대시보드')],
why=[('질문마다 맞는 그래프가 있다', '추세를 원그래프로 그리면 아무것도 안 보입니다.'),
     ('보는 사람마다 필요한 숫자가 다르다', '현장은 “지금 무엇을”, 관리자는 “추세가 어떻게”를 봅니다.'),
     ('배치가 판단을 바꾼다', '맨 앞의 큰 숫자가 회의의 결론이 됩니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 26(분포 · 산점도) → 챕터 28(구간 · 알림) → 챕터 30(주간 점검) → <b>챕터 31(현장 공유 대시보드)</b> → 챕터 32(종합 프로젝트 · 배포)</p>',
why_say=('asst', 'smile', 'KPI 화면과 혼동행렬은 실습 데이터 AI4I 100행으로 브라우저에서 바로 계산해요. 그래프는 외부 라이브러리 없이 그렸어요.'),
steps=[
dict(id='s1', short='그래프 고르기', title='질문에 맞는 그래프 — 그리고 AI에게 자연어로 부탁하기', concept='차트 선택', en='choosing a chart', tag='비교 → 막대 · 추세 → 선 · 관계 → 산점도 · 구성 → 누적 막대 · 분포 → 막대 분포(히스토그램)',
 scenes=[('실습', '전체', '')], sim='질문과 그래프 짝짓기',
 situation='아침 회의에서 여섯 가지 질문이 나왔습니다. “교대별 불량 수는?”, “8주 동안 판정 불가 비율은?”, “토크와 고장은 관계가 있나?” 질문마다 어떤 그래프가 맞을까요?',
 why=dict(problem='같은 데이터도 그래프 종류에 따라 보이는 것이 다릅니다.', limit='AI에게 “그래프 그려 줘”라고만 하면 AI가 아무 그래프나 고릅니다. 원그래프 열두 조각처럼 읽을 수 없는 그림이 오기도 합니다.', solution='질문의 종류로 고릅니다. ① 묶음끼리 비교 → 막대 ② 시간에 따른 변화 → 선 ③ 두 값의 관계 → 산점도 ④ 전체 안의 구성 → 누적 막대 ⑤ 값이 어떻게 퍼져 있나 → 막대 분포. 그리고 AI에게 부탁할 때 “질문 · 그래프 종류 · 가로축 · 세로축 · 강조할 것”을 함께 적습니다.', easy='길을 물을 때는 지도를, 시간을 물을 때는 시계를 보여 줍니다. 질문과 도구가 맞아야 답이 바로 보입니다.'),
 talk=[('doc', 'think', '질문마다 그래프를 골라 보세요. 다 고르면 AI에게 보낼 그래프 요청문이 함께 나옵니다.'),
       ('robo', 'happy', '원그래프가 제일 예쁘니까 다 원그래프로 하자!'),
       ('fly', 'point', '8주 추세를 원그래프로 그리면 여덟 조각 파이야. 오르는지 내리는지 하나도 안 보여.')],
 panel_title='직접 해 보기 — 회의 질문 여섯 개에 그래프 고르기',
 panel='<div id="ch"></div><div class="w-out" id="chout"></div><div class="promptbox" id="chp"></div>',
 explain='<p>자연어로 그래프를 부탁할 때 가장 자주 빠지는 것은 “강조할 것”입니다. “8주 판정 불가 비율을 선그래프로, 가로축 주차, 세로축 %, 점검 기준 5%를 빨간 점선으로”처럼 기준선 하나를 넣으면 그래프가 판단의 도구가 됩니다. 챕터 30의 주간 점검 그래프가 그 예입니다.</p><p>색도 약속을 정합니다. 이 연구실은 빨강 = 위험 · 놓침, 주황 = 주의 · 기준선, 청록 = 정상으로 씁니다. 화면마다 색의 뜻이 바뀌면 사람들이 잘못 읽습니다.</p>',
 interp='질문의 종류(비교 · 추세 · 관계 · 구성 · 분포)를 먼저 정하면 그래프는 저절로 정해집니다. AI 요청문에는 축과 기준선을 꼭 적습니다.',
 limit='그래프 하나를 잘 골라도 여러 그래프를 어떻게 한 화면에 놓을지는 별개의 문제입니다. 다음 단계에서 KPI 화면을 만듭니다.',
 quiz=[dict(q='“지난 8주 동안 판정 불가 비율이 어떻게 변했나?”에 맞는 그래프는?', o=['원그래프', '선그래프', '산점도'], a=1, why='시간에 따른 변화(추세)는 선그래프가 맞습니다. 기준선을 함께 그리면 넘은 주가 바로 보입니다.')]),
dict(id='s2', short='KPI 화면', title='현장 공유 KPI 화면 — 정상 · 주의 · 위험과 작업지시서 카드', concept='KPI 대시보드', en='KPI dashboard', tag='위에서 아래로: KPI 카드 네 개 → 구간 막대 → 위험 설비 카드 목록(책임자 · 행동 · 시한)',
 scenes=[('실습', '초파리팀', '시아')], sim='KPI 화면 만들기',
 situation='AI4I 설비 100대의 마모 점수로 아침 회의 화면을 만듭니다. 현장 반장은 “지금 무엇을 해야 하나”, 공장장은 “전체가 괜찮은가”를 봅니다. 한 화면에 무엇을 어떤 순서로 놓을까요?',
 why=dict(problem='숫자를 다 넣으면 화면이 표가 되고, 아무것도 눈에 들어오지 않습니다.', limit='보는 사람마다 필요한 숫자가 달라 한 화면에 다 맞추기 어렵습니다.', solution='① 맨 위 KPI 카드 네 개(위험 설비 수 · 주의 설비 수 · 평균 마모 점수 · 고장 수) ② 그 아래 구간 막대(정상 · 주의 · 위험) ③ 맨 아래 위험 설비 카드 목록 — 교안의 작업지시서 카드처럼 책임자 · 행동 · 시한을 붙입니다. 현장용은 스크롤 없이 한 화면, 상세는 눌러서 엽니다.', easy='자동차 계기판은 속도 · 연료 · 경고등만 크게 보여 줍니다. 엔진 온도 기록 전체는 정비소에서 봅니다.'),
 talk=[('doc', 'think', '구간 경계와 보기 대상을 바꿔 보세요. 카드 숫자와 아래 목록이 함께 바뀝니다.'),
       ('robo', 'wow', '설비 100대 표를 통째로 띄우자! 정보는 많을수록 좋아!'),
       ('fly', 'magnify', '반장님은 위험 13대만 보면 돼. 그 13대에 누가 언제까지 뭘 할지가 붙어 있어야 해.')],
 panel_title='직접 해 보기 — AI4I 100행으로 아침 회의 화면 만들기',
 panel='<label class="sl">주의 경계 <input type="range" id="k1" min="0.2" max="0.6" step="0.05" value="0.40"> <b id="k1v"></b></label><label class="sl">위험 경계 <input type="range" id="k2" min="0.5" max="0.9" step="0.05" value="0.70"> <b id="k2v"></b></label><div class="chipset"><button type="button" class="bt" id="vw0" aria-pressed="true">현장 반장용</button><button type="button" class="bt" id="vw1" aria-pressed="false">공장장용</button></div><div id="kc" class="chipset" style="gap:10px"></div><svg id="kb" viewBox="0 0 600 90" role="img" aria-label="정상 · 주의 · 위험 설비 수 막대"></svg><div id="kl"></div>',
 explain='<p>교안의 작업지시서 카드 앱은 위험 자리의 카드를 “책임자 / 행동 / 시한”이 단단한 카드로 만듭니다. 대시보드의 맨 아래 목록이 바로 그 카드 묶음입니다. 숫자를 본 사람이 같은 화면에서 바로 누구에게 무엇을 시킬지 알 수 있어야 합니다.</p><p>현장 반장용 화면은 “지금 할 일” 중심(위험 목록 위로), 공장장용 화면은 “전체 상태” 중심(구간 비율 · 평균 · 고장 수 위로)으로 순서만 바꿉니다. 같은 데이터, 같은 계산에서 순서만 다른 두 화면이면 숫자가 어긋날 일이 없습니다.</p>',
 interp='0.40 · 0.70 경계에서 위험 설비는 13대이고, 화면 맨 아래에 13장의 작업지시서 카드가 팀장 · 안전요원 · 1시간 시한과 함께 나옵니다.',
 limit='이 화면은 “지금 상태”만 보여 줍니다. 판정기 자체가 얼마나 믿을 만한지(놓친 고장)는 따로 보여 줘야 합니다. 다음 단계에서 봅니다.',
 quiz=[dict(q='현장 반장용 화면 맨 위에 둘 것으로 가장 알맞은 것은?', o=['설비 100대 전체 표', '위험 설비 수와 그 설비들의 할 일 카드', '지난 1년 평균 마모 점수'], a=1, why='현장은 “지금 무엇을 해야 하나”를 봅니다. 위험 설비와 책임자 · 행동 · 시한이 먼저입니다.')]),
dict(id='s3', short='놓친 고장 먼저', title='혼동행렬 대시보드 — 정확도 대신 놓친 고장을 맨 앞에', concept='지표 배치', en='FN-first metric layout', tag='배치 순서: ① 놓친 고장(FN) ② 재현율 ③ 헛걸음(FP) · 알림 수 ④ 정확도',
 scenes=[('실습', '주판봇팀', 'X3'), ('심사', '심판', '박사')], sim='알림 기준과 지표 배치',
 situation='마모 점수 알림 기준을 정하는 회의입니다. 화면 맨 위 큰 숫자가 “정확도 96%”인 화면과 “놓친 고장 4대”인 화면이 있습니다. 같은 기준, 같은 데이터입니다. 어느 화면이 회의를 바른 결론으로 이끌까요?',
 why=dict(problem='사람은 화면 맨 위의 큰 숫자를 결론으로 받아들입니다.', limit='고장이 드물면 정확도는 늘 높게 나옵니다(챕터 24의 “정확도는 다수를 따라간다”). 정확도를 맨 앞에 두면 위험한 기준이 좋아 보입니다.', solution='혼동행렬 대시보드의 순서를 정해 둡니다. ① 놓친 고장(FN) — 빨간 큰 카드 ② 재현율 ③ 헛걸음(FP)과 알림 수 ④ 정확도는 맨 뒤 작게. 그리고 기준 손잡이를 같은 화면에 두어 “기준을 바꾸면 무엇이 바뀌는지”를 회의에서 함께 봅니다.', easy='건강검진 결과지에서 “정상 항목 48개”보다 “재검 필요 1개”가 맨 위에 있어야 합니다.'),
 talk=[('doc', 'think', '알림 기준을 움직이고, 배치를 바꿔 보세요. 같은 숫자인데 맨 위에 무엇이 오느냐에 따라 느낌이 달라집니다.'),
       ('robo', 'chart', '기준 0.90이면 정확도 96%! 최고 기준이야, 이걸로 정하자!'),
       ('fly', 'arms', '0.90이면 고장 6대 중 4대를 놓쳐. 놓친 고장 카드를 맨 위에 두면 아무도 0.90을 고르지 않아.')],
 panel_title='직접 해 보기 — 알림 기준과 혼동행렬 대시보드 (AI4I 100행)',
 panel='<label class="sl">마모 알림 기준 <input type="range" id="ft" min="0.1" max="0.95" step="0.05" value="0.90"> <b id="ftv"></b></label><div class="chipset"><button type="button" class="bt" id="fl0" aria-pressed="true">놓친 고장 먼저</button><button type="button" class="bt" id="fl1" aria-pressed="false">정확도 먼저</button></div><div id="fc"></div><div class="tbl"><table id="fm"></table></div>',
 explain='<p>강좌 실습의 혼동행렬 대시보드는 네 자리 표와 지표 카드를 한 화면에 둡니다. 여기서 정할 것은 계산이 아니라 순서입니다. 이 연구실의 기본 순서는 놓친 고장 → 재현율 → 헛걸음 · 알림 수 → 정확도입니다. 챕터 24 교안의 한 줄 “몇 개 맞혔냐 말고, 몇 개 놓쳤냐로 보고하라”를 화면 배치로 옮긴 것입니다.</p><p>기준 0.30에서는 놓친 고장 0대, 알림 65대입니다. 0.40에서는 놓친 고장 1대, 알림 52대입니다. 어느 쪽을 고를지는 챕터 24 · 28처럼 놓침과 알림의 비용으로 정합니다. 대시보드는 그 맞교환을 회의 자리에서 바로 보이게 하는 도구입니다.</p>',
 interp='기준 0.90은 정확도 96%로 가장 높지만 놓친 고장이 4대입니다. 놓친 고장을 맨 앞에 두면 회의는 0.30~0.40 사이에서 알림 수와 맞바꾸는 논의로 갑니다.',
 limit='대시보드는 분석 결과를 보여 주는 화면입니다. 이 결과를 현장에서 매일 쓰는 도구로 배포하는 방식은 다음 챕터 종합 프로젝트에서 정합니다.',
 aicheck='<p>AI에게 대시보드 요약 문장을 부탁했더니 이렇게 왔습니다. <b>“알림 기준 0.90 적용 시 정확도 96.0%로 최적입니다. 헛걸음 0건으로 현장 부담이 없습니다. 도입을 권고합니다.”</b></p><ol><li>정확도와 헛걸음 숫자는 맞습니다. 그런데 놓친 고장 4대(재현율 33%)가 빠졌습니다.</li><li>“최적”의 기준이 정확도 하나입니다. 고장이 6%뿐인 데이터에서는 “전부 정상”도 94%입니다.</li><li>요약 문장에도 대시보드와 같은 순서(놓친 고장 먼저)를 지키라고 다시 부탁합니다.</li></ol>' + say('doc', 'judge', 'AI의 요약도 화면 배치처럼 순서가 결론을 만듭니다. 요약 첫 문장에 놓친 고장 수가 오게 부탁하세요.'),
 check=dict(title='여기까지 됐나요?', items=['질문의 종류(비교 · 추세 · 관계 · 구성 · 분포)로 그래프를 고르고, AI 요청문에 축과 기준선을 적었다', 'KPI 카드 → 구간 막대 → 작업지시서 카드 순으로 현장용 화면을 만들었다', '혼동행렬 대시보드에서 놓친 고장을 맨 앞, 정확도를 맨 뒤에 두었다'], ask='설비 데이터(AI4I 100행)로 HTML 한 장짜리 아침 회의 대시보드를 만들어 줘. [맨 위] KPI 카드 네 개: 놓친 고장(빨강, 가장 크게) · 위험 설비 수 · 알림 수 · 정확도(가장 작게). [가운데] 정상(0~0.40) · 주의(0.40~0.70) · 위험(0.70 이상) 설비 수 가로 막대, 색은 청록 · 주황 · 빨강. [아래] 위험 설비 카드: UID · 마모 점수 · 책임자(팀장 + 안전요원) · 행동(즉시 가동 중지 · 교체) · 시한(1시간 내). [조건] 외부 라이브러리 없이, 휴대폰 화면에서 가로 스크롤이 생기지 않게.'),
 quiz=[dict(q='고장이 드문 설비의 알림 기준 대시보드에서 맨 앞에 둘 숫자는?', o=['정확도', '놓친 고장 수', '전체 설비 수'], a=1, why='고장이 드물면 정확도는 늘 높습니다. 놓친 고장 수를 맨 앞에 두어야 위험한 기준을 고르지 않습니다.')]),
],
duel=dict(q='회의에서 마모 알림 기준을 정할 때, 어느 화면으로 정할까?', intro='같은 AI4I 100행으로, 두 화면이 맨 위 숫자를 가장 좋게 만드는 기준을 고르게 했습니다. 판정은 그 기준에서 놓친 고장 수입니다.',
 fly_pick='놓친 고장 먼저 화면 — 놓친 고장이 0인 가장 높은 기준', fly_line='놓친 고장 0부터.', robo_pick='정확도 먼저 화면 — 정확도가 가장 높은 기준', robo_line='정확도 최고가 최고지!',
 metric='놓친 고장(대)', step=1, higher=False,
 run='var D=window.__D31;function cm(t){var tp=0,fp=0;D.forEach(function(r){if(r[8]>=t){if(r[6])tp++;else fp++;}});return {fn:6-tp,acc:(tp+94-fp)/100};}var bt=0.05,ba=-1,ft=0.05;for(var i=1;i<=19;i++){var t=i*5/100,c=cm(t);if(c.acc>ba){ba=c.acc;bt=t;}if(c.fn===0)ft=t;}var f=cm(ft).fn,r=cm(bt).fn;return {fly:f,robo:r,flyTxt:f+"대 (기준 "+ft.toFixed(2)+")",roboTxt:r+"대 (기준 "+bt.toFixed(2)+")"};',
 announce='return "놓친 고장 먼저 화면은 "+r.fly+"대, 정확도 먼저 화면은 "+r.robo+"대를 놓치는 기준을 골랐어요.";',
 verdict='return res==="F"?"초파리팀 승. 정확도를 맨 앞에 둔 화면은 정확도 96%인 기준 0.90을 골랐고, 그 기준은 고장 6대 중 4대를 놓칩니다.":"주판봇팀 승.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 그래프 고르기</td><td>비교 · 추세 · 관계 · 구성 · 분포</td><td>AI 요청문에 축 · 기준선 · 강조</td></tr>'
 '<tr><td>2 KPI 화면</td><td>KPI 카드 → 구간 막대 → 작업지시서 카드</td><td>반장용 · 공장장용은 순서만 다르게</td></tr>'
 '<tr><td>3 놓친 고장 먼저</td><td>FN → 재현율 → FP · 알림 수 → 정확도</td><td>몇 개 놓쳤나로 보고</td></tr></tbody></table></div>',
outro=[('doc', 'verdict', '대시보드의 순서는 회사가 무엇을 가장 무겁게 보는지에 대한 약속입니다. 놓친 고장을 맨 앞에 두는 것부터 시작하세요.'),
       ('fly', 'coffee', '원그래프는 조각이 셋을 넘으면 안 써. 막대로 바꿔.'),
       ('robo', 'cry', '정확도 96%를 크게 띄웠다가 고장 네 대를 놓쳤어… 빨간 카드 맨 위로 옮길게.'),
       ('x3', 'joy', '우리 아침 회의 화면을 바꿨어요. 맨 위 빨간 숫자가 0이면 회의가 5분 만에 끝나요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch32_final_project.html">챕터 32 종합 프로젝트</a>에서 병목 과제 하나를 골라 분석 · 자동화 산출물을 완성하고, 모델을 현장에 배포하는 방식을 정합니다.</p>',
gloss={'대시보드': ('대시보드', '용어', '여러 지표와 그래프를 한 화면에 모은 것.', 'dashboard', 's2'),
       'KPI': ('KPI(핵심 성과 지표)', '약어', '매일 확인할 몇 개의 숫자.', 'kpi', 's2'),
       '차트 선택': ('차트 선택', '용어', '질문의 종류(비교 · 추세 · 관계 · 구성 · 분포)로 그래프를 고르는 일.', 'chart-choice', 's1'),
       '지표 배치': ('지표 배치', '용어', '화면에서 지표를 놓는 순서. 맨 앞의 숫자가 결론이 되기 쉽다.', 'metric-layout', 's3')},
facts=[('F1', 'AI4I 실습 100행의 마모 점수 구간은 0.40 · 0.70 경계에서 정상 48 · 주의 39 · 위험 13대다', '문헌 사실', 'ai', 's2', '실습 데이터 직접 계산'),
       ('F2', '마모 알림 기준 0.90은 정확도 96%이지만 고장 6대 중 4대를 놓치고, 0.30은 놓친 고장 0대 · 알림 65대다', '문헌 사실', 'ai', 's3', '실습 데이터 직접 계산'),
       ('F3', '작업지시서 카드의 위험 자리는 책임자 · 행동 · 시한이 모두 적힌다', '문헌 사실', 'wo', 's2', '3.2 위험 카드 템플릿')],
refs=[dict(id='wo', title='오류를 잡는 작업지시서 — 작업지시서 카드 앱 (교안 PDF, 3 · 4회차)', by='안상선'),
      dict(id='cmd', title='혼동행렬 대시보드 (강좌 실습 HTML)', by='강좌 실습 자료'),
      dict(id='ai', title='AI4I 실습 데이터 100행 (교안 파일 이름 ai4i_2024_mini.csv · 공개 원본 AI4I 2020)', by='강좌 실습 자료')],
models=['원자료의 “AI4I 2024”를 이 페이지에서는 공개 원본 이름인 “AI4I 2020”으로 바꿉니다.', '회의 질문 여섯 개와 화면 배치 예시는 설명용입니다.', '색 약속(빨강 · 주황 · 청록)은 이 연구실의 약속입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
var D=''' + json.dumps(_D, ensure_ascii=False, separators=(',', ':')) + r''';window.__D31=D;
var GT=['막대','선','산점도','누적 막대','막대 분포'];
var Q=[['교대별(주 · 야) 불량 수 비교',0,'가로축 교대, 세로축 불량 수, 기준 불량 수를 주황 점선으로'],['지난 8주 판정 불가 비율의 변화',1,'가로축 주차, 세로축 %, 점검 기준 5%를 빨간 점선으로'],['토크와 고장의 관계',2,'가로축 회전수, 세로축 토크, 고장 설비는 빨간 점으로'],['라인별 불량 유형 구성',3,'가로축 라인, 막대 안을 불량 유형별 색으로 나눠'],['설비 100대 마모 점수가 어떻게 퍼져 있나',4,'가로축 마모 점수 구간, 세로축 설비 수, 0.40 · 0.70 경계선 표시'],['라인 A · B의 OEE 세 비율 비교',0,'가로축 가용률 · 성능률 · 양품률, 라인별 막대 두 개씩']],qa={};
function chr(){$('#ch').innerHTML=Q.map(function(q,i){return '<div style="margin:8px 0;padding:8px 10px;border:1px solid #e3e7ec;border-radius:10px"><div>'+(i+1)+'. '+q[0]+'</div><div class="chipset" style="margin-top:6px">'+GT.map(function(g,j){var on=qa[i]===j,cls=on?(j===q[1]?' good':' badc'):'';return '<button type="button" class="bt'+cls+'" data-i="'+i+'" data-j="'+j+'" aria-pressed="'+on+'">'+g+'</button>';}).join('')+'</div></div>';}).join('');
 $$('#ch .bt').forEach(function(b){b.onclick=function(){qa[+b.dataset.i]=+b.dataset.j;chr();};});
 var n=Object.keys(qa).length,ok=Q.filter(function(q,i){return qa[i]===q[1];}).length;
 $('#chout').innerHTML='고른 질문 '+n+'/6 · 맞음 <b class="big">'+ok+'</b>'+(n===6&&ok<6?' — 빨간 것은 질문의 종류(비교 · 추세 · 관계 · 구성 · 분포)를 다시 보세요.':'');
 var last=-1;for(var k=0;k<Q.length;k++)if(qa[k]===Q[k][1])last=k;
 $('#chp').textContent=last<0?'맞게 고른 질문이 생기면 AI 요청문이 여기에 나옵니다.':'[그래프 요청] 질문: '+Q[last][0]+'\n그래프: '+GT[Q[last][1]]+'그래프\n축 · 강조: '+Q[last][2]+'\n색 약속: 빨강 = 위험 · 놓침, 주황 = 주의 · 기준선, 청록 = 정상\n제목에 질문을 그대로 쓰고, 그래프 아래에 한 줄 해석을 붙여 줘.';}
chr();
var vw=0;
function kr(){var a=+$('#k1').value,b=Math.max(a+0.05,+$('#k2').value);$('#k1v').textContent=a.toFixed(2);$('#k2v').textContent=b.toFixed(2);$('#vw0').setAttribute('aria-pressed',vw===0);$('#vw1').setAttribute('aria-pressed',vw===1);
 var z=[0,0,0],sum=0,fail=0,R=[];D.forEach(function(r){var k=r[8]<a?0:r[8]<b?1:2;z[k]++;sum+=r[8];fail+=r[6];if(k===2)R.push(r);});R.sort(function(p,q){return q[8]-p[8];});
 var C=[['위험 설비',z[2]+'대','#c9302c'],['주의 설비',z[1]+'대','#d9822b'],['평균 마모 점수',(sum/100).toFixed(2),'#0b7a86'],['고장 기록',fail+'대','#333']];if(vw===1)C=[C[2],C[3],C[1],C[0]];
 $('#kc').innerHTML=C.map(function(c,i){return '<div style="flex:1 1 120px;border:1px solid #e3e7ec;border-radius:12px;padding:10px 12px"><div style="font-size:13px;color:#555">'+c[0]+'</div><div style="font-size:'+(i===0?26:20)+'px;font-weight:700;color:'+c[2]+'">'+c[1]+'</div></div>';}).join('');
 var s='',x=0,col=['#0b7a86','#d9822b','#c9302c'],nm=['정상','주의','위험'];z.forEach(function(v,i){var w=v/100*580;s+='<rect x="'+(10+x)+'" y="20" width="'+w+'" height="36" fill="'+col[i]+'" fill-opacity="0.85"/>'+(w>40?'<text x="'+(10+x+w/2)+'" y="43" font-size="13" text-anchor="middle" fill="#fff">'+nm[i]+' '+v+'</text>':'');x+=w;});
 s+='<text x="10" y="78" font-size="11" fill="#555">설비 100대 · 경계 '+a.toFixed(2)+' / '+b.toFixed(2)+'</text>';$('#kb').innerHTML=s;
 var cards=R.slice(0,vw===0?13:5).map(function(r){return '<div style="display:inline-block;margin:4px;padding:8px 10px;border:2px solid #c9302c;border-radius:10px;min-width:150px"><b>'+r[0]+'</b> · 마모 '+r[8].toFixed(2)+'<br><span style="font-size:13px">팀장 + 안전요원 · 즉시 가동 중지 · 교체 · <b>1시간 내</b></span></div>';}).join('');
 $('#kl').innerHTML='<p style="margin:8px 0 4px"><b>위험 설비 작업지시서 카드</b> '+(vw===1&&R.length>5?'(상위 5장 · 나머지 '+(R.length-5)+'장은 눌러서 보기)':'('+R.length+'장)')+'</p>'+(cards||'<p>위험 설비가 없습니다.</p>');}
['#k1','#k2'].forEach(function(s){$(s).oninput=kr;});$('#vw0').onclick=function(){vw=0;kr();};$('#vw1').onclick=function(){vw=1;kr();};kr();
var fl=0;
function fr(){var t=+$('#ft').value;$('#ftv').textContent=t.toFixed(2);$('#fl0').setAttribute('aria-pressed',fl===0);$('#fl1').setAttribute('aria-pressed',fl===1);
 var tp=0,fp=0;D.forEach(function(r){if(r[8]>=t){if(r[6])tp++;else fp++;}});var fn=6-tp,tn=94-fp,acc=(tp+tn)/100,rc=tp/6;
 var K=[['놓친 고장(FN)',fn+'대','#c9302c'],['재현율',(100*rc).toFixed(0)+'%','#d9822b'],['알림 수 · 헛걸음',(tp+fp)+'대 · '+fp+'대','#0b7a86'],['정확도',(100*acc).toFixed(0)+'%','#555']];if(fl===1)K=K.slice().reverse();
 $('#fc').innerHTML='<div class="chipset" style="gap:10px">'+K.map(function(k,i){var big=i===0;return '<div style="flex:'+(big?'2 1 200px':'1 1 110px')+';border:'+(big?'2px':'1px')+' solid '+(big?k[2]:'#e3e7ec')+';border-radius:12px;padding:10px 12px"><div style="font-size:13px;color:#555">'+k[0]+'</div><div style="font-size:'+(big?34:18)+'px;font-weight:700;color:'+k[2]+'">'+k[1]+'</div></div>';}).join('')+'</div>';
 $('#fm').innerHTML='<thead><tr><th></th><th>알림 안 함</th><th>알림</th></tr></thead><tbody><tr><td>실제 정상</td><td>TN '+tn+'</td><td>FP '+fp+'</td></tr><tr><td>실제 고장</td><td style="background:#fbe3e1;color:#c9302c;font-weight:700">FN '+fn+'</td><td>TP '+tp+'</td></tr></tbody>';}
$('#ft').oninput=fr;$('#fl0').onclick=function(){fl=0;fr();};$('#fl1').onclick=function(){fl=1;fr();};fr();
'''
)
