**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 제조 AX 연구실

**AI 활용 제조현장 AX 실무 전문강사 양성과정(온라인)** 을 처음 접하는 제조 현장 재직자를 위한 해설 연구실입니다.

- 사이트: https://adminmrobo.github.io/ax_for_product_lab/
- 원자료: 노션 강좌 안내 · 챕터별 실습 페이지와 첨부 교안 PDF(오리엔테이션, AI 지도, 프롬프트 워크북, 하네스, 병목 분석, 보고서 · 판정 기준서, 데이터 분석 1~4회차, 품질 판정 자동화, 혼동행렬 리터러시, 배포 방식 등), 실습 데이터(AI4I 100행, H빔 압연 1,500행, 게스트하우스 댓글 400건)
- 스타일: 스마트 제조 연구실의 3D 공장 무대(흰 배경으로 고침) + 파이썬 머신러닝 연구소의 낮의 연구실(두 팀·박사·대항전)
- 적용 스킬: `ai-lab-explainer-plain 1.6`
- 언어: 한국어

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 연구실 지도 — 3D 35챕터 캠퍼스, 강좌 안내, 챕터 지도, 원자료 점검 |
| `chapters/ch01~ch34_*.html` | 챕터 1~34 해설 페이지 — 모두 강의 자료 기반 (34·35는 한 페이지) |
| `practice/index.html` | 마지막 장 · 실전 연습장 — 파레토 불량 공장, 하네스 점검실, 문서 자동화 계산기 |
| `slides/doc_automation.html` | 문서 자동화 실습 슬라이드 48매 (챕터 12 생산일보·점검일지 · 13 품질보고서·시정조치 · 14 작업지시서·SOP, 학생용) — `#ch12` `#ch13` `#ch14`로 바로 가기 |
| `assets/sf3d.js`, `assets/scenes.js` | three.js 3D 무대와 챕터별 장면 |
| `assets/vendor/three/` | three.js 0.170 (MIT) 로컬 사본 |
| `data/KG_00_registry.json` | 지식 색인 등록부 |

## 다시 만들기

```bash
python3 build/build.py
```

실습 슬라이드는 `python3 build/slides_doc.py`(원고: `build/slides_doc_content.py`, `build/slides_doc_ch.py`)로 다시 만듭니다.

`build/pages/plan.py`(35챕터 계획)와 `build/pages/chNN.py`(챕터 원고)를 읽어 모든 페이지를 단일 HTML로 만들고, 금지어 검사를 합니다. 새 챕터를 열려면 `build/pages/chNN.py`를 추가하면 됩니다.

## 원자료와 다르게 적은 것

- 총 교육 시간: 교안의 “공통 20H + 특화 60H + 실습 60H = 160H”는 합이 140H라, 노션 개요의 공통 40H로 바꿔 적었습니다.
- 문서 4종 자동화 절감률: 교안의 “평균 약 75%”를 합계 기준 약 71%(단순 평균 72.5%)로 바꿔 적었습니다.
- 실습 데이터 이름: 교안의 “AI4I 2024”를 공개 원본 이름인 “AI4I 2020”으로 바꿔 적었습니다(파일 이름 ai4i_2024_mini.csv는 그대로).
- 단계별 챕터 범위는 노션 계획표(도입 1~4 · 특화 5~21 · 실습 22~35)를 따릅니다.

## 라이선스

글 · 안상선 ((주)M-Robo 대표) · CC BY-NC 4.0. 캐릭터 그림은 연구실 캐릭터 팩(저작권자 허락 없이 재사용 불가). three.js는 MIT 라이선스.

---

<a id="en"></a>

# Manufacturing AX Lab

**Commentary lab for the AI-enabled manufacturing floor AX practical instructor training course (online)** for on-site manufacturing workers encountering it for the first time.

- Site: https://adminmrobo.github.io/ax_for_product_lab/index.en.html
- Source materials: Notion course guide · per-chapter practice pages and attached handout PDFs (orientation, AI guide, prompt workbook, harness, bottleneck analysis, report and judgment criteria, data analysis sessions 1–4, quality judgment automation, confusion matrix literacy, deployment methods, etc.), practice data (AI4I 100 rows, H-beam rolling 1,500 rows, guesthouse comments 400)
- Style: 3D factory stage from the smart manufacturing lab (background changed to white) + the daytime lab from the Python machine learning lab (two teams, doctor, head-to-head contests)
- Applied skill: `ai-lab-explainer-plain 1.6`
- Language: Korean

