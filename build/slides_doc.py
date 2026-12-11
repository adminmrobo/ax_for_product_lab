#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 자동화 실습 슬라이드(챕터 12~14) — 학생용 배포판
   build/slides_doc_content.py(슬라이드 원고) → slides/doc_automation.html (한 파일, 캐릭터 그림 내장)
   사용: python3 build/slides_doc.py"""
import os, sys, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from build import sprite_b64, NAMES, BANNED  # noqa: E402
import slides_doc_content as C  # noqa: E402

E = html.escape
OUT = os.path.join(ROOT, 'slides', 'doc_automation.html')
COLOR = {'doc': '#7a3fd6', 'asst': '#c42a6e', 'fly': '#c93030', 'robo': '#0b7a86', 'sia': '#5a5a6e', 'moa': '#93651a'}
SPRITES = {}

def face(who, mood='smile', size=76, cls='pf'):
    key = who + '_' + mood
    k, uri = sprite_b64(key)
    if not uri: return ''
    SPRITES[k] = uri
    return '<img class="%s" data-k="%s" width="%d" height="%d" alt="" aria-hidden="true">' % (cls, k, size, size)

def talk(lines, cls=''):
    out = []
    for who, mood, text in lines:
        out.append('<div class="say">%s<div class="bub"><span class="who" style="background:%s">%s</span><p>%s</p></div></div>' % (
            face(who, mood), COLOR.get(who, '#555'), NAMES[who], text))
    return '<div class="talk %s">%s</div>' % (cls, ''.join(out))

def pts(items, title='핵심 포인트'):
    return '<div class="pts"><div class="pth">%s</div><ol>%s</ol></div>' % (title, ''.join('<li>%s</li>' % i for i in items))

def dlg(lines):
    out = []
    for who, mood, text in lines:
        out.append('<div class="say">%s<div class="bub"><span class="who" style="background:%s">%s</span><p>%s</p></div></div>' % (
            face(who, mood, 60), COLOR.get(who, '#555'), NAMES[who], text))
    return '<div class="dlg"><div class="pth">개념 이해 · 연구실 대화</div>%s</div>' % ''.join(out)

def copybox(title, text, kind='prompt'):
    return ('<div class="cbox %s"><div class="cbh"><b>%s</b><button type="button" class="cp">복사</button></div><pre>%s</pre></div>'
            % (kind, E(title), E(text.strip('\n'))))

def outbox(title, body):
    return '<div class="obox"><div class="cbh"><b>%s</b><span class="badge">예시 출력</span></div><div class="ob">%s</div></div>' % (E(title), body)

def render(slides):
    total = len(slides); secs = []
    for i, s in enumerate(slides, 1):
        sid = s.get('id', 's%d' % i)
        cls = 'sl ' + s.get('cls', '')
        tag = s.get('tag', '')
        chrome = '' if s.get('bare') else ('<div class="tag" style="--tc:%s">%s</div><div class="foot"><span>스마트 제조 · 문서 자동화 실습</span><span>%d / %d</span></div>' % (s.get('tc', '#1e55c8'), tag, i, total))
        h = ('<h2>%s</h2>' % s['title']) if s.get('title') else ''
        secs.append('<section class="%s" id="%s" data-dash="%s" aria-label="%d번 슬라이드">%s%s<div class="body">%s</div></section>' % (
            cls, sid, s.get('dash', ''), i, chrome, h, s['body']))
    return '\n'.join(secs)

CSS = r'''
:root{--bg:#fff;--panel:#f6f8fa;--panel2:#eef2f6;--rule:#d5dbe2;--text:#16212b;--muted:#5b6874;--gfp:#13733a;--eye:#c9302c;--amber:#a35c00;--info:#1e55c8;--teal:#0b7a86;
--font:"IBM Plex Sans KR","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",system-ui,sans-serif;--mono:ui-monospace,"Cascadia Mono",Consolas,"D2Coding",monospace}
*{box-sizing:border-box}html,body{margin:0;height:100%;background:#dfe5ec;font-family:var(--font);color:var(--text);overflow:hidden}
#stage{position:absolute;left:50%;top:50%;width:1280px;height:720px;transform-origin:center center}
.sl{position:absolute;inset:0;background:var(--bg);border-radius:6px;box-shadow:0 10px 40px rgba(22,33,43,.18);padding:64px 64px 54px;display:none;overflow:hidden}
.sl.on{display:block}
.sl h2{margin:0 0 14px;font-size:34px;line-height:1.3;letter-spacing:-.5px}
.sl h2 small{display:block;font-size:17px;color:var(--muted);font-weight:500;letter-spacing:0;margin-top:2px}
.body{font-size:19px;line-height:1.6}
.tag{position:absolute;left:64px;top:22px;font-size:14px;font-weight:700;color:var(--tc);display:flex;align-items:center;gap:8px}
.tag::before{content:"";width:22px;height:6px;border-radius:3px;background:var(--tc)}
.foot{position:absolute;left:64px;right:64px;bottom:16px;display:flex;justify-content:space-between;font-size:13px;color:var(--muted)}
.pf{image-rendering:pixelated;flex:none}
.talk{display:flex;flex-direction:column;gap:12px}
.say{display:flex;gap:14px;align-items:flex-start}
.say .bub{background:var(--panel);border:1px solid var(--rule);border-radius:16px;padding:10px 16px;position:relative;max-width:100%}
.say .bub::before{content:"";position:absolute;left:-9px;top:22px;border:8px solid transparent;border-right-color:var(--rule);border-left:0}
.say .bub p{margin:2px 0 0;font-size:19px;line-height:1.55}
.say .who{font-size:13px;font-weight:700;color:#fff;border-radius:99px;padding:1px 10px;display:inline-block}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.cols.c3{grid-template-columns:repeat(3,1fr);gap:20px}
.cols.w64{grid-template-columns:1.35fr 1fr}
.card{background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:16px 18px}
.card h3{margin:0 0 6px;font-size:21px}
.card p{margin:4px 0;font-size:17px;line-height:1.55}
.num{display:inline-grid;place-items:center;width:34px;height:34px;border-radius:50%;color:#fff;font-weight:700;font-size:17px;margin-right:8px;vertical-align:middle}
.pill{display:inline-block;border-radius:99px;padding:2px 12px;font-size:14px;font-weight:700;background:var(--panel2);border:1px solid var(--rule);margin:2px 4px 2px 0}
.big{font-size:44px;font-weight:800;letter-spacing:-1px}
.mut{color:var(--muted)}
.cbox,.obox{border:1px solid var(--rule);border-radius:12px;overflow:hidden;background:#fff}
.cbh{display:flex;justify-content:space-between;align-items:center;padding:7px 12px;background:var(--panel2);font-size:15px}
.cbox.prompt .cbh{background:#e6eefb}.cbox.data .cbh{background:#e7f5ec}
.cbox pre{margin:0;padding:12px 14px;font-family:var(--mono);font-size:14.5px;line-height:1.55;white-space:pre-wrap;max-height:470px;overflow:auto}
.cp{font:inherit;font-size:14px;font-weight:700;border:1px solid var(--info);background:#fff;color:var(--info);border-radius:8px;padding:2px 12px;cursor:pointer}
.cp.done{background:var(--gfp);border-color:var(--gfp);color:#fff}
.badge{font-size:13px;font-weight:700;color:#fff;background:#7a3fd6;border-radius:99px;padding:1px 10px}
.ob{padding:12px 16px;font-size:16px;line-height:1.55}
.ob table,.tbl table{border-collapse:collapse;width:100%;font-size:15px}
.ob th,.ob td,.tbl th,.tbl td{border:1px solid var(--rule);padding:5px 8px;text-align:left;vertical-align:top}
.ob th,.tbl th{background:var(--panel2)}
.mark{background:#fdf3e1;border-bottom:2px solid var(--amber)}
.bad{background:#fcebea;border-bottom:2px solid var(--eye)}
.ok{color:var(--gfp);font-weight:700}.ng{color:var(--eye);font-weight:700}
ul.chk{list-style:none;padding:0;margin:0}ul.chk li{padding:6px 0 6px 34px;position:relative;font-size:19px}
ul.chk li::before{content:"✓";position:absolute;left:4px;top:4px;width:22px;height:22px;border-radius:6px;background:var(--gfp);color:#fff;font-size:14px;display:grid;place-items:center}
/* 표지 */
.cover{background:linear-gradient(180deg,#fff 0%,#fff 58%,#eef4fb 100%)}
.cover .ttl{position:absolute;left:84px;top:96px;right:84px}
.cover .kick{font-size:18px;font-weight:700;color:var(--teal);letter-spacing:.5px}
.cover h1{font-size:58px;line-height:1.22;margin:12px 0 18px;letter-spacing:-1.5px}
.cover .ov{font-size:22px;line-height:1.6;color:#33414e;max-width:900px}
.cover .subj{display:inline-block;margin-top:22px;font-size:20px;font-weight:700;border:2px solid var(--text);border-radius:10px;padding:6px 18px}
.cover svg.line{position:absolute;left:0;right:0;bottom:0;width:100%;height:210px}
.cover .crew{position:absolute;right:70px;top:70px;display:flex;gap:6px}
/* 챕터 표지 */
.chcov{color:#fff}
.chcov .cn{font-size:120px;font-weight:800;line-height:1;opacity:.95;letter-spacing:-4px}
.chcov h1{font-size:48px;margin:6px 0 16px;letter-spacing:-1px}
.chcov .goal{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);border-radius:14px;padding:14px 20px;font-size:20px;line-height:1.6;max-width:780px}
.chcov .tag,.chcov .foot{color:#fff}.chcov .bub p{color:var(--text)}.chcov .tag::before{background:#fff}
/* 대시보드 */
.dash{background:#0f1b26;border-radius:16px;padding:16px;color:#dfe8f1}
.dash svg{display:block;width:100%}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px}
.kpi{background:#172838;border:1px solid #27425a;border-radius:10px;padding:8px 12px}
.kpi b{display:block;font-size:28px;color:#fff;font-variant-numeric:tabular-nums}.kpi span{font-size:13px;color:#9fb3c6}
.kpi.warn b{color:#ffb347}.kpi.alarm b{color:#ff6b6b}
/* 흐름 */
.flow{display:flex;gap:10px;align-items:stretch}
.flow .st{flex:1;background:var(--panel);border:1px solid var(--rule);border-radius:14px;padding:14px;text-align:center;position:relative}
.flow .st:not(:last-child)::after{content:"▶";position:absolute;right:-17px;top:50%;transform:translateY(-50%);color:var(--muted);font-size:16px;z-index:2}
.flow .st b{display:block;font-size:20px;margin:6px 0 4px}.flow .st span{font-size:15px;color:var(--muted);line-height:1.45;display:block}
.flow .st .ic{font-size:30px}
/* 퀴즈 */
.quiz .q{font-weight:700;margin:4px 0 8px}
.quiz button.o{font:inherit;font-size:17px;display:block;width:100%;text-align:left;margin:6px 0;padding:8px 14px;border-radius:10px;border:1px solid var(--rule);background:#fff;cursor:pointer}
.quiz button.o.y{background:#e7f5ec;border-color:var(--gfp)}.quiz button.o.n{background:#fcebea;border-color:var(--eye)}
.quiz .why{font-size:16px;color:var(--muted);min-height:24px}
/* 조작부 */
#ui{position:fixed;right:14px;top:10px;opacity:.55;display:flex;gap:6px;align-items:center;z-index:9;font-size:13px}
#ui:hover{opacity:1}#ui button,#ui select{font:inherit;font-size:13px;border:1px solid var(--rule);background:rgba(255,255,255,.95);border-radius:8px;padding:4px 10px;cursor:pointer}
#bar{position:fixed;left:0;top:0;height:4px;background:var(--gfp);z-index:9;transition:width .2s}

/* v2: 밀도 · 정돈 */
.sl.on{display:flex;flex-direction:column}
.sl{padding:60px 56px 46px}
.sl h2{font-size:31px;padding-bottom:10px;border-bottom:2px solid var(--panel2);margin-bottom:16px}
.sl h2 small{font-size:16px}
.body{flex:1;min-height:0;display:flex;flex-direction:column;font-size:20px}
.body>.cols,.body>.grow{flex:1;min-height:0}
.cols{align-items:stretch}
.cols>div{display:flex;flex-direction:column;gap:12px;min-height:0}
.cols>.card,.cols>.cbox,.cols>.obox,.card.fill{min-height:0}
.cols>div>.card:last-child{flex:1}
.xt h3{font-size:18px;margin-bottom:6px}table.xtab{border-collapse:collapse;width:100%}table.xtab th,table.xtab td{border-bottom:1px solid var(--rule);padding:4px 7px;text-align:left;font-size:15.5px;line-height:1.45;vertical-align:top}table.xtab th{background:var(--panel2);font-size:14px}
.card h3{font-size:20px;margin-bottom:8px}.card{padding:14px 18px}.card p{font-size:18px}
.cbox,.obox{display:flex;flex-direction:column;min-height:0}
.cbox pre{flex:1;max-height:none;font-size:15.5px;line-height:1.5}
.ob{flex:1;font-size:17px;overflow:auto}.ob table{font-size:16px}.ob th,.ob td{padding:6px 9px}
.pts{background:#f3f6fb;border:1px solid #c9d6e8;border-left:6px solid var(--info);border-radius:12px;padding:14px 18px}
.pth{font-size:14px;font-weight:700;color:var(--info);letter-spacing:.3px;margin-bottom:6px;text-transform:uppercase}
.pts ol{margin:0;padding-left:22px}.pts li{font-size:19px;line-height:1.55;margin:7px 0}
.dlg{background:#faf8fd;border:1px solid #ddd2ee;border-left:6px solid #7a3fd6;border-radius:12px;padding:14px 16px;display:flex;flex-direction:column;gap:10px}
.dlg .pth{color:#7a3fd6}
.dlg .say .bub{background:#fff}.dlg .say .bub p{font-size:18px}
table.kv{border-collapse:collapse;width:100%}table.kv th,table.kv td{border-bottom:1px solid var(--rule);padding:6px 8px;text-align:left;vertical-align:top;font-size:17px;line-height:1.5}
table.kv th{width:30%;color:var(--muted);font-weight:700;white-space:nowrap}
ol.big-ol{margin:0;padding-left:26px}ol.big-ol li{font-size:20px;line-height:1.6;margin:10px 0}
.strip{margin-top:14px;background:var(--panel2);border-radius:10px;padding:10px 16px;font-size:17px}
.crewline{margin-top:auto;display:flex;align-items:center;gap:8px;font-size:16px;color:var(--muted);border-top:1px dashed var(--rule);padding-top:10px}
.tbl{font-size:16px}.tbl th,.tbl td{padding:8px 10px}
.flow .st{padding:16px 12px}.flow .st b{font-size:20px;margin-top:8px}.flow .st span{font-size:16px}
.chcov{padding:56px}
.chcov .goal{font-size:20px}
.agenda{background:rgba(255,255,255,.96);color:var(--text);border-radius:16px;padding:20px 24px;box-shadow:0 10px 30px rgba(0,0,0,.18)}
.agenda h3{margin:0 0 8px;font-size:20px}.agenda table{border-collapse:collapse;width:100%}
.agenda th,.agenda td{border-bottom:1px solid var(--rule);padding:9px 6px;text-align:left;font-size:17px}.agenda th{width:96px;color:var(--muted);white-space:nowrap}
.dash{flex:none}
.quiz .qi{margin-bottom:12px}

@media print{html,body{overflow:visible;background:#fff}#ui,#bar{display:none}#stage{position:static;transform:none!important;width:auto;height:auto}
 .sl{display:block!important;position:relative;width:1280px;height:720px;page-break-after:always;box-shadow:none;border-radius:0}@page{size:1280px 720px;margin:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
'''

JS = r'''
(function(){
var S=[].slice.call(document.querySelectorAll('.sl')),st=document.getElementById('stage'),cur=0,bar=document.getElementById('bar'),pg=document.getElementById('pg');
[].forEach.call(document.querySelectorAll('img[data-k]'),function(im){im.src=SP[im.dataset.k];});
function fit(){var k=Math.min(innerWidth/1300,innerHeight/740);st.style.transform='translate(-50%,-50%) scale('+k+')';}
addEventListener('resize',fit);fit();
var running=null;
function go(i,push){i=Math.max(0,Math.min(S.length-1,i));if(S[cur])S[cur].classList.remove('on');
 if(running&&running.stop)running.stop();running=null;cur=i;var s=S[i];s.classList.add('on');
 bar.style.width=((i+1)/S.length*100)+'%';pg.textContent=(i+1)+' / '+S.length;
 var d=s.dataset.dash;if(d&&window.DASH&&DASH[d]){running=DASH[d](s);}
 if(push!==false)history.replaceState(null,'','#'+s.id);}
function fromHash(){var h=location.hash.slice(1);if(!h)return 0;if(/^\d+$/.test(h))return +h-1;var el=document.getElementById(h);return el?S.indexOf(el.closest('.sl')):0;}
addEventListener('keydown',function(e){if(e.target.closest&&e.target.closest('select'))return;
 if(['ArrowRight','PageDown',' ','Enter'].indexOf(e.key)>=0){e.preventDefault();go(cur+1);}
 else if(['ArrowLeft','PageUp','Backspace'].indexOf(e.key)>=0){e.preventDefault();go(cur-1);}
 else if(e.key==='Home')go(0);else if(e.key==='End')go(S.length-1);});
var tx=null;addEventListener('touchstart',function(e){tx=e.touches[0].clientX;},{passive:true});
addEventListener('touchend',function(e){if(tx===null)return;var dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>50)go(cur+(dx<0?1:-1));tx=null;});
document.getElementById('prev').onclick=function(){go(cur-1);};document.getElementById('next').onclick=function(){go(cur+1);};
var jp=document.getElementById('jump');jp.onchange=function(){var el=document.getElementById(jp.value);if(el)go(S.indexOf(el));jp.selectedIndex=0;};
document.addEventListener('click',function(e){var b=e.target.closest('.cp');if(!b)return;var t=b.closest('.cbox').querySelector('pre').textContent;
 function ok(){b.textContent='복사됨';b.classList.add('done');setTimeout(function(){b.textContent='복사';b.classList.remove('done');},1600);}
 if(navigator.clipboard)navigator.clipboard.writeText(t).then(ok,function(){fb();});else fb();
 function fb(){var ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok();}catch(_){}ta.remove();}});
document.addEventListener('click',function(e){var b=e.target.closest('.quiz button.o');if(!b)return;var q=b.closest('.qi');
 [].forEach.call(q.querySelectorAll('button.o'),function(x){x.classList.remove('y','n');});b.classList.add(b.dataset.a==='1'?'y':'n');q.querySelector('.why').textContent=(b.dataset.a==='1'?'맞아요. ':'다시 보세요. ')+q.dataset.why;});
addEventListener('hashchange',function(){go(fromHash(),false);});
go(fromHash(),false);
})();
'''

def page(slides, dash_js):
    body = render(slides)
    for w in BANNED:
        if w in body:
            raise SystemExit('금지어 발견: ' + w)
    if '준비 중' in body: raise SystemExit('금지 표기: 준비 중')
    jumps = ''.join('<option value="%s">%s</option>' % (s['id'], s['jump']) for s in slides if s.get('jump'))
    return ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>%s</title><meta name="description" content="%s"><style>%s</style></head><body>'
            '<div id="bar"></div><div id="stage">%s</div>'
            '<div id="ui"><select id="jump" aria-label="바로 가기"><option>바로 가기</option>%s</select><button id="prev" aria-label="이전">◀</button><span id="pg"></span><button id="next" aria-label="다음">▶</button></div>'
            '<script>var SP=%s;</script><script>%s</script><script>%s</script></body></html>') % (
        E(C.TITLE), E(C.DESC), CSS, body, jumps, json.dumps(SPRITES), dash_js, JS)

def main():
    slides = C.slides(dict(face=face, talk=talk, copybox=copybox, outbox=outbox, pts=pts, dlg=dlg))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(page(slides, C.DASH_JS))
    print('slides:', len(slides), '→', os.path.relpath(OUT, ROOT), '%.0f KB' % (os.path.getsize(OUT) / 1024))

if __name__ == '__main__':
    main()
