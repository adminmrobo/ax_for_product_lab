# GPT 이미지 작업 꾸러미 — 표지 그림 36장

목차·챕터 1~34·실전 연습장의 표지 그림을 GPT 이미지 API로 만드는 꾸러미입니다. 그림은 각자 컴퓨터에서 만듭니다.
토큰/열쇠값은 환경 변수 `OPENAI_API_KEY`로만 넣고, 파일이나 저장소에는 적지 않습니다.

## 돌리는 법
1. `AX연구실_GPT작업_36장.zip`을 받아 풀고 `gpt_jobs` 폴더로 들어갑니다.
2. `pip install openai pillow`
3. 환경 변수에 토큰/열쇠값을 넣습니다 (PowerShell: `$env:OPENAI_API_KEY="..."`).
4. `python gpt_images.py --dry-run` → 목록만 확인 (비용 없음)
5. `python gpt_images.py --limit 2` → 목차 표지와 첫 챕터 표지만 시험
6. `python gpt_images.py` → 전체. 멈췄다가 다시 돌려도 이미 만든 그림은 건너뜁니다.
7. `out` 폴더와 `log.csv`를 zip으로 묶어 돌려주시면 검수하고 사이트에 넣습니다.

## 구성
- `make_jobs.py` → `jobs.jsonl` (그림 하나 = 한 줄). 장면을 고치려면 이 파일을 고친 뒤 다시 실행합니다.
- `refs/` 캐릭터 기준 그림 6장 (박사·하루·초파리 연구원·주판봇·시아·모아, 사이트 스프라이트를 4배 확대).
- 목차 표지(`cover_index`)를 먼저 만들고, 나머지 35장은 그 그림을 화풍 참고로 붙입니다.
- 받은 그림 반영: `python3 gpt_jobs/import_images.py <out> assets/img` (WebP 변환), 공유 미리보기는 `assets/img/og/cover_<키>.png` 1200×630.