## Language

This series is available in the Korean original and six translated editions.

- How to choose: pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered in the browser.
- Auto-switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you enter through a translated address, it opens as is.
- Add `?lang=en` to the end of the address to open in that language directly.
- Translated files follow the pattern `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Structure

| Path | Content |
|---|---|
| `index.html` | Lab map — 3D 35-chapter campus, course guide, chapter map, source material review |
| `chapters/ch01~ch34_*.html` | Commentary pages for Chapters 1–34 — all based on the lecture materials (34 and 35 share one page) |
| `practice/index.html` | Final chapter · Practice Lab — Pareto defect factory, harness inspection room, document automation calculator |
| `slides/doc_automation.html` | Document automation lab slides, 48 pages (Chapter 12 production log & inspection log · Chapter 13 quality report & corrective action · Chapter 14 work orders & SOP, student edition) — jump via `#ch12` `#ch13` `#ch14` |
| `assets/sf3d.js`, `assets/scenes.js` | three.js 3D stage and per-chapter scenes |
| `assets/vendor/three/` | three.js 0.170 (MIT), local copy |
| `data/KG_00_registry.json` | Knowledge index register |

## Rebuild

```bash
python3 build/build.py
```

The lab slides are regenerated with `python3 build/slides_doc.py` (source: `build/slides_doc_content.py`, `build/slides_doc_ch.py`).

Reads `build/pages/plan.py` (35-chapter plan) and `build/pages/chNN.py` (chapter drafts), builds all pages as a single HTML, and runs a banned-word check. To open a new chapter, add `build/pages/chNN.py`.

## Where this differs from the source

- Total training hours: the handout's "common 20H + specialized 60H + practice 60H = 160H" adds up to 140H, so it was changed to the Notion overview's common 40H.
- Document automation savings rate for the four documents: the handout's "about 75% on average" was changed to about 71% on a combined basis (simple average 72.5%).
- Practice data name: the handout's "AI4I 2024" was changed to the public source name "AI4I 2020" (the file name ai4i_2024_mini.csv is unchanged).
- Chapter ranges by stage follow the Notion plan (introduction 1–4 · specialized 5–21 · practice 22–35).

## License

Text · Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0. Character illustrations are from the lab's character pack (no reuse without the copyright holder's permission). three.js is under the MIT license.

---

<a id="zh"></a>

# 制造AX实验室

这是为初次接触**AI应用制造现场AX实务专职讲师培养课程（在线）**的制造现场在职人员准备的解读研究室。

- 网站：https://adminmrobo.github.io/ax_for_product_lab/index.zh.html
- 原始资料：Notion课程介绍 · 各章实习页面及附件讲义PDF（入门讲义、AI地图、提示词工作手册、Harness、瓶颈分析、报告·判定标准书、数据分析第1~4次、品质判定自动化、混淆矩阵素养、部署方式等）、实习数据（AI4I 100行、H型钢轧制1,500行、民宿评论400条）
- 风格：智能制造研究室的3D工厂舞台（已改为白色背景）+ Python机器学习研究所的白天研究室（两队·博士·对抗赛）
- 应用技能：`ai-lab-explainer-plain 1.6`
- 语言：韩语

## 语言

本系列提供韩语原版和6种外语版本。

- 选择方法：在页面最上方菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言为支持语言，则会切换到对应语言版。若通过译文网址进入，则直接打开。
- 在网址末尾加上`?lang=en`等即可直接以该语言打开。
- 语言版文件名格式为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 构成

| 路径 | 内容 |
|---|---|
| `index.html` | 研究室地图 — 3D 35章校园、课程介绍、章节地图、原始资料检查 |
| `chapters/ch01~ch34_*.html` | 第1~34章解读页面 — 全部基于讲义内容（34·35合为一页） |
| `practice/index.html` | 最后一章 · 实战练习场 — 帕累托不良工厂、Harness检修室、文档自动化计算器 |
| `slides/doc_automation.html` | 文档自动化实习幻灯片 48 张（第12章 生产日报·点检日志 · 第13章 质量报告·纠正措施 · 第14章 作业指令·SOP，学生版）— `#ch12` `#ch13` `#ch14` 直达链接 |
| `assets/sf3d.js`, `assets/scenes.js` | three.js 3D舞台与各章场景 |
| `assets/vendor/three/` | three.js 0.170（MIT）本地副本 |
| `data/KG_00_registry.json` | 知识索引登记簿 |

## 重新生成

