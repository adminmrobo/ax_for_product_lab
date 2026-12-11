# -*- coding: utf-8 -*-
# 문서 자동화 실습 슬라이드 — 챕터 12 · 13 · 14 · 마무리 원고
# 가상 공장 「한빛금속」 H빔 라인. 숫자는 모두 실습용 예시이며 슬라이드끼리 서로 맞춰 두었다.
#  - 12/11 주간조: 목표 120본, 실적 105본(87.5%), 검사 NG 7본(6.7%), 오븐 13:20~14:40 하강(최저 168°C)
#  - 주간 검사(12/7~12/12): 검사 1,180본, NG 59본(5.0%) — 도장 두께 24 · 용접 비드 15 · 치수 9 · 스크래치 7 · 기타 4
#  - 클레임 로트 HB-1211-03 = 12/11 13~15시 생산분 → 8D → 노즐 청소 SOP(챕터 14)로 이어진다
import html
E = html.escape


def chcover(add, ch, tc, num, title, goal, talkhtml, jump):
    add(ch, '', ('<div style="position:absolute;inset:0;background:linear-gradient(135deg,%s 0%%,%s 100%%)"></div>'
                 '<div style="position:relative;margin-top:10px"><div class="cn">%s</div><h1>%s</h1><div class="goal">%s</div>'
                 '<div style="margin-top:22px;max-width:900px">%s</div></div>') % (tc, shade(tc), num, title, goal, talkhtml),
        cls='chcov', id='ch' + num, jump=jump)


def shade(c):
    r, g, b = int(c[1:3], 16), int(c[3:5], 16), int(c[5:7], 16)
    return '#%02x%02x%02x' % (int(r * .55), int(g * .55), int(b * .55))


def quiz(items):
    out = []
    for q, opts, a, why in items:
        out.append('<div class="qi card" data-why="%s" style="margin-bottom:14px"><div class="q">%s</div>%s<div class="why"></div></div>' % (
            E(why), q, ''.join('<button type="button" class="o" data-a="%d">%s</button>' % (1 if i == a else 0, o) for i, o in enumerate(opts))))
    return '<div class="quiz">%s</div>' % ''.join(out)


def wtalk(talk, lines):
    """챕터 표지 위 흰 말풍선용"""
    return talk(lines).replace('class="bub"', 'class="bub" style="background:rgba(255,255,255,.96)"')


# ════════════════════════════════════════════
# 챕터 12 · 생산일보 · 점검일지
# ════════════════════════════════════════════
D12_MEMO = '''[12/11 주간조 교대 메모 — 반장 기록]
- 10:20 용접기 3호 와이어 교체 (약 10분 정지)
- 13:20쯤부터 건조 오븐 온도 떨어짐. 버너 2번 불꽃 약함
- 13:20~14:40 오븐 감속 운전. 최저 168도까지 내려감
- 14:40 버너 2번 노즐 청소 후 온도 정상 복귀
- 오후에 도장 두께 부족으로 검사 NG 늘어남
- 내일 오전 노즐 예비품 재고 확인 필요'''

D12_TABLE = '''[시간대별 실적 — 12/11 주간조, 목표 시간당 15본]
시간대 | 생산(본) | 검사 NG(본) | 오븐 평균(°C)
08-09 | 15 | 0 | 176.2
09-10 | 16 | 0 | 176.8
10-11 | 14 | 1 | 176.5
11-12 | 15 | 0 | 176.9
12-13 | 점심 휴식 | - | -
13-14 | 9 | 3 | 170.4
14-15 | 8 | 2 | 171.8
15-16 | 13 | 1 | 176.3
16-17 | 15 | 0 | 176.6'''

P12_DAILY = '''너는 H빔 공장의 생산관리 담당자다. 아래 [자료]만 사용해서 12/11 주간조 생산일보를 써라.

[기준]
- 주간조 목표: 120본 (시간당 15본 × 8시간)
- 검사 불량률 기준: 2% 이하
- 건조 오븐 정상 범위: 173.6~179.4°C

[양식]
1. 생산 실적 요약 표 (목표, 실적, 달성률, 검사 NG, 불량률) — 합계와 비율은 계산식을 함께 적어라
2. 기준을 벗어난 항목만 골라 시간 순서로 (원인 → 결과)
3. 설비 정지·조치 기록
4. 내일 확인할 일 (담당 부서 포함)

[금지]
- 자료에 없는 숫자, 원인, 사람 이름을 만들지 마라
- 자료로 확인되지 않는 추정은 문장 앞에 [추정]을 붙여라
- 400자 넘게 길게 쓰지 마라

[자료]
(여기에 교대 메모와 시간대별 실적표를 붙여 넣기)'''

D12_CHECK = '''[12/11 설비 일상점검 메모 — 점검자 손글씨 옮김]
절단기: 톱날 괜찮음. 절삭유 L선 아래라 보충함
용접기 1호: 이상 없음
용접기 2호: 토치 노즐 스패터 많아서 청소함
용접기 3호: 와이어 교체(10:20). 송급 롤러 닳은 것 같음
건조 오븐: 버너2 불꽃 약함 → 14:40 노즐 청소. 배기팬 소리 조금 남
컴프레서: 7.2bar, 드레인 뺌
안전: 소화기 압력 OK, 비상정지 버튼 눌러 봄 OK
※ 포장기, 크레인은 오늘 못 봄'''

P12_CHECK = '''너는 설비 보전 담당자다. 아래 [점검 메모]를 설비 점검일지 표로 정리해라.

[표 열]
설비 | 점검 항목 | 결과(정상 / 조치 완료 / 이상 / 미점검) | 조치 내용 | 후속 요청

[규칙]
- 메모에 적힌 내용만 쓴다. 메모에 없는 항목을 "정상"으로 채우지 마라
- 점검하지 못한 설비는 "미점검"으로 적어라
- 컴프레서 압력 기준은 6.5~8.0bar 이다
- 표 아래에 "정비 요청" 목록을 따로 만들고 긴급 / 이번 주 / 관찰로 나눠라
- "~것 같음" 같은 현장 표현은 [확인 필요]로 표시해라

[점검 메모]
(여기에 점검 메모를 붙여 넣기)'''


