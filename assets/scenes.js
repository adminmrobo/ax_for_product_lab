// 제조 AX 연구실 · 3D 장면 — 챕터마다 다른 작업대 (흰 배경 공장)
import { P, processLine, wall } from './sf3d.js';

const COL = { '도입': '#1e55c8', '특화': '#0b7a86', '실습': '#a35c00' };
function hudButtons(stage, items, onPick, start = 0) {
  const h = stage.querySelector('#hud2'); if (!h) return;
  h.innerHTML = '';
  items.forEach((t, i) => { const b = document.createElement('button'); b.className = 'bt'; b.type = 'button'; b.textContent = t; b.onclick = () => { h.querySelectorAll('.bt').forEach(x => x.classList.remove('on')); b.classList.add('on'); onPick(i); }; h.appendChild(b); });
  h.children[start] && h.children[start].classList.add('on');
}
const sign = (api, text, x, z, col, size = 1) => api.label(text, { x, y: 4.6, z, size, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: col });

export const scenes = {

  // 첫 화면 · 35챕터 공장 캠퍼스 (도입 → 특화 → 실습)
  hub: {
    opts: { cam: [0, 25, 29], target: [0, 0, 1], maxD: 70, ground: 64 },
    async build(api, stage) {
      const C = window.CHAPS || [];
      wall(api, { title: '제조 AX 연구실 — 35챕터 공장 캠퍼스', len: 60, z: -12 });
      const rows = { '도입': 8, '특화': 1, '실습': -6 };
      const groups = { '도입': [], '특화': [], '실습': [] };
      C.forEach(c => groups[c.stage].push(c));
      const pos = [];
      Object.entries(groups).forEach(([st, list]) => {
        const z = rows[st], gap = 2.45, x0 = -(list.length - 1) * gap / 2;
        api.box(list.length * gap + 1.2, .12, 3.2, st === '도입' ? '#d9e4f7' : st === '특화' ? '#d6ecee' : '#f3e5d1', { x: 0, z, y: .06, shadow: false });
        api.label(st + ' 단계 · 챕터 ' + list[0].num + '~' + list[list.length - 1].num, { x: x0 + 2.2, y: .7, z: z + 2.1, size: .7, bg: 'rgba(255,255,255,.96)', color: '#16212b', border: COL[st] });
        list.forEach((c, i) => {
          const x = x0 + i * gap; pos.push([x, z]);
          const tip = `<b>챕터 ${c.num} · ${c.title}</b><br>${c.stage} · ${c.kind}<br>${c.built ? '해설 열림 — 누르면 이동' : '준비 중'}`;
          const go = () => { location.href = c.href; };
          if (c.built) {
            api.box(1.8, 1.9, 1.8, '#ffffff', { x, z, tip, onClick: go });
            api.box(1.82, .35, 1.82, COL[c.stage], { x, z, y: 1.75, m: { emissive: COL[c.stage], emissiveIntensity: .35 } });
            api.box(1, .55, .05, '#5ee39c', { x, z: z + .93, y: 1.05, m: { emissive: '#5ee39c', emissiveIntensity: .6 } });
            api.label(`${c.num} ${c.title.replace(/ — .*/, '').slice(0, 12)}`, { x, y: 3.1 + (c.n % 2) * .9, z, size: .72, bg: 'rgba(255,255,255,.96)', color: '#16212b', border: COL[c.stage], onClick: go, tip });
          } else {
            api.box(1.4, .9, 1.4, '#c9d3da', { x, z, tip, onClick: go });
            api.label(c.num, { x, y: 1.5, z, size: .45, bg: 'none', color: '#5b6874' });
          }
        });
      });
      // 챕터 순서를 따라 흐르는 상자
      const tokens = []; for (let k = 0; k < 8; k++) { const t = api.box(.45, .35, .45, '#f1b646', { y: .35 }); t.userData.u = k / 8; tokens.push(t); }
      const n = pos.length - 1;
      api.tick((t, dt) => tokens.forEach(m => { m.userData.u = (m.userData.u + (dt > 0 && dt < 1 ? dt : 0) * .012) % 1; const f = m.userData.u * n, i = Math.min(n - 1, Math.floor(f)), r = f - i; const a = pos[i], b = pos[i + 1]; if (!a || !b) return; m.position.x = a[0] + (b[0] - a[0]) * r; m.position.z = a[1] + 1.3 + (b[1] - a[1]) * r; }));
      // 실전 연습장 건물
      P.packer(api, { x: 22, z: -6, tip: '<b>마지막 장 · 실전 연습장</b><br>누르면 이동', onClick: () => { location.href = 'practice/index.html'; } });
      api.label('★ 실전 연습장', { x: 23, y: 3.4, z: -6, size: .8, bg: 'rgba(255,255,255,.96)', color: '#16212b', border: '#9b3fb5', onClick: () => { location.href = 'practice/index.html'; } });
      await api.chars([{ key: 'doctor', x: -6, z: 12, pose: 'wave', tip: '박사 · 심판', unit: 2.3 }, { key: 'haru', x: -3.6, z: 12.2, pose: 'wave', tip: '조수 하루', unit: 2.2 }, { key: 'fruitfly', x: 3.6, z: 12, pose: 'think', tip: '초파리 연구원', unit: 2.1 }, { key: 'jupanbot', x: 6.2, z: 12, pose: 'cheer', tip: '주판봇', unit: 2.2 }]);
    }
  },

  // 챕터 1 · 160시간 지도 — 세 단계 단상과 네 가지 산출물
  ch01: {
    opts: { cam: [0, 16, 22], target: [0, 1.5, 0], maxD: 50 },
    async build(api, stage) {
      wall(api, { title: '160시간 지도 — 도입 · 특화 · 실습', len: 44, z: -8 });
      const S = [['공통 40H\n(온라인 선수학습)', 40, '#1e55c8', -9], ['특화 60H', 60, '#0b7a86', 0], ['실습 60H', 60, '#a35c00', 9]];
      S.forEach(([t, h, c, x]) => { const H = h / 20; api.box(6, H, 4, c, { x, z: -1, tip: `<b>${t.replace('\n', ' ')}</b><br>높이는 시간에 비례` }); api.label(t, { x, y: H + 1.6, z: -1, size: t.includes('\n') ? 1.4 : .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c }); });
      const O = [['출강 커리큘럼', -9], ['교안', -3], ['실습 데이터셋', 3], ['Demo Day', 9]];
      O.forEach(([t, x], i) => { const b = api.box(1.6, 1.2, 1.6, '#f1b646', { x, z: 5, tip: `<b>산출물 ${i + 1}</b><br>${t}` }); api.label(t, { x, y: 2.2, z: 5, size: .55 }); api.tick(tt => { b.position.y = .6 + .08 * Math.sin(tt * 2 + i); }); });
      await api.chars([{ key: 'doctor', x: -2.5, z: 8.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: 0, z: 8.7, pose: 'think', tip: '조수 하루', unit: 2.1 }, { key: 'moa', x: 2.5, z: 8.5, pose: 'cheer', tip: '인턴 모아', unit: 2 }]);
    }
  },

  // 챕터 2 · AI 지도 — 포함관계 고리 네 개
  ch02: {
    opts: { cam: [0, 20, 20], target: [0, 0, 0], maxD: 50 },
    async build(api, stage) {
      const R = [['인공지능', 9, '#c7d8f5', .3], ['머신러닝', 6.6, '#9fc3ea', .6], ['딥러닝', 4.3, '#6fa3dd', .9], ['생성형 AI', 2.1, '#f1b646', 1.2]];
      const rings = R.map(([t, r, c, h], i) => { const m = api.cyl(r, h, c, { x: 0, z: 0, seg: 48, tip: `<b>${t}</b><br>${['사람의 판단을 흉내 내는 모든 시도 (규칙 기반 포함)', '사람이 정해 준 특징을 보고 데이터에서 규칙을 찾는다', '특징까지 스스로 찾아내며 규칙을 찾는다', '딥러닝 안의 한 갈래 — 새 결과물을 만들어 낸다'][i]}` }); api.label(t, { x: -r + .9, y: h + 1.1, z: r * .55, size: .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#1e55c8' }); return m; });
      const ex = [['설비 알람 조건식', 7.6, 0], ['불량 예측 모델', 5.4, 1], ['이미지 결함 검출', 3.2, 2], ['보고서 초안 챗봇', 0, 3]];
      ex.forEach(([t, r, k], i) => { const a = -.6 - i * .35; const x = Math.cos(a) * r, z = Math.sin(a) * r * -1; api.box(.8, .8, .8, '#ffffff', { x, z, y: R[k][3] + .4, tip: `<b>${t}</b><br>→ ${R[k][0]}` }); });
      let sel = -1; hudButtons(stage, ['모두 보기', '인공지능', '머신러닝', '딥러닝', '생성형 AI'], i => { sel = i - 1; rings.forEach((m, j) => { m.material = api.mat(sel < 0 || j === sel ? R[j][2] : '#e6ebef'); }); });
      await api.chars([{ key: 'doctor', x: -10, z: 7, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: 10, z: 7, pose: 'think', tip: '조수 하루', unit: 2.1 }]);
    }
  },

  // 챕터 5 · 1년 기록의 네 국면 — 문 네 개를 지나는 길
  ch05: {
    opts: { cam: [0, 15, 22], target: [0, 1, 0], maxD: 50 },
    async build(api, stage) {
      wall(api, { title: 'AX 프로젝트 1년 — 네 국면', len: 44, z: -8 });
      const G = [['1국면 기대', '#13733a'], ['2국면 마찰', '#a35c00'], ['3국면 정체', '#c9302c'], ['4국면 정리', '#5b6874']];
      api.box(32, .1, 2.4, '#c9d3da', { x: 0, z: 0, y: .05, shadow: false });
      const lamps = G.map(([t, c], i) => { const x = -12 + i * 8; P.gate(api, { x, z: 0, color: c, tip: `<b>${t}</b>` }); api.label(t, { x, y: 4, z: 0, size: .75, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c }); return x; });
      const walker = api.box(.7, .7, .7, '#1e55c8', { y: .45 });
      api.tick(t => { const u = (t * .06) % 1; walker.position.x = -15 + 30 * u; });
      P.panel(api, { x: -14, z: 4, tip: '<b>숫자에서 시작</b><br>주 10시간 → 3시간 같은 목표 숫자' });
      P.sensor(api, { x: 14, z: 4, tip: '<b>2~4주 파일럿</b><br>작게 시험하고 넓힌다', color: '#5ee39c' });
      await api.chars([{ key: 'doctor', x: -3, z: 5.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'fruitfly', x: 0, z: 5.8, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 3, z: 5.5, pose: 'idle', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 챕터 6 · 하네스 5단계 라인 + 불량 파레토 막대
  ch06: {
    opts: { cam: [2, 17, 24], target: [0, 1, -1], maxD: 55 },
    async build(api, stage) {
      wall(api, { title: '하네스 공정 — 러프 지시에서 원샷 호출까지', len: 44, z: -10 });
      processLine(api, [
        { type: 'panel', name: '러프 지시', tip: '목적·독자·형식만 적어 첫 초안' },
        { type: 'sensor', name: '피드백 3축', tip: '형식·내용·톤을 0~5점으로' },
        { type: 'cnc', name: '개선 4요소', tip: '역할·제약·예시·트리거' },
        { type: 'rack', name: '스킬 저장', tip: '제목·태그·본문·입력형식' },
        { type: 'robot', name: '원샷 호출', tip: '30분 → 5분' },
      ], { z: 2, x0: -16, items: 8, colors: ['#c9d3da', '#f1b646', '#82b8ff', '#5ee39c'] });
      const D = [['스크래치', 23], ['찍힘', 12], ['치수불량', 10], ['이물질', 7], ['미조립', 3]];
      let cum = 0; const x0 = 4;
      D.forEach(([t, v], i) => { cum += v; const h = v / 4; api.box(1.3, h, 1.3, i < 3 ? '#c9302c' : '#c9d3da', { x: x0 + i * 1.8, z: -5, tip: `<b>${t}</b> ${v}개<br>누적 ${(100 * cum / 55).toFixed(1)}%` }); api.label(`${t} ${v}`, { x: x0 + i * 1.8, y: h + .8, z: -5, size: .45 }); });
      api.label('불량 55개 파레토 (빨강 = 누적 80%를 넘기는 데 필요한 세 유형)', { x: x0 + 3.6, y: 7.4, z: -5, size: .55, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: '#c9302c' });
      await api.chars([{ key: 'doctor', x: -8, z: 6.5, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'haru', x: -5.5, z: 6.7, pose: 'think', tip: '조수 하루', unit: 2.1 }, { key: 'jupanbot', x: 9, z: 4, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 실전 연습장 · 세 무대
  practice: {
    opts: { cam: [0, 13, 17], target: [0, 1, 0], maxD: 50 },
    async build(api, stage) {
      wall(api, { title: '실전 연습장 — 세 개의 무대', len: 44, z: -8 });
      const M = [['① 파레토 불량 공장', -11, '#c9302c', '#pareto'], ['② 하네스 점검실', 0, '#0b7a86', '#harness'], ['③ 문서 자동화 계산기', 11, '#1e55c8', '#docs']];
      M.forEach(([t, x, c, h]) => { api.box(8, .2, 6, '#ffffff', { x, z: 0, y: .1, tip: `<b>${t}</b><br>누르면 이 무대로`, onClick: () => { location.hash = h; } }); api.label(t, { x, y: 4.6, z: 0, size: .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c, onClick: () => { location.hash = h; } }); });
      [6, 4, 3, 2, 1].forEach((v, i) => api.box(.8, v * .5, .8, i < 3 ? '#c9302c' : '#c9d3da', { x: -14 + i * 1.3, z: 0 }));
      P.cnc(api, { x: 0, z: 0, tip: '하네스 점검' }); P.panel(api, { x: 11, z: 0, tip: '문서 자동화' }); P.packer(api, { x: 12, z: -1.5 });
      await api.chars([{ key: 'doctor', x: -4, z: 5, pose: 'wave', tip: '박사', unit: 2.1 }, { key: 'haru', x: -1.5, z: 5.2, pose: 'idle', tip: '조수 하루', unit: 2 }, { key: 'fruitfly', x: 1.5, z: 5, pose: 'think', tip: '초파리 연구원', unit: 2 }, { key: 'jupanbot', x: 4, z: 5, pose: 'cheer', tip: '주판봇', unit: 2.1 }]);
    }
  },

  // 준비 중인 챕터 · 공사 중 작업대
  slot: {
    opts: { cam: [0, 13, 18], target: [0, 1, 0], maxD: 40 },
    async build(api, stage) {
      const st = stage.dataset.stage || '특화', c = COL[st] || '#0b7a86';
      wall(api, { title: `챕터 ${stage.dataset.num ? +stage.dataset.num : ''} · 준비 중`, len: 28, z: -7 });
      const prop = { '도입': 'panel', '특화': 'cnc', '실습': 'sensor' }[st] || 'cnc';
      P[prop](api, { x: 0, z: -1, tip: `<b>${stage.dataset.title || ''}</b><br>${st} 단계 · 강의 자료를 기다리는 중` });
      for (let i = 0; i < 6; i++) api.box(.5, .8, .5, i % 2 ? '#f1b646' : '#16212b', { x: -6 + i * 2.4, z: 3 });
      api.box(14, .12, .12, '#f1b646', { x: 0, z: 3, y: .9 });
      P.forklift(api, { x: 6, z: 0, tip: '자재를 옮기는 중' });
      api.label(stage.dataset.title || '준비 중', { x: 0, y: 4.4, z: -1, size: .8, bg: 'rgba(255,255,255,.95)', color: '#16212b', border: c });
      await api.chars([{ key: 'jupanbot', x: -3, z: 5, pose: 'hold', tip: '주판봇', unit: 2.1 }, { key: 'doctor', x: 0, z: 5.3, pose: 'explain', tip: '박사', unit: 2.2 }, { key: 'x3', x: 3, z: 5, pose: 'wave', tip: 'X3', unit: 1.9 }]);
    }
  },
};
