# GPT 이미지 작업 꾸러미 — 챕터 일러스트 68장

챕터마다 두 단계에 들어갈 재미있는 장면 그림입니다. 모두 그 단계의 강의 내용을 소재로 하고, 연구실 식구 여섯 명(박사·하루·초파리 연구원·주판봇·시아·모아)이 고르게 나옵니다. 그림마다 2명 이상, 등장 횟수는 22~27번으로 맞췄습니다.
토큰/열쇠값은 환경 변수 `OPENAI_API_KEY`로만 넣고, 파일이나 저장소에는 적지 않습니다.

## 돌리는 법
1. `AX연구실_일러스트_GPT작업_68장.zip`을 받아 풀고 `gpt_jobs` 폴더로 들어갑니다.
2. `pip install openai pillow`
3. `python gpt_images.py --dry-run` → 목록만 확인 (비용 없음)
4. `python gpt_images.py --limit 2` → 두 장만 시험 (그림체·캐릭터 확인)
5. `python gpt_images.py` → 전체. 멈췄다가 다시 돌려도 이미 만든 그림은 건너뜁니다.
6. `out` 폴더를 zip으로 묶어 돌려주시면 검수하고 사이트에 넣습니다.

## 구성
- `make_ill_jobs.py` → `jobs.jsonl`(그림 하나 = 한 줄)과 `alts.json`(그림 설명). 장면을 고치려면 이 파일을 고친 뒤 다시 실행합니다.
- `refs/` 목차 표지(그림체 참고) + 캐릭터 기준 그림 6장.

## 사이트 반영
- `python3 gpt_jobs/import_images.py <out 폴더> assets/img/ill` → 1200×675 WebP
- `python3 build/build.py` → `assets/img/ill/ill_<챕터>_<단계>.webp`가 있는 단계에만 '상황' 아래에 그림이 들어갑니다. 없는 그림은 자리도 생기지 않습니다.