def ch12(S, add, h, TC):
    face, talk, copybox, outbox = h['face'], h['talk'], h['copybox'], h['outbox']
    tc = TC['12']
    def a(title, body, **kw): add('12', title, body, **kw)

    # 6 챕터 표지
    chcover(add, '12', tc, '12', '문서 자동화 ① 생산일보 · 점검일지',
            '<b>오늘 만들 것</b> — 교대 메모와 시간대별 실적으로 <b>생산일보 1장</b>, 손글씨 점검 메모로 <b>설비 점검일지 1장</b>을 생성형 AI로 만들고, 숫자를 직접 대조해 완성합니다.',
            wtalk(talk, [('doc', 'front', '퇴근 전 30분을 잡아먹던 일보를, AI 초안 5분 + 사람 검수 5분으로 바꿔 봅시다.')]), '챕터 12 · 생산일보·점검일지')

    # 7 대시보드
    a('오늘 하루, 라인에서 무슨 일이 있었나<small>08:00 → 17:00 하루를 빠르게 돌려 봅니다. 이 숫자들이 그대로 생산일보의 재료가 됩니다</small>', (
        '<div class="dash"><svg id="d12" viewBox="0 0 1120 300" aria-label="시간대별 생산 막대와 오븐 온도 선이 시간에 따라 그려지는 대시보드"></svg>'
        '<div class="kpis"><div class="kpi"><b id="k12t">08:00</b><span>현재 시각</span></div><div class="kpi"><b id="k12n">0</b><span>누적 생산 / 목표 120</span></div>'
        '<div class="kpi" id="k12ob"><b id="k12o">176.5</b><span>건조 오븐 °C (정상 173.6~179.4)</span></div><div class="kpi" id="k12qb"><b id="k12q">0</b><span>검사 NG(본)</span></div></div></div>'
        '<p class="mut" style="font-size:16px;margin:10px 0 0">13시가 지나면 무엇이 달라지는지 지켜보세요. 막대(생산)와 선(오븐 온도)이 같은 시각에 함께 꺾입니다.</p>'),
        dash='d12')

    # 8 왜 힘든가
    a('대화 ① 생산일보는 왜 매일 힘들까', '<div class="cols w64"><div>%s</div><div class="card"><h3>생산일보의 재료는 흩어져 있다</h3>'
      '<p>📒 반장 교대 메모 (손글씨 · 메신저)</p><p>📊 시간대별 실적표 (MES · 엑셀)</p><p>🌡️ 설비 온도 기록 (센서)</p><p>🔍 검사 NG 기록 (검사대)</p>'
      '<p style="margin-top:10px"><b>사람이 하는 일</b> = 모으기 → 계산하기 → 기준과 비교 → 문장으로 쓰기</p>'
      '<p class="mut">이 중 <b>모으기 · 계산 · 문장</b>은 AI가 빠르고, <b>기준과 비교</b>는 우리가 기준을 줘야 합니다.</p></div></div>' % talk([
          ('moa', 'cry', '퇴근 30분 전마다 메모, 엑셀, 검사 기록을 모아서 일보를 써요. 매일 같은 문장인데도 오래 걸려요.'),
          ('asst', 'smile', '그럼 그냥 AI한테 “생산일보 써 줘” 하면 되는 거 아니에요?'),
          ('robo', 'happy', '그렇지! 자료 몽땅 넣고 한 줄이면 끝!'),
          ('doc', 'think', '반만 맞습니다. AI는 문장은 잘 쓰지만, <b>무엇이 평소와 다른지</b>는 모릅니다. 그걸 알려 주는 게 오늘의 핵심입니다.')]))

    # 9 기준선
    a('대화 ② AI는 우리 공장의 “정상”을 모른다<small>개념: 정상 기준선</small>', '<div class="cols w64"><div>%s</div><div>'
      '<div class="card"><h3>기준선 = 정상이라고 볼 범위</h3><p>오븐 평소 온도 175~178°C → 평균 176.5°C</p>'
      '<p>흔들림 폭(표준편차) 약 0.96°C</p><p>정상 범위 = 평균 ± 3 × 흔들림 폭</p><p class="big" style="color:%s">173.6 ~ 179.4°C</p>'
      '<p class="mut">이 범위를 벗어나면 “평소 흔들림으로는 설명하기 어려운 값” → 보고서에 적는다</p></div>'
      '<div class="card" style="margin-top:12px"><h3>오늘 쓸 기준 세 가지</h3><p>① 생산 목표 120본 ② 불량률 2%% 이하 ③ 오븐 173.6~179.4°C</p></div></div></div>' % (talk([
          ('asst', 'shock', '168도면 낮은 거예요? 숫자만 봐서는 잘 모르겠어요.'),
          ('fly', 'magnify', '같은 168도라도 어떤 오븐엔 정상이고 우리 오븐엔 이상이야. AI도 너처럼 몰라.'),
          ('doc', 'board', '그래서 기준선을 숫자로 줍니다. 평소 값의 평균에서 흔들림 폭의 세 배까지를 정상으로 보면, 진짜 이상만 남습니다.'),
          ('sia', 'think', '기준이 없으면 AI가 168도를 “다소 변동”이라고 부드럽게 써 버리겠네요.')]), tc))

    # 10 프롬프트 5요소
    def el(n, col, t, d): return '<div class="card" style="border-left:6px solid %s"><h3><span class="num" style="background:%s">%s</span>%s</h3><p>%s</p></div>' % (col, col, n, t, d)
    a('개념: 문서 자동화 프롬프트의 5요소<small>세 챕터의 모든 실습 프롬프트가 이 뼈대를 씁니다</small>', '<div class="cols c3">%s</div><div style="margin-top:16px">%s</div>' % (''.join([
        el(1, '#1e55c8', '역할', '“너는 생산관리 담당자다” — 어떤 눈으로 볼지 정한다'),
        el(2, '#13733a', '자료', '메모 · 표를 그대로 붙인다. 요약해서 넣지 않는다'),
        el(3, '#c9302c', '기준', '목표 · 정상 범위 · 판정 기준을 숫자로 준다'),
        el(4, '#a35c00', '양식', '회사 양식의 순서와 표 열을 그대로 지정한다'),
        el(5, '#7a3fd6', '금지', '없는 숫자 금지 · 추정은 [추정] 표시 · 분량 제한'),
        '<div class="card" style="background:#fff8e6;border-color:#e8c37a"><h3>💡 외우는 법</h3><p><b>역 · 자 · 기 · 양 · 금</b><br>“역자가 기양금을 냈다”</p></div>']),
        talk([('robo', 'meh', '5개나 써야 해? 귀찮은데…'), ('fly', 'coffee', '한 번 만들어 두면 내일부터는 [자료]만 바꿔 붙이면 돼. 그게 자동화야.')])))

    # 11 실습 1-1 자료
    a('실습 1-1 · 자료 — 교대 메모와 시간대별 실적<small>두 상자를 모두 복사해 두세요. 다음 슬라이드의 프롬프트 [자료] 자리에 붙입니다</small>',
      '<div class="cols">%s%s</div>' % (copybox('교대 메모 (자료 1)', D12_MEMO, 'data'), copybox('시간대별 실적표 (자료 2)', D12_TABLE, 'data')))

    # 12 실습 1-1 프롬프트
    a('실습 1-1 · 프롬프트 — 생산일보 만들기', '<div class="cols w64">%s<div>%s<div class="card" style="margin-top:14px"><h3>따라 하기</h3>'
      '<p>① 프롬프트 복사 → AI 대화창에 붙이기</p><p>② 맨 아래 [자료] 자리에 자료 1 · 2 붙이기</p><p>③ 보내기 → 결과를 다음 슬라이드와 비교</p></div></div></div>' % (
          copybox('생산일보 프롬프트', P12_DAILY), talk([('sia', 'guide', '역할 · 기준 · 양식 · 금지 · 자료, 5요소가 다 들어 있죠? 기준 세 줄이 제일 중요해요.')])))

    # 13 예시 출력
    a('실습 1-1 · 예시 출력 — AI가 쓴 생산일보<small>여러분의 결과와 비교하세요. 문장은 달라도 숫자는 같아야 합니다</small>', '<div class="cols w64">%s<div>%s</div></div>' % (
        outbox('12/11 주간조 생산일보 (AI 초안)',
               '<table><tr><th>목표</th><th>실적</th><th>달성률</th><th>검사 NG</th><th>불량률</th></tr>'
               '<tr><td>120본</td><td>105본</td><td>87.5%<br><span class="mut">105 ÷ 120</span></td><td>7본</td><td class="ng">6.7%<br><span class="mut">7 ÷ 105</span></td></tr></table>'
               '<p style="margin:10px 0 4px"><b>기준 이탈 (시간순)</b></p>'
               '<p>① 13:20 건조 오븐 버너 2번 불꽃 약화 → 온도 하강, 최저 168°C (정상 173.6~179.4°C)</p>'
               '<p>② 13~15시 생산 17본(목표 30본), 도장 두께 부족으로 NG 5본</p>'
               '<p>③ 14:40 노즐 청소 후 온도 정상 복귀, 15시 이후 생산 회복</p>'
               '<p style="margin:10px 0 4px"><b>설비 정지</b> 용접기 3호 와이어 교체 10:20 (약 10분)</p>'
               '<p><b>내일 확인</b> 노즐 예비품 재고 (보전팀) · <span class="mark">[추정] 오후 NG 5본은 오븐 온도 하강과 관련</span> (품질팀 확인)</p>'),
        talk([('doc', 'judge', '좋은 초안입니다. 원인(오븐) → 결과(NG · 생산 감소) 순서이고, 확인 안 된 연결에는 [추정]이 붙었습니다.'),
              ('asst', 'report', '계산식이 같이 있으니 105 ÷ 120을 제가 바로 다시 눌러 볼 수 있어요. 87.5% 맞아요!')])))

    # 14 환각
    a('대화 ③ AI가 지어낸 숫자 잡기<small>주판봇이 자료만 넣고 “생산일보 써 줘”라고 했을 때 나온 글</small>', '<div class="cols">%s<div>%s</div></div>' % (
        outbox('주판봇의 생산일보 (기준·금지 없이)',
               '<p>금일 주간조는 총 <span class="bad">110본</span>을 생산하여 목표 대비 양호한 실적을 보였습니다. 오후에 <span class="bad">작업자 숙련도 부족</span>으로 일부 불량이 발생하였으나, '
               '오븐 온도는 <span class="bad">다소 변동이 있었으나 안정적</span>으로 유지되었습니다. 전반적으로 <span class="bad">특이사항 없이</span> 원활하게 가동되었습니다.</p>'
               '<p class="mut" style="margin-top:12px">빨간 밑줄 = 자료와 다르거나 자료에 없는 말</p>'),
        talk([('fly', 'arms', '15+16+14+15+9+8+13+15를 직접 더해 봐. 105야. 110은 어디서 왔지?'),
              ('robo', 'cry', '헉… 숙련도 얘기는 메모에 한 줄도 없는데 그럴듯해서 믿을 뻔했어.'),
              ('doc', 'verdict', '이게 환각입니다. 그럴듯한 숫자와 원인을 지어냅니다. 그래서 <b>계산식 요구 · [추정] 표시 · 자료 밖 금지</b>를 프롬프트에 넣는 겁니다.'),
              ('asst', 'firm', '168도를 “안정적”이라고 쓴 건 기준선을 안 줬기 때문이네요!')])))

    # 15 실습 1-2 자료
    a('실습 1-2 · 자료 — 설비 일상점검 메모<small>현장 손글씨를 그대로 옮긴 메모입니다. 문장이 짧고 표현이 제각각이죠</small>', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('점검 메모 (자료 3)', D12_CHECK, 'data'),
        talk([('sia', 'think', '“닳은 것 같음”, “소리 조금 남”… 이걸 점검일지 표로 바꾸는 게 생각보다 귀찮아요.'),
              ('fly', 'point', '마지막 줄 봤어? 포장기랑 크레인은 못 봤대. AI가 이걸 “정상”으로 채우는지 꼭 확인해.')])))

    # 16 실습 1-2 프롬프트
    a('실습 1-2 · 프롬프트 — 점검일지 표 + 정비 요청', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('점검일지 프롬프트', P12_CHECK),
        talk([('doc', 'board', '핵심 규칙은 하나입니다. <b>“안 본 것은 미점검”</b>. 빈 곳을 정상으로 채우는 AI 습관을 막습니다.'),
              ('moa', 'ok', '결과를 네 가지로만 쓰게 하니까 회사 양식에 옮기기도 쉬워요.')])))

    # 17 예시 출력
    a('실습 1-2 · 예시 출력 — 설비 점검일지', '<div class="cols w64">%s<div>%s</div></div>' % (
        outbox('12/11 설비 점검일지 (AI 초안)',
               '<table><tr><th>설비</th><th>결과</th><th>조치 · 후속</th></tr>'
               '<tr><td>절단기</td><td>조치 완료</td><td>절삭유 보충</td></tr>'
               '<tr><td>용접기 1호</td><td class="ok">정상</td><td>-</td></tr>'
               '<tr><td>용접기 2호</td><td>조치 완료</td><td>토치 노즐 스패터 청소</td></tr>'
               '<tr><td>용접기 3호</td><td class="ng">이상</td><td>송급 롤러 마모 [확인 필요]</td></tr>'
               '<tr><td>건조 오븐</td><td class="ng">이상</td><td>노즐 청소 완료 · 배기팬 소음 [확인 필요]</td></tr>'
               '<tr><td>컴프레서</td><td class="ok">정상</td><td>7.2bar (기준 6.5~8.0) · 드레인</td></tr>'
               '<tr><td>안전 설비</td><td class="ok">정상</td><td>소화기 · 비상정지 확인</td></tr>'
               '<tr><td>포장기 · 크레인</td><td><b>미점검</b></td><td>내일 점검</td></tr></table>'
               '<p style="margin:8px 0 0"><b>정비 요청</b> 긴급: 오븐 버너 노즐 예비품 · 이번 주: 용접기 3호 송급 롤러 · 관찰: 오븐 배기팬 소음</p>'),
        talk([('asst', 'spark', '포장기 · 크레인이 “미점검”으로 따로 나왔어요! 규칙 한 줄이 이렇게 중요하네요.'),
              ('fly', 'clip', '오븐 노즐이 생산일보에도, 점검일지에도 나왔지? 두 문서가 같은 사건을 가리키는지 맞춰 보는 것도 검수야.')])))

    # 18 검수 체크리스트
    a('사람이 하는 5분 검수 — 체크리스트', '<div class="cols"><ul class="chk">'
      '<li><b>합계 다시 더하기</b> — 실적 · NG 합계를 계산기로 한 번</li>'
      '<li><b>비율 다시 나누기</b> — 달성률 · 불량률의 분모가 맞는지</li>'
      '<li><b>단위 확인</b> — 본 · °C · bar · 분</li>'
      '<li><b>자료에 없는 말 찾기</b> — 원인 · 사람 · 숫자</li>'
      '<li><b>[추정] · [확인 필요] 남기기</b> — 지우지 말고 담당자에게</li>'
      '<li><b>빠진 항목</b> — 미점검 · 휴식 시간 · 정지 기록</li></ul><div>%s</div></div>' % talk([
          ('doc', 'judge', 'AI 초안이 아무리 매끄러워도 결재란에 서명하는 사람은 여러분입니다.'),
          ('moa', 'report', '체크리스트를 일보 양식 맨 아래에 붙여 두고, 확인한 줄에 표시하면 기록도 남아요.'),
          ('robo', 'blush', '나는 합계 다시 더하기부터 습관 들일게…')]))

    # 19 정리 + 퀴즈
    a('챕터 12 정리', '<div class="cols"><div><div class="card"><h3>한 줄 요약</h3><p>AI에게 <b>기준선과 양식</b>을 주면 생산일보 · 점검일지 초안은 몇 분이면 나온다. 대신 <b>숫자 대조와 [추정] 확인</b>은 사람이 한다.</p></div>'
      '<div class="card" style="margin-top:12px"><h3>내 현장에 가져가기</h3><p>우리 라인의 기준 세 가지(목표 · 불량률 · 핵심 설비 정상 범위)를 적어 프롬프트 [기준]에 넣어 보세요.</p></div></div><div>%s</div></div>' % quiz([
          ('Q1. AI가 오븐 168°C를 “안정적”이라고 쓴 가장 큰 이유는?', ['AI 성능이 낮아서', '정상 범위(기준선)를 주지 않아서', '자료가 너무 길어서'], 1, '기준선이 없으면 AI는 무엇이 이상인지 판단할 근거가 없습니다.'),
          ('Q2. 점검 메모에 없는 설비는 점검일지에 어떻게 적어야 할까?', ['정상', '미점검', '빈 곳으로 둔다'], 1, '안 본 것을 정상으로 적으면 점검일지 전체를 믿을 수 없게 됩니다.')]))


