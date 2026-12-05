# 챕터 15 · n8n 업무 자동화 ① — 교안 「코딩 없이 AI 자동화 실전 강좌 — 프롬프트에서 하네스까지」 1~4부
PAGE = dict(
num='15', slug='n8n1', short='n8n 자동화 ①', scene='ch15',
title='n8n 업무 자동화 ①', title_en='No-code automation with n8n (1): from prompt to workflow', subtitle='회사 비유로 용어 잡기 → 검색 주소 만들기 → 블록 6개 → 내 자료로 답하기(RAG)',
kicker='챕터 15 · 특화 단계 · 실습',
question='“매일 아침 뉴스 브리핑을, 코딩 한 줄 없이 휴대폰으로 받을 수 있을까?”',
desc='AI 활용 제조현장 AX 실무 전문강사 양성과정 챕터 15 해설 — LLM·프롬프트·n8n·에이전트·MCP·RAG·하네스를 회사 비유로 정리하고, 구글 뉴스 검색 주소를 만들고, 블록 6개(트리거 → 수집 → 개수 제한 → 묶기 → AI 요약 → 텔레그램)로 매일 아침 브리핑을 자동화하고, 내 자료에서 먼저 찾는 RAG를 체험합니다.',
cover_alt='흰 공장 바닥 위에 컨베이어 벨트가 있고, 여섯 개의 블록이 차례로 놓여 기사 카드를 휴대폰까지 나르는 3D 장면',
hud='<b>n8n 자동화 ①</b> · 회사 비유 → 검색 주소 → 블록 6개 → RAG',
intro='<p>챕터 6~9의 뉴스 브리핑 하네스는 사람이 매번 실행해야 했습니다. 챕터 13·14의 텔레그램 봇은 사람이 물어야 움직였습니다. 이번 챕터는 n8n이라는 블록 연결 도구로, 정해진 시각에 저절로 뉴스를 모아 요약해서 휴대폰으로 보내는 흐름을 만듭니다.</p>',
kpis=[('8개', '회사 비유로 잡는 용어'), ('4가지', '검색 문법 (기간 · 또는 · 제외 · 언론사)'), ('6블록', '트리거 → RSS → 제한 → 묶기 → AI → 텔레그램'), ('0줄', '필요한 코딩')],
hero_talk=[('doc', 'front', '자동화는 거창한 시스템이 아닙니다. 매일 같은 순서로 하던 일을 블록으로 이어 두는 것입니다.'),
           ('robo', 'coin', '자동화하려면 개발자를 뽑아야지! 코딩 없이 어떻게 해?'),
           ('fly', 'clip', 'n8n 워크플로는 사실 글(JSON)이야. AI에게 “이 흐름 만들어 줘” 하면 붙여 넣을 글을 줘.')],
first3=('용어를 회사 비유로 정리하고, 뉴스 검색 주소를 만들고, 블록 여섯 개를 이어 매일 아침 요약이 휴대폰으로 오게 합니다.',
        '매일 30분씩 하던 뉴스 정리를 블록 여섯 개가 대신하면, 사람은 결과를 읽고 판단하는 데만 시간을 씁니다.',
        '경쟁사·원자재·규제 동향 브리핑, 사내 매뉴얼 질의응답(RAG)을 코딩 없이 만듭니다.'),
abbr=[('n8n', '블록을 선으로 이어 일을 자동으로 흐르게 하는 워크플로 도구. 셀프 호스트(내 PC·사내 서버)나 클라우드로 쓴다'), ('RAG', '답하기 전에 내 자료에서 관련 부분을 먼저 찾아 근거로 쓰는 방법. 오픈북 시험'), ('MCP', '도구를 한 번 만들면 여러 AI에 꽂아 쓰는 표준 연결 규격. 표준 콘센트')],
recap='챕터 9에서 구글 뉴스 주소의 hl · gl · ceid로 나라와 언어를 바꿨습니다. 이번에는 q 자리의 검색 문법과, 그 주소를 매일 자동으로 부르는 방법을 봅니다.',
links=[('노션 챕터 15 페이지', 'https://app.notion.com/p/mrobo2016/AI-AX-3cd17a4520ed808b9db7c788d2d7c33c', '강좌 안내에서 챕터 15로 이동 — 코딩 없이 AI 자동화 교안과 부록')],
why=[('사람이 매번 실행하면 바쁜 날 빠진다', '하네스가 좋아도 실행을 잊으면 브리핑이 끊깁니다.'),
     ('도구를 잇는 일이 대부분이다', '수집·요약·전송은 각각 쉬운데, 이어 붙이는 일이 번거롭습니다.'),
     ('AI는 내 자료를 모른다', '사내 매뉴얼을 묻는 질문에 AI가 일반 상식을 지어냅니다. 내 자료를 먼저 찾게 해야 합니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 6~9(하네스 프롬프트) → 챕터 13·14(텔레그램 봇) → <b>챕터 15(n8n 블록 6개 · RAG)</b> → 챕터 16(에이전트 · 하네스 2×2 · 루프 안전장치 · 운영)</p>',
why_say=('asst', 'smile', '교안은 다섯 겹(두뇌 → 지시 → 자료 → 손발 → 환경)으로 쌓아 가요. 이 페이지는 1~4부, 다음 챕터는 5부(하네스 · MCP · 루프)예요.'),
steps=[
dict(id='s1', short='회사 비유', title='용어 여덟 개를 회사 비유로 — 그리고 “역맥작형제”', concept='AI 자동화 용어 지도', en='automation vocabulary', tag='방법: 용어 ↔ 회사 비유 짝짓기',
 scenes=[('실습', '전체', '')],
 situation='n8n 강의를 들으러 왔더니 LLM, 에이전트, MCP, RAG, 하네스가 한꺼번에 나옵니다. 이걸 다 외워야 할까요?',
 why=dict(problem='새 용어가 한꺼번에 나오면 서로 어떤 관계인지 모릅니다.', limit='정의를 하나씩 외우면 다음 날 섞입니다.', solution='교안은 한 회사로 비유합니다. LLM은 직원의 두뇌, 프롬프트는 업무 지시서, n8n은 자동 컨베이어 벨트, 에이전트는 스스로 판단하는 경력 직원, MCP는 표준 콘센트, RAG는 참고자료 서랍, 하네스는 책상·장비·사내 규칙 전체입니다. 프로그램이 두뇌를 부를 때 쓰는 열쇠값은 사내 전화번호와 출입증입니다.', easy='처음 보는 공장도 “원료 창고 → 가공 → 조립 → 출하”로 보면 어디가 어딘지 보입니다.'),
 talk=[('doc', 'think', '왼쪽 용어를 누르고 오른쪽 비유를 눌러 짝을 지어 보세요. 다 맞히면 다섯 겹 순서가 나옵니다.'),
       ('robo', 'happy', 'LLM이 다 하는 거 아냐? 나머지는 다 장식이지!'),
       ('fly', 'point', 'LLM은 두뇌뿐이야. 눈도 손도 책상도 없어. 그 빈틈을 자료·도구·환경이 채워.')],
 panel_title='직접 해 보기 — 용어와 회사 비유 짝짓기',
 panel='<div class="w-row" style="align-items:flex-start"><div class="chipset" id="tm1" style="flex:1 1 200px"></div><div class="chipset" id="tm2" style="flex:1 1 260px"></div></div><div class="w-out" id="tmout"></div>',
 explain='<p>교안은 LLM이 잘하는 것(글 읽기·쓰기·요약)과 혼자서는 못 하는 것(최신 정보 찾기, 실제 행동, 내 회사 자료 알기)을 나눕니다. 빈틈을 AI가 그럴듯한 말로 메울 때 환각이 생깁니다. 그래서 자료(RAG), 손발(도구·MCP), 환경(하네스)을 바깥에 붙입니다.</p><p>프롬프트의 다섯 요소는 <b>역맥작형제</b>로 외웁니다. ① 역할(너는 누구인가) ② 맥락(어떤 상황인가) ③ 작업(무엇을 할까) ④ 형식(어떤 모양으로) ⑤ 제약(지킬 규칙). 교안은 마지막 제약을 환각을 막는 안전장치로 강조합니다.</p>',
 interp='여덟 용어가 회사의 어느 자리인지 알면, 새 도구가 나와도 “이건 손발이구나, 이건 서랍이구나”로 자리를 잡을 수 있습니다.',
 limit='용어를 알아도 실제로 흐름을 돌리려면 재료(뉴스)를 가져올 주소가 필요합니다. 다음 단계에서 만듭니다.',
 quiz=[dict(q='교안의 회사 비유에서 RAG는?', o=['표준 콘센트', '참고자료 서랍', '자동 컨베이어 벨트'], a=1, why='RAG는 답하기 전에 내 자료(서랍)를 먼저 찾아보는 방법입니다. 콘센트는 MCP, 컨베이어는 n8n입니다.')]),
dict(id='s2', short='검색 주소', title='구글 뉴스 RSS — 검색 문법 네 가지로 주소 만들기', concept='RSS 검색 주소', en='news RSS query', tag='방법: q= 검색어 + when:1d · OR · -제외 · site:',
 scenes=[('실습', '초파리팀', '시아')], sim='RSS 주소 만들기',
 situation='매일 아침 “반도체” 뉴스를 받고 싶습니다. 그런데 주가 기사가 너무 많고, 특정 경제지 기사만 보고 싶을 때도 있습니다. 주소 하나로 이걸 조절할 수 있을까요?',
 why=dict(problem='검색어 하나만 넣으면 오래된 기사, 관심 없는 주가 기사가 섞입니다.', limit='받은 뒤 사람이 거르면 자동화의 의미가 줄어듭니다.', solution='교안의 검색 문법 네 가지를 q 자리에 씁니다. ① 최근 하루: 반도체+when:1d ② 둘 중 하나: 삼성전자+OR+SK하이닉스 ③ 특정 단어 제외: 반도체+-주가 ④ 특정 언론사만: 반도체+site:hankyung.com. 언어·나라는 hl=ko · gl=KR · ceid=KR:ko로 둡니다.', easy='자재 창고에 “최근 입고분 중, 이 규격만, 이 납품처 것만” 하고 조건을 붙여 꺼내 달라는 것과 같습니다.'),
 talk=[('doc', 'think', '검색어를 적고 문법 네 가지를 켜고 꺼 보세요. 완성된 주소가 아래에 나옵니다. 이 주소를 n8n의 RSS Read 블록에 그대로 붙입니다.'),
       ('robo', 'wow', '검색어에 단어를 많이 넣을수록 정확해지겠지!'),
       ('fly', 'magnify', '단어를 늘리면 오히려 결과가 0건이 돼. 기간과 제외를 먼저 써 봐.')],
 panel_title='직접 해 보기 — 구글 뉴스 RSS 주소 만들기',
 panel='<div class="w-row"><label class="sl">검색어 <input id="rq" value="반도체" style="width:140px"></label><label class="sl"><input type="checkbox" id="r1" checked> 최근 하루</label><label class="sl"><input type="checkbox" id="r2"> 또는 <input id="r2v" value="HBM" style="width:80px"></label><label class="sl"><input type="checkbox" id="r3" checked> 제외 <input id="r3v" value="주가" style="width:70px"></label><label class="sl"><input type="checkbox" id="r4"> 언론사 <input id="r4v" value="hankyung.com" style="width:120px"></label></div><div class="promptbox" id="rout"></div><div class="w-out" id="rnote"></div>',
 explain='<p>RSS는 사이트가 새 글 목록을 기계가 읽기 좋은 모양으로 내보내는 통로입니다. 구글 뉴스 RSS는 검색 결과를 무료로 받는 가장 쉬운 방법입니다. 교안은 두 가지 주의를 붙입니다. 공식 API가 아니어서 형식이 바뀔 수 있고, 기사 본문을 그대로 다시 배포하면 안 됩니다.</p><p>RSS 말고도 무료 통로가 있습니다. 키워드가 분명하면 구글 뉴스 RSS, 특정 출처만이면 매체 자체 RSS, 숫자·날씨·시세는 공공데이터 같은 전용 API가 더 안정적입니다.</p>',
 interp='“제외”와 “최근 하루” 두 개만 켜도 매일 받는 기사 수가 눈에 띄게 줄고, 남은 기사는 관심사에 가깝습니다. 요약하는 AI의 부담도 줄어듭니다.',
 limit='주소가 있어도 매일 사람이 열어 봐야 하면 자동화가 아닙니다. 다음 단계에서 블록 여섯 개로 잇습니다.',
 quiz=[dict(q='반도체 기사 중 주가 이야기를 빼려면 q에 무엇을 넣을까?', o=['반도체+OR+주가', '반도체+-주가', '반도체+site:주가'], a=1, why='단어 앞에 빼기(-)를 붙이면 그 단어가 들어간 기사를 제외합니다.')]),
dict(id='s3', short='블록 6개', title='블록 여섯 개 — 매일 8시 뉴스 요약을 텔레그램으로', concept='워크플로', en='n8n workflow', tag='방법: Schedule → RSS Read → Limit → Aggregate → Basic LLM Chain → Telegram',
 scenes=[('실습', '주판봇팀', 'X3')], sim='워크플로 블록 순서',
 situation='주소가 준비되었습니다. 이제 매일 아침 8시에 저절로 기사를 가져와 요약해서 휴대폰으로 보내고 싶습니다. 블록을 어떤 순서로 이어야 할까요?',
 why=dict(problem='블록 순서가 틀리면 흐름이 멈추거나, 기사 100개가 AI에 한꺼번에 들어가 비용과 시간이 커집니다.', limit='한 블록씩 설명서를 찾아 연결하면 처음 쓰는 사람에게 오래 걸립니다.', solution='교안의 여섯 블록 순서를 따릅니다. ① Schedule Trigger(매일 8시 시작) ② RSS Read(기사 가져오기) ③ Limit(최근 10개만) ④ Aggregate(10개를 한 본문으로 묶기) ⑤ Basic LLM Chain(역맥작형제 5요소로 요약) ⑥ Telegram(휴대폰으로 전송). 블록 대신 말로 “이 흐름을 만들어 줘”라고 AI에게 부탁해 받은 JSON을 빈 캔버스에 붙여 넣어도 됩니다.', easy='공정 순서표대로 설비를 배치하는 것과 같습니다. 포장 설비를 가공 앞에 두면 라인이 돌지 않습니다.'),
 talk=[('doc', 'think', '아래 블록을 순서대로 눌러 이어 보세요. 다 이으면 하루 처리 기사 수와 AI가 읽는 분량이 나옵니다. Limit 숫자도 바꿔 보세요.'),
       ('robo', 'chart', 'Limit은 왜 넣어? 기사는 많을수록 좋지! 100개 다 요약하자!'),
       ('fly', 'arms', '100개를 묶으면 AI가 읽을 분량이 열 배야. 비용도 열 배, 요약은 흐려져.')],
 panel_title='직접 해 보기 — 블록 순서 잇기와 AI가 읽는 분량',
 panel='<div class="chipset" id="blk"></div><div class="promptbox" id="flow"></div><label class="sl">Limit <input type="range" id="lim" min="5" max="100" step="5" value="10"> <b id="limv"></b></label><div class="w-out" id="blkout"></div>',
 explain='<p>교안이 안내하는 “말로 만드는” 순서는 다섯 걸음입니다. ① 채팅 AI에 흐름을 설명하는 프롬프트 입력 ② 받은 JSON 전체 복사 ③ n8n 빈 캔버스에 붙여 넣기 → 블록 여섯 개 자동 생성 ④ 토큰·열쇠값 연결 → 실행 ⑤ 오류 메시지는 그대로 AI에게 보여 주고 다음 행동을 묻기.</p><p>Basic LLM Chain 블록의 프롬프트에는 챕터 6~9의 하네스를 그대로 씁니다. 역할(10년 차 산업부 기자), 맥락(독자는 울산 부품사 대표), 작업(10개 기사를 핵심 3개로), 형식(3줄 + 링크), 제약(기사에 없는 내용 금지)입니다.</p>',
 interp='기사 한 건을 약 500자로 보면, Limit 10이면 AI가 매일 5,000자 안팎을 읽습니다. Limit 100이면 50,000자로, 요약 품질은 떨어지고 비용은 열 배가 됩니다.',
 limit='정해진 순서로만 도는 워크플로는 예측 가능하고 싸지만, 질문이 다양해지면 대응하지 못합니다. 그때는 다음 챕터의 에이전트를 씁니다. 그 전에, AI가 내 자료를 모르는 문제를 먼저 풉니다.',
 code_title='교안의 블록 여섯 개로 보면',
 code=[('Schedule Trigger · 08:00', '매일 8시에 시작'), ('RSS Read · news.google.com/rss/search?q=…', '앞 단계에서 만든 주소'), ('Limit · 10', '최근 10개만 통과'), ('Aggregate', '10개를 하나의 본문으로'), ('Basic LLM Chain · 역맥작형제', '하네스 프롬프트로 요약'), ('Telegram · 채팅 번호', '휴대폰으로 전송 — 토큰은 n8n 자격 증명에만')],
 quiz=[dict(q='Aggregate 블록이 하는 일은?', o=['기사를 10개로 줄인다', '여러 기사를 하나의 본문으로 묶는다', '텔레그램으로 보낸다'], a=1, why='Limit이 개수를 줄이고, Aggregate가 남은 기사를 한 본문으로 묶어 AI에 한 번에 넘깁니다.')]),
dict(id='s4', short='RAG', title='내 자료에서 먼저 찾기 — 코딩 없이 RAG', concept='검색 증강 생성', en='retrieval-augmented generation', tag='방법: 질문 → 내 자료 검색 → 찾은 부분만 근거로 답 · 없으면 “찾을 수 없습니다”',
 scenes=[('실습', '전체', ''), ('심사', '심판', '박사')], sim='사내 FAQ RAG',
 situation='사내 설비 매뉴얼을 묻는 직원 질문에 AI가 일반 상식으로 그럴듯하게 답했습니다. 우리 공장의 실제 기준과 다릅니다. 어떻게 해야 할까요?',
 why=dict(problem='AI는 우리 회사 매뉴얼을 학습한 적이 없습니다.', limit='매뉴얼 전체를 매번 프롬프트에 붙이면 길어지고, 매뉴얼이 바뀔 때마다 고쳐야 합니다.', solution='RAG를 씁니다. 질문이 오면 ① 내 자료에서 관련 부분을 찾고 ② 찾은 부분만 근거로 답하고 ③ 찾지 못하면 “자료에서 찾을 수 없습니다”라고 답하게 합니다. 교안은 이를 오픈북 시험이라고 부릅니다.', easy='시험장에 교과서를 들고 들어가되, 교과서에 없는 답은 쓰지 않는 규칙입니다.'),
 talk=[('doc', 'think', '아래 사내 FAQ(예시 다섯 줄)에 질문을 넣어 보세요. 찾은 줄이 표시되고, 없으면 “찾을 수 없습니다”가 나옵니다. “내일 날씨”도 물어보세요.'),
       ('robo', 'coin', '모르는 건 AI가 그럴듯하게 채워 주면 되잖아? 빈 답보다 낫지!'),
       ('fly', 'magnify', '설비 기준을 그럴듯하게 채우면 그게 사고야. “찾을 수 없습니다”가 정답일 때가 있어.')],
 panel_title='직접 해 보기 — 사내 FAQ 다섯 줄로 RAG 흉내 내기',
 panel='<input id="rgq" style="width:100%;font:inherit;padding:10px;border:1px solid #cfd8e3;border-radius:8px" value="건조 오븐 온도 기준이 몇 도야?"><div class="tbl"><table><thead><tr><th>사내 FAQ (예시)</th><th>찾음</th></tr></thead><tbody id="rgt"></tbody></table></div><div class="promptbox" id="rgout"></div>',
 explain='<p>교안은 비슷해 보이는 세 방법을 비교합니다. <b>RAG</b>는 답할 때 내 자료에서 찾아 쓰므로 초기 비용이 낮고, 문서만 바꾸면 갱신되며, 숫자·날짜에 비교적 안전합니다. <b>파인튜닝</b>은 모델을 내 데이터로 다시 학습시키는 방법으로 비용이 크고, 말투는 잡혀도 사실을 지어낼 수 있습니다. <b>프롬프트 캐싱</b>은 같은 지시·자료를 반복 호출할 때 비용을 줄입니다. 교안의 실무 가이드는 “초기 도입은 RAG부터”입니다.</p><p>이 페이지의 검색은 단어가 겹치는지만 보는 단순한 방식입니다. 실제 RAG는 뜻이 비슷한 문장도 찾습니다.</p>',
 interp='RAG 봇의 “찾을 수 없습니다”는 실패가 아니라 정직한 답입니다. 이 답이 많이 나오는 질문이 곧 매뉴얼에 보탤 항목 목록입니다.',
 limit='RAG도 찾은 자료가 틀리면 틀린 답을 냅니다. 자료를 최신으로 관리하는 사람이 있어야 합니다. 다음 챕터에서 에이전트와 하네스의 검사 장치로 이어 갑니다.',
 check=dict(title='여기까지 됐나요?', items=['여덟 용어를 회사 비유로 설명할 수 있고, 역맥작형제 다섯 요소로 프롬프트를 쓴다', '검색 문법(기간 · 또는 · 제외 · 언론사)으로 RSS 주소를 만들었다', 'n8n 블록 여섯 개를 이어 매일 아침 요약을 텔레그램으로 받았다', '사내 자료 몇 개로 RAG 질의응답을 돌려 “찾을 수 없습니다”가 나오는지 확인했다'], ask='n8n 워크플로 JSON을 만들어 줘. 매일 08:00 Schedule Trigger → RSS Read(주소: 내가 줄게) → Limit 10 → Aggregate → Basic LLM Chain(역할 · 맥락 · 작업 · 형식 · 제약 5요소 프롬프트 포함) → Telegram 순서야. 토큰과 열쇠값 자리는 비워 두고 자격 증명에서 연결하게 해 줘.'),
 quiz=[dict(q='교안이 초기 도입으로 권하는 것은?', o=['파인튜닝', 'RAG', '모델 새로 만들기'], a=1, why='RAG는 초기 비용이 낮고 문서만 바꾸면 갱신되어 처음 시작하기에 알맞습니다.')]),
],
duel=dict(q='매일 아침 뉴스 브리핑, 누가 만들까?', intro='한 주(5일) 동안 담당자가 브리핑에 쓴 시간을 비교했습니다. 적을수록 좋습니다(시간은 설명용 예시).',
 fly_pick='n8n 블록 6개 + 결과만 읽기', fly_line='블록은 지치지 않는다.', robo_pick='매일 직접 검색하고 AI 채팅에 붙여 요약', robo_line='내가 직접 해야 믿음이 가지!',
 metric='주당 브리핑 작업 시간(분)', step=2, higher=False,
 run='return {fly:15,robo:75,flyTxt:"15분",roboTxt:"75분"};',
 announce='return "블록 쪽은 하루 3분씩 읽기만 해서 주 "+r.fly+"분, 직접 한 쪽은 하루 15분씩 주 "+r.robo+"분이 들었어요.";',
 verdict='return res==="F"?"초파리팀 승. 직접 한 쪽은 바쁜 수요일에 브리핑을 건너뛰었습니다. 블록 쪽은 같은 시각에 같은 형식으로 다섯 번 도착했습니다.":"주판봇팀 승.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 회사 비유</td><td>두뇌 · 지시서 · 컨베이어 · 경력 직원 · 콘센트 · 서랍 · 책상</td><td>역맥작형제 5요소로 프롬프트</td></tr>'
 '<tr><td>2 검색 주소</td><td>when:1d · OR · -제외 · site:</td><td>관심 기사만 받기</td></tr>'
 '<tr><td>3 블록 6개</td><td>트리거 → RSS → Limit → Aggregate → AI → 텔레그램</td><td>매일 8시 브리핑 자동 도착</td></tr>'
 '<tr><td>4 RAG</td><td>내 자료에서 먼저 찾고, 없으면 없다고</td><td>사내 매뉴얼 질의응답</td></tr></tbody></table></div>',
outro=[('doc', 'verdict', '블록 여섯 개가 매일 같은 일을 하는 동안, 사람은 그 결과로 무엇을 할지 판단하는 데 시간을 씁니다.'),
       ('fly', 'coffee', 'Limit 10은 아끼는 숫자가 아니라 요약을 또렷하게 하는 숫자야.'),
       ('robo', 'cry', '수요일에 브리핑을 빼먹었어… 내일부터 블록에 맡길게.'),
       ('x3', 'joy', '오늘 아침 8시에 첫 브리핑이 휴대폰으로 왔어요! 코딩 0줄!')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch16_n8n2.html">챕터 16 n8n 업무 자동화 ②</a>에서 에이전트와 하네스 2×2, 루프의 멈춤 조건, 운영 안정화와 보안 습관을 다룹니다.</p>',
gloss={'n8n': ('n8n', '용어', '블록을 선으로 이어 일을 자동으로 흐르게 하는 워크플로 도구. 셀프 호스트와 클라우드로 쓸 수 있다.', 'n8n', 's3'),
       'RAG': ('RAG(검색 증강 생성)', '약어', '답하기 전에 내 자료에서 관련 부분을 찾아 근거로 쓰는 방법. 오픈북 시험에 빗댄다.', 'rag', 's4'),
       'RSS': ('RSS', '약어', '사이트가 새 글 목록을 기계가 읽기 좋은 모양으로 내보내는 통로.', 'rss', 's2'),
       '역맥작형제': ('역맥작형제', '용어', '프롬프트 다섯 요소(역할 · 맥락 · 작업 · 형식 · 제약)의 첫 글자를 모은 외우기 말.', 'five-elements', 's1'),
       'MCP': ('MCP', '약어', '도구를 한 번 만들면 여러 AI에 꽂아 쓰는 표준 연결 규격. 표준 콘센트에 빗댄다.', 'mcp', 's1')},
facts=[('F1', '교안은 LLM·프롬프트·n8n·에이전트·MCP·RAG·하네스 등을 회사 비유로 설명한다', '문헌 사실', 'nocode', 's1', '1부 용어표'),
       ('F2', '프롬프트 5요소는 역할·맥락·작업·형식·제약(역맥작형제)이며 제약이 환각을 막는 안전장치다', '문헌 사실', 'nocode', 's1', '2부'),
       ('F3', '구글 뉴스 RSS 검색 문법은 when:1d, OR, -제외, site:의 네 가지이며 공식 API가 아니어서 형식이 바뀔 수 있다', '문헌 사실', 'nocode', 's2', '검색 문법 4가지'),
       ('F4', '뉴스 봇은 Schedule Trigger, RSS Read, Limit, Aggregate, Basic LLM Chain, Telegram의 블록 6개로 만든다', '문헌 사실', 'nocode', 's3', '블록 6개'),
       ('F5', 'RAG는 초기 비용이 낮고 문서만 바꾸면 갱신되며 초기 도입은 RAG부터 권한다', '문헌 사실', 'nocode', 's4', 'RAG vs 파인튜닝 vs 캐싱')],
refs=[dict(id='nocode', title='코딩 없이 AI 자동화 실전 강좌 — 프롬프트에서 하네스까지 (교안 PDF)', by='안상선')],
models=['기사 한 건 약 500자, 대항전의 작업 시간은 설명용 예시입니다.', '사내 FAQ 다섯 줄과 RAG 검색은 단어 겹침만 보는 단순한 흉내입니다. 실제 RAG는 뜻이 비슷한 문장도 찾습니다.', '토큰·열쇠값은 이 페이지 어디에도 적지 않습니다. 실습 때 n8n 자격 증명에만 넣습니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
var TM=[['LLM','직원의 두뇌'],['프롬프트','업무 지시서'],['n8n','자동 컨베이어 벨트'],['에이전트','스스로 판단하는 경력 직원'],['MCP','표준 콘센트'],['RAG','참고자료 서랍'],['하네스','책상 · 장비 · 사내 규칙 전체'],['열쇠값(토큰)','사내 전화번호 + 출입증']];
var order=[3,6,0,7,2,5,1,4],pick=-1,done={};
function tmr(){$('#tm1').innerHTML=TM.map(function(t,i){return '<button type="button" class="bt'+(done[i]?' good':'')+'" data-i="'+i+'" aria-pressed="'+(pick===i)+'">'+t[0]+'</button>';}).join('');
 $('#tm2').innerHTML=order.map(function(j){var used=Object.keys(done).some(function(k){return +k===j;});return '<button type="button" class="bt'+(used?' good':'')+'" data-j="'+j+'">'+TM[j][1]+'</button>';}).join('');
 $$('#tm1 .bt').forEach(function(b){b.onclick=function(){pick=+b.dataset.i;tmr();};});
 $$('#tm2 .bt').forEach(function(b){b.onclick=function(){if(pick<0){$('#tmout').innerHTML='먼저 왼쪽 용어를 누르세요.';return;}var j=+b.dataset.j;if(j===pick){done[pick]=1;pick=-1;tmr();}else{$('#tmout').innerHTML='<span style="color:#c9302c">'+TM[pick][0]+' ≠ '+TM[j][1]+'</span> · 다시 골라 보세요.';}};});
 var n=Object.keys(done).length;if(pick>=0||n)$('#tmout').innerHTML='맞힌 짝 <b>'+n+'/8</b>'+(n===8?'<br>다섯 겹 순서: 두뇌(LLM) → 지시(프롬프트) → 자료(RAG) → 손발(도구 · MCP) → 환경(하네스)':(pick>=0?' · 고른 용어: <b>'+TM[pick][0]+'</b>':''));else $('#tmout').innerHTML='왼쪽 용어를 누르고, 오른쪽에서 맞는 비유를 누르세요.';}
tmr();
function rr(){var q=$('#rq').value.trim().replace(/\s+/g,'+'),p=[q];if($('#r2').checked)p=[q+'+OR+'+$('#r2v').value.trim()];if($('#r3').checked)p.push('-'+$('#r3v').value.trim());if($('#r4').checked)p.push('site:'+$('#r4v').value.trim());if($('#r1').checked)p.push('when:1d');
 var url='https://news.google.com/rss/search?q='+p.join('+')+'&hl=ko&gl=KR&ceid=KR:ko';$('#rout').textContent=url;
 var n=0;['#r1','#r2','#r3','#r4'].forEach(function(k){if($(k).checked)n++;});$('#rnote').innerHTML='켠 문법 <b>'+n+'개</b>'+(n>=3?' · 조건이 많으면 결과가 0건일 수 있습니다. 하나씩 늘려 보세요.':'')+'<br><span style="font-size:13px;color:#5b6874">공식 API가 아니므로 형식이 바뀔 수 있고, 기사 본문은 다시 배포하지 않습니다.</span>';}
['#rq','#r2v','#r3v','#r4v'].forEach(function(k){$(k).oninput=rr;});['#r1','#r2','#r3','#r4'].forEach(function(k){$(k).onchange=rr;});rr();
var BL=['Schedule Trigger','RSS Read','Limit','Aggregate','Basic LLM Chain','Telegram'],sh=[3,0,5,1,4,2],seq=[];
function blr(){$('#blk').innerHTML=sh.map(function(i){var k=seq.indexOf(i);return '<button type="button" class="bt'+(k>=0?' good':'')+'" data-i="'+i+'" aria-pressed="'+(k>=0)+'">'+(k>=0?(k+1)+'. ':'')+BL[i]+'</button>';}).join('')+'<button type="button" class="bt" id="blreset">다시</button>';
 $$('#blk .bt[data-i]').forEach(function(b){b.onclick=function(){var i=+b.dataset.i;if(seq.indexOf(i)>=0)return;if(i===seq.length){seq.push(i);}else{$('#blkout').innerHTML='<span style="color:#c9302c">'+BL[i]+'</span>는 아직입니다. 지금 와야 할 블록은 '+(seq.length+1)+'번째입니다.';return;}blr();};});
 $('#blreset').onclick=function(){seq=[];blr();};
 $('#flow').textContent=seq.length?seq.map(function(i){return BL[i];}).join(' → '):'블록을 순서대로 눌러 이어 보세요.';
 var L=+$('#lim').value;$('#limv').textContent=L+'개';
 $('#blkout').innerHTML=(seq.length===6?'<b style="color:#13733a">완성</b> — 매일 08:00에 저절로 돕니다.<br>':'이은 블록 '+seq.length+'/6<br>')+'AI가 읽는 분량 ≈ '+L+' × 500자 = <b class="big">'+(L*500).toLocaleString()+'자</b>'+(L>20?' · 요약이 흐려지고 비용이 커집니다.':'');}
$('#lim').oninput=blr;blr();
var FAQ=['건조 오븐 온도 기준은 180 ± 3°C이며 벗어나면 도장 반장에게 알린다','프레스 금형 교체는 주 1회 금요일 야간에 한다','안전 교육은 매월 첫째 주 화요일 오후 2시에 한다','설비 이상 신고는 보전팀 내선 2000으로 한다','측정값 −999는 측정 실패이므로 판정하지 않고 보류한다'];
function rgr(){var q=$('#rgq').value,ws=q.replace(/[?？.,!]/g,' ').split(/\s+/).filter(function(w){return w.length>=2;}).map(function(w){return w.replace(/(이야|야|은|는|이|가|을|를|에|의|도|요)$/,'');}).filter(function(w){return w.length>=2;});
 var hit=FAQ.map(function(f){return ws.filter(function(w){return f.indexOf(w)>=0;}).length;}),mx=Math.max.apply(null,hit),bi=hit.indexOf(mx);
 $('#rgt').innerHTML=FAQ.map(function(f,i){var on=mx>=1&&i===bi;return '<tr><td>'+f+'</td><td style="color:'+(on?'#13733a':'#9aa7b4')+'">'+(on?'근거로 씀':(hit[i]?'일부 겹침':'—'))+'</td></tr>';}).join('');
 $('#rgout').textContent=mx>=1?'[답] '+FAQ[bi]+'\n[근거] 사내 FAQ '+(bi+1)+'번 줄':'[답] 사내 자료에서 찾을 수 없습니다. 담당 부서에 문의해 주세요.\n(자료에 없는 내용은 지어내지 않습니다)';}
$('#rgq').oninput=rgr;rgr();
'''
)
