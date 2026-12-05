# 챕터 20 · 데이터 분석 프로젝트 설계 — 교안 「데이터 셋에 어떤 말을 걸까」(2회차 · 라우팅 · 컬럼 정리 · 출력 형식) + 실습 데이터 AI4I 2020
import os
_D = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'ai4i_mini.json'), encoding='utf-8'))
PAGE = dict(
num='20', slug='analysis_design', short='분석 설계', scene='ch20',
title='데이터 분석 프로젝트 설계', title_en='Designing a data analysis project', subtitle='질문 → 분류인가 회귀인가 → 컬럼 네 묶음 → 출력 약속과 평가 지표',
kicker='챕터 20 · 특화 단계 · 실습',
question='“분석을 시작하기 전에, 무엇을 정해 두어야 결과가 현장 행동으로 이어질까?”',
desc='AI 활용 제조현장 AX 실무 전문강사 양성과정 챕터 20 해설 — 현장 질문을 분류(정상인가)와 회귀(얼마나 더 쓸 수 있나)로 나누고, AI4I 2020 실습 데이터 14개 컬럼을 입력 · 제외 · 분류 정답 · 회귀 정답의 네 묶음으로 정리하고, 결과를 JSON 한 줄로 받는 약속과 평가 지표(정확도 · MAE · RMSE)를 미리 정하는 분석 계획을 세웁니다.',
cover_alt='흰 작업대 위에 질문 카드가 두 갈래(라벨 상자와 눈금자)로 나뉘고, 그 아래 데이터 열이 네 묶음으로 정리된 3D 장면',
hud='<b>분석 설계</b> · 질문 라우팅 → 컬럼 네 묶음 → 출력 약속 · 평가 지표',
intro='<p>챕터 19의 작업지시서 카드는 “마모 점수 0.78”이라는 숫자에서 시작했습니다. 그 숫자는 누가, 어떤 데이터로, 어떤 질문에 답해 만든 걸까요? 이번 챕터는 분석에 들어가기 전에 정할 것 세 가지를 실습 데이터로 정합니다. 무엇을 물을지, 어떤 열을 쓸지, 답을 어떤 모양으로 받고 어떻게 채점할지입니다.</p>',
kpis=[('2갈래', '분류(라벨) · 회귀(숫자)'), ('14열 → 4묶음', '입력 5 · 제외 1 · 분류 정답 6 · 회귀 정답 2'), ('JSON 한 줄', '{prediction, confidence} · {estimated_wear, rationale}'), ('MAE 0.063', '예시 세 건의 평균 절대 오차')],
hero_talk=[('doc', 'front', '분석 프로젝트의 절반은 분석 전에 끝납니다. 질문과 열과 답의 모양을 먼저 정하세요.'),
           ('robo', 'coin', '데이터 파일 통째로 AI에 넣고 “분석해 줘” 하면 되지! 열이 많을수록 좋잖아?'),
           ('fly', 'clip', 'UID 같은 부품 번호를 입력으로 넣으면 AI가 번호 순서로 고장을 맞히는 척해. 빼야 할 열이 있어.')],
first3=('현장 질문을 분류와 회귀로 나누고, 데이터 열을 네 묶음으로 정리하고, 답의 모양(JSON)과 채점 방법을 분석 전에 정합니다.',
        '이 세 가지 없이 시작하면 결과를 받아도 현장 행동(작업지시서)으로 옮길 수 없고, 잘했는지도 판단할 수 없습니다.',
        '설비 예지 보전, 불량 예측, 공구 교체 시점 예측 같은 과제를 한 장의 분석 계획서로 시작합니다.'),
abbr=[('분류', '정해진 라벨(정상/이상 등) 중 하나를 고르는 예측'), ('회귀', '연속된 숫자(마모 점수, 남은 시간 등)를 맞히는 예측'), ('MAE · RMSE', '평균 절대 오차 · 제곱 평균 제곱근 오차. 회귀 예측이 평균 얼마나 빗나갔는지')],
recap='챕터 19에서 마모 점수를 정상 · 주의 · 위험으로 나눠 작업지시서 카드를 만들었습니다. 이번에는 그 점수를 만들 분석을 거꾸로 설계합니다.',
links=[('노션 챕터 20 페이지', 'https://app.notion.com/p/mrobo2016/AI-AX-3cd17a4520ed808b9db7c788d2d7c33c', '강좌 안내에서 챕터 20으로 이동 — 2회차 교안과 실습 데이터')],
why=[('질문이 흐리면 답도 흐리다', '“분석해 줘”에는 분류로도 회귀로도 답할 수 있어 결과가 매번 다릅니다.'),
     ('모든 열이 입력은 아니다', '부품 번호는 빼고, 정답 열은 입력에 섞지 않아야 합니다.'),
     ('채점 기준이 없으면 좋은지 모른다', '숫자가 나와도 얼마나 맞았는지 재는 방법을 미리 정해야 합니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 17·18(기준선 · 판정 기준서) → 챕터 19(작업지시서) → <b>챕터 20(분석 설계)</b> → 챕터 21(중간 발표 · 환각 방지) → 챕터 22·23(분류 · 회귀 프롬프트로 실제 분석) → 챕터 24(평가 지표의 함정)</p>',
why_say=('asst', 'smile', '교안 2회차는 데이터 살펴보기 → 분류 프롬프트 → 회귀 프롬프트 → 결과 비교 → 자주 하는 실수 순서예요. 이 챕터는 그중 “분석 전에 정할 것”만 모았어요.'),
steps=[
dict(id='s1', short='질문 라우팅', title='질문 라우팅 — 정상인가(분류), 얼마나 더(회귀)', concept='분류와 회귀 라우팅', en='classification vs regression routing', tag='방법: 답이 라벨이면 분류, 숫자면 회귀',
 scenes=[('실습', '전체', '')], sim='질문 라우팅',
 situation='팀장님이 질문 다섯 개를 줬습니다. “이 공구 지금 고장 날까?”, “이 공구 몇 분 더 쓸 수 있어?”, “불량 유형이 뭐야?”, “다음 달 불량률은 몇 %야?”, “이 댓글은 불만이야 칭찬이야?” 각각 어떤 분석으로 답해야 할까요?',
 why=dict(problem='질문의 모양을 정하지 않으면 같은 데이터에서 엉뚱한 모양의 답이 나옵니다.', limit='“고장 날까?”에 “마모 0.62”로 답하면 작업자는 고장인지 아닌지 다시 판단해야 합니다.', solution='교안은 공장의 두 가지 질문으로 나눕니다. “이 부품은 정상인가, 아닌가”는 분류(라벨로 답), “이 부품은 앞으로 얼마나 더 쓸 수 있는가”는 회귀(숫자로 답)입니다. 같은 데이터 한 줄도 분류로 읽으면 “이상 1”, 회귀로 읽으면 “마모 0.78”입니다.', easy='건강검진에서 “정상 · 경계 · 이상”은 분류이고, “혈압 132”는 회귀입니다. 같은 사람, 다른 질문입니다.'),
 talk=[('doc', 'think', '질문마다 분류와 회귀 중 하나를 눌러 보세요. 다 맞히면 이 프로젝트의 분석 계획 첫 줄이 만들어집니다.'),
       ('robo', 'happy', '“몇 % 일까?”는 퍼센트니까 분류지! 확률 같은 거잖아!'),
       ('fly', 'point', '불량률 3.2%처럼 숫자로 답하면 회귀야. 라벨 중에 고르면 분류고.')],
 panel_title='직접 해 보기 — 현장 질문 라우팅',
 panel='<div id="rq"></div><div class="w-out" id="rqout"></div>',
 explain='<p>교안의 1회차는 두 모델을 비유로 잡습니다. 분류는 의사결정 나무 비유로 정상 · 이상의 경계를 긋고, 회귀는 안전벨트 · 수명 비유로 “몇 번 더 쓸 수 있는지”를 숫자로 읽습니다. 분석 계획서 첫 줄은 “이 프로젝트는 분류다 / 회귀다”입니다.</p><p>한 과제에 두 질문이 다 들어 있을 수도 있습니다. 챕터 19의 작업지시서는 분류(고장 유형)와 회귀(마모 점수)의 답을 한 카드에 함께 담았습니다.</p>',
 interp='질문을 분류로 정하면 채점은 “몇 개 맞혔나”로, 회귀로 정하면 “평균 얼마나 빗나갔나”로 합니다. 질문이 정해져야 채점 방법이 정해집니다.',
 limit='질문을 정해도 어떤 열로 답할지 정하지 않으면 AI는 모든 열을 섞어 씁니다. 다음 단계에서 열을 묶습니다.',
 quiz=[dict(q='“이 공구는 앞으로 몇 분 더 쓸 수 있어?”는?', o=['분류', '회귀'], a=1, why='남은 시간이라는 연속된 숫자로 답하므로 회귀입니다.')]),
dict(id='s2', short='컬럼 네 묶음', title='14개 컬럼을 네 묶음으로 — 입력 · 제외 · 분류 정답 · 회귀 정답', concept='변수 역할 정의', en='feature and target roles', tag='방법: 입력 5 · 제외(UID) 1 · 분류 정답 6 · 회귀 정답 2',
 scenes=[('실습', '초파리팀', '시아')], sim='컬럼 묶기',
 situation='실습 데이터는 14개 컬럼입니다. 이 중 어떤 열을 AI에게 입력으로 주고, 어떤 열은 정답으로 숨겨 두고, 어떤 열은 아예 빼야 할까요?',
 why=dict(problem='정답 열이 입력에 섞이면 AI는 답을 보고 답을 맞힙니다. 실제 현장에서는 그 열이 없습니다.', limit='부품 번호(UID) 같은 식별자는 숫자처럼 보이지만 아무 의미가 없어 엉뚱한 패턴을 만듭니다.', solution='교안대로 네 묶음으로 나눕니다. ① 입력 5개: 공기 온도 · 공정 온도 · 회전수 · 토크 · 공구 사용 시간 ② 제외: UID(부품 번호) ③ 분류 정답 6개: machine_failure + 고장 원인 5종(twf · hdf · pwf · osf · rnf) ④ 회귀 정답 2개: wear_proxy(마모 점수) · temp_diff(공정 − 공기 온도 차).', easy='시험 문제지(입력)와 답안지(정답)를 한 장에 인쇄하면 시험이 되지 않습니다. 수험 번호(UID)는 문제에 넣지 않습니다.'),
 talk=[('doc', 'think', '14개 열을 하나씩 눌러 네 묶음 중 하나로 보내 보세요. 다 맞히면 실습 데이터 100행의 기초 통계가 나옵니다.'),
       ('robo', 'wow', 'machine_failure도 입력에 넣으면 고장 예측이 100% 맞겠네!'),
       ('fly', 'magnify', '그건 답을 보고 맞히는 거야. 내일 아침 설비에는 machine_failure 열이 없어.')],
 panel_title='직접 해 보기 — AI4I 2020 14개 컬럼 네 묶음으로',
 panel='<div id="cols"></div><div class="w-out" id="colout"></div>',
 explain='<p>교안은 컬럼을 수치형과 범주형으로도 나눕니다. 수치형은 공기 온도 · 공정 온도 · 회전수 · 토크 · 공구 사용 시간 · wear_proxy · temp_diff처럼 크기가 의미 있는 값이고, 범주형은 machine_failure와 다섯 원인처럼 0/1 라벨입니다. UID는 식별자입니다.</p><p>결측치도 미리 봅니다. 교안의 원본에서 결측은 극소수이고, 노션 실습 파일 100행에는 결측이 없습니다. 원자료 교안의 “AI4I 2024”는 이 페이지에서 데이터셋의 원래 이름 “AI4I 2020”으로 바꿉니다.</p>',
 interp='실습 100행에서 고장(machine_failure = 1)은 6행, 6%입니다. 정상이 94%라 “모두 정상”이라고만 답해도 정확도가 94%가 됩니다. 이 함정은 챕터 24에서 다룹니다.',
 limit='묶음이 정해지면 AI에게 줄 입력과 받을 답의 모양을 약속해야 합니다. 다음 단계에서 JSON 출력과 채점 방법을 정합니다.',
 quiz=[dict(q='UID(부품 번호)는 어느 묶음일까?', o=['입력', '제외', '분류 정답'], a=1, why='식별자는 예측에 의미가 없고 엉뚱한 패턴을 만들 수 있어 제외합니다.')]),
dict(id='s3', short='출력 · 채점', title='답의 모양과 채점 방법 — JSON 한 줄과 MAE · RMSE', concept='출력 형식과 평가 지표', en='output contract and metrics', tag='약속: 분류 {prediction, confidence} · 회귀 {estimated_wear, rationale} · 채점 정확도 · MAE · RMSE',
 scenes=[('실습', '주판봇팀', 'X3'), ('심사', '심판', '박사')], sim='MAE · RMSE 계산기',
 situation='AI에게 마모 점수를 물었더니 어떤 때는 “0.46 정도요”, 어떤 때는 “중간쯤 마모되었습니다”라고 답합니다. 그리고 그 답이 얼마나 맞았는지 어떻게 알 수 있을까요?',
 why=dict(problem='답의 모양이 매번 다르면 작업지시서 앱에 자동으로 넣을 수 없습니다.', limit='“잘 맞는 것 같다”는 느낌으로는 프로젝트의 성과를 보고할 수 없습니다.', solution='교안은 JSON 한 줄을 약속합니다. 분류는 {"prediction": 0 또는 1, "confidence": 0.0~1.0}, 회귀는 {"estimated_wear": 0.0~1.0, "rationale": "한 줄 이유"}입니다. 채점은 분석 전에 정합니다. 분류는 정확도와 놓침(챕터 24), 회귀는 MAE(평균 절대 오차)와 RMSE(큰 오차를 더 무겁게 보는 오차)입니다.', easy='납품 서류 양식이 정해져 있어야 받는 쪽이 자동으로 입고 처리를 합니다. 검수 기준도 납품 전에 정합니다.'),
 math=dict(q='MAE랑 RMSE는 어떻게 달라요?', school='절댓값, 제곱근, 평균', eq='MAE = |오차|의 평균 · RMSE = √(오차²의 평균)',
  rows=[('오차', '예측값 − 실제값'), ('|  |', '절댓값 — 부호를 떼고 크기만'), ('√( )', '제곱근 — 제곱했던 단위를 되돌림')],
  calc='실제 0.21 · 0.52 · 0.78 / 예측 0.25 · 0.45 · 0.70 → 오차 +0.04 · −0.07 · −0.08<br>MAE = (0.04 + 0.07 + 0.08) ÷ 3 = <b>0.0633</b><br>RMSE = √((0.0016 + 0.0049 + 0.0064) ÷ 3) = √0.0043 = <b>0.0656</b>',
  comment='RMSE가 MAE보다 조금 크네요. 큰 오차(0.08)를 제곱해서 더 무겁게 봐서 그렇군요.'),
 talk=[('doc', 'think', '아래 세 예측값을 움직여 보세요. MAE와 RMSE가 다시 계산됩니다. 한 건만 크게 틀리게 해 보면 두 값의 차이가 벌어집니다.'),
       ('robo', 'chart', '평균만 맞으면 되지! 하나 크게 틀려도 나머지가 잘 맞으면 괜찮아!'),
       ('fly', 'arms', '위험 부근(0.78)을 0.40으로 예측하면 그 한 건이 교체를 놓치는 사고야. RMSE가 그걸 크게 보여 줘.')],
 panel_title='직접 해 보기 — 출력 약속 + MAE · RMSE 계산기 (교안 예시 값)',
 panel='<div class="promptbox" id="ctr"></div><div id="pr"></div><div class="w-out" id="mout"></div><div class="promptbox" id="plan"></div>',
 explain='<p>교안이 JSON 한 줄을 고집하는 이유는 두 가지입니다. 파싱(기계가 읽기)이 쉽고, 3·4회차의 작업지시서 앱에서 같은 모양을 그대로 쓰기 때문입니다. confidence와 rationale은 사람이 결과를 믿을지 판단하는 근거입니다.</p><p>분석 계획서는 한 장이면 됩니다. ① 질문과 갈래(분류/회귀) ② 입력 열 · 정답 열 · 제외 열 ③ 출력 JSON ④ 채점 지표와 합격선 ⑤ 결과를 받을 행동(작업지시서 카드)입니다.</p>',
 interp='MAE 0.063은 마모 점수를 평균 0.06 빗나간다는 뜻입니다. 정상 · 주의 · 위험 구간 폭(0.30~0.40)에 비하면 작아서, 구간 판정이 바뀌는 일은 경계 근처에서만 생깁니다.',
 limit='계획서가 있어도 발표 자리에서 숫자를 지어내면 프로젝트 전체의 신뢰가 무너집니다. 다음 챕터 중간 발표에서 환각 방지 점검을 함께 합니다.',
 check=dict(title='여기까지 됐나요?', items=['현장 질문을 분류와 회귀로 나눠 분석 계획서 첫 줄에 적었다', '데이터 열을 입력 · 제외 · 분류 정답 · 회귀 정답으로 묶고, 정답 열이 입력에 섞이지 않게 했다', '출력 JSON과 채점 지표(정확도 · MAE · RMSE)와 합격선을 분석 전에 정했다'], ask='우리 공정 데이터의 열 목록을 줄게. 현장 질문 “(질문)”이 분류인지 회귀인지 정하고, 열을 입력 · 제외 · 정답으로 나눠 이유를 적고, 답을 받을 JSON 한 줄 형식과 채점 지표, 합격선을 포함한 분석 계획서 한 장을 써 줘.'),
 quiz=[dict(q='한 건을 크게 틀렸을 때 MAE보다 더 크게 늘어나는 지표는?', o=['정확도', 'RMSE', '건수'], a=1, why='RMSE는 오차를 제곱해 평균 내므로 큰 오차를 더 무겁게 반영합니다.')]),
],
duel=dict(q='분석 프로젝트, 어떻게 시작할까?', intro='같은 데이터로 두 조가 2주짜리 분석을 했습니다. 판정은 결과를 작업지시서 카드에 바로 넣을 수 있었던 비율입니다(결과는 설명용 예시).',
 fly_pick='분석 계획서 한 장(질문 · 열 · JSON · 채점)부터', fly_line='분석 전에 절반을 끝낸다.', robo_pick='파일 통째로 넣고 “분석해 줘”', robo_line='AI가 알아서 찾겠지!',
 metric='카드에 바로 쓴 결과 비율(%)', step=2,
 run='return {fly:90,robo:30,flyTxt:"90%",roboTxt:"30%"};',
 announce='return "계획서 쪽은 결과의 "+r.fly+"%, 통째로 넣은 쪽은 "+r.robo+"%만 카드에 바로 들어갔어요.";',
 verdict='return res==="F"?"초파리팀 승. 통째로 넣은 쪽은 답이 문장 · 표 · 숫자로 섞여 왔고, machine_failure를 입력에 넣어 정확도 100%라는 잘못된 보고를 했습니다.":"주판봇팀 승.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 질문 라우팅</td><td>라벨이면 분류, 숫자면 회귀</td><td>“고장 날까?” 분류 · “몇 분 더?” 회귀</td></tr>'
 '<tr><td>2 컬럼 네 묶음</td><td>입력 5 · 제외 1 · 분류 정답 6 · 회귀 정답 2</td><td>정답 열은 입력에 넣지 않는다</td></tr>'
 '<tr><td>3 출력 · 채점</td><td>JSON 한 줄 · 정확도 · MAE · RMSE</td><td>MAE 0.0633 · RMSE 0.0656 (예시)</td></tr></tbody></table></div>',
outro=[('doc', 'verdict', '질문 · 열 · 답의 모양 · 채점. 이 네 줄이 적힌 계획서 한 장이 분석의 절반입니다.'),
       ('fly', 'coffee', '정확도 100%가 나오면 축하하기 전에 정답 열이 입력에 섞였는지부터 봐.'),
       ('robo', 'cry', 'machine_failure를 입력에 넣고 100%라고 보고했어… 다시 묶을게.'),
       ('x3', 'joy', '분석 계획서 한 장 완성! 질문은 회귀, 채점은 MAE로 정했어요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch21_checkpoint2.html">챕터 21 중간점검 · 할루시네이션 방지 및 특화 프로젝트 발표</a>에서 지금까지 만든 산출물 한 건을 시연하고 환각을 점검합니다.</p>',
gloss={'분류': ('분류', '용어', '정해진 라벨 중 하나를 고르는 예측. “정상인가, 아닌가”.', 'classification', 's1'),
       '회귀': ('회귀', '용어', '연속된 숫자를 맞히는 예측. “얼마나 더 쓸 수 있나”.', 'regression', 's1'),
       'MAE': ('MAE(평균 절대 오차)', '약어', '예측과 실제의 차이를 부호 없이 평균한 값.', 'mae', 's3'),
       'RMSE': ('RMSE(제곱 평균 제곱근 오차)', '약어', '오차를 제곱해 평균한 뒤 제곱근. 큰 오차를 더 무겁게 본다.', 'rmse', 's3'),
       '정답 누수': ('정답 누수', '용어', '정답 열이나 정답에서 나온 정보가 입력에 섞여 성능이 부풀려지는 실수.', 'target-leakage', 's2')},
facts=[('F1', '공장의 두 질문은 “정상인가, 아닌가”(분류)와 “앞으로 얼마나 더 쓸 수 있는가”(회귀)다', '문헌 사실', 'm1c', 's1', '1회차 도입'),
       ('F2', '14개 컬럼은 입력 · 제외 · 분류 · 회귀의 네 그룹으로 나뉜다', '문헌 사실', 'm2', 's2', '표 2-1'),
       ('F3', '분류 출력은 {"prediction", "confidence"}, 회귀 출력은 {"estimated_wear", "rationale"}의 JSON 한 줄이다', '문헌 사실', 'm2', 's3', '2.2 · 2.3'),
       ('F4', '실습 파일 100행 중 machine_failure = 1은 6행이며 결측은 없다', '문헌 사실', 'ai4i', 's2', '실습 파일 직접 집계')],
refs=[dict(id='m2', title='데이터 셋에 어떤 말을 걸까 — 분류와 회귀의 프롬프트를 실제로 써 본다 (교안 PDF, 2회차)', by='안상선'),
      dict(id='m1c', title='코딩 없는 제조업의 AI 데이터 분석 — 비유와 개념 (교안 PDF, 1회차)', by='안상선'),
      dict(id='ai4i', title='AI4I 2020 예지 보전 데이터 실습 파일 100행 (노션 첨부 ai4i_2024_mini.csv)', by='안상선')],
models=['원자료 교안의 “AI4I 2024”를 이 페이지에서는 데이터셋의 원래 이름 “AI4I 2020”으로 바꿉니다.', '노션 실습 파일은 9개 열(UID · 다섯 입력 · machine_failure · 고장 유형 · wear_proxy)로 정리되어 있어, 14개 컬럼 표는 교안의 원본 구성을 따랐습니다.', 'MAE · RMSE 예시 세 건(실제 0.21 · 0.52 · 0.78, 예측 0.25 · 0.45 · 0.70)은 설명용 예시입니다. 대항전 결과도 설명용 예시입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
var D=''' + json.dumps(_D, ensure_ascii=False) + r''';
var RQ=[['이 공구 지금 고장 날까?','분류'],['이 공구 몇 분 더 쓸 수 있어?','회귀'],['불량 유형이 뭐야?','분류'],['다음 달 불량률은 몇 %야?','회귀'],['이 댓글은 불만이야 칭찬이야?','분류']],ra={};
function rqr(){$('#rq').innerHTML=RQ.map(function(q,i){return '<div class="w-row" style="justify-content:space-between;border-bottom:1px solid #e3e8ee;padding:4px 0"><span style="flex:1 1 220px">'+(i+1)+'. '+q[0]+'</span><span class="chipset">'+['분류','회귀'].map(function(k){var cls=ra[i]===k?(k===q[1]?' good':' badc'):'';return '<button type="button" class="bt'+cls+'" data-i="'+i+'" data-k="'+k+'" aria-pressed="'+(ra[i]===k)+'">'+k+'</button>';}).join('')+'</span></div>';}).join('');
 $$('#rq .bt').forEach(function(b){b.onclick=function(){ra[+b.dataset.i]=b.dataset.k;rqr();};});
 var n=Object.keys(ra).length,ok=Object.keys(ra).filter(function(i){return ra[i]===RQ[i][1];}).length;
 $('#rqout').innerHTML=n?'답한 질문 '+n+'/5 · 맞힘 <b>'+ok+'</b>'+(ok===5?'<br>분석 계획서 첫 줄: “공구 교체 판단 — ① 고장 여부는 분류 ② 남은 사용 시간은 회귀”':''):'질문마다 분류 또는 회귀를 눌러 보세요.';}
rqr();
var CO=[['UID','제외'],['air_temp_k','입력'],['process_temp_k','입력'],['rotational_speed_rpm','입력'],['torque_nm','입력'],['tool_wear_min','입력'],['machine_failure','분류 정답'],['twf','분류 정답'],['hdf','분류 정답'],['pwf','분류 정답'],['osf','분류 정답'],['rnf','분류 정답'],['wear_proxy','회귀 정답'],['temp_diff','회귀 정답']],G=['입력','제외','분류 정답','회귀 정답'],ca={};
function mean(a){return a.reduce(function(x,y){return x+y;},0)/a.length;}
function colr(){$('#cols').innerHTML=CO.map(function(c,i){var a=ca[i];return '<div class="w-row" style="justify-content:space-between;border-bottom:1px solid #e3e8ee;padding:3px 0"><code style="flex:1 1 170px">'+c[0]+'</code><span class="chipset">'+G.map(function(g){var cls=a===g?(g===c[1]?' good':' badc'):'';return '<button type="button" class="bt'+cls+'" data-i="'+i+'" data-g="'+g+'" aria-pressed="'+(a===g)+'">'+g+'</button>';}).join('')+'</span></div>';}).join('');
 $$('#cols .bt').forEach(function(b){b.onclick=function(){ca[+b.dataset.i]=b.dataset.g;colr();};});
 var n=Object.keys(ca).length,ok=Object.keys(ca).filter(function(i){return ca[i]===CO[i][1];}).length,leak=Object.keys(ca).filter(function(i){return ca[i]==='입력'&&CO[i][1].indexOf('정답')>=0;}).map(function(i){return CO[i][0];});
 var h='정한 열 '+n+'/14 · 맞힘 <b>'+ok+'</b>';if(leak.length)h+='<br><span style="color:#c9302c">정답 누수: '+leak.join(', ')+'를 입력에 넣었습니다. 현장에는 이 열이 없습니다.</span>';
 if(ok===14){var f=D.filter(function(r){return r[6]===1;}).length;h+='<br><b style="color:#13733a">교안과 같습니다.</b> 실습 100행 기초 통계: 토크 평균 '+mean(D.map(function(r){return r[4];})).toFixed(2)+'Nm · 공구 사용 평균 '+mean(D.map(function(r){return r[5];})).toFixed(1)+'분 · 회전수 평균 '+mean(D.map(function(r){return r[3];})).toFixed(1)+'rpm · 고장 '+f+'행('+f+'%) · 결측 0';}
 $('#colout').innerHTML=h;}
colr();
$('#ctr').textContent='[분류 출력] { "prediction": 0 또는 1, "confidence": 0.0 ~ 1.0 }\n[회귀 출력] { "estimated_wear": 0.0 ~ 1.0, "rationale": "한 줄 이유" }';
var A=[0.21,0.52,0.78],P=[0.25,0.45,0.70];
$('#pr').innerHTML=A.map(function(a,i){return '<label class="sl" style="display:flex;gap:8px;align-items:center">실제 '+a.toFixed(2)+' · 예측 <input type="range" min="0" max="1" step="0.01" value="'+P[i]+'" data-i="'+i+'" style="flex:1"><b class="pv" style="width:44px"></b></label>';}).join('');
function mr(){var p=$$('#pr input').map(function(x){return +x.value;});$$('#pr .pv').forEach(function(b,i){b.textContent=p[i].toFixed(2);});
 var e=p.map(function(v,i){return v-A[i];}),mae=mean(e.map(Math.abs)),rmse=Math.sqrt(mean(e.map(function(x){return x*x;})));
 function bd(s){return s>=0.70?'위험':s>=0.40?'주의':'정상';}var flip=p.filter(function(v,i){return bd(v)!==bd(A[i]);}).length;
 $('#mout').innerHTML='오차 '+e.map(function(x){return (x>=0?'+':'')+x.toFixed(2);}).join(' · ')+'<br>MAE <b class="big">'+mae.toFixed(4)+'</b> · RMSE <b class="big">'+rmse.toFixed(4)+'</b> · RMSE − MAE = '+(rmse-mae).toFixed(4)+(flip?'<br><span style="color:#c9302c">구간 판정이 바뀐 건 '+flip+'개</span> — 작업지시서 카드가 달라집니다.':'<br>세 건 모두 구간 판정(정상 · 주의 · 위험)은 그대로입니다.');
 $('#plan').textContent='[분석 계획서 · 예시]\n① 질문: 이 공구는 얼마나 더 쓸 수 있는가 → 회귀\n② 입력: 공기 온도 · 공정 온도 · 회전수 · 토크 · 공구 사용 시간 / 제외: UID / 정답: wear_proxy\n③ 출력: { "estimated_wear", "rationale" }\n④ 채점: MAE '+mae.toFixed(3)+' (합격선 0.08 이하) · 구간 판정 일치\n⑤ 행동: 작업지시서 카드(정상 · 주의 · 위험)';}
$$('#pr input').forEach(function(x){x.oninput=mr;});mr();
'''
)