# ════════════════════════════════════════════
# 챕터 13 · 품질보고서 · 시정조치
# ════════════════════════════════════════════
D13_WEEK = '''[주간 검사 기록 — 12/7(월) ~ 12/12(토), H빔 최종 검사]
일자 | 검사(본) | NG(본)
12/7 | 200 | 6
12/8 | 196 | 7
12/9 | 198 | 19
12/10 | 195 | 12
12/11 | 199 | 9
12/12 | 192 | 6

[NG 유형별 건수 — 주간 합계]
도장 두께 부족 24 / 용접 비드 불량 15 / 치수 이탈 9 / 표면 스크래치 7 / 기타 4

[메모] 12/9 오후 건조 오븐 버너 노즐 막힘으로 온도 하강 기록 있음'''

P13_WEEK = '''너는 H빔 공장의 품질 담당자다. 아래 [검사 기록]으로 주간 품질보고서를 써라.

[판정 기준]
- 주간 불량률 목표: 3% 이하
- 하루 불량률이 6%를 넘으면 "이상일"로 표시

[양식]
1. 주간 요약 표: 검사 수, NG 수, 불량률(계산식 포함), 목표 대비
2. 일자별 불량률 표 + 이상일 표시
3. 파레토: NG 유형을 많은 순으로 정렬하고 누적 비율(%)을 붙여라
4. 상위 유형 1~2개의 대책 방향 (자료에 근거가 있는 것만)
5. 다음 주 확인 사항

[금지]
- 합계가 맞지 않으면 보고서를 쓰지 말고 "합계 불일치"라고 먼저 알려라
- 자료에 없는 원인은 [추정]을 붙여라

[검사 기록]
(여기에 검사 기록을 붙여 넣기)'''

D13_CLAIM = '''[고객 클레임 메일 — A건설 자재팀, 12/18 수신]
지난주 납품받은 H빔(로트 HB-1211-03) 30본 중 4본에서
도장이 벗겨지고 녹이 생겼습니다. 현장 야적 2주째입니다.
사진 첨부합니다. 원인과 대책을 7일 안에 회신 바랍니다.

[현장 조사 메모 — 품질팀]
- 로트 HB-1211-03 (30본) = 12/11 주간조 13~16시 생산분 (9 + 8 + 13본)
- 같은 시간대 건조 오븐 최저 168°C (정상 173.6~179.4°C)
- 보관 샘플 5개 도막 두께: 62 / 68 / 71 / 84 / 86 µm (기준 80µm 이상)
- 오븐 버너 2번 노즐 막힘, 14:40 청소 (점검일지 기록)
- 노즐 청소 주기: 주 1회 (정해진 절차서 없음, 숙련자 경험으로 실시)
- 검사 기준: 도막 두께 2시간마다 1회 측정. 오븐 온도 이탈 시 추가 측정 규정 없음'''

P13_8D = '''너는 품질 담당자다. 아래 [자료]로 고객에게 보낼 시정조치 보고서(8D) 초안을 써라.

[양식 — 8단계 표]
D1 팀 구성 | D2 문제 정의(무엇이·언제·몇 개) | D3 임시 조치 | D4 근본 원인
D5 영구 대책 | D6 효과 검증 방법 | D7 재발 방지(표준·절차서 개정) | D8 마무리

[규칙]
- D4는 "발생 원인"(왜 불량이 생겼나)과 "유출 원인"(왜 검사에서 못 걸렀나)을 나눠라
- D4는 "왜?"를 다섯 번 이어 가는 5 Why 형식으로 써라
- 자료로 확인된 사실은 [확인], 아직 확인 안 된 것은 [추정]을 붙여라
- "작업자 부주의"처럼 사람 탓으로 끝내지 마라. 설비·절차·기준에서 원인을 찾아라
- 숫자는 자료에 있는 것만 써라
- 고객에게 보내는 문서이므로 정중한 문체로

[자료]
(여기에 클레임 메일과 현장 조사 메모를 붙여 넣기)'''


