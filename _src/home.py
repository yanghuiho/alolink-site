"""알로링크 홈페이지 만들기:  python3 _src/home.py
앱을 넣을 때: _src/site.json 의 "apps" 에 한 묶음 더하고 다시 돌리면 첫 화면 목록·앱 소개 페이지(apps/이름.html)·사이트맵이 함께 생긴다.
  {"id":"영문이름","name":"앱 이름","line":"한 줄 설명","icon":"img/아이콘.webp","about":["문단","문단"],
   "shots":["img/화면1.webp"],"store":"https://play.google.com/…","privacy":"폴더/privacy.html","terms":"폴더/terms.html","open":true}
"open" 이 true 인 것만 나온다. 공개 저장소이므로 공개 전 앱은 이 파일에도 적지 않는다.
글을 바꾸면 글꼴(fonts/home.woff2, 쓰는 글자만 담아 가볍게)도 여기서 다시 만든다. 처리방침·약관 폴더는 건드리지 않는다."""
import json, os, re, html, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(root, '_src/site.json'))); E = html.escape
APPS = [a for a in C['apps'] if a.get('open')]; MAIL = C['mail']

SITE_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "알로링크", "alternateName": ["ALOLINK", "알로링크 ALOLINK"], "url": C['url'] + '/'}, ensure_ascii=False) + '</script>'

def page(title, desc, body, path, on='', up='', js=()):
    cur = lambda k: ' aria-current="page"' if k == on else ''
    canon = C['url'] + '/' + ('' if path == 'index.html' else path)
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:type" content="website"><meta property="og:site_name" content="ALOLINK"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{C['url']}/img/og.png"><meta name="theme-color" content="#0B0A1F">{SITE_LD if path == 'index.html' else ''}
<link rel="icon" href="{up}img/orb-s.webp"><link rel="preload" href="{up}fonts/home.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{up}home.css"></head><body>
<a class="skip" href="#main">본문으로 바로 가기</a>
<header><div class="in"><a class="word" href="/"><i></i>ALOLINK</a><nav aria-label="메뉴"><a class="opt" href="/#why">하는 일</a><a href="/#apps"{cur('apps')}>서비스</a><a href="{up}help.html"{cur('help')}>도움말</a><a href="{up}help.html#ask">문의</a></nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="in"><a class="word" href="/"><i></i>ALOLINK</a><span>알로링크</span><div class="r"><a href="mailto:{MAIL}">{MAIL}</a><a href="{up}help.html#policy">약관과 처리방침</a></div>{f'<p class="biz">{E(C["biz"])}</p>' if C['biz'] else ''}</div></footer>
{''.join(f'<script src="{up}{j}" defer></script>' for j in js)}
</body></html>
'''

if APPS:
    apps = '<h2>알로링크 서비스</h2><div class="apps">' + ''.join(f'<article class="app"><img src="{E(a["icon"])}" alt="" loading="lazy"><div><h3>{E(a["name"])}</h3><p>{E(a["line"])}</p></div><a class="btn" href="apps/{a["id"]}.html" aria-label="{E(a["name"])} 자세히 보기">자세히 보기</a></article>' for a in APPS) + '</div>'
else:
    apps = f'''<div class="soon"><h2>첫 서비스를<br>준비하고 있습니다</h2><div><p>충분히 써 보고, 권해도 되겠다 싶을 때 이 자리에서 소개하겠습니다.</p><a class="btn" href="help.html?t=news#ask">출시 소식 받기</a></div></div>'''

HOME = f'''<section class="hero"><div class="orb" aria-hidden="true"><canvas></canvas></div><div class="in">
<h1>소중한 것을<br>잇는 기술</h1>
<p>사람과 동물을 안전하게 잇고, 하루를 편하게 하고, 어제보다 나은 나를 돕습니다. 알로링크는 그런 휴대폰 서비스를 만듭니다.</p>
<div class="row"><a class="btn pri" href="#why">하는 일 보기</a><a class="btn" href="help.html#ask">문의하기</a></div></div></section>