```bash
python3 build/build.py
```

实习幻灯片请用 `python3 build/slides_doc.py` 重新生成（原稿：`build/slides_doc_content.py`、`build/slides_doc_ch.py`）。

读取`build/pages/plan.py`（35章计划）与`build/pages/chNN.py`（章节原稿），生成为单一HTML页面，并进行禁用词检查。若要新增章节，只需添加`build/pages/chNN.py`即可。

## 与原始资料不同之处

- 总教学时间：讲义中的“公共20H + 专项60H + 实习60H = 160H”合计为140H，因此改为按Notion概览中的公共40H记载。
- 文档四种自动化节省率：讲义中的“平均约75%”改为按合计计算的约71%（简单平均72.5%）。
- 实习数据名称：讲义中的“AI4I 2024”改为公开原始名称“AI4I 2020”（文件名ai4i_2024_mini.csv保持不变）。
- 各阶段章节范围遵循Notion计划表（导入1~4 · 专项5~21 · 实习22~35）。

## 许可

文字 · 安尚善（(株)M-Robo 代表）· CC BY-NC 4.0。角色插图为研究室角色包（未经版权人许可不得再利用）。three.js为MIT许可。

---

<a id="ja"></a>

# 製造AX研究室

**AI活用製造現場AX実務専門講師養成課程（オンライン）** に初めて触れる製造現場の在職者のための解説研究室です。

- サイト: https://adminmrobo.github.io/ax_for_product_lab/index.ja.html
- 原資料: ノーションの講座案内 · 章別の実習ページと添付教案PDF（オリエンテーション、AI地図、プロンプトワークブック、ハーネス、ボトルネック分析、報告書・判定基準書、データ分析第1〜4回、品質判定の自動化、混同行列リテラシー、配布方式など）、実習データ（AI4I 100行、H形鋼圧延1,500行、ゲストハウスのコメント400件）
- スタイル: スマート製造研究室の3D工場の舞台（白背景に修正）+ Pythonの機械学習研究所の昼の研究室（2チーム・博士・対抗戦）
- 適用スキル: `ai-lab-explainer-plain 1.6`
- 言語: 韓国語

## 言語

このシリーズは韓国語の原本と外国語版6種で読めます。

- 選び方: 画面最上部のメニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版に移ります。翻訳版のURLで開いた場合はそのまま開きます。
- URLの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 構成

| 経路 | 内容 |
|---|---|
| `index.html` | 研究室マップ — 3D 35章のキャンパス、講座案内、章マップ、原資料の点検 |
| `chapters/ch01~ch34_*.html` | 第1〜34章の解説ページ — すべて講義資料に基づく（34・35は1ページ） |
| `practice/index.html` | 最後の章 · 実戦演習場 — パレート不良工場、ハーネス点検室、文書自動化計算機 |
| `slides/doc_automation.html` | 文書自動化実習スライド48枚（第12章 生産日報・点検日誌 · 第13章 品質報告書・是正処置 · 第14章 作業指示書・SOP、受講者用）— `#ch12` `#ch13` `#ch14` でショートカット |
| `assets/sf3d.js`, `assets/scenes.js` | three.js 3Dの舞台と章別の場面 |
| `assets/vendor/three/` | three.js 0.170（MIT）のローカルコピー |
| `data/KG_00_registry.json` | 知識索引の登録簿 |

## 作り直す

```bash
python3 build/build.py
```

実習スライドは `python3 build/slides_doc.py`（原稿: `build/slides_doc_content.py`、`build/slides_doc_ch.py`）で作り直します。

`build/pages/plan.py`（35章の計画）と `build/pages/chNN.py`（章の原稿）を読み込み、すべてのページを単一のHTMLにし、禁止語の検査を行います。新しい章を開くには `build/pages/chNN.py` を追加すれば良いです。

## 原資料と違えて書いたこと

- 総教育時間: 教案の「共通20H + 特化60H + 実習60H = 160H」は合計が140Hになるため、ノーション概要の共通40Hに直して書きました。
- 文書4種の自動化削減率: 教案の「平均約75%」を合計基準の約71%（単純平均72.5%）に直して書きました。
- 実習データ名: 教案の「AI4I 2024」を公開原本の名前「AI4I 2020」に直して書きました（ファイル名 ai4i_2024_mini.csv はそのまま）。
- 段階別の章の範囲はノーションの計画表（導入1〜4 · 特化5〜21 · 実習22〜35）に従います。

## ライセンス