def ch13(S, add, h, TC):
    face, talk, copybox, outbox = h['face'], h['talk'], h['copybox'], h['outbox']
    tc = TC['13']
    def a(title, body, **kw): add('13', title, body, **kw)

    chcover(add, '13', tc, '13', '문서 자동화 ② 품질보고서 · 시정조치',
            '<b>오늘 만들 것</b> — 일주일 검사 기록으로 <b>품질 주간보고 1장</b>, 고객 클레임과 현장 조사 메모로 <b>시정조치 보고서(8D 초안) 1장</b>. 확인된 사실과 추정을 나눠 쓰는 법을 익힙니다.',
            wtalk(talk, [('fly', 'magnify', '품질 문서는 고객이 읽어. 그럴듯한 추측 한 줄이 회사 신뢰를 깎을 수 있어.')]), '챕터 13 · 품질보고서·시정조치')

    # 21 대시보드
    a('검사대에서 쌓이는 불량, 파레토로 보기<small>검사대를 지나는 H빔이 OK와 NG로 갈리고, NG는 유형별로 쌓입니다 (주간 59본 기준)</small>', (
        '<div class="dash"><svg id="d13" viewBox="0 0 1120 330" aria-label="검사대에서 불량이 유형별 통으로 떨어지고 파레토 막대와 누적선이 자라는 대시보드"></svg>'
        '<div class="kpis"><div class="kpi"><b id="k13i">0</b><span>검사(본)</span></div><div class="kpi"><b id="k13n">0</b><span>NG(본)</span></div>'
        '<div class="kpi" id="k13rb"><b id="k13r">0.0%</b><span>불량률 (목표 3% 이하)</span></div><div class="kpi"><b id="k13c">-</b><span>상위 2유형 누적 비율</span></div></div></div>'), dash='d13')

    # 22 판정 기준서
    a('대화 ① 판정 기준 없이 품질보고서를 맡기면', '<div class="cols w64"><div>%s</div><div class="card"><h3>품질 문서에 꼭 있어야 할 기준</h3>'
      '<p>🎯 <b>목표</b> 주간 불량률 3%% 이하</p><p>🚨 <b>이상 판단</b> 하루 6%% 초과 = 이상일</p><p>📏 <b>제품 기준</b> 도막 두께 80µm 이상</p>'
      '<p style="margin-top:10px" class="mut">기준이 문서(판정 기준서)로 있으면 AI도, 신입도, 감사원도 같은 결론을 냅니다.</p></div></div>' % talk([
          ('robo', 'chart', '불량 59개! 많은 것 같으니 AI한테 “심각하다”고 쓰게 하자!'),
          ('asst', 'think', '59개가 많은 거예요, 적은 거예요? 1,180개 중에 59개면…'),
          ('doc', 'board', '59 ÷ 1,180 = 5.0%입니다. 목표 3%를 넘었으니 “목표 초과”가 맞는 표현입니다. “심각”은 기준이 없는 말이죠.'),
          ('fly', 'point', '하루씩 보면 12/9가 19개로 9.6%야. 그날만 따로 봐야 원인이 보여.')]))

    # 23 파레토 개념
    a('개념: 파레토 — 몇 개의 큰 원인부터<small>NG 유형을 많은 순으로 세우고 누적 비율을 그리면, 어디부터 손댈지 보입니다</small>', '<div class="cols w64"><div class="card">'
      '<svg viewBox="0 0 560 300" style="width:100%%" aria-label="파레토 그림: 도장 두께 24, 용접 비드 15, 치수 9, 스크래치 7, 기타 4와 누적 비율 선">%s</svg></div><div>%s</div></div>' % (pareto_svg(), talk([
          ('asst', 'spark', '도장 두께랑 용접 비드 두 개만 합쳐도 66%예요!'),
          ('doc', 'front', '그게 파레토입니다. 다섯 유형을 다 쫓지 말고 위의 두 개부터. 보고서의 대책도 이 순서로 씁니다.'),
          ('sia', 'explain', '누적 비율 = 위에서부터 차례로 더한 건수 ÷ 전체 59. 24 ÷ 59 = 40.7%, 39 ÷ 59 = 66.1%.')])))

    # 24 자료
    a('실습 2-1 · 자료 — 일주일 검사 기록', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('주간 검사 기록 (자료 4)', D13_WEEK, 'data'),
        talk([('moa', 'report', '검사대에서 매일 모은 기록이에요. 날짜별 표와 유형별 합계가 따로 있어요.'),
              ('fly', 'clip', '날짜별 NG를 더하면 59, 유형별을 더해도 59여야 해. 이게 안 맞으면 보고서를 쓰기 전에 멈춰야 돼.')])))

    # 25 프롬프트
    a('실습 2-1 · 프롬프트 — 품질 주간보고', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('품질 주간보고 프롬프트', P13_WEEK),
        talk([('doc', 'think', '이번 프롬프트의 새 기술은 <b>“합계가 안 맞으면 멈춰라”</b>입니다. AI에게 자료 검사를 먼저 시키는 거죠.'),
              ('sia', 'guide', '[검사 기록] 자리에 자료 4를 붙이고 보내 보세요.')])))

    # 26 예시 출력
    a('실습 2-1 · 예시 출력 — 품질 주간보고', '<div class="cols w64">%s<div>%s</div></div>' % (
        outbox('주간 품질보고 12/7~12/12 (AI 초안)',
               '<p><b>요약</b> 검사 1,180본 · NG 59본 · 불량률 <span class="ng">5.0%</span> (59 ÷ 1,180) → 목표 3% <b>초과</b></p>'
               '<table><tr><th>일자</th><th>12/7</th><th>12/8</th><th>12/9</th><th>12/10</th><th>12/11</th><th>12/12</th></tr>'
               '<tr><td>불량률</td><td>3.0%</td><td>3.6%</td><td class="ng">9.6% 이상일</td><td class="ng">6.2% 이상일</td><td>4.5%</td><td>3.1%</td></tr></table>'
               '<p style="margin:8px 0 2px"><b>파레토</b> 도장 두께 24 (40.7%) → 용접 비드 15 (66.1%) → 치수 9 (81.4%) → 스크래치 7 (93.2%) → 기타 4 (100%)</p>'
               '<p><b>대책 방향</b> ① 도장 두께: 12/9 오븐 노즐 막힘 기록과 시기가 겹침 → 건조 온도 관리 점검 <span class="mark">[추정]</span> ② 용접 비드: 원인 자료 없음 → 다음 주 유형별 세부 기록 필요</p>'),
        talk([('asst', 'report', '이상일이 이틀이네요. 12/9가 9.6%, 12/10이 6.2%. 직접 나눠 봤더니 맞아요.'),
              ('fly', 'arms', '용접 비드는 “원인 자료 없음”이라고 솔직하게 썼지? 모르는 걸 모른다고 쓰는 게 좋은 품질보고서야.')])))

    # 27 8D 개념
    steps = [('D1', '팀 구성', '누가 맡나'), ('D2', '문제 정의', '무엇이 · 언제 · 몇 개'), ('D3', '임시 조치', '고객 피해부터 막기'), ('D4', '근본 원인', '발생 · 유출 원인'),
             ('D5', '영구 대책', '원인을 없애는 조치'), ('D6', '효과 검증', '정말 줄었나'), ('D7', '재발 방지', '표준 · 절차서 개정'), ('D8', '마무리', '공유 · 감사')]
    a('개념: 시정조치 보고서의 8단계 (8D)<small>고객 클레임에 답하는 국제적으로 많이 쓰는 양식입니다</small>', (
        '<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">%s</div><div style="margin-top:16px">%s</div>') % (
        ''.join('<div class="card" style="%s"><h3><span class="num" style="background:%s;width:auto;padding:0 8px;border-radius:8px">%s</span>%s</h3><p class="mut">%s</p></div>' % (
            'border:2px solid #c9302c' if d in ('D4', 'D7') else '', tc, d, t, x) for d, t, x in steps),
        talk([('doc', 'front', 'AI가 가장 잘 틀리는 곳이 D4(근본 원인), 사람이 가장 잘 빼먹는 곳이 D7(절차서 개정)입니다. 빨간 테두리 두 곳을 기억하세요.'),
              ('moa', 'think', 'D7에서 절차서를 고치면… 그게 챕터 14의 SOP로 이어지는 거군요!')])))

    # 28 5 Why
    whys = [('왜 도장이 벗겨졌나?', '도막이 덜 굳었고 두께가 기준(80µm) 미달', '[확인] 샘플 3개 62 · 68 · 71µm'),
            ('왜 덜 굳었나?', '건조 온도가 168°C까지 낮았다', '[확인] 오븐 기록'),
            ('왜 온도가 낮았나?', '버너 2번 불꽃이 약했다', '[확인] 교대 메모'),
            ('왜 불꽃이 약했나?', '노즐이 도료 분진으로 막혔다', '[확인] 점검일지'),
            ('왜 막힐 때까지 몰랐나?', '청소 주기 주 1회, 절차서 없이 경험으로만', '[확인] 조사 메모 → 근본 원인')]
    a('대화 ② 5 Why — “사람 탓”에서 멈추지 않기', '<div class="cols w64"><div>%s</div><div>%s</div></div>' % (
        ''.join('<div class="card" style="padding:8px 14px;margin-bottom:8px;display:flex;gap:12px;align-items:center"><span class="num" style="background:%s">%d</span><div><b>%s</b><br>%s <span class="mut" style="font-size:15px">%s</span></div></div>' % (tc, i + 1, q, a_, e) for i, (q, a_, e) in enumerate(whys)),
        talk([('robo', 'coin', '원인? 작업자가 오븐을 잘 안 봐서지! “작업자 부주의, 교육 강화” 끝!'),
              ('fly', 'arms', '그러면 다음 달에 또 터져. 사람을 바꿔도 노즐은 또 막히거든.'),
              ('doc', 'verdict', '“왜”를 다섯 번 물어 절차와 기준까지 내려가야 근본 원인입니다. 프롬프트에 <b>사람 탓 금지</b>를 넣은 이유죠.')])))

    # 29 자료
    a('실습 2-2 · 자료 — 고객 클레임과 현장 조사 메모<small>로트 HB-1211-03은 챕터 12에서 본 바로 그 시간대(12/11 13~16시) 생산분입니다</small>',
      '<div class="cols w64">%s<div>%s</div></div>' % (copybox('클레임 메일 + 조사 메모 (자료 5)', D13_CLAIM, 'data'),
                                                       talk([('sia', 'shock', '챕터 12 생산일보에 적었던 오븐 온도 하강이 고객 클레임으로 돌아왔어요!'),
                                                             ('doc', 'think', '그래서 생산일보의 [추정] 한 줄을 지우지 말라고 한 겁니다. 문서는 서로 이어집니다.')])))

    # 30 프롬프트
    a('실습 2-2 · 프롬프트 — 시정조치 보고서(8D) 초안', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('8D 초안 프롬프트', P13_8D),
        talk([('doc', 'board', '규칙 세 개가 핵심입니다. ① 발생 원인과 유출 원인 나누기 ② [확인] · [추정] 붙이기 ③ 사람 탓 금지.'),
              ('asst', 'smile', '유출 원인은 “검사에서 왜 못 걸렀나”군요. 2시간마다 측정이라 사이에 낀 불량을 놓친 거고요.')])))

    # 31 예시 출력
    a('실습 2-2 · 예시 출력 — 8D 초안 (요약)', '<div class="cols w64">%s<div>%s</div></div>' % (
        outbox('시정조치 보고서 HB-1211-03 (AI 초안)',
               '<table><tr><th style="width:92px">단계</th><th>내용</th></tr>'
               '<tr><td>D2 문제</td><td>로트 HB-1211-03 30본 중 4본 도장 박리 · 녹 (야적 2주) [확인]</td></tr>'
               '<tr><td>D3 임시</td><td>고객 4본 교체 · 같은 시간대 생산 재고 전수 도막 측정</td></tr>'
               '<tr><td>D4 발생</td><td>노즐 막힘 → 불꽃 약화 → 168°C 건조 → 경화 · 두께 미달 → 근본: 청소 주기 주 1회, 절차서 없음 [확인]</td></tr>'
               '<tr><td>D4 유출</td><td>도막 측정 2시간마다 1회, 오븐 이탈 시 추가 측정 규정 없음 [확인]</td></tr>'
               '<tr><td>D5 영구</td><td>노즐 매일 작업 전 청소 · 오븐 이탈 시 해당 시간 로트 자동 보류 · 추가 측정</td></tr>'
               '<tr><td>D6 검증</td><td>4주간 도장 두께 NG 건수 비교 <span class="mark">[추정: 목표치는 품질팀 결정]</span></td></tr>'
               '<tr><td>D7 재발</td><td>노즐 청소 SOP 신규 제정 · 검사 기준서 개정</td></tr></table>'),
        talk([('fly', 'coffee', '좋아. 4본 중 몇 개가 오븐 시간대 생산인지는 아직 [확인] 안 됐지? 고객에게 보내기 전에 이건 사람이 채워야 해.'),
              ('robo', 'sigh', '“작업자 부주의”가 하나도 없네… 대신 할 일이 훨씬 구체적이야.')])))

    # 32 검수 절차
    a('품질 문서의 검수 절차 — 작성 · 검토 · 승인', '<div class="flow" style="margin-bottom:18px">'
      '<div class="st"><div class="ic">🤖</div><b>작성 (AI 초안)</b><span>양식 채우기 · 계산 · 문장</span></div>'
      '<div class="st"><div class="ic">🔍</div><b>검토 (품질 담당)</b><span>숫자 대조 · [추정] 확인 또는 삭제 근거 기록</span></div>'
      '<div class="st"><div class="ic">✍️</div><b>승인 (팀장)</b><span>대책 실행 가능성 · 고객 발송 결정</span></div>'
      '<div class="st"><div class="ic">📁</div><b>보관</b><span>초안 · 수정본 함께 보관</span></div></div>'
      '<div class="cols"><ul class="chk"><li>[추정]은 확인 후에만 지운다 (근거 메모 남기기)</li><li>고객 문서에 내부 사람 이름 · 단가 넣지 않기</li><li>회사 기밀 자료는 회사가 허용한 AI 도구에만 넣기</li></ul><div>%s</div></div>' % talk([
          ('doc', 'judge', 'AI는 작성자이지 승인자가 아닙니다. 서명란은 언제나 사람 몫입니다.')]))

    # 33 정리
    a('챕터 13 정리', '<div class="cols"><div><div class="card"><h3>한 줄 요약</h3><p><b>판정 기준 · 파레토 · 8D 양식</b>을 주면 품질 문서 초안은 AI가 쓴다. <b>[확인] · [추정] 구분과 근본 원인의 깊이</b>는 사람이 지킨다.</p></div>'
      '<div class="card" style="margin-top:12px"><h3>내 현장에 가져가기</h3><p>최근 클레임 한 건을 골라, 자료를 넣고 D4를 5 Why로 다시 써 보세요. 사람 탓으로 끝났던 원인이 바뀌는지 보세요.</p></div></div><div>%s</div></div>' % quiz([
          ('Q1. 주간 검사 1,180본 중 NG 59본이면 불량률은?', ['약 3.0%', '5.0%', '약 9.6%'], 1, '59 ÷ 1,180 = 0.05 → 5.0%. 9.6%는 12/9 하루의 불량률입니다.'),
          ('Q2. 8D의 근본 원인으로 가장 알맞은 것은?', ['작업자 부주의', '오븐 온도가 낮았다', '노즐 청소 주기와 절차서가 없었다'], 2, '절차 · 기준 수준까지 내려가야 다시 생기지 않게 막을 수 있습니다.')]))


