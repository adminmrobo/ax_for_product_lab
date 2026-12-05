# -*- coding: utf-8 -*-
"""챕터 표지 그림 요청 목록(jobs.jsonl)을 만든다.
python3 gpt_jobs/make_jobs.py  →  gpt_jobs/jobs.jsonl
그림 키는 assets/img/og/cover_<키>.png 자리와 같다(cover_01 … cover_34, cover_index, cover_practice)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

CAST = {
    'doc': ('refs/doc_base.png', 'The Professor: adult man in his 50s, spiky black hair with one white streak, round teal glasses, white lab coat over black vest and dark tie, big friendly smile.'),
    'haru': ('refs/haru_base.png', 'Haru the assistant: adult woman in her 20s, pink hair in two side buns with long pink hair below, one navy-blue streak in the center of the bangs, blue eyes, lavender hoodie under a white lab coat.'),
    'fly': ('refs/fly_base.png', 'Fruit-fly researcher: a friendly human-sized fruit fly standing upright, big red compound eyes, blue round helmet with colored cables, white lab coat, clear wings, always holding a clipboard.'),
    'robo': ('refs/robo_base.png', 'Abacus Bot: boxy beige retro-computer robot, green screen face with a simple smile, one antenna with a red ball, wooden abacus built into its chest, grey segmented arms.'),
    'sia': ('refs/sia_base.png', 'Intern Sia: adult woman in her 20s, long straight black hair, calm face, black long-sleeved dress with white collar and grey bow.'),
    'moa': ('refs/moa_base.png', 'Intern Moa: adult woman in her 20s, long light-brown hair, white frilled headband with a white ribbon above her LEFT ear, brown dress with white collar and red bow, cheerful.'),
}

KO = {'doc': '박사', 'haru': '하루', 'fly': '초파리 연구원', 'robo': '주판봇', 'sia': '시아', 'moa': '모아'}

STYLE = ('Style: detailed 16-bit RPG pixel art drawn directly at 1600px or wider, small dense pixels, fine detail on faces, hands and props; '
         'bright clean factory-lab look with a white floor and white walls, soft daylight, accent colors deep blue, teal and amber. '
         'Match the character designs in the reference images exactly.')
TAIL = ('No text, no letters, no numbers, no logos, no watermark anywhere in the image. All people are adults with adult proportions, modest clothing, '
        'no school uniforms. Do not resemble any real person or any famous character.')

# 키: (제목, 장면(영어), 등장인물)
COVERS = [
    ('index', '제조 AX 연구실 목차', 'A white factory campus seen from a slight high angle: three rows of small workstations (blue, teal, amber roofs) lined up like a model town, glowing screens on each one. In front, the whole team stands together waving.', ['doc', 'haru', 'fly', 'robo', 'sia', 'moa']),
    ('01', '오리엔테이션', 'Three white podiums of different heights (short, tall, tall) stand side by side on the factory floor; four floating boxes in front of them hold a curriculum binder, a lecture booklet, a data disk and a small stage with a spotlight. The Professor welcomes the viewer with an open hand.', ['doc', 'haru']),
    ('02', '인공지능 모델 vs 딥러닝', 'Four nested round discs lie on the floor, largest to smallest, like a target seen from above at an angle; on them sit small props: an alarm lamp, a defect-predicting gauge, a camera inspecting a part, and a chat bubble device. The fruit-fly researcher points at the innermost disc.', ['fly', 'doc']),
    ('03', '생성형 AI는 어떻게 말을 만드나', 'A short conveyor carries glowing word tiles through five small stations: a cutter that splits tiles into pieces, a numbering stamp, a star-map projector, a scoreboard with four bars of different height, and a mold that shapes the final sentence card. Haru watches the bars with curiosity.', ['haru', 'robo']),
    ('04', '프롬프트 양산 제작 방법', 'A small press machine stamps out many identical card blanks from one template mold; cards fill a tray and exactly one card glows green while the others stay grey. Abacus Bot proudly holds a stack, the fruit-fly researcher inspects the green one.', ['robo', 'fly']),
    ('05', 'AX 프로젝트 실패 이유', 'A path across the white floor passes through four gates in a row: a bright gate with balloons, a gate with sparks and friction, a gate with a paused sign shape, and a tidy gate with sorted boxes. A blue crate travels along the path. The Professor and Abacus Bot watch from the side.', ['doc', 'robo', 'fly']),
    ('06', '경영환경 분석', 'A conveyor with five stations turns a crumpled rough note into a neat bound report; behind it stand five bar-shaped pillars of decreasing height like a defect chart. The fruit-fly researcher marks the tallest pillar on a clipboard.', ['fly', 'sia']),
    ('07', '뉴스 수집·구조화', 'A tall pile of newspapers pours into a big funnel and comes out the bottom as a thin, tidy two-page report on a tray. Intern Moa feeds newspapers in, Haru catches the report.', ['moa', 'haru']),
    ('08', '할루시네이션 제거', 'Four stations in a row: a balance scale weighing paper cards, a stack of chat cards that fade from solid to transparent, a metal clamp pinning a card to its source book, and a big rubber stamp hovering over a card. The fruit-fly researcher holds the stamp with a suspicious look.', ['fly', 'doc']),
    ('09', '하네스 엔지니어링 종합', 'One sturdy metal frame on a workbench; colorful topic cards slide in and out of the same frame like interchangeable cartridges. Four small stations around it. The Professor demonstrates swapping a card.', ['doc', 'haru']),
    ('10', '나만의 강의 슬라이드 만들기', 'On a long white workbench a pile of handwritten lecture notes sits on the left and a neat row of glowing slide panels comes out to the right, like a printing line. Intern Sia arranges the slides.', ['sia', 'haru']),
    ('11', '하네스 프롬프트의 한계점', 'On the left of a workbench a very tall tower of rule cards leans dangerously; on the right only five cards lie neatly side by side. Abacus Bot keeps adding cards to the tower while the fruit-fly researcher steadies it nervously.', ['robo', 'fly']),
    ('12', '제조업 혁신 및 병목현상 찾기', 'Five connected machines on a production line; in front of the painting-and-drying machine boxes are piled up high while the other machines have short queues. The Professor points at the pile with a pointer.', ['doc', 'moa']),
    ('13', '텔레그램 봇 만들기 ①', 'A large phone-shaped terminal stands on a workbench, surrounded by twelve building blocks; three of the blocks glow in brighter colors and are wired to the phone. Haru connects a cable.', ['haru', 'robo']),
    ('14', '텔레그램 봇 만들기 ②', 'A phone-shaped terminal next to a three-light traffic signal (green, yellow, red); in front of the red light a bright emergency guide board already stands. The fruit-fly researcher raises a hand to stop.', ['fly', 'sia']),
    ('15', 'n8n 업무 자동화 ①', 'A conveyor belt with six chunky blocks in a row passes a news card from block to block until it reaches a phone at the end. Intern Moa cheers as the card arrives.', ['moa', 'robo']),
    ('16', 'n8n 업무 자동화 ②', 'Blocks connected in a circular loop on the floor; at three points stand small stop signs, and beside one sits a big round approve button with a person-shaped icon shape (no text). Haru rests a hand on the button.', ['haru', 'doc']),
    ('17', 'AI 현장 보고서 자동화 ①', 'An industrial oven, an inspection table and a packing table connected in a line; next to the oven floats a temperature line graph between an upper and a lower guide line. Intern Sia reads the graph.', ['sia', 'fly']),
    ('18', 'AI 현장 보고서 자동화 ②', 'On an inspection table many small measurement cards are sorted into three bins: green, red and yellow. Abacus Bot drops cards fast, the fruit-fly researcher checks the yellow bin.', ['robo', 'fly']),
    ('19', '작업지시서·SOP 자동 생성', 'Grey cards travel on three branching paths and turn into green, yellow and red action cards at the ends, like a sorting rail. The Professor holds a finished manual binder.', ['doc', 'moa']),
    ('20', '데이터 분석 프로젝트 설계', 'A question card splits into two paths: one leading to labeled boxes, the other to a long measuring ruler; below, columns of data blocks are grouped into four neat bundles. Haru sketches the plan on a clipboard.', ['haru', 'sia']),
    ('21', '중간점검 · 특화 프로젝트 발표', 'A small white presentation stage with a locked side door and an open main gate; news cards enter through the open gate and become a tidy table on a screen. The fruit-fly researcher presents, the team watches.', ['fly', 'moa', 'doc']),
    ('22', '데이터 분석 M1 리뷰', 'A transparent glass panel standing on a workbench with about a hundred small dots on it, one straight boundary line and one slanted trend line crossing the dots. Intern Sia points at the boundary.', ['sia', 'robo']),
    ('23', '데이터 분석 M1 · M2', 'Three cards stacked in layers (a role badge card, a form template card, an example card) feed into a slot, and a single slim answer card comes out the other side. Haru catches the answer card.', ['haru', 'doc']),
    ('24', '분류기 만들기', 'A large two-by-two judging board lies on a workbench; three squares glow softly and one square glows red. The fruit-fly researcher points to the red square, Abacus Bot looks surprised.', ['fly', 'robo']),
    ('25', '분류 모델 응용 (댓글 분석)', 'Speech-bubble cards are sorted into five colored stacks; one stack is wired to a red alarm bell that is ringing. Intern Moa sorts bubbles cheerfully, a sleepy pillow mascot shape sits on the bench.', ['moa', 'haru']),
    ('26', '제조 데이터 탐색', 'A bar histogram sculpture and a scatter-dot cloud sculpture stand side by side on a workbench; nearby three gears are linked in a chain. Haru measures the bars with a ruler.', ['haru', 'sia']),
    ('27', '불량 원인 분석', 'Seven steel H-beam cross-sections stand in a row on a workbench; two of them carry red marker tags. The fruit-fly researcher inspects one with a magnifying glass.', ['fly', 'doc']),
    ('28', '이상 탐지 · 예지보전', 'A milling machine model with a traffic light; above it a rising wear line slowly climbs past a yellow guide line toward a red guide line. Abacus Bot watches the line climb, the Professor checks a pocket watch.', ['robo', 'doc']),
    ('29', '이미지 기반 외관검사 ①', 'Five photos of steel weld seams lie on a workbench; above each photo floats a tiny glowing grid of pixel squares. Intern Sia aligns the photos.', ['sia', 'haru']),
    ('30', '이미지 기반 외관검사 ②', 'One weld seam photo fans out into many copies that are rotated, flipped and brightened; next to them sits a five-by-five judging board. The fruit-fly researcher compares two copies.', ['fly', 'moa']),
    ('31', '시각화 · 대시보드', 'One big screen stands on a workbench; at the top of the screen one red card stands out, below it bar and line charts. Haru points at the red card.', ['haru', 'robo']),
    ('32', '종합 프로젝트', 'A laptop on a workbench passes a glowing model through a single USB stick to a tablet mounted on an inspection station that shows three status lamps (green, yellow, red). The Professor plugs in the USB stick.', ['doc', 'fly']),
    ('33', '교안 · 출강 커리큘럼 제작', 'Three boxes of increasing size sit side by side on a workbench; each holds a lecture booklet, a data disk and a sealed envelope with a small padlock. Intern Moa packs the third box.', ['moa', 'sia']),
    ('34', 'Demo Day 시연 · 수료', 'A small white stage with a lectern; a laptop and an inspection display glow on it, three feedback cards lie in the front row, confetti in the air. The whole team celebrates.', ['doc', 'haru', 'fly', 'robo', 'sia', 'moa']),
    ('practice', '실전 연습장', 'A training ground with three small stages side by side: a production line, an inspection booth and a control room with screens; each has a control panel with green and blue knobs. Haru and the fruit-fly researcher turn the knobs.', ['haru', 'fly', 'robo']),
]


def job(key, title, scene, cast):
    refs = [CAST[c][0] for c in cast]
    if key != 'index':
        refs = ['out:cover_index'] + refs  # 목차 표지를 화풍 참고로
    who = ' '.join(CAST[c][1] for c in cast)
    page = 'index.html' if key == 'index' else ('practice/index.html' if key == 'practice' else 'chapters/ch%s_*.html' % key)
    prompt = '\n'.join([
        'Website top cover illustration, wide 16:9.',
        STYLE + (' Use the first reference image only for the art style and palette.' if key != 'index' else ''),
        'Layout: the scene props fill the center and right two thirds; the characters stand in the left third at about one third of the image height; keep a calm white margin at the top edge.',
        'Characters: ' + who,
        'Scene: ' + scene,
        'Background: bright white factory-lab floor and walls, light grey grid lines on the floor.',
        TAIL,
    ])
    return {'key': 'cover_' + key, 'size': '1536x1024', 'refs': refs, 'prompt': prompt, 'page': page,
            'part': '표지 · ' + title, 'alt': '%s 표지. 흰 공장 연구실에 %s이(가) 서 있는 픽셀아트 그림' % (title, '·'.join(KO[c] for c in cast))}


if __name__ == '__main__':
    out = os.path.join(HERE, 'jobs.jsonl')
    with open(out, 'w', encoding='utf-8') as f:
        for k, t, s, c in COVERS:
            f.write(json.dumps(job(k, t, s, c), ensure_ascii=False) + '\n')
    print(len(COVERS), '→', out)