文 · アン・サンソン（(株)M-Robo 代表）· CC BY-NC 4.0. キャラクターの絵は研究室のキャラクターパックです（著作権者の許可なく再利用不可）。three.js は MIT ライセンスです。

---

<a id="uz"></a>

# Ishlab chiqarish AX laboratoriyasi

**AI qo‘llanilgan ishlab chiqarish AX amaliy o‘qituvchisi tayyorlash kursi (onlayn)** bilan birinchi marta tanishayotgan ishlab chiqarish xodimlari uchun sharh laboratoriyasi.

- Sayt: https://adminmrobo.github.io/ax_for_product_lab/index.uz.html
- Manba: Notion kurs e’lони · har bob amaliyot sahifalari va biriktirilgan darslik PDFlar (orientatsiya, AI xaritasi, prompt daftari, garnitura, darboğaz tahlili, hisobot · baholash mezoni, ma’lumot tahlili 1–4-mashg‘ulot, sifat bahosini avtomatlashtirish, chalkashlik matritsasi savodxonligi, joylashtirish usullari va h.k.), amaliyot ma’lumotlari (AI4I 100 qator, H-nur prokatlash 1500 qator, mehmonxona sharhlari 400 ta)
- Uslub: Aqlli ishlab chiqarish laboratoriyasi 3D zavod sahnasi (oq fonga o‘tkazilgan) + Python mashinaviy o‘rganish tadqiqot markazining kunduzgi laboratoriyasi (ikki jamoa · doktor · musobaqa)
- Qo‘llangan ko‘nikma: `ai-lab-explainer-plain 1.6`
- Til: koreys tili

## Til

Bu seriyani koreyscha asl nusxada va 6 ta chet tilidagi variantda ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlovchisidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi variantga o‘tiladi. Tarjima manziliga kirsangiz, o‘sha yerda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tilli fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzilma

| Yo‘l | Mazmun |
|---|---|
| `index.html` | Laboratoriya xaritasi — 3D 35 bobli kampus, kurs sharhi, bob xaritasi, asl ma’lumotlarni tekshirish |
| `chapters/ch01~ch34_*.html` | 1–34-boblar sharh sahifalari — hammasi o‘quv materiallari asosida (34 va 35 bitta sahifada) |
| `practice/index.html` | Oxirgi bob · Amaliyot maydoni — Pareto nuqson zavodi, garnitura tekshiruv xonasi, hujjat avtomatlashtirish kalkulyatori |
| `slides/doc_automation.html` | Hujjat avtomatlashtirish amaliyoti slaydlari 48 ta (12-bob ishlab chiqarish kunlik hisoboti · nazorat jurnali, 13-bob sifat hisoboti · tuzatish chorasi, 14-bob ish topshiriqnomasi · SOP, o'quvchi uchun) — `#ch12` `#ch13` `#ch14` orqali tezkor o'tish |
| `assets/sf3d.js`, `assets/scenes.js` | three.js 3D sahna va bob bo‘yicha manzaralar |
| `assets/vendor/three/` | three.js 0.170 (MIT) mahalliy nusxasi |
| `data/KG_00_registry.json` | Bilimlar indeksi ro‘yxati |

## Qayta yaratish

```bash
python3 build/build.py
```

Amaliyot slaydlari `python3 build/slides_doc.py` (matn: `build/slides_doc_content.py`, `build/slides_doc_ch.py`) bilan qayta yaratiladi.

`build/pages/plan.py` (35 bob rejasi) va `build/pages/chNN.py` (bob matnlari)ni o‘qib, barcha sahifalarni bitta HTML ga yig‘adi va taqiqlangan so‘zlarni tekshiradi. Yangi bob ochish uchun `build/pages/chNN.py` qo‘shing.

## Asl ma’lumotdan farqli yozilganlar

- Umumiy o‘quv vaqti: darslikdagi “umumiy 20 soat + maxsus 60 soat + amaliyot 60 soat = 160 soat” yig‘indisi 140 soat chiqqani uchun, Notion umumiy ma’lumotidagi umumiy 40 soat bilan almashtirildi.
- Hujjat 4 turi bo‘yicha avtomatlashtirish tejami: darslikdagi “o‘rtacha taxminan 75%” yig‘indi bo‘yicha taxminan 71% (oddiy o‘rtacha 72.5%) bilan almashtirildi.
- Amaliyot ma’lumoti nomi: darslikdagi “AI4I 2024” ochiq manbadagi asl nomi “AI4I 2020” bilan almashtirildi (fayl nomi ai4i_2024_mini.csv o‘zgarmagan).
- Bosqichlar bo‘yicha bob oralig‘i Notion rejasiga muvofiq (kirish 1–4 · maxsus 5–21 · amaliyot 22–35).

## Litsenziya

Matn · Ahn Sangsun ((Chiq.) M-Robo rahbari) · CC BY-NC 4.0. Qahramon rasmlari laboratoriya qahramonlar to‘plami (mualliflik huquqi egasining ruxsatisiz qayta foydalanish mumkin emas). three.js — MIT litsenziyasi.

---

<a id="ru"></a>

# Лаборатория производственного AX

Это исследовательская лаборатория с разбором для производственных работников, впервые знакомящихся с **программой подготовки штатных лекторов по практическому AX на производстве с ИИ (онлайн)**.

- Сайт: https://adminmrobo.github.io/ax_for_product_lab/index.ru.html
- Исходные материалы: объявление курса в Notion · практические страницы по главам и прилагаемые PDF учебных материалов (вводный курс, карта ИИ, рабочая тетрадь по промптам, каркас, анализ узких мест, отчёт и критерии оценки, анализ данных 1–4 занятия, автоматизация оценки качества, грамотность в матрице ошибок, способы развёртывания и др.), практические данные (AI4I 100 строк, прокатка H-балки 1500 строк, 400 комментариев гостевого дома)
- Стиль: 3D-сцена завода из «Лаборатории умного производства» (фон исправлен на белый) + «Дневная лаборатория» из лаборатории машинного обучения на Python (две команды, доктор, соревнование)
- Применённый навык: `ai-lab-explainer-plain 1.6`
- Язык: корейский

## Язык

Этот цикл доступен в корейском оригинале и в шести переводах.

- Как выбрать: в меню в самом верху страницы — поле 🌐 выбора языка, или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, открывается версия на нём. Если вы пришли по адресу перевода, он открывается как есть.
- Чтобы открыть сразу на нужном языке, допишите к адресу `?lang=en` и т. п.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Состав

| Путь | Содержание |
|---|---|
| `index.html` | Карта лаборатории — 3D-кампус из 35 глав, информация о курсе, карта глав, проверка исходных материалов |
| `chapters/ch01~ch34_*.html` | Страницы разбора глав 1–34 — все основаны на материалах лекций (34 и 35 — на одной странице) |
| `practice/index.html` | Последний раздел · Практическая лаборатория — цех дефектов Парето, проверочная каркаса, калькулятор автоматизации документов |
| `slides/doc_automation.html` | Слайды практикума по документам, 48 шт. (глава 12 производственный отчёт и журнал проверки · 13 отчёт о качестве и корректирующие действия · 14 рабочая инструкция и SOP, для студентов) — переход по `#ch12` `#ch13` `#ch14` |
| `assets/sf3d.js`, `assets/scenes.js` | 3D-сцены three.js и сцены по главам |
| `assets/vendor/three/` | Локальная копия three.js 0.170 (MIT) |
| `data/KG_00_registry.json` | Реестр индекса знаний |

## Пересборка

```bash
python3 build/build.py
```

Слайды практикума пересобираются командой `python3 build/slides_doc.py` (исходники: `build/slides_doc_content.py`, `build/slides_doc_ch.py`).

Скрипт читает `build/pages/plan.py` (план 35 глав) и `build/pages/chNN.py` (тексты глав), собирает все страницы в один HTML и проверяет запрещённые слова. Чтобы открыть новую главу, добавьте `build/pages/chNN.py`.

## Что отличается от исходных материалов

- Общее время обучения: в учебном материале «20H общих + 60H специальных + 60H практики = 160H», но сумма равна 140H, поэтому здесь указано 40H общих из обзора Notion.
- Доля экономии по четырём документам: «в среднем около 75%» из учебного материала заменена на около 71% по сумме (простое среднее 72,5%).
- Название практических данных: «AI4I 2024» из учебного материала записано как «AI4I 2020» — публичное название оригинала (имя файла ai4i_2024_mini.csv оставлено прежним).
- Диапазоны глав по этапам следуют плану Notion (введение 1–4 · специальные 5–21 · практика 22–35).

## Лицензия

Текст · Ан Сансон (генеральный директор M-Robo) · CC BY-NC 4.0. Иллюстрации персонажей из набора персонажей лаборатории (без разрешения правообладателя повторное использование запрещено). three.js — лицензия MIT.

---

<a id="vi"></a>

# Phòng nghiên cứu AX Sản xuất

Phòng nghiên cứu giải thích dành cho nhân viên đang làm việc tại hiện trường sản xuất lần đầu tiếp cận **Khóa đào tạo giảng viên AX thực hành trong sản xuất có AI (trực tuyến)**.

- Trang web: https://adminmrobo.github.io/ax_for_product_lab/index.vi.html
- Tài liệu gốc: Thông báo khóa học trên Notion · trang thực hành từng chương và giáo án PDF đính kèm (định hướng, hướng dẫn AI, sổ bài tập prompt, harness, phân tích nút thắt, tiêu chuẩn báo cáo·phán định, phân tích dữ liệu buổi 1~4, tự động phán định chất lượng, hiểu ma trận nhầm lẫn, phương thức triển khai, v.v.), dữ liệu thực hành (AI4I 100 dòng, cán H-beam 1,500 dòng, 400 bình luận nhà nghỉ)
- Phong cách: sân khấu nhà máy 3D của Phòng nghiên cứu nhà máy thông minh (đổi nền trắng) + phòng nghiên cứu ban ngày của Viện nghiên cứu Machine Learning Python (hai đội · tiến sĩ · đấu đội)
- Kỹ năng áp dụng: `ai-lab-explainer-plain 1.6`
- Ngôn ngữ: tiếng Hàn

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Có thể thêm `?lang=en` vào cuối địa chỉ để mở thẳng bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/ax_for_product_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Cấu trúc

| Đường dẫn | Nội dung |
|---|---|
| `index.html` | Bản đồ phòng nghiên cứu — Campus 3D 35 chương, giới thiệu khóa học, bản đồ chương, kiểm tra tài liệu gốc |
| `chapters/ch01~ch34_*.html` | Trang giải thích chương 1~34 — tất cả dựa trên tài liệu bài giảng (34·35 là một trang) |
| `practice/index.html` | Trang cuối · Phòng luyện tập thực chiến — Nhà máy lỗi Pareto, Phòng kiểm tra Harness, Máy tính tự động hóa tài liệu |
| `slides/doc_automation.html` | Slide thực hành tự động hóa tài liệu 48 trang (Chương 12 nhật báo sản xuất · điểm kiểm tra · Chương 13 báo cáo chất lượng · hành động khắc phục · Chương 14 hướng dẫn công việc · SOP, bản học viên) — đi nhanh bằng `#ch12` `#ch13` `#ch14` |
| `assets/sf3d.js`, `assets/scenes.js` | Sân khấu 3D three.js và cảnh theo chương |
| `assets/vendor/three/` | Bản sao cục bộ three.js 0.170 (MIT) |
| `data/KG_00_registry.json` | Sổ đăng ký chỉ mục tri thức |

## Dựng lại

```bash
python3 build/build.py
```

Slide thực hành được tạo lại bằng `python3 build/slides_doc.py` (bản thảo: `build/slides_doc_content.py`, `build/slides_doc_ch.py`).

Đọc `build/pages/plan.py` (kế hoạch 35 chương) và `build/pages/chNN.py` (bản thảo chương) để tạo mọi trang thành HTML đơn và kiểm tra từ cấm. Để mở chương mới, chỉ cần thêm `build/pages/chNN.py`.

## Những điểm khác với tài liệu gốc

- Tổng thời gian đào tạo: giáo án ghi “chung 20H + chuyên 60H + thực hành 60H = 160H” nhưng tổng là 140H, nên đã đổi thành 40H chung theo tổng quan Notion.
- Tỷ lệ tiết kiệm tự động hóa bốn tài liệu: “trung bình khoảng 75%” trong giáo án đã đổi thành khoảng 71% theo tổng (trung bình đơn 72.5%).
- Tên dữ liệu thực hành: “AI4I 2024” trong giáo án đã đổi thành “AI4I 2020” là tên công khai gốc (tên tệp ai4i_2024_mini.csv giữ nguyên).
- Phạm vi chương theo giai đoạn tuân theo bảng kế hoạch Notion (Nhập môn 1~4 · Chuyên sâu 5~21 · Thực hành 22~35).

## Giấy phép

Nội dung · Ahn Sangsun (Giám đốc M-Robo Co., Ltd.) · CC BY-NC 4.0. Hình nhân vật là gói nhân vật của phòng nghiên cứu (không được tái sử dụng khi chưa có sự cho phép của tác giả). three.js theo giấy phép MIT.