def pareto_svg():
    data = [('도장 두께', 24), ('용접 비드', 15), ('치수', 9), ('스크래치', 7), ('기타', 4)]
    tot = 59; x0, y0, w, hh = 50, 250, 90, 220; out = []; cum = 0; pts = []
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#5b6874"/>' % (x0, y0, x0 + 5 * w + 20, y0))
    for i, (n, v) in enumerate(data):
        bh = v / 24 * 150; x = x0 + 10 + i * w
        out.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s" rx="4"/>' % (x, y0 - bh, w - 24, bh, '#9b3fb5' if i < 2 else '#c9b3d6'))
        out.append('<text x="%d" y="%.1f" text-anchor="middle" font-size="14" font-weight="700">%d</text>' % (x + (w - 24) / 2, y0 - bh - 6, v))
        out.append('<text x="%d" y="%d" text-anchor="middle" font-size="13" fill="#5b6874">%s</text>' % (x + (w - 24) / 2, y0 + 18, n))
        cum += v; py = y0 - cum / tot * hh; pts.append((x + (w - 24) / 2, py))
        out.append('<text x="%d" y="%.1f" text-anchor="middle" font-size="12" fill="#c9302c">%.1f%%</text>' % (x + (w - 24) / 2 + 22, py - 6, cum / tot * 100))
    out.append('<polyline points="%s" fill="none" stroke="#c9302c" stroke-width="2.5"/>' % ' '.join('%.1f,%.1f' % p for p in pts))
    out += ['<circle cx="%.1f" cy="%.1f" r="4" fill="#c9302c"/>' % p for p in pts]
    out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#c9302c" stroke-dasharray="4 4" opacity=".5"/>' % (x0, y0 - .8 * hh, x0 + 5 * w + 20, y0 - .8 * hh))
    out.append('<text x="%d" y="%.1f" font-size="12" fill="#c9302c">80%%</text>' % (x0 - 40, y0 - .8 * hh + 4))
    return ''.join(out)


# ════════════════════════════════════════════
# 챕터 14 · 작업지시서 · SOP
# ════════════════════════════════════════════
D14_PLAN = '''[12/19(금) 생산계획 — 2교대, 라인 능력 시간당 15본]
제품 | 수량 | 고객 | 납기 | 비고
H-300x300 12m | 80본 | A건설 | 12/20 | 도장 2회
H-200x200 10m | 120본 | B철강 | 12/23 | 일반 도장
재작업 HB-1211-03 나머지 | 26본 | A건설 | 12/20 | 회수 후 예방 재도장, 도막 전수 측정

[설비 · 인원]
- 용접기 3호: 09:00~09:40 송급 롤러 교체 (용접기 3대 중 1대 정지)
- 건조 오븐: 교대 시작 전 버너 노즐 청소 20분 (8D 대책, 신규)
- 교대: 주간 08~17시, 야간 20~05시 (각 8시간 가동)'''

P14_WO = '''너는 H빔 공장의 생산 반장이다. 아래 [계획]으로 12/19 작업지시서를 만들어라.

[양식 — 작업 하나당 한 줄]
작업 번호 | 제품 · 수량 | 교대 · 시간 | 공정 순서 | 품질 확인 포인트 | 주의 사항

[규칙]
- 납기가 빠른 작업을 먼저 배치하라
- 재작업은 오븐 노즐 청소가 끝난 뒤에 배치하라
- 생산 능력을 계산식으로 보여라 (정지 시간 반영). 계획이 능력을 넘거나 여유가 거의 없으면 맨 위에 경고하라
- 자료에 없는 사람 이름은 쓰지 마라. 담당은 "용접 담당"처럼 역할로 써라
- 작업자가 서서 읽을 수 있게 한 줄은 짧게

[계획]
(여기에 생산계획을 붙여 넣기)'''

D14_VOICE = '''[숙련자 구술 녹취 받아쓰기 — 건조 오븐 버너 노즐 청소, 경력 18년 보전 반장]
"노즐 청소는요, 일단 버너 끄고 한 30분은 식혀야 돼요. 안 그러면 데어요.
가스 메인 밸브 잠근 거 꼭 두 번 확인하고. 이거 빼먹으면 큰일 나요.
덮개 열고 노즐 빼서 와이어 브러시로 문지르고, 구멍은 0.8mm 핀으로 뚫어요.
더 굵은 거 쓰면 구멍이 커져서 불꽃 모양이 바뀌어요.
다시 끼우고 이음부는 비눗물 발라서 거품 나는지 봐요. 거품 나면 다시 조이고.
점화해서 불꽃이 파랗고 길이 한 5센티면 된 거고, 노란 불꽃이면 다시 해요.
그다음에 온도가 176도 근처까지 올라오는지 10분 지켜보고 일지에 적고요.
아, 장갑은 꼭 내열 장갑, 보안경도 끼고요."'''

P14_SOP = '''너는 제조 현장 표준 문서 담당자다. 아래 [구술]을 표준작업절차서(SOP)로 바꿔라.

[양식]
1. 목적 2. 적용 범위 3. 보호구 · 준비물 4. 작업 순서(번호, 한 줄에 한 동작)
5. 품질 확인 기준(숫자로) 6. 이상 시 조치 7. 기록

[규칙]
- 구술에 있는 안전 내용은 하나도 빼지 말고, 해당 순서 앞에 ⚠ 표시를 붙여라
- 구술의 "한 30분", "한 5센티" 같은 말은 숫자로 쓰되 [현장 확인]을 붙여라
- 구술에 없는 단계를 지어내지 마라. 필요해 보이는 단계는 맨 아래 "추가 검토 제안"에만 적어라
- 오븐 정상 온도 범위는 173.6~179.4°C 이다
- 문장은 "~한다"로 짧게

[구술]
(여기에 녹취 받아쓰기를 붙여 넣기)'''

P14_EASY = '''위에서 만든 SOP를 현장 벽에 붙일 한 장 요약으로 바꿔라.
- 쉬운 한국어로, 한 줄에 한 동작, 10줄 이내
- 안전 문장(⚠)은 줄이지 말고 그대로 두어라
- 같은 내용을 베트남어로도 아래에 써라
- 숫자(30분, 0.8mm, 5cm, 173.6~179.4°C)는 두 언어 모두 그대로 써라'''