<section class="link" id="why"><div class="in"><h2>생명을 잇고 지킵니다</h2><p>떨어져 있어도 서로 닿아 있게, 필요한 순간에 빨리 닿도록 돕습니다. 사람도, 함께 사는 동물도 똑같이 소중한 가족입니다.</p>
<div class="wide"><svg viewBox="0 0 1240 420" role="img" aria-label="서로 빛으로 이어진 사람들과 강아지"><defs><radialGradient id="o" cx=".34" cy=".28" r=".85"><stop offset="0" stop-color="#C5B4FA"/><stop offset=".5" stop-color="#6F58B8"/><stop offset="1" stop-color="#231A5C"/></radialGradient><linearGradient id="w"><stop offset="0" stop-color="#C9BBFF"/><stop offset="1" stop-color="#FFD3B5"/></linearGradient></defs><g fill="none" stroke="url(#w)" stroke-width="3" stroke-linecap="round"><path d="M170 250C300 90 420 110 540 210S820 330 900 150 1040 160 1090 270"/><path d="M170 250C330 390 420 330 540 210" opacity=".45"/><path d="M540 210C690 60 800 70 900 150" opacity=".45"/></g><g transform="translate(170 250)"><circle r="79" fill="#C9BBFF" opacity=".1"/><circle r="62" fill="url(#o)"/><g transform="scale(1.24)" fill="#FFF4E2"><circle cy="-13" r="12"/><path d="M-23 27c0-15 10-23 23-23s23 8 23 23z"/></g></g><g transform="translate(540 210)"><circle r="118" fill="#C9BBFF" opacity=".1"/><circle r="92" fill="url(#o)"/><g transform="scale(1.84)" fill="#FFF4E2"><circle cy="-13" r="12"/><path d="M-23 27c0-15 10-23 23-23s23 8 23 23z"/></g></g><g transform="translate(900 150)"><circle r="69" fill="#C9BBFF" opacity=".1"/><circle r="54" fill="url(#o)"/><g transform="scale(1.08)" fill="#FFF4E2"><circle cy="-13" r="12"/><path d="M-23 27c0-15 10-23 23-23s23 8 23 23z"/></g></g><g transform="translate(1090 270)"><circle r="95" fill="#C9BBFF" opacity=".1"/><circle r="74" fill="url(#o)"/><g transform="scale(1.48)" fill="#FFF4E2"><path d="M-21-15c-9-1-13 9-10 19 1 4 6 5 8 1l4-8z"/><path d="M21-15c9-1 13 9 10 19-1 4-6 5-8 1l-4-8z"/><path d="M0-21c14 0 21 9 21 22S12 24 0 24-21 14-21 1-14-21 0-21z"/><g fill="#3A2C7C"><circle cx="-8" cy="-2" r="2.8"/><circle cx="8" cy="-2" r="2.800"/><ellipse cy="8" rx="5" ry="3.600"/></g></g></g></svg></div><div class="tall"><svg viewBox="0 0 360 330" role="img" aria-label="서로 빛으로 이어진 사람들과 강아지"><g fill="none" stroke="url(#w)" stroke-width="2.500" stroke-linecap="round"><path d="M70 90C120 30 180 60 200 130S250 250 290 240"/><path d="M200 130C160 200 130 250 85 255" /><path d="M70 90C40 160 50 210 85 255" opacity=".45"/></g><g transform="translate(70 90)"><circle r="46" fill="#C9BBFF" opacity=".1"/><circle r="36" fill="url(#o)"/><g transform="scale(0.72)" fill="#FFF4E2"><circle cy="-13" r="12"/><path d="M-23 27c0-15 10-23 23-23s23 8 23 23z"/></g></g><g transform="translate(200 130)"><circle r="69" fill="#C9BBFF" opacity=".1"/><circle r="54" fill="url(#o)"/><g transform="scale(1.08)" fill="#FFF4E2"><circle cy="-13" r="12"/><path d="M-23 27c0-15 10-23 23-23s23 8 23 23z"/></g></g><g transform="translate(85 255)"><circle r="44" fill="#C9BBFF" opacity=".1"/><circle r="34" fill="url(#o)"/><g transform="scale(0.68)" fill="#FFF4E2"><circle cy="-13" r="12"/><path d="M-23 27c0-15 10-23 23-23s23 8 23 23z"/></g></g><g transform="translate(286 240)"><circle r="59" fill="#C9BBFF" opacity=".1"/><circle r="46" fill="url(#o)"/><g transform="scale(0.92)" fill="#FFF4E2"><path d="M-21-15c-9-1-13 9-10 19 1 4 6 5 8 1l4-8z"/><path d="M21-15c9-1 13 9 10 19-1 4-6 5-8 1l-4-8z"/><path d="M0-21c14 0 21 9 21 22S12 24 0 24-21 14-21 1-14-21 0-21z"/><g fill="#3A2C7C"><circle cx="-8" cy="-2" r="2.8"/><circle cx="8" cy="-2" r="2.800"/><ellipse cy="8" rx="5" ry="3.600"/></g></g></g></svg></div></div></section>

