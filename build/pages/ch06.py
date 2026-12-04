# 챕터 6 · 하네스 엔지니어링 ① 경영환경 분석 — H5 프롬프트 5단계 워크북 + 노션 챕터 6 실습(파레토·뉴스 브리핑)
PAGE = dict(
num='06', slug='harness1', short='하네스 ①', scene='ch06',
title='하네스 엔지니어링 ① 경영환경 분석', title_en='Harness engineering 1: from rough prompt to reusable skill', subtitle='러프 지시에서 원샷 호출까지, 그리고 불량 20건',
kicker='챕터 6 · 특화 단계 · 실습',
question='“30분 걸리던 보고서를, 한 줄 호출로 5분에 끝낼 수 있을까?”',
desc='AI 활용 제조현장 AX 실무 전문강사 양성과정 챕터 6 해설 — 프롬프트 5단계(러프 지시·피드백 3축·개선 4요소·스킬 저장·원샷 호출), 불량 20건 파레토 분석, 경영환경 뉴스 브리핑 하네스.',
cover_alt='흰 공장 바닥 위 컨베이어에 러프 지시·피드백 3축·개선 4요소·스킬 저장·원샷 호출 다섯 공정이 늘어서 있고, 뒤쪽에 스크래치 23·찍힘 12·치수불량 10·이물질 7·미조립 3 불량 막대가 서 있는 3D 장면',
hud='<b>하네스 공정</b> · 상자가 공정을 지날수록 색이 바뀐다 · 뒤쪽 막대 = 불량 55개 파레토',
intro='<p><b>하네스</b>는 AI에게 일을 맡길 때 역할·맥락·제약·출력형식·검증을 묶어 고정한 틀입니다. 이 챕터에서는 러프한 첫 지시를 다듬어 “나의 스킬”로 저장하는 다섯 단계를 익히고, 그 틀로 불량 데이터와 경영환경 뉴스를 분석해 봅니다.</p>',
kpis=[('30→5분', '스킬 저장 뒤 원샷 호출 (교안 예시)'), ('3축', '형식 · 내용 · 톤, 0~5점'), ('55개', '불량 20건의 총수량'), ('81.8%', '상위 3개 유형의 누적 비율')],
hero_talk=[('doc', 'front', '프롬프트는 한 번 쓰고 버리는 문장이 아니라, 다듬어서 저장하는 나의 자산입니다. 오늘 그 첫 자산을 만듭니다.'),
           ('robo', 'coin', '처음부터 완벽한 프롬프트를 쓰면 되잖아! 조건 50개 넣자!'),
           ('fly', 'clip', '완벽한 문장을 만들려다 아예 못 시작해. 일단 러프하게 던지고 고치는 게 먼저야.')],
first3=('러프 지시 → 피드백 3축 → 개선 4요소 → 스킬 저장 → 원샷 호출의 다섯 단계로 프롬프트를 “재사용하는 틀(하네스)”로 만듭니다.',
        '매번 새로 쓰는 프롬프트는 결과가 들쭉날쭉하고 자산으로 남지 않습니다. 틀로 저장하면 다음엔 제목 한 줄로 같은 품질이 나옵니다.',
        '불량 데이터 정리, 주간 품질 보고, 경영환경 뉴스 브리핑처럼 반복되는 일이 첫 하네스 후보입니다.'),
abbr=[('SOP', '표준작업지침서(Standard Operating Procedure)'), ('4M', '사람(Man)·설비(Machine)·재료(Material)·방법(Method) — 불량 원인을 나누는 네 갈래'), ('Pareto', '파레토 — 많이 일어나는 순서로 늘어놓아 핵심 소수를 찾는 분석')],
recap='챕터 5에서 “숫자에서 시작하라”를 배웠습니다. 하네스는 그 숫자와 형식을 AI 지시문 안에 고정하는 방법입니다.',
links=[('노션 챕터 6 페이지', 'https://app.notion.com/p/58217a4520ed827180df8174c2d71a72', '불량 데이터 20건과 뉴스 브리핑 실습 원문')],
why=[('같은 질문, 매번 다른 답', '프롬프트를 매번 새로 쓰면 형식·톤이 그때그때 달라 보고서로 쓰기 어렵습니다.'),
     ('혼자 써 보기에 머문다', '잘 된 프롬프트가 개인 메모장에만 있으면 팀 자산이 되지 않습니다.'),
     ('가르치려면 틀이 필요하다', '“역할·제약·예시·트리거”처럼 이름 붙은 틀이 있어야 동료에게 전할 수 있습니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 5(숫자·권한 먼저) → <b>챕터 6(하네스 ①)</b> → 챕터 7(뉴스 수집·구조화) → 챕터 8(할루시네이션 제거) → 챕터 9(하네스 종합) → 챕터 11(하네스의 한계)</p>',
why_say=('asst', 'smile', '이 다섯 단계를 여기서는 “5단계 프롬프트 다듬기”라고 부를게요. 하나씩 올라가면 30분 일이 5분이 된대요.'),
steps=[
dict(id='s1', short='러프 + 3축', title='러프 지시와 피드백 3축 — 먼저 던지고, 차이만 고친다', concept='러프 지시와 피드백 3축', en='rough prompt and three axis feedback', tag='방법: 목적·독자·형식 → 형식·내용·톤 채점',
 scenes=[('실습', '주판봇팀', 'X3')],
 situation='“이번 주 품질 이슈 보고서”를 AI에게 시키려는데, 완벽한 지시문을 쓰려다 10분째 빈 화면만 보고 있다면?',
 why=dict(problem='완벽한 문장을 만들려는 부담이 호출 자체를 막습니다.', limit='결과가 기대와 다르면 처음부터 다시 쓰느라 시간이 두 배로 듭니다.', solution='목적·독자·형식 세 가지만 채워 먼저 던지고(러프 지시), 결과를 형식·내용·톤 세 축으로 0~5점 채점해 낮은 축만 고칩니다.', easy='초벌구이 후 재벌구이. 처음부터 완성품을 굽지 않습니다.'),
 math=dict(q='세 축 점수를 어떻게 합쳐요? 평균을 내면 되나요?', school='합과 최솟값 — 가장 약한 고리 찾기', eq='개선할 축 = 점수가 가장 낮은 축',
  rows=[('형식 0~5', '요청한 모양(표·목록·1페이지)인가'), ('내용 0~5', '사실·수치가 맞고 근거 데이터에 기반했나'), ('톤 0~5', '독자(팀장·대표)에게 맞는 격식·길이인가'), ('합계 /15', '전체 수준을 보는 참고값')],
  calc='형식 2 · 내용 4 · 톤 5 → 합계 11/15<br>평균은 3.7점이지만, 고칠 곳은 <b>가장 낮은 형식(2점)</b> 하나<br>→ “반드시 표 5행으로” 같은 형식 강제 문장을 추가',
  comment='평균만 보면 괜찮아 보이는데, 제일 낮은 축 하나를 고치는 게 핵심이네요.'),
 talk=[('doc', 'think', 'X3 씨, 아래 세 손잡이로 AI 첫 결과를 채점해 보세요. 어느 축을 먼저 고쳐야 할까요?'),
       ('robo', 'happy', '점수 낮은 거 다 한꺼번에 고치면 되지!'),
       ('fly', 'point', '한꺼번에 고치면 뭐가 효과 있었는지 몰라. 가장 낮은 하나만.')],
 panel_title='직접 해 보기 — AI 첫 결과 채점하기 (3축 점수표)',
 panel='<div class="w-row"><label class="sl">형식 <input type="range" id="ax0" min="0" max="5" value="2"><b id="ax0v">2</b></label><label class="sl">내용 <input type="range" id="ax1" min="0" max="5" value="4"><b id="ax1v">4</b></label><label class="sl">톤 <input type="range" id="ax2" min="0" max="5" value="5"><b id="ax2v">5</b></label></div><div class="w-out" id="axout"></div>',
 explain='<p>러프 지시 예: “이번 주 품질 이슈를 정리해서 품질팀장에게 보낼 한 페이지 보고서를 표 형식으로 만들어 줘. 데이터는 붙여 넣을 테니 형식부터 잡아 줘.” ① 목적(품질 보고서) ② 독자(품질팀장) ③ 형식(표 + 한 페이지)만 있으면 충분합니다.</p>',
 interp='흔한 실수 셋: “잘 만들어 줘”만 쓰고 목적을 비우기, 모든 조건을 한 번에 적으려다 멈추기, 결과가 다르면 처음부터 다시 쓰기.',
 limit='3축 채점으로 무엇이 부족한지는 알지만, 어떤 문장으로 고칠지는 아직입니다. 다음 단계의 개선 4요소가 그 문장입니다.',
 quiz=[dict(q='러프 지시에서 꼭 채울 세 가지는?', o=['역할·제약·예시', '목적·독자·형식', '형식·내용·톤'], a=1, why='러프 지시는 목적·독자·형식만. 형식·내용·톤은 결과를 채점하는 세 축입니다.'),
       dict(q='형식 1 · 내용 4 · 톤 3이면 먼저 고칠 축은?', o=['형식', '내용', '톤'], a=0, why='가장 낮은 축 하나만 고칩니다.')]),
dict(id='s2', short='4요소 + 저장', title='개선 4요소와 스킬 저장 — 30분 일이 5분이 되는 이유', concept='개선 4요소와 스킬 저장', en='four elements and skill saving', tag='방법: 역할·제약·예시·트리거 → 제목·태그·본문·입력형식',
 scenes=[('조별발표', '초파리팀', 'X1')],
 situation='매주 월요일 같은 품질 보고서를 만듭니다. 매번 30분씩 프롬프트를 다시 쓰고 있다면, 한 달에 몇 시간을 버리는 걸까요?',
 why=dict(problem='잘 다듬은 프롬프트도 저장하지 않으면 다음 주에 다시 처음부터 씁니다.', limit='메모장에 문장만 복사해 두면 무엇을 붙여 넣어야 하는지, 언제 쓰는지가 빠집니다.', solution='역할·제약·예시·트리거 4요소로 다듬고, 제목·직무 태그·본문·입력 데이터 형식 4속성으로 스킬 카드를 저장해 다음엔 제목 한 줄로 호출합니다.', easy='자주 쓰는 엑셀 서식을 템플릿으로 저장해 두는 것과 같습니다.'),
 math=dict(q='30분이 5분이 되면 한 달에 얼마나 아끼는 거예요?', school='곱셈과 비율', eq='월 절감 = (30 − 5) × 주 횟수 × 4주',
  rows=[('30분', '스킬 없이 매번 프롬프트를 쓰고 고치는 시간'), ('5분', '저장한 스킬을 한 줄로 호출하고 확인하는 시간'), ('주 횟수', '이 보고서를 쓰는 횟수')],
  calc='주 1회: 25분 × 1 × 4 = <b>100분</b><br>주 3회: 25분 × 3 × 4 = <b>300분(5시간)</b><br>절감률: 25 ÷ 30 = <b>83%</b>',
  comment='한 번 저장하는 데 30분 더 써도, 2주면 본전이 넘네요.'),
 talk=[('doc', 'think', 'X1 씨, 아래 네 요소를 하나씩 켜 보세요. 프롬프트가 어떻게 바뀌나요?'),
       ('robo', 'chart', '네 개 다 켜면 끝! 저장은 귀찮은데 생략하자.'),
       ('fly', 'arms', '저장 안 하면 다음 주에 또 30분이야. 입력 데이터 형식까지 적어 둬야 남도 써.')],
 panel_title='직접 해 보기 — 4요소를 켜며 스킬 카드 만들기',
 panel='<div class="chipset" id="el4"></div><div class="meterbar"><i id="el4bar"></i></div><div class="promptbox" id="el4out"></div>',
 explain='<p>스킬 카드 예: <b>제목</b> “품질 주간 보고서 1페이지”(명사로 끝, 12자 이내) · <b>태그</b> #품질 #주간 #보고 · <b>본문</b> [역할] 제조 품질 분석가 [제약] 표 5행, 한국어, 경영진 보고용 [예시] 라인/불량률/원인/조치 4열 [트리거] 붙여 넣는 데이터로 즉시 작성 · <b>입력 형식</b> 붙여 넣을 열 순서.</p>',
 interp='호출은 한 줄입니다: “「품질 주간 보고서 1페이지」 스킬로 이 데이터 정리해 줘.” 교안은 6직무 × 2스킬 = 12개 자산을 수료 목표로 둡니다.',
 limit='스킬은 형식을 고정하지만, 붙여 넣은 데이터가 무엇을 말하는지는 사람이 먼저 알아야 합니다. 다음 단계에서 실제 불량 데이터를 분석합니다.',
 changed='교안 워크북이 붙인 단계 묶음 이름 대신, 이 페이지에서는 “5단계 프롬프트 다듬기”로 부릅니다.',
 quiz=[dict(q='개선 4요소가 아닌 것은?', o=['역할', '트리거', '글자 수 최대화'], a=2, why='역할·제약·예시·트리거가 4요소입니다.'),
       dict(q='스킬을 저장할 때 “입력 데이터 형식”을 적는 이유는?', o=['보기 좋으라고', '붙여 넣을 열 순서를 알아야 남도 같은 결과를 내서', 'AI가 요구해서'], a=1, why='무엇을 어떤 순서로 붙여 넣는지 적어야 동료가 써도 같은 품질이 나옵니다.')]),
dict(id='s3', short='불량 파레토', title='불량 20건 파레토 — 무엇부터 고칠까', concept='파레토 분석', en='pareto analysis', tag='방법: 많은 순서로 늘어놓고 누적 비율 보기',
 scenes=[('실습', '전체', ''), ('심사', '심판', '박사')], sim='불량 파레토 차트',
 situation='한 주 동안 불량 기록 20건이 쌓였습니다. 모든 원인을 다 고치기엔 사람도 시간도 모자랍니다. 어디부터 손대야 할까요?',
 why=dict(problem='불량 원인을 다 고치려 하면 시간과 비용이 너무 많이 듭니다.', limit='기록을 날짜순으로만 보면 어느 유형이 큰지 보이지 않습니다.', solution='유형별로 모아 많은 순서로 늘어놓고 누적 비율을 그려, 전체의 80% 근처를 차지하는 “핵심 소수”에 먼저 집중합니다(파레토 분석).', easy='방 청소할 때 가장 넓게 어지른 물건부터 치우는 것과 같습니다.'),
 math=dict(q='비율이랑 누적 비율은 어떻게 계산해요?', school='비율과 누적합', eq='비율 = 유형 수량 ÷ 전체 수량,  누적 비율 = 앞 유형들의 비율을 차례로 더한 값',
  rows=[('유형 수량', '그 불량 유형의 수량 합계'), ('전체 수량', '20건 기록의 수량을 모두 더한 값 = 55'), ('누적 비율', '많은 순서로 더해 가며 80%를 언제 넘는지 본다')],
  calc='스크래치 23 ÷ 55 = <b>41.8%</b> → 누적 41.8%<br>찍힘 12 ÷ 55 = 21.8% → 누적 <b>63.6%</b><br>치수불량 10 ÷ 55 = 18.2% → 누적 <b>81.8%</b> ← 여기서 80%를 넘음<br>이물질 7 → 94.5%, 미조립 3 → 100%',
  comment='상위 두 개로는 63.6%라서, 80%를 넘기려면 세 유형이 필요하네요.'),
 talk=[('doc', 'think', '아래 차트를 “수량”과 “건수”로 바꿔 보세요. 그리고 라인별로 쪼개 보면 무엇이 보이나요?'),
       ('robo', 'wow', '스크래치가 1등! 전 공장 스크래치 교육 실시!'),
       ('fly', 'magnify', '라인별로 쪼개 봐. 스크래치 23개 중 22개가 라인A야. 전 공장 교육이 필요할까?')],
 panel_title='직접 해 보기 — 불량 20건 파레토 차트',
 panel='<div class="chipset" id="pmode"><button type="button" class="bt" data-m="q" aria-pressed="true">수량 기준</button><button type="button" class="bt" data-m="c" aria-pressed="false">건수 기준</button></div>'
       '<div class="chipset" id="pby" style="margin-top:6px"><button type="button" class="bt" data-b="type" aria-pressed="true">불량 유형별</button><button type="button" class="bt" data-b="line" aria-pressed="false">라인별</button><button type="button" class="bt" data-b="worker" aria-pressed="false">작업자별</button><button type="button" class="bt" data-b="scratch" aria-pressed="false">스크래치만 라인별</button></div>'
       '<canvas class="pchart" id="pchart" role="img" aria-label="불량 파레토 차트 — 막대는 수량, 선은 누적 비율"></canvas><div class="w-out" id="pout"></div>'
       '<details class="deep"><summary><span class="dt">불량 데이터 20건 원본</span><span class="ds">노션 챕터 6 표 그대로</span></summary><div class="in" id="praw"></div></details>',
 explain='<p>수량 기준으로 보면 스크래치(23) · 찍힘(12) · 치수불량(10)이 누적 81.8%를 차지합니다. 다시 쪼개면 스크래치 23개 중 22개가 라인A, 작업자 김·정이 맡은 공정입니다. 파레토는 “무엇부터”를 알려 주고, 층별(라인·작업자로 쪼개기)은 “어디서”를 알려 줍니다.</p>',
 interp='개선안 첫 줄은 “라인A 외관 공정의 스크래치”입니다. 전 공장 교육보다 라인A의 취급 방법·지그·포장을 먼저 봅니다(원인은 4M으로 확인).',
 limit='20건 한 주치 기록이라 우연일 수 있습니다. 다음 주에도 같은 순서가 나오는지 확인해야 합니다. 또 수량과 건수 중 어느 기준을 쓸지 보고서에 밝혀야 합니다.',
 changed='노션 참고 설명의 표(A 10건·B 6건·C 3건·D 1건, 상위 2개 = 80%)는 파레토를 설명하기 위한 별도 예시입니다. 실제 불량 데이터 20건으로 계산하면 상위 2개는 63.6%, 상위 3개가 81.8%입니다.',
 aicheck='<p>AI에게 20건을 붙여 넣고 파레토를 시켰더니 <b>“스크래치 7건(35%)이 1위, 상위 2개 유형이 80%를 차지합니다”</b>라고 답했다고 해 봅시다.</p><ol><li><b>기준이 섞였습니다.</b> 7건은 건수(행 수) 기준입니다. 수량 기준이면 23개, 41.8%입니다.</li><li><b>80% 주장은 틀렸습니다.</b> 건수 기준 상위 2개(스크래치 7 + 찍힘 4 또는 치수불량 4)는 11/20 = 55%, 수량 기준도 63.6%입니다.</li><li>“80/20 법칙”을 데이터에 끼워 맞춘 문장입니다. 직접 누적을 계산해 확인하세요.</li></ol>' + say('doc', 'judge', 'AI는 유명한 법칙에 숫자를 맞추려는 버릇이 있습니다. 기준(수량·건수)을 먼저 정하고, 누적 비율은 직접 확인하세요.'),
 quiz=[dict(q='불량 20건의 총수량은?', o=['20개', '55개', '45개'], a=1, why='20건 기록의 수량을 모두 더하면 55개입니다. 건수(20)와 수량(55)은 다릅니다.'),
       dict(q='누적 비율이 처음으로 80%를 넘는 것은 몇 번째 유형에서?', o=['2번째(찍힘)', '3번째(치수불량)', '4번째(이물질)'], a=1, why='41.8 → 63.6 → 81.8%. 세 번째 치수불량에서 넘습니다.')]),
dict(id='s4', short='뉴스 브리핑', title='경영환경 뉴스 브리핑 하네스 — 대표에게 1페이지', concept='경영환경 분석 하네스', en='business environment briefing harness', tag='방법: 수신자·목적·형식·제약·검색식·표',
 scenes=[('실습', '초파리팀', '시아')],
 situation='고환율·고유가로 걱정이 많은 울산 자동차 부품 회사 대표가 “요즘 상황 한 장으로 정리해 줘”라고 합니다. AI에게 어떻게 시킬까요?',
 why=dict(problem='뉴스는 많고, 대표는 바쁘고, AI는 자료에 없는 숫자를 지어낼 수 있습니다.', limit='“이란-미국 뉴스 정리해 줘” 한 줄이면 독자도 형식도 근거도 없는 긴 글이 나옵니다.', solution='수신자 · 목적(동향 → 결론·리스크·제안 1줄씩) · 형식(1페이지) · 제약(자료 밖 수치 금지, 근거 문단 표기) · 검색식(구글·네이버 뉴스 주소) · 결과 표를 하네스로 묶습니다.', easy='비서에게 “누구에게, 왜, 몇 장으로, 무엇은 하지 말고, 어디서 찾아서” 다섯 가지를 함께 말하는 것과 같습니다.'),
 talk=[('doc', 'think', '시아 씨, 아래 여섯 항목을 켜고, 검색어를 넣어 뉴스 검색 주소까지 만들어 보세요.'),
       ('robo', 'coin', '숫자가 많을수록 대표님이 좋아하실 거야! 환율 전망치도 AI한테 지어내라고 하자!'),
       ('fly', 'point', '“자료 밖 수치 금지”가 이 하네스의 핵심이야. 지어낸 전망치는 대표의 판단을 망쳐.')],
 panel_title='직접 해 보기 — 뉴스 브리핑 하네스 조립',
 panel='<div class="chipset" id="nb6"></div><div class="w-row"><label class="sl">수신자 <select id="nbto" style="max-width:100%"><option value="0">울산 자동차 부품 제조업체 대표이사 (고환율·고유가 걱정)</option><option value="1">울산 외국인 용접공 파견업체 대표 (비자·입국·조선 수주)</option></select></label></div>'
       '<div class="w-row"><label class="sl">검색어 <input type="text" id="nbq" value="이란 미국 전쟁" style="width:200px"></label><label class="sl">뉴스 출처 <select id="nbsrc"><option value="g">구글 뉴스</option><option value="n">네이버 뉴스</option></select></label></div>'
       '<div class="meterbar"><i id="nbbar"></i></div><div class="promptbox" id="nbout"></div><p id="nblink" style="font-size:14px"></p>',
 explain='<p>노션 실습은 이 하네스로 만든 결과 PDF를 다시 AI에게 보여 주고 “이 PDF를 한 번에 만드는 프롬프트를 MD 파일로 남겨라”라고 시킵니다. 결과물에서 거꾸로 하네스를 뽑아내는 연습입니다. 이어서 수신자를 파견업체 대표로, 출처를 네이버 뉴스로 바꿔 하네스가 재사용되는지 확인합니다.</p>',
 interp='수신자와 검색어만 바꾸면 같은 틀로 다른 회사 브리핑이 나옵니다. 이것이 “스킬 자산”입니다. 챕터 7에서는 이 흐름을 뉴스 수집·요약·표준 포맷 파이프라인으로 넓힙니다.',
 limit='검색 결과 자체가 틀리거나 오래된 기사일 수 있습니다. 출처 고정과 근거 검증은 챕터 8(할루시네이션 제거)에서 다룹니다.',
 aicheck='<p>AI 브리핑에 <b>“다음 달 원/달러 환율은 1,520원으로 예상됩니다”</b>라는 문장이 있습니다. 하네스의 제약 “자료 밖 수치 금지, 근거 문단 표기”로 점검하면?</p><ol><li>이 숫자가 첨부한 검색 결과 표의 어느 기사에 있는지 근거 문단을 찾습니다.</li><li>없으면 AI가 만든 수치입니다. 삭제하거나 “자료에 전망치 없음”으로 바꿉니다.</li><li>있으면 기사 날짜와 출처를 함께 적습니다.</li></ol>' + say('doc', 'judge', '대표에게 가는 숫자 하나는 회사의 결정이 됩니다. 근거 문단이 없는 숫자는 빼는 게 원칙입니다.'),
 code_title='노션 실습 지시문으로 보면',
 code=[('수신자: 현재 고환율 및 고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사', '독자를 구체적으로 — 톤과 관심사가 정해진다'),
       ('목적: 동향 → 결론·리스크·제안 1줄씩', '읽고 나서 무엇을 결정할지까지 정한다'),
       ('형식: 1페이지 (헤드라인 + 본문)', '길이를 고정해 바쁜 독자에게 맞춘다'),
       ('제약: 자료 밖 수치 금지, 근거 문단 표기', '지어낸 숫자를 막는 가장 중요한 줄'),
       ('https://news.google.com/search?q=검색어&hl=ko&gl=KR&ceid=KR%3Ako', '검색식을 주소로 고정해 같은 출처에서 찾게 한다')],
 check=dict(title='여기까지 됐나요?', items=['러프 지시를 목적·독자·형식 세 가지로 써 봤다', '결과를 형식·내용·톤 0~5점으로 채점하고 가장 낮은 축 하나를 고쳤다', '스킬 카드(제목·태그·본문·입력형식)를 하나 저장했다'], ask='내 업무 「(업무 이름)」을 역할·제약·예시·트리거 4요소로 다듬고, 제목·태그·본문·입력형식이 있는 스킬 카드로 정리해 줘.'),
 quiz=[dict(q='뉴스 브리핑 하네스에서 지어낸 숫자를 막는 항목은?', o=['형식: 1페이지', '제약: 자료 밖 수치 금지, 근거 문단 표기', '수신자'], a=1, why='제약 항목이 근거 없는 수치를 막습니다.')]),
],
duel=dict(q='불량 개선, 어디에 힘을 쓸까?', intro='같은 개선 인력으로 두 팀이 계획을 냈습니다. 판정은 줄어드는 불량 수량으로 합니다(효과 비율은 설명용 가정).',
 fly_pick='라인A 스크래치 집중 개선 (대상 22개, 절반 줄이기)', fly_line='파레토로 찾고 층별로 쪼갠 곳 하나에 힘을 모은다.', robo_pick='전 라인·전 유형 일괄 교육 (대상 55개, 10% 줄이기)', robo_line='다 같이 조금씩 줄이면 전체가 줄지!',
 metric='줄어드는 불량 수량(개)', step=2,
 run='var f=22*0.5,r=55*0.1;return {fly:f,robo:r,flyTxt:f+"개",roboTxt:r+"개"};',
 announce='return "라인A 스크래치 22개의 50% = "+r.fly+"개, 전체 55개의 10% = "+r.robo+"개 줄어요.";',
 verdict='return res==="F"?"초파리팀 승. 같은 힘이면 <b>핵심 소수에 집중</b>한 쪽이 두 배 줄입니다. 다만 50%·10%는 가정이라, 실제 효과는 다음 주 데이터로 다시 재야 합니다.":"주판봇팀 승.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 러프 + 3축</td><td>목적·독자·형식으로 던지고, 형식·내용·톤 중 가장 낮은 축만 고친다</td><td>빈 화면 앞에서 멈추지 않기</td></tr>'
 '<tr><td>2 4요소 + 저장</td><td>역할·제약·예시·트리거, 제목·태그·본문·입력형식</td><td>30분 → 5분, 주 3회면 월 5시간</td></tr>'
 '<tr><td>3 불량 파레토</td><td>수량 55개 중 상위 3유형이 81.8%, 스크래치는 라인A에 22개</td><td>“무엇부터”는 파레토, “어디서”는 층별</td></tr>'
 '<tr><td>4 뉴스 브리핑</td><td>수신자·목적·형식·제약·검색식·표</td><td>자료 밖 수치 금지가 핵심</td></tr></tbody></table></div>',
outro=[('doc', 'verdict', '오늘 만든 스킬 카드가 첫 자산입니다. 다음 주 월요일, 제목 한 줄로 호출해 보세요.'),
       ('fly', 'coffee', 'AI가 “상위 2개가 80%”라고 하면 직접 더해 봐. 오늘은 63.6%였어.'),
       ('robo', 'cry', '전 공장 교육이 질 줄이야… 집중이 이렇게 세다니.'),
       ('x3', 'joy', '저는 검색 주소 만드는 버튼이 제일 좋았어요!')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch07_harness2_news.html">챕터 7 뉴스 수집·구조화</a>에서 이 하네스를 일곱 단계 워크플로로 키웁니다. 오늘 배운 것을 <a href="../practice/index.html#pareto">실전 연습장 ① 파레토 불량 공장</a>과 <a href="../practice/index.html#harness">② 하네스 점검실</a>에서 미션으로 풀어 보세요.</p>',
gloss={'하네스': ('하네스', '용어', 'AI에게 일을 맡길 때 역할·맥락·제약·출력형식·검증을 묶어 고정한 틀.', 'harness', 's2'),
       '파레토': ('파레토 분석', '용어', '원인을 많은 순서로 늘어놓고 누적 비율을 그려, 전체의 대부분을 차지하는 핵심 소수를 찾는 분석.', 'pareto-analysis', 's3'),
       '층별': ('층별', '용어', '데이터를 라인·작업자·시간대처럼 기준별로 쪼개 보는 품질 관리 방법.', 'stratification', 's3'),
       '트리거': ('트리거', '용어', '스킬이 언제 일을 시작하는지 정한 문장. 예: “데이터를 붙여 넣으면 즉시 작성”.', 'trigger', 's2')},
facts=[('F1', '프롬프트 5단계: 러프 지시 → 피드백 수집 → 프롬프트 개선 → 스킬 저장 → 원샷 호출', '문헌 사실', 'h5', 's1', '5단계 전체 그림'),
       ('F2', '스킬 저장 뒤 원샷 호출로 30분 작업이 5분이 된다(교안 예시)', '문헌 사실', 'h5', 's2', 'STEP 05 시간 비교'),
       ('F3', '불량 20건의 수량 합계는 55개이며 스크래치 23 · 찍힘 12 · 치수불량 10 · 이물질 7 · 미조립 3이다', '문헌 사실', 'notion6', 's3', '불량 데이터 표 (이 사이트에서 다시 계산)'),
       ('F4', '뉴스 브리핑 지시문은 수신자·목적·형식·제약·검색식·표를 명시한다', '문헌 사실', 'notion6', 's4', '오늘의 실습'),
       ('F5', '라인A 스크래치 집중 개선의 실제 감소 효과', '미확인', 'notion6', 's3', '')],
refs=[dict(id='h5', title='프롬프트 생성 실습 — 러프 지시에서 원샷 프롬프팅까지 (제조 6직무 실습 워크북)', by='안상선'),
      dict(id='notion6', title='06 챕터 : 하네스 엔지니어링 ① 경영환경 분석 (노션)', by='안상선', URL='https://app.notion.com/p/58217a4520ed827180df8174c2d71a72')],
models=['3축 점수와 4요소 미리보기 문장은 설명용 예시입니다.', '대항전의 개선 효과(50%·10%)는 설명용 가정입니다.', '파레토 숫자는 노션 표 20건을 이 페이지에서 다시 계산한 값입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
/* 단계 1 */
var AX=['형식','내용','톤'],FIX=['“반드시 표 5행, 1페이지로”처럼 형식을 강제하는 문장을 추가','“붙여 넣은 데이터의 수치만 인용하고 출처를 표기”를 추가','“경영진 보고용 격식 톤, 3문장 요약”처럼 톤과 길이를 지정'];
function ax(){var v=[0,1,2].map(function(i){var x=+$('#ax'+i).value;$('#ax'+i+'v').textContent=x;return x;}),sum=v[0]+v[1]+v[2],m=Math.min.apply(null,v),k=v.indexOf(m);
 $('#axout').innerHTML='합계 <b class="big">'+sum+'/15</b> · 평균 '+(sum/3).toFixed(1)+'점<br>'+(m>=4?'세 축 모두 4점 이상 — 이대로 스킬 저장 단계로 가도 좋습니다.':'먼저 고칠 축: <b>'+AX[k]+'('+m+'점)</b> → '+FIX[k]);}
[0,1,2].forEach(function(i){$('#ax'+i).oninput=ax;});ax();
/* 단계 2 */
var EL=[['역할','[역할] 너는 제조 품질 분석가다.'],['제약','[제약] 표 5행, 한국어, 경영진 보고용, 1페이지 이내.'],['예시','[예시] 라인 / 불량률 / 원인 / 조치 4열. 예: 라인A · 2.3% · 원자재 수분 · 작업자 재교육'],['트리거','[트리거] 데이터를 붙여 넣으면 바로 작성을 시작한다.']],eo=[0,0,0,0];
$('#el4').innerHTML=EL.map(function(e,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="false">☐ '+e[0]+'</button>';}).join('');
function el4(){var n=eo.reduce(function(a,b){return a+b;},0);$$('#el4 .bt').forEach(function(b,i){b.setAttribute('aria-pressed',!!eo[i]);b.textContent=(eo[i]?'☑ ':'☐ ')+EL[i][0];});$('#el4bar').style.width=(n*25)+'%';
 var body=EL.filter(function(e,i){return eo[i];}).map(function(e){return e[1];}).join('\n');
 $('#el4out').textContent=n===0?'(러프 지시) 이번 주 품질 보고서 한 페이지로 만들어 줘.':n<4?'이번 주 품질 보고서 한 페이지로 만들어 줘.\n'+body+'\n\n— 4요소 중 '+n+'개. 나머지를 켜 보세요.':'■ 스킬 카드\n제목: 품질 주간 보고서 1페이지\n태그: #품질 #주간 #보고\n본문:\n'+body+'\n입력 형식: 날짜 | 라인 | 불량유형 | 수량 순서로 붙여 넣기\n\n■ 다음부터 호출은 한 줄\n「품질 주간 보고서 1페이지」 스킬로 이 데이터 정리해 줘.';}
$$('#el4 .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;eo[i]=eo[i]?0:1;el4();};});el4();
/* 단계 3 */
var R=[['11/1','라인A','스크래치','외관','김',3],['11/1','라인B','찍힘','외관','이',2],['11/1','라인A','치수불량','치수','박',2],['11/2','라인A','스크래치','외관','김',4],['11/2','라인C','이물질','조립','최',2],['11/2','라인B','찍힘','외관','이',3],['11/3','라인A','스크래치','외관','정',3],['11/3','라인B','치수불량','치수','박',4],['11/3','라인C','미조립','조립','최',1],['11/4','라인A','스크래치','외관','김',5],['11/4','라인B','찍힘','외관','이',4],['11/4','라인C','이물질','조립','강',3],['11/5','라인A','스크래치','외관','정',3],['11/5','라인A','치수불량','치수','박',2],['11/5','라인B','찍힘','외관','이',3],['11/6','라인A','미조립','조립','강',2],['11/6','라인C','이물질','조립','최',2],['11/6','라인B','치수불량','치수','박',2],['11/7','라인A','스크래치','외관','김',4],['11/7','라인B','스크래치','외관','이',1]];
window.DEFECTS=R;var mode='q',by='type';
$('#praw').innerHTML=LAB.tableHTML(['날짜','라인','불량유형','검출공정','작업자','수량'],R);
function agg(){var col={type:2,line:1,worker:4,scratch:1}[by],m={};R.forEach(function(r){if(by==='scratch'&&r[2]!=='스크래치')return;m[r[col]]=(m[r[col]]||0)+(mode==='q'?r[5]:1);});
 return Object.keys(m).map(function(k){return [k,m[k]];}).sort(function(a,b){return b[1]-a[1];});}
function draw(){var d=agg(),T=d.reduce(function(a,b){return a+b[1];},0),cv=$('#pchart'),F=LAB.fit(cv),c=F.c,W=F.W,H=F.H,L=40,Rr=40,Tp=16,B=30,n=d.length,bw=(W-L-Rr)/n,mx=d[0][1]*1.1;
 c.clearRect(0,0,W,H);c.font='12px '+getComputedStyle(document.body).fontFamily;c.strokeStyle='#e3e8ee';c.fillStyle='#5b6874';
 for(var g=0;g<=4;g++){var y=Tp+(H-Tp-B)*(1-g/4);c.beginPath();c.moveTo(L,y);c.lineTo(W-Rr,y);c.stroke();c.textAlign='right';c.fillText(Math.round(mx*g/4),L-6,y+4);c.textAlign='left';c.fillText((g*25)+'%',W-Rr+4,y+4);}
 var cum=0,pts=[],k80=-1;d.forEach(function(e,i){cum+=e[1];var p=cum/T;if(k80<0&&p>=0.8)k80=i;var h=(H-Tp-B)*e[1]/mx,x=L+bw*i+bw*.15;c.fillStyle=(k80<0||i<=k80)?'#c9302c':'#c9d3da';c.fillRect(x,H-B-h,bw*.7,h);c.fillStyle='#16212b';c.textAlign='center';c.fillText(e[1],x+bw*.35,H-B-h-4);c.fillStyle='#5b6874';c.fillText(e[0],x+bw*.35,H-B+16);pts.push([L+bw*(i+.5),Tp+(H-Tp-B)*(1-p)]);});
 c.strokeStyle='#1e55c8';c.lineWidth=2;c.beginPath();pts.forEach(function(p,i){i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]);});c.stroke();pts.forEach(function(p){c.fillStyle='#1e55c8';c.beginPath();c.arc(p[0],p[1],3.5,0,7);c.fill();});
 c.setLineDash([4,4]);c.strokeStyle='#a35c00';var y8=Tp+(H-Tp-B)*.2;c.beginPath();c.moveTo(L,y8);c.lineTo(W-Rr,y8);c.stroke();c.setLineDash([]);c.lineWidth=1;LAB.stamp(c,W-Rr,'노션 실습 데이터 20건');
 cum=0;var rows=d.map(function(e){cum+=e[1];return e[0]+' '+e[1]+' ('+(e[1]/T*100).toFixed(1)+'%, 누적 '+(cum/T*100).toFixed(1)+'%)';});
 $('#pout').innerHTML='<b>'+({type:'불량 유형별',line:'라인별',worker:'작업자별',scratch:'스크래치만 라인별'})[by]+' · '+(mode==='q'?'수량':'건수')+' 기준</b> 합계 '+T+'<br>'+rows.join(' · ')+'<br>누적 80%를 넘기는 데 필요한 항목: <b>'+(k80+1)+'개</b> (빨간 막대)';}
$$('#pmode .bt').forEach(function(b){b.onclick=function(){mode=b.dataset.m;$$('#pmode .bt').forEach(function(x){x.setAttribute('aria-pressed',x===b);});draw();};});
$$('#pby .bt').forEach(function(b){b.onclick=function(){by=b.dataset.b;$$('#pby .bt').forEach(function(x){x.setAttribute('aria-pressed',x===b);});draw();};});
LAB.addMod($('#pchart'),function(dt){if(!dt)draw();});draw();
/* 단계 4 */
var NB=[['수신자','수신자: {TO}'],['목적','목적: 동향 → 결론·리스크·제안을 1줄씩'],['형식','형식: 1페이지 (헤드라인 + 본문)'],['제약','제약: 자료 밖 수치 금지, 근거 문단 표기'],['검색식','아래 검색 주소로 뉴스를 찾고 그 결과를 반드시 첨부: {URL}'],['결과 표','검색 결과는 표(날짜 · 매체 · 제목 · 핵심 한 줄)로 정리']],no=[1,0,0,0,0,0];
var TO=['현재 고환율 및 고유가로 걱정이 많은 울산 자동차 부품 제조업체 대표이사','외국인 용접공을 파견하는 울산 선박 용접 전문 인력파견업체 대표 (관심사: 외국인 비자·입국 문제, 울산 조선업체 해외 수주 현황)'];
$('#nb6').innerHTML=NB.map(function(e,i){return '<button type="button" class="bt" data-i="'+i+'" aria-pressed="false">☐ '+e[0]+'</button>';}).join('');
function url(){var q=$('#nbq').value.trim()||'검색어';return $('#nbsrc').value==='g'?'https://news.google.com/search?q='+encodeURIComponent(q)+'&hl=ko&gl=KR&ceid=KR%3Ako':'https://search.naver.com/search.naver?where=news&ie=utf8&sm=nws_hty&query='+encodeURIComponent(q).replace(/%20/g,'+');}
function nb(){var n=no.reduce(function(a,b){return a+b;},0),u=url();$$('#nb6 .bt').forEach(function(b,i){b.setAttribute('aria-pressed',!!no[i]);b.textContent=(no[i]?'☑ ':'☐ ')+NB[i][0];});$('#nbbar').style.width=(n/6*100)+'%';
 var lines=NB.filter(function(e,i){return no[i];}).map(function(e){return '- '+e[1].replace('{TO}',TO[+$('#nbto').value]).replace('{URL}',u);});
 $('#nbout').textContent='아래 검색 결과를 보고 「'+($('#nbq').value||'검색어')+'」 뉴스 1페이지 브리핑을 써 줘. 단 다음 방침으로 진행한다.\n'+lines.join('\n')+(n<6?'\n\n— 6항목 중 '+n+'개. '+(no[3]?'':'“제약”이 꺼져 있으면 AI가 자료에 없는 숫자를 지어낼 수 있습니다.'):'\n\n— 6항목 모두 켜짐. 이 하네스를 스킬로 저장하세요.');
 $('#nblink').innerHTML='검색 주소: <a href="'+u+'" target="_blank" rel="noopener">'+LAB.esc(u)+'</a>';}
$$('#nb6 .bt').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;no[i]=no[i]?0:1;nb();};});['nbq','nbto','nbsrc'].forEach(function(id){$('#'+id).oninput=nb;$('#'+id).onchange=nb;});nb();
'''
)