def ch14(S, add, h, TC):
    face, talk, copybox, outbox = h['face'], h['talk'], h['copybox'], h['outbox']
    tc = TC['14']
    def a(title, body, **kw): add('14', title, body, **kw)

    chcover(add, '14', tc, '14', '작업지시서 · SOP 자동 생성',
            '<b>오늘 만들 것</b> — 내일 생산계획으로 <b>작업지시서 1장</b>, 숙련자의 말을 받아쓴 녹취로 <b>SOP 1부</b>, 그리고 현장 벽에 붙일 <b>쉬운 한국어 · 외국어 한 장 요약</b>.',
            wtalk(talk, [('moa', 'cheer', '챕터 13의 8D에서 “노즐 청소 SOP를 만든다”고 했죠? 오늘 그걸 진짜로 만들어요!')]), '챕터 14 · 작업지시서·SOP')

    # 35 대시보드
    a('작업지시가 라인으로 내려가는 하루<small>지시서 3건이 교대 · 공정을 따라 진행됩니다. 정지 시간(용접기 정비 · 오븐 청소)이 끼면 어떻게 밀리는지 보세요</small>', (
        '<div class="dash"><svg id="d14" viewBox="0 0 1120 320" aria-label="작업지시서 세 건이 시간축 위에서 진행 막대로 채워지는 움직이는 간트 대시보드"></svg>'
        '<div class="kpis"><div class="kpi"><b id="k14t">08:00</b><span>현재 시각</span></div><div class="kpi"><b id="k14d">0 / 226</b><span>완료(본) / 계획</span></div>'
        '<div class="kpi" id="k14sb"><b id="k14s">가동</b><span>라인 상태</span></div><div class="kpi warn"><b>≈ 0.7본</b><span>능력 여유 (226.7 − 226)</span></div></div></div>'), dash='d14')

    # 36 지시서 vs SOP
    a('대화 ① 작업지시서와 SOP는 무엇이 다를까', '<div class="cols w64"><div>%s</div><div><div class="card" style="border-left:6px solid %s"><h3>작업지시서 = 오늘 무엇을</h3><p>날짜 · 제품 · 수량 · 순서 · 담당 · 시간<br><span class="mut">매일 바뀐다 → 계획표에서 자동 생성하기 좋다</span></p></div>'
      '<div class="card" style="border-left:6px solid #13733a;margin-top:12px"><h3>SOP = 언제나 어떻게</h3><p>목적 · 순서 · 안전 · 품질 기준 · 이상 시 조치<br><span class="mut">잘 안 바뀐다 → 숙련자의 머릿속을 문서로 옮기기</span></p></div></div></div>' % (talk([
          ('asst', 'think', '둘 다 “작업 순서”가 들어 있는데, 뭐가 달라요?'),
          ('doc', 'board', '작업지시서는 <b>오늘 무엇을 몇 개</b>, SOP는 <b>언제 하든 어떻게</b>입니다. 지시서의 각 줄이 “SOP-07에 따라”처럼 SOP를 가리키면 둘이 연결됩니다.'),
          ('fly', 'clip', '노즐 청소는 지금 반장님 머릿속에만 있어. 그분이 휴가 가면 아무도 못 해. 그게 8D에서 찾은 근본 원인이었지.')]), tc))

    # 37 SOP 뼈대
    parts = [('목적', '왜 하는가'), ('적용 범위', '어느 설비 · 언제'), ('보호구 · 준비물', '장갑 · 보안경 · 공구'), ('작업 순서', '한 줄에 한 동작'),
             ('품질 확인', '숫자 기준'), ('이상 시 조치', '이러면 멈추고 연락'), ('기록', '어디에 무엇을')]
    a('개념: SOP의 뼈대 7가지', '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:10px">%s</div><div style="margin-top:20px" class="cols"><div>%s</div>'
      '<div class="card"><h3>좋은 작업 순서 한 줄의 조건</h3><p>① 동사로 끝난다 (“잠근다”)<br>② 숫자가 있다 (“30분”)<br>③ 한 줄에 동작 하나<br>④ 위험한 동작 앞에 ⚠</p></div></div>' % (
        ''.join('<div class="card" style="text-align:center;padding:12px 8px"><span class="num" style="background:%s;margin:0">%d</span><h3 style="font-size:18px;margin-top:8px">%s</h3><p class="mut" style="font-size:14px">%s</p></div>' % (tc, i + 1, t, d) for i, (t, d) in enumerate(parts)),
        talk([('sia', 'explain', '숙련자 말에는 4번(순서)이 대부분이고, 1 · 2 · 7번은 거의 없어요. AI가 양식에 맞춰 빈 곳을 알려 주면 좋겠어요.'),
              ('doc', 'front', '정확합니다. 단, 빈 곳을 <b>지어내 채우지</b> 말고 “추가 검토 제안”으로 따로 적게 합니다.')])))

    # 38 템플릿
    a('대화 ② 양식은 고정하고, 내용만 바꿔 채운다<small>개념: 템플릿 + 변수</small>', '<div class="cols w64"><div>%s</div><div class="card"><h3>템플릿 한 번 → 매일 재사용</h3>'
      '<pre style="font-family:var(--mono);font-size:14px;background:#fff;border:1px solid var(--rule);border-radius:8px;padding:10px;white-space:pre-wrap;margin:6px 0">작업 번호 | 제품 · 수량 | 교대 · 시간\n공정 순서 | 품질 확인 | 주의 사항\n\n[계획] ← 매일 이 자리만 바꾼다</pre>'
      '<p class="mut">양식이 같아야 작업자가 어디를 봐야 할지 헷갈리지 않고, 어제와 오늘 지시서를 비교하기도 쉽습니다.</p></div></div>' % talk([
          ('robo', 'wow', 'AI가 매번 예쁜 새 양식을 만들어 주면 더 좋은 거 아냐?'),
          ('fly', 'arms', '매일 표 모양이 바뀌면 현장은 혼란이야. 양식은 우리가 정하고, AI는 정해진 자리만 채워.'),
          ('asst', 'smile', '그래서 프롬프트에 [양식]을 글자 그대로 써 주는 거군요.')]))

    # 39 자료
    a('실습 3-1 · 자료 — 내일 생산계획과 설비 상태', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('12/19 생산계획 (자료 6)', D14_PLAN, 'data'),
        talk([('moa', 'think', '재작업 26본은 챕터 13 클레임 로트에서 교체한 4본을 뺀 나머지예요. 예방 차원에서 회수해 다시 칠해요. 오븐 청소가 끝난 뒤에 해야 하고요.'),
              ('fly', 'magnify', '80 + 120 + 26 = 226본. 하루 능력 240본에서 정지 시간을 빼면 얼마 남지? AI가 이걸 경고하는지 봐.')])))

    # 40 프롬프트
    a('실습 3-1 · 프롬프트 — 작업지시서', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('작업지시서 프롬프트', P14_WO),
        talk([('doc', 'think', '새 규칙은 <b>“능력을 계산식으로 보여라”</b>입니다. 계획이 무리인지 AI가 먼저 손을 들게 합니다.'),
              ('sia', 'guide', '[계획] 자리에 자료 6을 붙이고 보내요.')])))

    # 41 예시 출력
    a('실습 3-1 · 예시 출력 — 12/19 작업지시서', '<div class="cols w64">%s<div>%s</div></div>' % (
        outbox('12/19 작업지시서 (AI 초안)',
               '<p class="ng" style="margin:0 0 6px">⚠ 여유 거의 없음: 능력 약 226.7본 vs 계획 226본</p>'
               '<p class="mut" style="font-size:14px;margin:0 0 8px">240 − 오븐 청소 2회(20분 × 15본/시 = 5본 × 2) − 용접기 1대 40분(5본/시 × 40/60 ≈ 3.3본) ≈ 226.7</p>'
               '<table><tr><th>번호</th><th>제품 · 수량</th><th>교대 · 시간</th><th>품질 확인</th></tr>'
               '<tr><td>WO-1</td><td>H-300 · 80본 (도장 2회)</td><td>주간 08:20~</td><td>도막 80µm 이상</td></tr>'
               '<tr><td>WO-2</td><td>재작업 · 26본</td><td>주간 WO-1 후</td><td>도막 전수 측정</td></tr>'
               '<tr><td>WO-3</td><td>H-200 · 120본</td><td>주간 잔여 + 야간</td><td>2시간마다 측정</td></tr></table>'
               '<p style="margin:8px 0 0"><b>주의</b> 08:00~08:20 노즐 청소(SOP 따름) · 09:00~09:40 용접기 3호 정지 → 용접 2대 운전</p>'),
        talk([('asst', 'report', '226.7본 계산식이 같이 있어서 제가 확인할 수 있었어요. 하루 종일 한 번도 막히면 안 되는 계획이네요.'),
              ('doc', 'judge', '이 경고를 보고 반장이 “WO-3 일부를 다음 날로” 같은 결정을 합니다. 결정은 사람, 계산과 경고는 AI.')])))

    # 42 구술 자료
    a('실습 3-2 · 자료 — 숙련자의 말을 받아쓴 녹취<small>휴대폰 녹음 → 받아쓰기(음성 인식)로 얻은 글입니다</small>', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('숙련자 구술 (자료 7)', D14_VOICE, 'data'),
        talk([('sia', 'smile', '말투 그대로라 읽기는 편한데, 순서랑 안전 내용이 섞여 있어요.'),
              ('fly', 'point', '“두 번 확인”, “내열 장갑”, “보안경” — 안전 문장이 네 군데 있어. AI가 하나라도 빼면 그 SOP는 못 써.')])))

    # 43 프롬프트
    a('실습 3-2 · 프롬프트 — 구술을 SOP로', '<div class="cols w64">%s<div>%s</div></div>' % (
        copybox('SOP 프롬프트', P14_SOP),
        talk([('doc', 'board', '“한 30분”은 사람 말로는 충분하지만 문서로는 모호합니다. 숫자로 쓰되 <b>[현장 확인]</b>을 붙여 숙련자에게 다시 묻게 합니다.')])))

    # 44 예시 출력
    a('실습 3-2 · 예시 출력 — 노즐 청소 SOP (작업 순서 부분)', '<div class="cols w64">%s<div>%s</div></div>' % (
        outbox('SOP-07 건조 오븐 버너 노즐 청소 (AI 초안)',
               '<p style="margin:0 0 6px"><b>보호구</b> ⚠ 내열 장갑 · 보안경 <b>준비물</b> 와이어 브러시 · 0.8mm 핀 · 비눗물</p>'
               '<p style="margin:2px 0">1. 버너를 끈다.</p><p style="margin:2px 0">2. ⚠ 30분 이상 식힌다. [현장 확인]</p>'
               '<p style="margin:2px 0">3. ⚠ 가스 메인 밸브를 잠그고 두 번 확인한다.</p><p style="margin:2px 0">4. 덮개를 열고 노즐을 뺀다.</p>'
               '<p style="margin:2px 0">5. 와이어 브러시로 닦고 0.8mm 핀으로 구멍을 뚫는다. (더 굵은 핀 금지)</p>'
               '<p style="margin:2px 0">6. ⚠ 노즐을 끼우고 이음부에 비눗물을 발라 거품이 없는지 본다.</p>'
               '<p style="margin:2px 0">7. 점화한다. 불꽃이 파랗고 길이 약 5cm [현장 확인]</p>'
               '<p style="margin:2px 0">8. 10분간 온도가 173.6~179.4°C에 드는지 보고 점검일지에 적는다.</p>'
               '<p class="mut" style="margin:6px 0 0;font-size:14px">이상 시: 노란 불꽃 → 5번부터 다시 · 거품 → 다시 조인 뒤 6번 / 추가 검토 제안: 청소 후 가스 밸브 여는 단계</p>'),
        talk([('asst', 'spark', '안전 ⚠ 네 개가 다 살아 있어요. 그리고 “가스 밸브 다시 여는 단계”가 구술에 없다는 걸 AI가 제안으로 알려 줬어요!'),
              ('fly', 'clip', '그게 바로 [현장 확인]이 필요한 곳이야. 반장님께 들고 가서 물어봐.')])))

    # 45 쉬운 한국어 · 외국어
    a('실습 3-3 · 현장 게시용 한 장 — 쉬운 한국어와 외국어<small>앞의 SOP 대화에 이어서 아래 프롬프트를 보내세요</small>', '<div class="cols">%s%s</div>' % (
        copybox('한 장 요약 프롬프트 (이어서 보내기)', P14_EASY),
        outbox('벽에 붙이는 한 장 (AI 초안 일부)',
               '<p style="margin:2px 0">⚠ 버너를 끄고 30분 기다려요.</p><p style="margin:2px 0">⚠ 가스 밸브를 잠가요. 두 번 확인해요.</p><p style="margin:2px 0">⚠ 내열 장갑, 보안경을 껴요.</p>'
               '<p style="margin:2px 0">노즐 구멍은 0.8mm 핀으로만 뚫어요.</p><p style="margin:2px 0">불꽃: 파란색, 약 5cm = OK</p>'
               '<hr style="border:0;border-top:1px dashed var(--rule)"><p style="margin:2px 0">⚠ Tắt đầu đốt và chờ 30 phút.</p><p style="margin:2px 0">⚠ Khóa van gas. Kiểm tra hai lần.</p>'
               '<p class="mut" style="font-size:14px;margin:6px 0 0">외국어 문장은 그 언어를 쓰는 동료에게 한 번 읽어 달라고 하고 게시합니다.</p>')))

    # 46 안전 문장
    a('대화 ③ 안전 문장은 사람이 지킨다', '<div class="cols">%s<div>%s</div></div>' % (
        outbox('규칙 없이 “짧게 요약해 줘”만 했을 때',
               '<p>1. 버너를 끄고 노즐을 뺀다.</p><p>2. 브러시로 청소하고 핀으로 뚫는다.</p><p>3. 다시 끼우고 점화한다.</p><p>4. 불꽃과 온도를 확인한다.</p>'
               '<p class="ng" style="margin-top:10px">빠진 것: 30분 냉각 · 가스 밸브 잠금 · 내열 장갑 · 보안경 · 비눗물 누설 확인</p>'),
        talk([('robo', 'happy', '네 줄! 엄청 깔끔하다. 벽에 붙이기 딱 좋은데?'),
              ('fly', 'cry', '깔끔한 대신 화상이랑 가스 누설 경고가 다 사라졌어. 이걸 붙이면 사고 나.'),
              ('doc', 'verdict', 'AI는 “짧게”를 들으면 안전 문장부터 줄입니다. 그래서 <b>⚠는 줄이지 말라</b>는 규칙을 넣고, 게시 전 숙련자 · 안전 담당이 서명합니다.'),
              ('moa', 'ok', 'SOP 아래에 “검토: 보전 반장 · 안전 담당” 서명란을 꼭 넣을게요.')])))

    # 47 정리
    a('챕터 14 정리', '<div class="cols"><div><div class="card"><h3>한 줄 요약</h3><p>작업지시서는 <b>계획표 + 고정 양식 + 능력 계산</b>으로, SOP는 <b>숙련자 구술 + 7가지 뼈대 + 안전 문장 보존</b>으로 만든다. 안전과 결정은 사람이 서명한다.</p></div>'
      '<div class="card" style="margin-top:12px"><h3>내 현장에 가져가기</h3><p>우리 현장에서 “그분만 아는 작업” 하나를 골라 3분 녹음 → 받아쓰기 → SOP 프롬프트로 초안을 만들어 보세요.</p></div></div><div>%s</div></div>' % quiz([
          ('Q1. 구술의 “한 30분”을 SOP에 옮기는 가장 좋은 방법은?', ['그대로 “한 30분” 쓰기', '“30분 이상 [현장 확인]”으로 쓰기', '모호하니 빼기'], 1, '숫자로 바꾸되 숙련자에게 다시 확인하도록 표시를 남깁니다.'),
          ('Q2. AI가 요약하면서 가장 잘 빼먹는 것은?', ['작업 순서 번호', '안전 경고 문장', '제목'], 1, '“짧게”라는 요청을 받으면 경고 문장부터 줄어듭니다. 규칙으로 막고 사람이 확인합니다.')]))