<section class="two band"><div class="in">
<div><div class="scene"><div class="ln"><span>날짜와 시간</span><span>자동으로 넣음</span></div><div class="ln"><span>장소</span><span>자동으로 넣음</span></div><div class="ask"><b>누구에게 알릴까요?</b><div>이것만 정하면 끝납니다.</div></div></div><h2>사람을 편하게 합니다</h2><p>저절로 될 수 있는 일은 저절로 되게 만듭니다. 사람은 정말 정해야 할 것만 정하면 됩니다.</p></div>
<div><div class="scene grow" role="img" aria-label="월요일부터 일요일까지 조금씩 자라는 구슬 일곱 개">{''.join(f'<span><i style="width:{22+i*13}%;margin-bottom:{i*i*3.2:.0f}px"></i>{d}</span>' for i,d in enumerate('월화수목금토일'))}</div><h2>나를 키우고 돌봅니다</h2><p>배우고, 쉬고, 몸과 마음을 챙기는 일. 무리하지 않는 작은 하루가 쌓여 어제보다 나아지도록 곁에서 돕습니다.</p></div>
<p class="note">화면과 그림은 이해를 돕기 위해 만든 예시입니다.</p></div></section>

<section class="vow band"><div class="in"><h2>만들 때 지키는<br>약속</h2><div><h3>먼저 묻고 바꿉니다</h3><p>중요한 것은 허락하신 뒤에만 바꾸고, 되돌릴 수 있게 합니다.</p><h3>쉬운 말로 이야기합니다</h3><p>설명서를 찾지 않아도 되게, 겁주거나 부추기지 않게 씁니다.</p></div></div></section>

<section class="band" id="apps"><div class="in">{apps}</div></section>

