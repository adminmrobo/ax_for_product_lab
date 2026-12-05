# 첫 화면 — 연구실 지도
IDX['desc'] = COURSE + '(온라인)을 처음 접하는 분을 위한 해설 연구실. 35챕터 지도, 3D 공장 캠퍼스, 챕터별 실험·퀴즈·팀 대항전, 실전 연습장.'
IDX['cover_alt'] = '흰 바닥의 3D 공장 캠퍼스. 도입·특화·실습 세 줄에 35챕터 작업대가 놓여 있고, 해설이 열린 챕터는 색 지붕과 화면이 켜져 있다. 앞쪽에 박사·하루·초파리 연구원·주판봇이 서 있다.'
IDX['stage_desc'] = {'도입': 'AI 개념 정리 · 실습 환경 · 프롬프트 양산', '특화': '실패 사례 · 하네스 엔지니어링 · 봇과 n8n 자동화 · 보고서·SOP', '실습': '데이터 분석 · 분류기 · 이상 탐지 · 외관검사 · 교안 · Demo Day'}
IDX['refs'] = [
    dict(id='notion', title='AI 활용 제조현장 AX 실무 전문강사 양성과정 : 온라인 (노션 강좌 안내)', by='안상선', URL='https://app.notion.com/p/mrobo2016/AI-AX-3cd17a4520ed808b9db7c788d2d7c33c'),
    dict(id='a01', title='A01 오리엔테이션 교안 (PDF)', by='안상선'),
    dict(id='md01', title='머신러닝과 딥러닝 MD-1 「AI 지도 그리기」 교안 (PDF)', by='안상선'),
]
IDX['models'] = ['3D 캠퍼스의 건물 크기와 배치는 설명용입니다.', '챕터 계획은 노션 표 기준이며 강의 진행 중 달라질 수 있습니다.']
IDX['body'] = '''
<header class="hero"><div class="wrap">
<div class="kicker">AI 활용 제조현장 AX 실무 전문강사 양성과정 · 해설 연구실</div>
<h1>제조 AX 연구실<br><span style="font-size:.55em;color:#5b6874">현장 노하우를 AI로 가르치는 강사가 되는 35챕터</span></h1>
<p class="question">“현장에서 손으로 하던 일을, AI와 함께 하는 방법으로 바꾸고 — 그 방법을 동료에게 가르칠 수 있을까?”</p>
<p>이 연구실은 노션 강좌 안내 페이지와 교안을 바탕으로, AI를 처음 접하는 제조 현장 재직자도 끝까지 읽을 수 있게 풀어 쓴 해설입니다. 위의 3D 캠퍼스에서 색 지붕이 켜진 건물을 누르면 그 챕터 해설로 갑니다.</p>
<div class="statgrid">
 <div><b>35</b><span>챕터 (34·35는 Demo Day 하나)</span></div>
 <div><b>160H</b><span>공통 40H + 특화 60H + 실습 60H</span></div>
 <div><b>30 : 70</b><span>이론 대 실습 비중</span></div>
 <div><b>4</b><span>산출물 — 커리큘럼 · 교안 · 데이터셋 · 시연</span></div>
</div>
<div class="talk">''' + say('doc', 'front', '어서 오세요. 이 연구실의 목표는 도구 사용법이 아니라 <b>“내 현장의 일을 AI로 바꾸고, 그걸 가르치는 힘”</b>입니다. 코드를 몰라도 괜찮습니다.') + say('robo', 'coin', '도구는 많을수록 좋지! ChatGPT, Claude, Gemini, Qwen, n8n… 전부 다 켜자!') + say('fly', 'point', '잠깐. 도구보다 먼저 “어느 일에서 몇 시간을 줄일지”부터 정해야 해. 챕터 5에서 그걸 보여 줄게.') + '''</div>
</div></header>

<section class="level" id="course"><div class="wrap">
<h2>강좌 안내</h2>
<div class="first3"><h3>처음 오신 분께 — 이 과정을 3줄로</h3><ol>
<li><b>무엇을</b> 생성형 AI로 현장 문서(생산일보·품질보고서·작업지시서·SOP)를 만들고, 데이터를 분석·시각화하는 방법을 배웁니다.</li>
<li><b>왜 중요한가</b> 도구를 쓰는 사람은 많지만, 현장 공정을 알면서 도구를 이어 줄 수 있는 강사는 드뭅니다.</li>
<li><b>업무에서는</b> 과정이 끝나면 7·14·21시간짜리 단기 교육을 직접 설계해 출강할 수 있는 포트폴리오가 남습니다.</li></ol>
<span class="nocode">코드·수식을 몰라도 됩니다. Excel을 쓸 수 있고 새 도구에 거부감이 없으면 충분합니다.</span>
<details><summary>자주 나오는 영어 약어 풀이</summary><ul>
<li><b>AX</b> — AI Transformation. AI로 일하는 방식 자체를 바꾸는 일</li>
<li><b>DX</b> — Digital Transformation. 디지털로 일하는 방식을 바꾸는 일 (AX는 그 안의 AI 쪽)</li>
<li><b>LLM</b> — 대규모 언어 모델. ChatGPT·Claude 같은 글을 만들어 내는 AI</li>
<li><b>SOP</b> — 표준작업절차서(Standard Operating Procedure)</li>
<li><b>OEE</b> — 설비종합효율. 가동률 × 성능률 × 양품률</li>
<li><b>n8n</b> — 여러 프로그램을 이어 일을 자동으로 처리하는 워크플로 도구</li></ul></details></div>
<div class="steps">
<div><span class="n">1</span><b>교육 목표</b>제조 AX 이해 · 생성형 AI 문서화 · 데이터 분석·시각화 · 단기 교육 설계·전달</div>
<div><span class="n">2</span><b>교육 대상</b>제조현장 재직자 · 강사 활동 희망자 · AX 혁신 리더</div>
<div><span class="n">3</span><b>운영 방식</b>공통과정 온라인 선수학습 + 특화·실습 오프라인 집체교육, 모의강의(Demo Day)와 1:1 멘토링</div>
<div><span class="n">4</span><b>준비물</b>인터넷 연결 PC, Google 계정, 생성형 AI 도구 계정(무료 가능). 실습은 Colab · Notion · 생성형 AI 웹 도구</div>
</div>
</div></section>

<section class="level" id="chapters"><div class="wrap">
<h2>35챕터 지도</h2>
<p>도입 → 특화 → 실습의 세 단계로, <b>이론 학습 → 실무 적용 → 실행·출강</b> 흐름을 따라갑니다. 34개 페이지(34·35는 한 페이지) 모두 강의 자료(교안 PDF · 실습 데이터 · 노션 실습 페이지)를 바탕으로 한 해설입니다. 카드를 누르면 그 챕터로 갑니다.</p>
{{CHAPTERS}}
</div></section>

<section class="level" id="check"><div class="wrap">
<h2>원자료 점검 — 이 사이트가 바꾼 숫자</h2>
<p>노션 강좌 안내와 오리엔테이션 교안(A01)을 맞춰 보니 서로 다른 숫자가 있었습니다. 숨기지 않고 어떻게 적었는지 밝혀 둡니다.</p>
<div class="checkbox"><h4>① 총 교육 시간</h4><p>A01 교안은 <b>“공통 20H + 특화 60H + 실습 60H = 총 160H”</b>라고 적었지만, 이 셋을 더하면 140H입니다. 노션 강좌 안내는 공통과정을 <b>40H</b>로 적고 있고, 40H로 보면 합이 160H로 맞습니다. 원자료의 “공통 20H”를 이 페이지에서는 <b>“공통 40H”</b>로 바꿉니다.</p></div>
<div class="checkbox"><h4>② 단계별 챕터 범위</h4><p>A01 교안은 도입 1~5 · 특화 6~22 · 실습 23~35로, 노션 계획표는 도입 1~4 · 특화 5~21 · 실습 22~35로 나눴습니다. 이 사이트는 <b>노션 계획표</b>를 따릅니다. 노션 강의자료 모음(데이터베이스)에는 지금 27개 페이지가 있고 그중 두 개(19·20번)는 같은 내용이 겹쳐 있어, 챕터 번호는 계획표의 35챕터를 기준으로 삼았습니다.</p></div>
<div class="checkbox"><h4>③ 문서 자동화 시간 절감</h4><p>A01 교안은 문서 네 종의 자동화를 “평균 약 75% 시간 절감”으로 적었습니다. 표의 숫자로 다시 계산하면 합계 기준 220분 → 63분으로 <b>약 71%</b>, 네 문서 절감률의 단순 평균은 <b>72.5%</b>입니다. 이 사이트는 <b>“약 71%(합계 기준)”</b>로 바꿉니다. 자세한 계산은 <a href="chapters/ch01_orientation.html#s2">챕터 1 단계 2</a>에 있습니다.</p></div>
<div class="checkbox"><h4>④ 과정 이름</h4><p>교안 파일 이름 일부에 “DX”가 남아 있지만, 과정 이름은 <b>AX</b>(AI 활용)로 통일합니다.</p></div>
</div></section>

<section class="level" id="teams"><div class="wrap">
<h2>연구실의 두 팀과 심판</h2>
<p>각 챕터마다 두 팀이 같은 문제에 다른 답을 내고, 박사가 숫자로 판정합니다. 초파리팀은 그럴듯한 AI 답부터 의심하고, 주판봇팀은 도구를 크게 많이 써 봅니다. 어느 팀이 늘 이기지는 않습니다.</p>
{{TEAMS}}
</div></section>

<section class="level" id="how"><div class="wrap">
<h2>이 연구실에서 공부하는 법</h2>
<div class="steps">
<div><span class="n">1</span><b>3D 무대 둘러보기</b>표지의 공장은 끌어서 돌리고, 물건에 손을 대면 설명이 나옵니다. 무대가 안 보여도 본문은 그대로 읽을 수 있습니다.</div>
<div><span class="n">2</span><b>3줄 상자부터</b>각 챕터 처음의 “3줄” 상자만 읽어도 무엇을, 왜 배우는지 잡힙니다.</div>
<div><span class="n">3</span><b>버튼 눌러 보기</b>손잡이와 버튼은 눌러도 아무것도 망가지지 않습니다. 숫자가 어떻게 바뀌는지만 보세요.</div>
<div><span class="n">4</span><b>AI 판단 코너</b>AI가 낸 답에서 이상한 점을 찾는 연습입니다. 강사가 되면 가장 많이 쓰는 힘입니다.</div>
<div><span class="n">5</span><b>실전 연습장</b>마지막 장에서 파레토 분석, 하네스 점검, 문서 자동화 계산을 미션으로 풀어 봅니다.</div>
</div>
''' + say('moa', 'cheer', '막히면 그 자리에서 멈춰도 괜찮아요! 처음엔 다들 오래 봐요.') + '''
</div></section>
'''
