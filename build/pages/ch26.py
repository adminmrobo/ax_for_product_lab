# 챕터 26 · 제조 데이터 탐색 — 실습 데이터 AI4I(100행 발췌) + 설비종합효율(OEE) 기본식
import os
_D = json.load(open(os.path.join(os.path.dirname(__file__), 'data', 'ai4i_mini.json'), encoding='utf-8'))
PAGE = dict(
num='26', slug='eda', short='데이터 탐색', scene='ch26',
title='제조 데이터 탐색', title_en='Exploring manufacturing data: distributions, relationships and OEE', subtitle='한 열씩 분포 보기 → 두 열의 관계와 상관 · 누수 → 설비종합효율(OEE) 세 곱',
kicker='챕터 26 · 실습 단계 · 실습',
question='“모델을 만들기 전에, 데이터 100행을 어떤 순서로 들여다봐야 할까?”',
desc='AI 활용 제조현장 AX 실무 전문강사 양성과정 챕터 26 해설 — 실습 데이터 AI4I 100행으로 열마다 평균 · 중앙값 · 분포를 보고(평균 토크 40Nm 뒤에 숨은 75Nm), 두 열의 산점도와 상관으로 관계와 누수를 확인하고, 생산량 · 불량 · 정지 시간을 설비종합효율(OEE) = 가용률 × 성능률 × 양품률로 묶습니다.',
cover_alt='흰 작업대 위에 막대 분포 그래프와 점 구름 그래프가 나란히 서 있고, 세 개의 톱니바퀴가 곱셈 기호로 이어진 3D 장면',
hud='<b>데이터 탐색</b> · 열마다 분포 → 두 열 관계 · 상관 · 누수 → OEE = 가용률 × 성능률 × 양품률',
intro='<p>챕터 24 · 25에서 분류기를 만들고 채점했습니다. 그런데 현장에서는 모델보다 먼저 할 일이 있습니다. 데이터를 들여다보는 일(EDA, 탐색적 데이터 분석)입니다. 실습 데이터 AI4I 100행으로, 열 하나씩 → 두 열의 관계 → 라인 전체의 효율 순서로 봅니다. 교안 원본의 파일 이름은 ai4i_2024_mini이지만 공개 원본은 AI4I 2020 데이터 셋입니다.</p>',
kpis=[('100행', 'AI4I 실습 발췌 · 고장 6행'), ('40Nm', '평균 토크 — 최댓값은 75Nm'), ('0.68', '토크와 고장의 상관(100행 기준)'), ('83.8%', 'OEE 예 = 0.90 × 0.95 × 0.98')],
hero_talk=[('doc', 'front', '평균 하나로 데이터를 요약하면, 평균에서 멀리 떨어진 몇 대가 사라집니다. 고장은 대개 그 몇 대에 있습니다.'),
           ('robo', 'coin', '평균 토크 40Nm! 정상 범위네! 데이터 확인 끝!'),
           ('fly', 'clip', '최댓값이 75야. 평균의 두 배 가까이. 그 한 대가 뭔지는 봤어?')],
first3=('데이터를 받으면 ① 열마다 분포 ② 두 열의 관계 ③ 라인 전체 효율 순서로 보고, 이상한 값과 누수를 먼저 찾습니다.',
        '분포를 안 보고 모델부터 만들면, 단위 오류 · 결측(-999) · 극단값 · 정답을 베낀 열이 모델 안으로 그대로 들어갑니다.',
        '생산일보의 생산량 · 불량 · 정지 시간을 OEE 한 숫자로 묶고, 어느 손실이 가장 큰지부터 개선합니다.'),
abbr=[('EDA', '탐색적 데이터 분석(Exploratory Data Analysis) — 모델 전에 데이터를 그림과 요약으로 들여다보는 일'), ('OEE', '설비종합효율(Overall Equipment Effectiveness) — 가용률 × 성능률 × 양품률'), ('r', '상관계수 — 두 값이 함께 움직이는 정도, −1~1')],
recap='챕터 20에서 열을 입력 · 출력 · 식별자 · 누수로 나눴고, 챕터 22에서 산점도에 경계선을 그었습니다. 이번에는 그 전에 데이터를 한 열씩 봅니다.',
links=[('노션 챕터 26 페이지', 'https://app.notion.com/p/mrobo2016/AI-AX-3cd17a4520ed808b9db7c788d2d7c33c', '강좌 안내에서 챕터 26으로 이동 — 실습 데이터와 탐색 안내')],
why=[('평균은 극단을 숨긴다', '100대 중 2대의 극단 토크가 평균 40Nm 안에 묻힙니다.'),
     ('함께 움직인다고 원인은 아니다', '공기 온도와 공정 온도는 상관이 0.99지만 서로의 원인이라 할 수 없습니다.'),
     ('라인은 숫자 하나로 비교해야 한다', '정지 · 속도 · 불량을 따로 보면 어디부터 고칠지 다툽니다.')],
bigpicture='<p class="bridge-line"><b>큰 그림 —</b> 챕터 20(분석 설계) → 챕터 24 · 25(분류기) → <b>챕터 26(데이터 탐색 · OEE)</b> → 챕터 27(불량 원인 분석) → 챕터 28(이상 탐지 · 예지보전)</p>',
why_say=('asst', 'smile', '모두 실습 데이터 100행을 브라우저에서 직접 계산해요. OEE는 생산일보에 나오는 숫자 다섯 개로 계산해 봐요.'),
steps=[
dict(id='s1', short='한 열씩', title='한 열씩 분포 보기 — 평균 · 중앙값 · 최솟값 · 최댓값', concept='기술통계와 분포', en='descriptive statistics and distribution', tag='방법: 열 하나 고르기 → 다섯 숫자 요약 → 막대 분포(히스토그램) → 튀는 값 찾기',
 scenes=[('실습', '전체', '')], sim='열 분포 보기',
 situation='AI4I 100행을 받았습니다. 공기 온도 · 공정 온도 · 회전수 · 토크 · 공구 사용 시간 다섯 열이 있습니다. 모델을 만들기 전에 각 열에서 무엇을 확인해야 할까요?',
 why=dict(problem='평균 하나만 보면 극단값과 이상한 값이 숨습니다.', limit='표 100행을 눈으로 훑으면 놓치고, 1만 행이면 불가능합니다.', solution='열마다 다섯 숫자(평균 · 중앙값 · 최솟값 · 최댓값 · 표준편차)를 내고 막대 분포를 그립니다. 평균과 중앙값이 많이 다르거나, 최댓값이 평균에서 표준편차 몇 배 이상 떨어져 있으면 그 행을 직접 엽니다. -999 같은 측정 실패 값(챕터 18)도 여기서 걸립니다.', easy='반 평균 키가 165cm라도 190cm 학생 한 명은 평균만 봐서는 보이지 않습니다. 키 순서로 줄을 세워 봐야 보입니다.'),
 math=dict(q='표준편차가 뭐예요? 평균에서 얼마나 떨어졌는지예요?', school='평균과 산포도(분산 · 표준편차)',
  eq='표준편차 σ = √(각 값과 평균의 차이를 제곱해 평균낸 값)',
  rows=[('평균 μ(뮤)', '모든 값을 더해 개수로 나눈 값'), ('σ(시그마)', '값들이 평균에서 보통 얼마나 떨어져 있는지'), ('(값 − μ) ÷ σ', '그 값이 평균에서 표준편차 몇 개만큼 떨어졌는지')],
  calc='토크: 평균 40.05Nm, 표준편차 4.77Nm. 최댓값 75.0Nm는 (75.0 − 40.05) ÷ 4.77 = 7.3 — 표준편차 7개 이상 떨어져 있습니다. 이 행(A0095)은 실제로 고장(과부하) 행입니다.',
  comment='평균에서 σ 몇 개 떨어졌는지로 보니까 “얼마나 튀는지”를 숫자로 말할 수 있네요.'),
 talk=[('doc', 'think', '열을 바꿔 가며 분포를 보세요. 빨간 막대는 고장 행이 들어 있는 구간입니다.'),
       ('robo', 'happy', '평균만 정상이면 다 정상이지! 막대그림까지 볼 필요 있어?'),
       ('fly', 'point', '토크를 눌러 봐. 오른쪽 끝에 외따로 떨어진 막대 두 개가 있어.')],
 panel_title='직접 해 보기 — AI4I 100행 열별 분포 (실습 데이터)',
 panel='<div class="chipset" id="ec"></div><svg id="eh" viewBox="0 0 600 240" role="img" aria-label="선택한 열의 막대 분포"></svg><div class="w-out" id="eout"></div>',
 explain='<p>평균과 중앙값을 나란히 보는 이유가 있습니다. 토크는 평균 40.05, 중앙값 39.0으로 비슷하지만 최댓값이 75.0입니다. 회전수는 평균 1,509.5인데 최솟값이 1,180으로, 아래쪽으로 튄 행(A0093)이 있습니다. 이 두 행이 모두 고장 행입니다.</p><p>탐색에서 찾은 튀는 값은 바로 지우지 않습니다. 측정 오류(-999, 단위 혼입)인지, 진짜 사건(과부하 · 급정지)인지 먼저 가립니다. 측정 오류면 보류 · 제외하고, 진짜 사건이면 오히려 가장 중요한 행입니다.</p>',
 interp='토크 75Nm는 평균에서 표준편차 7개 이상 떨어진 값이고, 그 행은 과부하 고장입니다. 분포를 봐야 고장 후보가 먼저 보입니다.',
 limit='열 하나만 보면 “토크는 정상 범위인데 공구가 오래 쓴” 같은 조합은 못 봅니다. 다음 단계에서 두 열을 함께 봅니다.',
 code_title='교안의 파이썬 코드로 보면 (몰라도 됩니다)',
 code=[('df.describe()', '열마다 개수 · 평균 · 표준편차 · 최솟값 · 사분위 · 최댓값'), ('df["torque_nm"].hist(bins=10)', '토크를 10개 구간으로 나눈 막대 분포')],
 quiz=[dict(q='평균은 정상 범위인데 최댓값이 평균에서 표준편차 7개 떨어져 있다면?', o=['평균이 정상이니 넘어간다', '그 행을 직접 열어 측정 오류인지 실제 사건인지 가린다', '그 행을 바로 지운다'], a=1, why='튀는 값은 지우기 전에 원인을 가립니다. 실제 사건이면 가장 중요한 행입니다.')]),
dict(id='s2', short='두 열 관계', title='두 열의 관계 — 산점도 · 상관 · 누수 찾기', concept='산점도와 상관계수', en='scatter plot and correlation', tag='방법: X · Y 열 고르기 → 점 구름 → 상관계수 r → “원인인가, 베낀 열인가”',
 scenes=[('실습', '초파리팀', '시아')], sim='산점도와 상관',
 situation='공구 사용 시간과 마모 점수, 토크와 고장, 공기 온도와 공정 온도. 어떤 짝은 함께 움직이고 어떤 짝은 따로 놉니다. 함께 움직이면 원인일까요?',
 why=dict(problem='열 하나씩 보면 두 값이 함께 만드는 패턴을 놓칩니다.', limit='상관이 높다고 원인은 아닙니다. 또 상관이 1.0에 가까우면 원인이 아니라 같은 값을 다른 이름으로 적은 열(누수)일 수 있습니다.', solution='X · Y를 골라 점 구름을 그리고 상관계수 r을 함께 봅니다. ① r이 0.99 이상이면 두 열이 사실상 같은 정보인지 의심(누수 · 중복) ② r이 0.5 안팎이면 함께 볼 후보 ③ 원인은 공정 지식으로 따로 확인합니다.', easy='아이스크림 판매량과 물놀이 사고는 함께 늘지만, 둘 다 더운 날씨 때문입니다. 아이스크림이 사고의 원인은 아닙니다.'),
 math=dict(q='상관계수 r은 어떻게 읽어요?', school='일차함수의 기울기 부호, 산점도',
  eq='r = −1(반대로 움직임) … 0(관계 없음) … +1(함께 움직임)',
  rows=[('r ≈ 1.0', '거의 한 직선 — 같은 정보이거나 베낀 열'), ('r ≈ 0.7', '뚜렷하게 함께 움직임'), ('r ≈ 0', '직선 관계 없음 (곡선 관계는 있을 수 있음)'), ('r < 0', '한쪽이 오르면 다른 쪽은 내림')],
  calc='100행 기준: 공구 사용 시간 ↔ 마모 점수 r = 1.00 (마모 점수 ≈ 공구 사용 시간 × 0.00396, 챕터 22). 토크 ↔ 고장 r = 0.68. 회전수 ↔ 토크 r = −0.56. 공기 온도 ↔ 공정 온도 r = 0.99.',
  comment='마모 점수는 공구 시간을 다시 적은 것뿐이네요. 그래서 챕터 20에서 누수라고 했군요.'),
 talk=[('doc', 'think', 'X와 Y를 바꿔 가며 점 구름과 r을 보세요. 빨간 점은 고장 행입니다.'),
       ('robo', 'wow', '공구 시간이랑 마모 점수가 r = 1.00! 완벽한 예측 변수 찾았다!'),
       ('fly', 'magnify', '그건 같은 값을 두 번 적은 거야. 정답을 시험지에 적어 둔 것과 같아.')],
 panel_title='직접 해 보기 — 두 열 산점도와 상관계수 (AI4I 100행)',
 panel='<label class="sl">X <select id="ex"></select></label><label class="sl">Y <select id="ey"></select></label><svg id="es" viewBox="0 0 600 300" role="img" aria-label="두 열 산점도"></svg><div class="w-out" id="esout"></div>',
 explain='<p>회전수와 토크의 r = −0.56은 공정 지식과 맞습니다. 같은 출력이면 회전이 느릴수록 토크가 커집니다. A0093(1,180rpm · 68Nm)처럼 왼쪽 위 끝에 혼자 있는 점은 출력 고장 후보입니다.</p><p>공기 온도와 공정 온도의 r = 0.99는 공정 온도가 공기 온도를 따라 움직이도록 만든 데이터이기 때문입니다. 이럴 때는 두 열 대신 차이(공정 − 공기)를 새 열로 만드는 편이 정보가 많습니다(챕터 24의 특성공학).</p>',
 interp='r이 1.00인 짝은 원인이 아니라 누수 후보로, 0.68 안팎인 짝은 함께 볼 후보로 적습니다. 원인 여부는 다음 챕터에서 공정 지식과 함께 따집니다.',
 limit='관계를 찾아도 “라인 전체가 얼마나 잘 돌고 있는가”는 답하지 못합니다. 다음 단계에서 OEE로 묶습니다.',
 aicheck='<p>AI에게 100행을 주고 요약을 부탁했더니 이렇게 왔습니다. <b>“공구 사용 시간과 마모 점수의 상관이 1.00으로, 공구 사용 시간이 마모를 일으키는 가장 강력한 원인입니다. 또한 공기 온도가 공정 온도를 0.99만큼 결정합니다.”</b></p><ol><li>마모 점수는 공구 사용 시간으로 만든 열입니다. 상관 1.00은 원인이 아니라 같은 정보라는 신호입니다.</li><li>상관 0.99는 “0.99만큼 결정한다”는 뜻이 아닙니다. 함께 움직이는 정도일 뿐입니다.</li><li>“가장 강력한 원인”이라는 말에 근거(공정 지식 · 실험)가 없습니다.</li></ol>' + say('doc', 'judge', '상관은 “함께 움직인다”까지만 말합니다. 원인이라는 말은 공정 지식과 실험이 있어야 쓸 수 있습니다.'),
 quiz=[dict(q='두 열의 상관이 1.00으로 나왔을 때 먼저 의심할 것은?', o=['가장 좋은 원인을 찾았다', '같은 정보를 다른 이름으로 적은 열(누수 · 중복)', '데이터가 부족하다'], a=1, why='상관이 1에 가까우면 한 열을 다른 열로 계산했을 가능성이 큽니다. 챕터 20의 누수입니다.')]),
dict(id='s3', short='OEE', title='설비종합효율(OEE) — 가용률 × 성능률 × 양품률', concept='설비종합효율', en='overall equipment effectiveness', tag='입력: 계획 시간 · 정지 시간 · 이상적 사이클타임 · 생산 수 · 불량 수',
 scenes=[('실습', '주판봇팀', 'X3'), ('심사', '심판', '박사')], sim='OEE 계산기',
 situation='한 교대의 생산일보입니다. 계획 500분, 정지 50분, 이상적 사이클타임 28.5초, 생산 900개, 불량 18개. 이 라인은 얼마나 잘 돌았을까요? 어디부터 고쳐야 할까요?',
 why=dict(problem='정지 시간 · 속도 · 불량을 따로 보면 팀마다 자기 숫자만 봅니다.', limit='생산량 하나로는 “멈춰서 못 만든 것”과 “느려서 못 만든 것”과 “만들었지만 불량인 것”이 구별되지 않습니다.', solution='세 손실을 비율 세 개로 나눠 곱합니다. ① 가용률 = 실제 가동 시간 ÷ 계획 시간 (정지 손실) ② 성능률 = 이상적 사이클타임 × 생산 수 ÷ 가동 시간 (속도 손실) ③ 양품률 = 양품 ÷ 생산 수 (품질 손실). OEE = ① × ② × ③. 가장 낮은 비율이 가장 큰 손실입니다.', easy='배달원의 하루로 치면, 오토바이 고장으로 쉰 시간(가용률), 길이 막혀 늦은 것(성능률), 음식이 식어 반품된 것(양품률)입니다.'),
 math=dict(q='세 비율을 왜 더하지 않고 곱해요?', school='비율의 곱, 백분율',
  eq='OEE = 가용률 × 성능률 × 양품률',
  rows=[('가용률', '(500 − 50) ÷ 500 = 0.90'), ('성능률', '28.5초 × 900개 = 25,650초 = 427.5분, ÷ 450분 = 0.95'), ('양품률', '(900 − 18) ÷ 900 = 0.98')],
  calc='0.90 × 0.95 × 0.98 = 0.838, 약 83.8%. 곱하는 이유: 남은 시간 중에서, 그 안에서 만든 것 중에서, 다시 그중 양품 — 앞 단계가 남긴 것에 다음 비율이 걸리기 때문입니다.',
  comment='세 단계를 차례로 통과한 비율이라 곱하는 거군요. 하나만 0.5여도 전체가 반이 되겠어요.'),
 talk=[('doc', 'think', '정지 시간 · 생산 수 · 불량 수를 바꿔 보세요. 세 비율 중 가장 낮은 것이 빨갛게 표시됩니다.'),
       ('robo', 'chart', '불량률이 2%밖에 안 되니까, 품질은 신경 끄고 생산량만 올리자!'),
       ('fly', 'arms', '정지 시간 50분이 가용률 0.90이야. 세 비율 중 가장 낮은 게 정지 손실이야.')],
 panel_title='직접 해 보기 — 생산일보 숫자 다섯 개로 OEE 계산',
 panel='<div class="chipset"><label class="sl">계획 시간(분) <input type="number" id="op" value="500" min="1" style="width:80px"></label><label class="sl">정지 시간(분) <input type="number" id="od" value="50" min="0" style="width:80px"></label><label class="sl">이상적 사이클타임(초) <input type="number" id="oc" value="28.5" step="0.1" min="0.1" style="width:80px"></label><label class="sl">생산 수 <input type="number" id="on" value="900" min="0" style="width:80px"></label><label class="sl">불량 수 <input type="number" id="ob" value="18" min="0" style="width:80px"></label></div><svg id="osv" viewBox="0 0 600 150" role="img" aria-label="OEE 세 비율 막대"></svg><div class="w-out" id="oout"></div>',
 explain='<p>OEE는 흔히 85%를 높은 수준의 기준으로 이야기하지만, 업종과 설비마다 다르므로 같은 라인의 지난달과 비교하는 데 먼저 씁니다. 성능률이 1을 넘으면 이상적 사이클타임을 잘못 잡았다는 신호입니다.</p><p>챕터 12의 병목 분석과 이어집니다. 가용률이 낮은 공정은 실질 사이클타임(사이클타임 ÷ 가동률)이 길어져 병목이 됩니다. 생산일보 앱(챕터 17)에 이 계산을 넣으면 매일 같은 기준으로 비교할 수 있습니다.</p>',
 interp='이 교대의 OEE는 83.8%이고, 세 손실 중 정지 손실(가용률 0.90)이 가장 큽니다. 정지 원인 기록부터 들여다보는 것이 순서입니다.',
 limit='OEE는 어디서 잃었는지 알려 주지만 왜 잃었는지는 알려 주지 않습니다. 불량의 원인은 다음 챕터에서 공정 변수로 찾습니다.',
 check=dict(title='여기까지 됐나요?', items=['열마다 평균 · 중앙값 · 최솟값 · 최댓값을 보고 튀는 행을 직접 열었다', '산점도와 상관으로 함께 볼 짝과 누수 후보(r ≈ 1)를 구별했다', '생산일보 숫자로 OEE를 계산하고 가장 큰 손실을 찾았다'], ask='첨부한 데이터(AI4I 100행)를 탐색해 줘. ① 열마다 평균 · 중앙값 · 최솟값 · 최댓값 · 표준편차 표 ② 평균에서 표준편차 3개 이상 떨어진 행의 UID와 그 값 ③ 상관계수가 0.95 이상인 짝과 그 이유 추정(원인이라고 쓰지 말 것) ④ 고장 행 6개의 공통점 세 줄. 계산 과정을 숫자로 보여 줘.'),
 quiz=[dict(q='가용률 0.80 · 성능률 0.95 · 양품률 0.99일 때 OEE와 가장 큰 손실은?', o=['약 75%, 정지 손실', '약 91%, 속도 손실', '약 99%, 품질 손실'], a=0, why='0.80 × 0.95 × 0.99 = 0.752. 세 비율 중 가용률이 가장 낮으므로 정지 손실이 가장 큽니다.')]),
],
duel=dict(q='AI4I 100행에서 고장 후보를 찾을 때, 무엇을 볼까?', intro='같은 100행에서 두 방식으로 “따로 봐야 할 설비”를 고릅니다. 판정은 그렇게 고른 것 중 실제 고장 행의 수입니다.',
 fly_pick='토크 · 회전수 분포에서 평균 ± 3σ 밖', fly_line='튀는 행을 직접 연다.', robo_pick='평균 토크 40Nm만 보고 보고', robo_line='평균이 정상이면 끝!',
 metric='찾아낸 고장 행(개)', step=1,
 run='var D=window.__D26;function ms(i){var m=0,s=0;D.forEach(function(r){m+=r[i];});m/=D.length;D.forEach(function(r){s+=(r[i]-m)*(r[i]-m);});return [m,Math.sqrt(s/(D.length-1))];}var t=ms(4),q=ms(3),f=0;D.forEach(function(r){if((Math.abs(r[4]-t[0])>3*t[1]||Math.abs(r[3]-q[0])>3*q[1])&&r[6])f++;});return {fly:f,robo:0,flyTxt:f+"개",roboTxt:"0개"};',
 announce='return "분포를 본 쪽은 고장 행 "+r.fly+"개, 평균만 본 쪽은 0개를 찾았어요.";',
 verdict='return res==="F"?"초파리팀 승. 과부하(A0095, 75Nm)와 출력 고장(A0093, 1,180rpm)이 평균 ± 3σ 밖에서 바로 보였습니다. 나머지 고장은 다음 챕터들의 조합 규칙이 맡습니다.":"주판봇팀 승.";'),
summary='<div class="tbl"><table><thead><tr><th>단계</th><th>핵심 한 줄</th><th>업무에서는</th></tr></thead><tbody>'
 '<tr><td>1 한 열씩</td><td>평균 · 중앙값 · 최솟값 · 최댓값 · σ와 막대 분포</td><td>튀는 행은 지우기 전에 원인부터</td></tr>'
 '<tr><td>2 두 열 관계</td><td>산점도 · 상관 r · 누수 후보</td><td>상관은 원인이 아니다</td></tr>'
 '<tr><td>3 OEE</td><td>가용률 × 성능률 × 양품률</td><td>가장 낮은 비율이 가장 큰 손실</td></tr></tbody></table></div>',
outro=[('doc', 'verdict', '데이터를 먼저 보면 모델이 할 일이 줄어듭니다. 튀는 행 두 개는 그림 한 장으로 찾았습니다.'),
       ('fly', 'coffee', '상관 1.00이 나오면 기뻐하기 전에 그 열을 어떻게 만들었는지 물어봐.'),
       ('robo', 'cry', '평균 40Nm만 보고 보고했는데, 75Nm 설비가 멈췄대…'),
       ('x3', 'joy', '우리 라인 OEE 계산했더니 가용률이 제일 낮았어요. 금형 교체 시간부터 보기로 했어요.')],
next_note='<p class="recap"><b>다음 —</b> <a href="ch27_defect_cause.html">챕터 27 불량 원인 분석</a>에서 H빔 1,500개로 불량과 정상이 어느 공정 변수에서 갈리는지 찾습니다.</p>',
gloss={'EDA': ('EDA(탐색적 데이터 분석)', '약어', '모델 전에 데이터를 요약과 그림으로 들여다보는 일.', 'eda', 's1'),
       '표준편차': ('표준편차(σ)', '용어', '값들이 평균에서 보통 얼마나 떨어져 있는지 나타내는 값.', 'standard-deviation', 's1'),
       '상관계수': ('상관계수(r)', '용어', '두 값이 직선으로 함께 움직이는 정도. −1~1. 원인을 뜻하지 않는다.', 'correlation', 's2'),
       'OEE': ('OEE(설비종합효율)', '약어', '가용률 × 성능률 × 양품률. 정지 · 속도 · 품질 손실을 한 숫자로 묶는다.', 'oee', 's3')},
facts=[('F1', 'AI4I 실습 100행에서 토크 평균은 40.05Nm, 표준편차 4.77Nm, 최댓값 75.0Nm(A0095, 고장)다', '문헌 사실', 'ai', 's1', '실습 데이터 직접 계산'),
       ('F2', '100행에서 토크와 고장의 상관은 0.68, 공구 사용 시간과 마모 점수의 상관은 1.00이다', '문헌 사실', 'ai', 's2', '실습 데이터 직접 계산'),
       ('F3', 'OEE = 가용률 × 성능률 × 양품률이며, 0.90 × 0.95 × 0.98 = 0.838이다', '문헌 사실', 'oee', 's3', '정의와 계산'),
       ('F4', 'OEE 85%를 높은 수준의 기준으로 흔히 이야기한다', '미확인', 'oee', 's3', '업종마다 다름')],
refs=[dict(id='ai', title='AI4I 실습 데이터 100행 (교안 파일 이름 ai4i_2024_mini.csv · 공개 원본 AI4I 2020 Predictive Maintenance Dataset)', by='강좌 실습 자료'),
      dict(id='oee', title='설비종합효율(OEE) 기본식 — 가용률 · 성능률 · 양품률', by='일반 생산관리 개념')],
models=['원자료의 “AI4I 2024”를 이 페이지에서는 공개 원본 이름인 “AI4I 2020”으로 바꿉니다(실습 파일 이름은 그대로).', '분포 · 상관 · 대항전은 모두 실습 100행으로 브라우저에서 직접 계산합니다.', 'OEE 예의 생산일보 숫자(500분 · 50분 · 28.5초 · 900개 · 18개)는 설명용 예시입니다.'],
js=r'''
var $=LAB.$,$$=LAB.$$;
var D=''' + json.dumps(_D, ensure_ascii=False, separators=(',', ':')) + r''';window.__D26=D;
var C=[['공기 온도(K)',1],['공정 온도(K)',2],['회전수(rpm)',3],['토크(Nm)',4],['공구 사용(분)',5],['마모 점수',8]],ci=3;
function st(i){var v=D.map(function(r){return r[i];}).sort(function(a,b){return a-b;}),n=v.length,m=v.reduce(function(a,b){return a+b;},0)/n,s=Math.sqrt(v.reduce(function(a,b){return a+(b-m)*(b-m);},0)/(n-1));return {m:m,s:s,md:(v[n/2-1]+v[n/2])/2,mn:v[0],mx:v[n-1]};}
function f(x){return Math.abs(x)>=100?x.toFixed(1):x.toFixed(2);}
$('#ec').innerHTML=C.map(function(c,i){return '<button type="button" class="bt" data-i="'+i+'">'+c[0]+'</button>';}).join('');
function eh(){$$('#ec .bt').forEach(function(b,i){b.setAttribute('aria-pressed',i===ci);});var i=C[ci][1],t=st(i),B=10,w=(t.mx-t.mn)/B||1,cnt=[],bad=[],k;for(k=0;k<B;k++){cnt.push(0);bad.push(0);}
 D.forEach(function(r){var b=Math.min(B-1,Math.floor((r[i]-t.mn)/w));cnt[b]++;if(r[6])bad[b]++;});var mx=Math.max.apply(null,cnt),s='';
 for(k=0;k<B;k++){var h=cnt[k]/mx*170,x=40+k*54;s+='<rect x="'+x+'" y="'+(200-h)+'" width="48" height="'+h+'" fill="'+(bad[k]?'#c9302c':'#0b7a86')+'" fill-opacity="'+(bad[k]?0.85:0.7)+'"/><text x="'+(x+24)+'" y="'+(195-h)+'" font-size="12" text-anchor="middle" fill="#333">'+cnt[k]+'</text><text x="'+(x+24)+'" y="216" font-size="10" text-anchor="middle" fill="#555">'+f(t.mn+k*w)+'</text>';}
 s+='<line x1="'+(40+(t.m-t.mn)/w*54)+'" y1="20" x2="'+(40+(t.m-t.mn)/w*54)+'" y2="200" stroke="#d9822b" stroke-width="2" stroke-dasharray="5 4"/><text x="'+(44+(t.m-t.mn)/w*54)+'" y="32" font-size="12" fill="#d9822b">평균</text><text x="590" y="236" font-size="11" text-anchor="end" fill="#555">빨간 막대 = 고장 행이 든 구간</text>';
 $('#eh').innerHTML=s;var z=(t.mx-t.m)/t.s,zl=(t.m-t.mn)/t.s;
 $('#eout').innerHTML=C[ci][0]+' · 평균 <b>'+f(t.m)+'</b> · 중앙값 '+f(t.md)+' · 최솟값 '+f(t.mn)+' · 최댓값 '+f(t.mx)+' · 표준편차 '+f(t.s)+'<br>최댓값은 평균에서 <b class="big">σ '+z.toFixed(1)+'개</b>, 최솟값은 σ '+zl.toFixed(1)+'개 떨어져 있습니다.'+(Math.max(z,zl)>=3?' — <b style="color:#c9302c">3개 이상: 그 행을 직접 열어 보세요.</b>':'');}
$$('#ec .bt').forEach(function(b){b.onclick=function(){ci=+b.dataset.i;eh();};});eh();
var S=[['공기 온도(K)',1],['공정 온도(K)',2],['회전수(rpm)',3],['토크(Nm)',4],['공구 사용(분)',5],['마모 점수',8]];
$('#ex').innerHTML=S.map(function(c,i){return '<option value="'+i+'"'+(i===2?' selected':'')+'>'+c[0]+'</option>';}).join('');
$('#ey').innerHTML=S.map(function(c,i){return '<option value="'+i+'"'+(i===3?' selected':'')+'>'+c[0]+'</option>';}).join('');
function es(){var xi=S[+$('#ex').value][1],yi=S[+$('#ey').value][1],a=st(xi),b=st(yi),cv=0,s='';
 D.forEach(function(r){cv+=(r[xi]-a.m)*(r[yi]-b.m);});var r_=cv/((D.length-1)*a.s*b.s);
 function X(v){return 50+(v-a.mn)/((a.mx-a.mn)||1)*530;}function Y(v){return 260-(v-b.mn)/((b.mx-b.mn)||1)*240;}
 D.forEach(function(r){s+='<circle cx="'+X(r[xi]).toFixed(1)+'" cy="'+Y(r[yi]).toFixed(1)+'" r="'+(r[6]?5:3)+'" fill="'+(r[6]?'#c9302c':'#0b7a86')+'" fill-opacity="'+(r[6]?0.9:0.5)+'"><title>'+r[0]+'</title></circle>';});
 s+='<line x1="50" y1="262" x2="585" y2="262" stroke="#555"/><line x1="48" y1="15" x2="48" y2="262" stroke="#555"/><text x="318" y="292" font-size="13" text-anchor="middle" fill="#333">'+S[+$('#ex').value][0]+' →</text><text x="14" y="140" font-size="13" text-anchor="middle" fill="#333" transform="rotate(-90 14 140)">'+S[+$('#ey').value][0]+' →</text>';
 $('#es').innerHTML=s;var ar=Math.abs(r_),msg=xi===yi?'같은 열을 골랐습니다.':ar>=0.95?'<b style="color:#c9302c">거의 한 직선 — 같은 정보이거나 한 열로 다른 열을 계산한 누수 후보입니다.</b>':ar>=0.5?'뚜렷하게 '+(r_>0?'함께':'반대로')+' 움직입니다. 함께 볼 후보입니다(원인은 따로 확인).':'직선 관계는 약합니다.';
 $('#esout').innerHTML='상관계수 r = <b class="big">'+r_.toFixed(2)+'</b> · '+msg;}
$('#ex').onchange=es;$('#ey').onchange=es;es();
function oe(){var P=Math.max(1,+$('#op').value||1),Dn=Math.min(P,Math.max(0,+$('#od').value||0)),ct=Math.max(0.1,+$('#oc').value||0.1),N=Math.max(0,+$('#on').value||0),Bd=Math.min(N,Math.max(0,+$('#ob').value||0));
 var run=P-Dn,A=run/P,Pf=run?ct*N/60/run:0,Q=N?(N-Bd)/N:0,O=A*Pf*Q,V=[['가용률 (정지 손실)',A],['성능률 (속도 손실)',Pf],['양품률 (품질 손실)',Q]],lo=0,s='';
 V.forEach(function(v,i){if(v[1]<V[lo][1])lo=i;});
 V.forEach(function(v,i){var w=Math.min(1.1,v[1])*400;s+='<text x="0" y="'+(28+i*42)+'" font-size="13" fill="#333">'+v[0]+'</text><rect x="150" y="'+(14+i*42)+'" width="'+w+'" height="22" fill="'+(i===lo?'#c9302c':'#0b7a86')+'" fill-opacity="0.8"/><text x="'+(156+w)+'" y="'+(30+i*42)+'" font-size="13" fill="#333">'+v[1].toFixed(3)+'</text>';});
 $('#osv').innerHTML=s;
 $('#oout').innerHTML='OEE = '+A.toFixed(2)+' × '+Pf.toFixed(2)+' × '+Q.toFixed(2)+' = <b class="big">'+(O*100).toFixed(1)+'%</b> · 가장 큰 손실: <b style="color:#c9302c">'+V[lo][0]+'</b>'+(Pf>1?' · <b>성능률이 1을 넘습니다 — 이상적 사이클타임을 다시 확인하세요.</b>':'');}
['#op','#od','#oc','#on','#ob'].forEach(function(s){$(s).oninput=oe;});oe();
'''
)