<section class="call band"><div class="in"><div><h2>궁금한 점이 있으신가요?</h2><p>서비스 문의와 제휴 제안을 한곳에서 받습니다.</p></div><a class="btn" href="help.html#ask">문의하기</a></div></section>
'''

FAQ = [('서비스는 언제 나오나요?', '출시일은 정해지는 대로 이 홈페이지에 올립니다. 문의하기에서 ‘출시 소식’을 골라 메일을 보내시면 나올 때 알려 드립니다.'),
 ('문의하면 답은 어디로 오나요?', '문의를 보내신 메일 주소로 답합니다. 답을 받을 다른 주소가 있으면 내용에 적어 주세요.'),
 ('함께 일하고 싶습니다', '제휴와 제안 모두 환영합니다. ‘제휴·제안’을 고르고 어떤 일을 함께하고 싶은지 편하게 적어 주세요.'),
 ('탈퇴나 삭제를 요청하고 싶습니다', '‘탈퇴·삭제’를 고르고 쓰시던 서비스 이름과 요청 내용을 적어 주세요. 주민등록번호나 비밀번호는 보내지 마세요.')]
if APPS: FAQ = FAQ[1:]
pol = ''.join(f'<p>{E(a["name"])}: <a href="{a["privacy"]}">개인정보 처리방침</a>' + (f' / <a href="{a["terms"]}">이용약관</a>' if a.get('terms') else '') + '</p>' for a in APPS) or '<p>약관과 개인정보 처리방침은 서비스마다 따로 둡니다. 서비스가 나오면 이 자리에서 바로 보실 수 있습니다.</p>'
HELP = f'''<section class="top"><div class="in"><h1>무엇을 도와드릴까요?</h1><p>자주 묻는 질문을 먼저 보시고, 없는 내용은 바로 문의해 주세요.</p></div></section>
<section class="help band" style="max-width:calc(1240px + 2*var(--gut));margin:0 auto"><div>{''.join(f'<details{" open" if i==0 else ""}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i,(q,a) in enumerate(FAQ))}
<div id="policy" style="margin-top:56px"><h2 style="font-size:28px;margin-bottom:12px">약관과 처리방침</h2>{pol}</div></div>
<form id="ask"><h2>문의하기</h2><p>쓰시는 메일 앱에서 보내집니다.</p>
<fieldset><legend>어떤 문의인가요?</legend><div class="chips"><label><input type="radio" name="t" id="t-use" value="서비스 문의" checked><span>서비스 문의</span></label><label><input type="radio" name="t" id="t-news" value="출시 소식"><span>출시 소식</span></label><label><input type="radio" name="t" id="t-biz" value="제휴·제안"><span>제휴·제안</span></label><label><input type="radio" name="t" id="t-info" value="탈퇴·삭제"><span>탈퇴·삭제</span></label></div></fieldset>
<label class="t" for="txt">내용</label><textarea id="txt" placeholder="궁금한 점을 편하게 적어 주세요"></textarea>
<button class="btn pri" type="submit">메일 앱에서 보내기</button><button class="btn" type="button" id="copy">메일 주소와 내용 복사하기</button>
<p id="msg" role="status">받는 주소: {MAIL}</p></form></section>
'''
SITE_JS = '''/* 홈페이지에서 누르는 것들. 서버로 보내는 것은 없다 */
{const $=s=>document.querySelector(s);
const f=$('#ask');if(f){const K='alo-ask',x=$('#txt'),m=$('#msg'),kind=()=>f.querySelector(':checked').value,MAIL='__MAIL__';
try{const s=JSON.parse(sessionStorage.getItem(K)||'null');if(s){x.value=s.x;const r=document.getElementById(s.t);if(r)r.checked=true}}catch(e){}
if(new URLSearchParams(location.search).get('t')==='news')$('#t-news').checked=true;
f.addEventListener('input',()=>{try{sessionStorage.setItem(K,JSON.stringify({x:x.value,t:f.querySelector(':checked').id}))}catch(e){}});
f.addEventListener('submit',e=>{e.preventDefault();if(!x.value.trim()&&!$('#t-news').checked){m.textContent='내용을 한 줄이라도 적어 주세요.';x.focus();return}
location.href=`mailto:${MAIL}?subject=${encodeURIComponent('[알로링크] '+kind())}&body=${encodeURIComponent(x.value)}`;m.textContent='메일 앱이 열리지 않으면 바로 위 버튼으로 복사해 보내 주세요.'});
$('#copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(`${MAIL}\\n[알로링크] ${kind()}\\n\\n${x.value}`);m.textContent='복사했습니다. 메일에 붙여 넣어 보내 주세요.'}catch(e){m.textContent='복사하지 못했습니다. 이 주소로 보내 주세요: '+MAIL}})}}
'''.replace('__MAIL__', MAIL)
out = {'index.html': page('알로링크 ALOLINK', '소중한 것을 잇는 기술. 사람과 동물의 안전, 편리한 하루, 어제보다 나은 나를 돕는 휴대폰 서비스를 만듭니다.', HOME, 'index.html', js=('orb.js', 'site.js')),
 'help.html': page('도움말과 문의 | 알로링크', '알로링크에 자주 묻는 질문과 문의하기.', HELP, 'help.html', 'help', js=('site.js',)),
 '404.html': page('페이지를 찾을 수 없습니다 | 알로링크', '주소를 다시 확인해 주세요.', '<section class="top" style="min-height:62vh"><div class="in"><h1>이 주소에는<br>페이지가 없습니다</h1><p>주소가 바뀌었거나 잘못 적혔을 수 있습니다.</p><div class="row" style="margin-top:32px"><a class="btn pri" href="/">처음으로</a><a class="btn" href="/help.html">도움말 보기</a></div></div></section>', '404.html', up='/'),
 'site.js': SITE_JS}
for a in APPS:
    pol2 = f'<a class="btn" href="../{a["privacy"]}">개인정보 처리방침</a>' + (f'<a class="btn" href="../{a["terms"]}">이용약관</a>' if a.get('terms') else '')
    out[f'apps/{a["id"]}.html'] = page(f'{a["name"]} | 알로링크', a['line'], f'''<section class="top"><div class="in"><img src="../{E(a["icon"])}" alt="" width="96" height="96" style="border-radius:24px;margin-bottom:28px"><h1>{E(a["name"])}</h1><p>{E(a["line"])}</p><div class="row" style="margin-top:32px">{f'<a class="btn pri" href="{E(a["store"])}">구글 플레이에서 받기</a>' if a.get('store') else ''}<a class="btn" href="../help.html#ask">문의하기</a></div><div class="shots">{''.join(f'<img src="../{E(s)}" alt="{E(a["name"])} 화면" loading="lazy">' for s in a.get('shots', []))}</div></div></section>
<section class="band"><div class="in">{''.join(f'<p style="font-size:19px;max-width:36em;margin-bottom:18px">{E(t)}</p>' for t in a.get('about', []))}<div class="row" style="margin-top:36px">{pol2}</div></div></section>''', f'apps/{a["id"]}.html', 'apps', up='../')
keep = {f'{a["id"]}.html' for a in APPS}; d = os.path.join(root, 'apps')
if os.path.isdir(d):
    for f in os.listdir(d):
        if f.endswith('.html') and f not in keep: os.remove(os.path.join(d, f))
urls = [C['url'] + '/', C['url'] + '/help.html'] + [f'{C["url"]}/apps/{a["id"]}.html' for a in APPS]
out['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{u}</loc></url>' for u in urls) + '</urlset>\n'
for k, v in out.items():
    p = os.path.join(root, k); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(v)
txt = ''.join(sorted(set(''.join(out.values())) | set(map(chr, range(32, 127))) | set('·’‘“”…–—'))).replace('\n', '')
t = '/tmp/home-glyphs.txt'; open(t, 'w').write(txt)
subprocess.run([sys.executable, '-m', 'fontTools.subset', os.path.join(root, 'fonts/PretendardVariable.woff2'), '--text-file=' + t, '--flavor=woff2', '--layout-features=*', '--output-file=' + os.path.join(root, 'fonts/home.woff2')], check=True)
print('만듦:', ', '.join(out), '| 글꼴', os.path.getsize(os.path.join(root, 'fonts/home.woff2')) // 1024, 'KB')