def closing(S, add, h, TC):
    talk = h['talk']
    add('all', '세 문서는 하나의 순환으로 이어진다<small>오늘 만든 여섯 문서가 서로를 고칩니다</small>', (
        '<div class="cols w64"><div class="card" style="padding:10px"><svg id="cyc" viewBox="0 0 620 400" aria-label="생산일보, 품질보고서, 시정조치, SOP, 작업지시서가 원을 이루며 빛이 돌아가는 순환 그림"></svg></div>'
        '<div>%s<div class="card" style="margin-top:14px;border:2px solid #1e55c8"><h3>📝 나의 현장 과제</h3>'
        '<p>① 우리 현장 문서 하나를 골라 5요소(역 · 자 · 기 · 양 · 금) 프롬프트로 만든다<br>② AI 초안과 내가 쓴 문서를 나란히 놓고 숫자 · 안전 문장을 대조한다<br>③ 걸린 시간과 고친 곳 수를 적어 온다</p></div></div></div>') % talk([
            ('doc', 'front', '생산일보의 [추정] 한 줄이 클레임의 근본 원인이 되었고, 8D가 SOP를 낳았고, SOP가 내일 작업지시서에 들어갔습니다.'),
            ('robo', 'smile', 'AI는 글을 빨리 쓰고, 우리는 숫자랑 안전을 지킨다. 이제 알겠어!')]),
        dash='cyc', id='closing', jump='마무리')


DASH_JS = r'''
(function(){
var NS='http://www.w3.org/2000/svg';
function el(t,a,p){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}
function txt(p,x,y,s,a){var t=el('text',Object.assign({x:x,y:y,fill:'#dfe8f1','font-size':13},a||{}),p);t.textContent=s;return t;}
function hm(m){var h=Math.floor(m/60),mm=Math.round(m%60);return (h<10?'0':'')+h+':'+(mm<10?'0':'')+mm;}
/* 챕터 12: 시간대별 생산 막대 + 오븐 온도 */
DASH.d12=function(s){
 var sv=s.querySelector('#d12');sv.innerHTML='';
 var P=[15,16,14,15,null,9,8,13,15],Q=[0,0,1,0,0,3,2,1,0];
 var bx=50,bw=500,by=250,bh=200;
 txt(sv,bx,22,'시간대별 생산(본) · 점선 = 목표 15',{'font-size':14,'font-weight':700});
 el('line',{x1:bx,y1:by,x2:bx+bw,y2:by,stroke:'#4b6378'},sv);
 var ty=by-15/18*bh;el('line',{x1:bx,y1:ty,x2:bx+bw,y2:ty,stroke:'#ffb347','stroke-dasharray':'5 4'},sv);
 var bars=P.map(function(v,i){var x=bx+8+i*55;txt(sv,x+20,by+18,(8+i)+'시',{'text-anchor':'middle','font-size':12,fill:'#9fb3c6'});
  return {r:el('rect',{x:x,y:by,width:40,height:0,rx:3,fill:'#5b86c9'},sv),v:v,l:txt(sv,x+20,by-4,'',{'text-anchor':'middle','font-size':13,'font-weight':700})};});
 var ox=620,ow=470,oy=250,oh=200,lo=160,hi=185;function Y(v){return oy-(v-lo)/(hi-lo)*oh;}
 txt(sv,ox,22,'건조 오븐 온도(°C) · 초록 띠 = 정상 173.6~179.4',{'font-size':14,'font-weight':700});
 el('rect',{x:ox,y:Y(179.4),width:ow,height:Y(173.6)-Y(179.4),fill:'#13733a',opacity:.28},sv);
 el('line',{x1:ox,y1:oy,x2:ox+ow,y2:oy,stroke:'#4b6378'},sv);
 [8,10,12,14,16].forEach(function(hh){txt(sv,ox+(hh-8)/9*ow,oy+18,hh+'시',{'text-anchor':'middle','font-size':12,fill:'#9fb3c6'});});
 [165,170,175,180].forEach(function(v){txt(sv,ox-6,Y(v)+4,v,{'text-anchor':'end','font-size':11,fill:'#9fb3c6'});});
 var path=el('polyline',{points:'',fill:'none',stroke:'#7fc8ff','stroke-width':2.5},sv),dot=el('circle',{r:5,fill:'#7fc8ff'},sv);
 var note=txt(sv,ox+260,Y(166)+4,'',{'font-size':13,fill:'#ff6b6b','font-weight':700});
 function temp(m){var t=176.5+Math.sin(m/37)*0.6;if(m>=320&&m<=400){var k=m<360?(m-320)/40:1-(m-360)/60*0.3;t=176.5-8.5*Math.min(1,k);}if(m>400&&m<=420)t=168+(m-400)/20*8.5;return t;}
 var T=0,dur=20,raf,last=performance.now(),pts=[];
 var kt=s.querySelector('#k12t'),kn=s.querySelector('#k12n'),ko=s.querySelector('#k12o'),kq=s.querySelector('#k12q'),kob=s.querySelector('#k12ob'),kqb=s.querySelector('#k12qb');
 function tick(now){T+=(now-last)/1000;last=now;if(T>dur+3){T=0;pts=[];}
  var m=Math.min(540,T/dur*540),hr=m/60,sum=0,ng=0;
  bars.forEach(function(b,i){var f=Math.max(0,Math.min(1,hr-i));if(b.v===null){b.r.setAttribute('height',0);b.l.textContent=f>0?'점심':'';b.l.setAttribute('y',by-6);return;}
   var v=b.v*f,h=v/18*bh;b.r.setAttribute('y',by-h);b.r.setAttribute('height',h);b.r.setAttribute('fill',i===5||i===6?'#ff6b6b':'#5b86c9');b.l.textContent=f>=1?b.v:'';b.l.setAttribute('y',by-h-5);sum+=Math.floor(v);ng+=Math.floor(Q[i]*f);});
  var t=temp(m);if(!pts.length||m-pts[pts.length-1][0]>=4)pts.push([m,t]);
  path.setAttribute('points',pts.map(function(p){return (ox+p[0]/540*ow).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' '));
  dot.setAttribute('cx',ox+m/540*ow);dot.setAttribute('cy',Y(t));var bad=t<173.6||t>179.4;dot.setAttribute('fill',bad?'#ff6b6b':'#7fc8ff');
  note.textContent=m>330?'13:20 버너 2번 불꽃 약화 → 최저 168°C':'';
  kt.textContent=hm(480+m);kn.textContent=sum+' / 120';ko.textContent=t.toFixed(1);kob.className='kpi'+(bad?' alarm':'');kq.textContent=ng;kqb.className='kpi'+(ng>2?' warn':'');
  raf=requestAnimationFrame(tick);}
 raf=requestAnimationFrame(tick);return {stop:function(){cancelAnimationFrame(raf);}};
};
/* 챕터 13: 검사대 → 유형별 통 → 파레토 */
DASH.d13=function(s){
 var sv=s.querySelector('#d13');sv.innerHTML='';
 var TY=[['도장 두께',24,'#c77dff'],['용접 비드',15,'#ff9f43'],['치수',9,'#54a0ff'],['스크래치',7,'#1dd1a1'],['기타',4,'#c8d6e5']];
 var DAY=[[200,6],[196,7],[198,19],[195,12],[199,9],[192,6]],NAMES=['12/7','12/8','12/9','12/10','12/11','12/12'];
 el('rect',{x:20,y:92,width:520,height:10,rx:5,fill:'#27425a'},sv);
 var gate=el('g',{},sv);el('rect',{x:250,y:30,width:70,height:62,rx:8,fill:'#172838',stroke:'#13733a','stroke-width':3},gate);txt(gate,285,66,'검사',{'text-anchor':'middle','font-size':16,'font-weight':700});
 var lamp=el('circle',{cx:310,cy:42,r:6,fill:'#3ecf6e'},gate);
 var day=txt(sv,24,24,'',{'font-size':14,'font-weight':700});
 TY.forEach(function(t,i){var x=40+i*100;el('rect',{x:x,y:220,width:80,height:70,rx:6,fill:'none',stroke:t[2],'stroke-width':2},sv);txt(sv,x+40,306,t[0],{'text-anchor':'middle','font-size':12,fill:'#9fb3c6'});t.c=txt(sv,x+40,262,'0',{'text-anchor':'middle','font-size':20,'font-weight':700,fill:t[2]});t.n=0;t.x=x;});
 var px=600,pw=490,py=290,ph=230;txt(sv,px,24,'파레토 (많은 순) · 빨간 선 = 누적 비율',{'font-size':14,'font-weight':700});
 el('line',{x1:px,y1:py,x2:px+pw,y2:py,stroke:'#4b6378'},sv);el('line',{x1:px,y1:py-.8*ph,x2:px+pw,y2:py-.8*ph,stroke:'#ff6b6b','stroke-dasharray':'4 4',opacity:.5},sv);txt(sv,px+pw-4,py-.8*ph-4,'80%',{'text-anchor':'end','font-size':11,fill:'#ff6b6b'});
 var pb=TY.map(function(t,i){var x=px+14+i*96;txt(sv,x+34,py+16,t[0],{'text-anchor':'middle','font-size':12,fill:'#9fb3c6'});return el('rect',{x:x,y:py,width:68,height:0,rx:3,fill:t[2]},sv);});
 var cl=el('polyline',{points:'',fill:'none',stroke:'#ff6b6b','stroke-width':2.5},sv);
 var seq=[];TY.forEach(function(t,i){for(var k=0;k<t[1];k++)seq.push(i);});for(var i=seq.length-1;i>0;i--){var j=(i*7919)%(i+1);var tmp=seq[i];seq[i]=seq[j];seq[j]=tmp;}
 var items=[],raf,last=performance.now(),insp=0,ng=0,di=0,dIn=0,dNg=0,spawnT=0,si=0;
 var ki=s.querySelector('#k13i'),kn=s.querySelector('#k13n'),kr=s.querySelector('#k13r'),krb=s.querySelector('#k13rb'),kc=s.querySelector('#k13c');
 function reset(){insp=ng=di=dIn=dNg=si=0;TY.forEach(function(t){t.n=0;});items.forEach(function(it){it.g.remove();});items=[];}
 function tick(now){var dt=Math.min(50,now-last)/1000;last=now;spawnT-=dt;
  if(di>=DAY.length){if(spawnT<-4){reset();}}
  else if(spawnT<=0){spawnT=0.06;var batch=10,d=DAY[di];var n=Math.min(batch,d[0]-dIn);
   var needNg=d[1]-dNg,isNg=needNg>0&&Math.random()<needNg/((d[0]-dIn)/batch)*0.9;
   if(dIn+n>=d[0]&&needNg>0)isNg=true;
   dIn+=n;insp+=n;var g=el('rect',{x:20,y:80,width:30,height:11,rx:2,fill:'#8aa0b4'},sv);items.push({g:g,x:20,y:80,ng:isNg?seq[si++%seq.length]:-1,st:0});
   if(isNg){dNg++;}if(dIn>=d[0]){if(dNg<d[1]){/* 남은 NG 몰아서 */while(dNg<d[1]){var g2=el('rect',{x:20,y:80,width:30,height:11,rx:2,fill:'#8aa0b4'},sv);items.push({g:g2,x:-20-dNg*12,y:80,ng:seq[si++%seq.length],st:0});dNg++;}}di++;dIn=0;dNg=0;spawnT=0.6;}}
  items.forEach(function(it){if(it.st===0){it.x+=dt*420;if(it.x>270){if(it.ng>=0){it.st=1;it.g.setAttribute('fill','#ff6b6b');lamp.setAttribute('fill','#ff6b6b');setTimeout(function(){lamp.setAttribute('fill','#3ecf6e');},250);ng++;}else it.st=2;}}
   else if(it.st===1){var t=TY[it.ng],tx=t.x+25;it.x+=(tx-it.x)*Math.min(1,dt*6);it.y+=dt*320;if(it.y>240){it.dead=1;t.n++;}}
   else{it.x+=dt*420;if(it.x>560)it.dead=1;}
   it.g.setAttribute('x',it.x);it.g.setAttribute('y',it.y);});
  items=items.filter(function(it){if(it.dead){it.g.remove();return false;}return true;});
  day.textContent='검사일 '+(NAMES[Math.min(di,5)]||'')+'  ·  주간 누적';
  var cum=0,pts=[],tot=Math.max(1,TY.reduce(function(a,t){return a+t.n;},0));
  TY.forEach(function(t,i){t.c.textContent=t.n;var h=t.n/24*ph*0.75;pb[i].setAttribute('y',py-h);pb[i].setAttribute('height',h);cum+=t.n;pts.push((px+48+i*96)+','+(py-cum/tot*ph).toFixed(1));});
  cl.setAttribute('points',pts.join(' '));
  ki.textContent=insp.toLocaleString();kn.textContent=ng;var r=insp?ng/insp*100:0;kr.textContent=r.toFixed(1)+'%';krb.className='kpi'+(r>3?' alarm':'');
  kc.textContent=tot>1?((TY[0].n+TY[1].n)/tot*100).toFixed(1)+'%':'-';
  raf=requestAnimationFrame(tick);}
 raf=requestAnimationFrame(tick);return {stop:function(){cancelAnimationFrame(raf);items.forEach(function(it){it.g.remove();});}};
};
/* 챕터 14: 작업지시 간트 */
DASH.d14=function(s){
 var sv=s.querySelector('#d14');sv.innerHTML='';
 var x0=150,x1=1100,y0=50;function X(m){return x0+(m-480)/(1260-480)*(x1-x0);}
 /* 주간 08~17, 야간 20~05 → 화면에는 08:00~21:00까지만 그리고 야간은 띠로 */
 [8,10,12,14,16,18,20].forEach(function(hh){var x=X(hh*60);el('line',{x1:x,y1:y0-8,x2:x,y2:290,stroke:'#27425a'},sv);txt(sv,x,y0-14,hh+':00',{'text-anchor':'middle','font-size':12,fill:'#9fb3c6'});});
 el('rect',{x:X(1020),y:y0,width:X(1200)-X(1020),height:230,fill:'#27425a',opacity:.35},sv);txt(sv,(X(1020)+X(1200))/2,y0+225,'교대 · 휴식',{'text-anchor':'middle','font-size':12,fill:'#9fb3c6'});
 el('rect',{x:X(1200),y:y0,width:x1-X(1200),height:230,fill:'#1f3a52',opacity:.5},sv);txt(sv,X(1200)+6,y0+225,'야간 →',{'font-size':12,fill:'#9fb3c6'});
 var EV=[[480,500,'노즐 청소','#ffb347',0],[540,580,'용접기 3호 정비','#ff9f43',1]];
 var rows=[['정비 · 청소',null],['WO-1 H-300 80본','#5b86c9'],['WO-2 재작업 26본','#c77dff'],['WO-3 H-200 120본','#1dd1a1']];
 rows.forEach(function(r,i){txt(sv,14,y0+30+i*52,r[0],{'font-size':14,'font-weight':700,fill:r[1]||'#ffb347'});});
 EV.forEach(function(e){el('rect',{x:X(e[0]),y:y0+12,width:X(e[1])-X(e[0]),height:28,rx:5,fill:e[3],opacity:.85},sv);txt(sv,X(e[0]),y0+56,e[2],{'font-size':12,fill:e[3],'font-weight':700});});
 /* 계획: WO-1 08:20~13:52(80본, 정비 중 감속) · WO-2 13:52~15:36 · WO-3 15:36~17:00 주간 + 야간 */
 var WO=[[1,500,840,80],[2,840,945,26],[3,945,1020,19]];
 var bars=WO.map(function(w){var y=y0+12+w[0]*52;el('rect',{x:X(w[1]),y:y,width:X(w[2])-X(w[1]),height:28,rx:5,fill:'none',stroke:rows[w[0]][1],'stroke-dasharray':'4 3'},sv);
  return {w:w,r:el('rect',{x:X(w[1]),y:y,width:0,height:28,rx:5,fill:rows[w[0]][1]},sv),t:txt(sv,X(w[1])+6,y+19,'',{'font-size':12,'font-weight':700,fill:'#0f1b26'})};});
 var y3=y0+12+3*52;el('rect',{x:X(1200),y:y3,width:x1-X(1200),height:28,rx:5,fill:'none',stroke:'#1dd1a1','stroke-dasharray':'4 3'},sv);
 var night=el('rect',{x:X(1200),y:y3,width:0,height:28,rx:5,fill:'#1dd1a1'},sv);
 var cur=el('line',{x1:0,y1:y0-6,x2:0,y2:290,stroke:'#ff6b6b','stroke-width':2},sv);
 var T=0,dur=18,raf,last=performance.now();var kt=s.querySelector('#k14t'),kd=s.querySelector('#k14d'),ks=s.querySelector('#k14s'),ksb=s.querySelector('#k14sb');
 function tick(now){T+=(now-last)/1000;last=now;if(T>dur+3)T=0;var m=480+Math.min(1,T/dur)*780;
  cur.setAttribute('x1',X(m));cur.setAttribute('x2',X(m));var done=0;
  bars.forEach(function(b){var f=Math.max(0,Math.min(1,(m-b.w[1])/(b.w[2]-b.w[1])));b.r.setAttribute('width',(X(b.w[2])-X(b.w[1]))*f);var n=Math.round(b.w[3]*f);b.t.textContent=f>0.15?n+'본':'';done+=n;});
  var nf=Math.max(0,Math.min(1,(m-1200)/60));night.setAttribute('width',(x1-X(1200))*nf);done+=Math.round(nf*14);
  kt.textContent=hm(m);kd.textContent=done+' / 226';
  var st='가동',cls='kpi';if(m<500){st='노즐 청소';cls='kpi warn';}else if(m>=540&&m<580){st='용접 2대 운전';cls='kpi warn';}else if(m>=1020&&m<1200){st='교대 · 휴식';}
  ks.textContent=st;ksb.className=cls;raf=requestAnimationFrame(tick);}
 raf=requestAnimationFrame(tick);return {stop:function(){cancelAnimationFrame(raf);}};
};
/* 마무리: 문서 순환 */
DASH.cyc=function(s){
 var sv=s.querySelector('#cyc');sv.innerHTML='';var cx=310,cy=200,R=150;
 var N=[['생산일보','#0b7a86','챕터 12'],['품질보고서','#9b3fb5','챕터 13'],['시정조치(8D)','#9b3fb5','챕터 13'],['SOP 개정','#a35c00','챕터 14'],['작업지시서','#a35c00','챕터 14']];
 el('circle',{cx:cx,cy:cy,r:R,fill:'none',stroke:'#d5dbe2','stroke-width':6},sv);
 var nodes=N.map(function(n,i){var a=-Math.PI/2+i*2*Math.PI/5,x=cx+R*Math.cos(a),y=cy+R*Math.sin(a);var g=el('g',{},sv);
  var c=el('rect',{x:x-70,y:y-24,width:140,height:48,rx:12,fill:'#fff',stroke:n[1],'stroke-width':3},g);
  var t=el('text',{x:x,y:y-2,'text-anchor':'middle','font-size':16,'font-weight':700,fill:'#16212b'},g);t.textContent=n[0];
  var t2=el('text',{x:x,y:y+16,'text-anchor':'middle','font-size':12,fill:n[1]},g);t2.textContent=n[2];return {c:c,col:n[1]};});
 var lab=el('text',{x:cx,y:cy+6,'text-anchor':'middle','font-size':15,fill:'#5b6874'},sv);
 var MSG=['오븐 168°C를 [추정]과 함께 기록','도장 두께 NG가 파레토 1위','근본 원인: 청소 절차서 없음','노즐 청소 SOP-07 제정','다음 날 지시서에 “SOP-07 따름”'];
 var dot=el('circle',{r:9,fill:'#1e55c8'},sv);var T=0,raf,last=performance.now();
 function tick(now){T+=(now-last)/1000;last=now;var p=(T/12)%1,a=-Math.PI/2+p*2*Math.PI;dot.setAttribute('cx',cx+R*Math.cos(a));dot.setAttribute('cy',cy+R*Math.sin(a));
  var k=Math.floor(p*5+0.5)%5;nodes.forEach(function(n,i){n.c.setAttribute('fill',i===k?'#eef4fb':'#fff');n.c.setAttribute('stroke-width',i===k?5:3);});lab.textContent=MSG[k];
  raf=requestAnimationFrame(tick);}
 raf=requestAnimationFrame(tick);return {stop:function(){cancelAnimationFrame(raf);}};
};
})();
'''
