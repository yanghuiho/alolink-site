import json,html
CSS="""*{box-sizing:border-box}body{margin:0;font-family:Pretendard,-apple-system,'Segoe UI',Roboto,sans-serif;background:#140F29;color:#F2EEFF;line-height:1.7;word-break:keep-all}
@font-face{font-family:Pretendard;src:url(fonts/PretendardVariable.woff2) format('woff2');font-weight:45 920}
.w{max-width:760px;margin:0 auto;padding:28px 20px 80px}.top{display:flex;align-items:center;gap:10px;font-weight:800;font-size:20px}
.lang{margin-left:auto;display:flex;gap:6px}.lang button{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);color:#F2EEFF;border-radius:99px;padding:5px 12px;font:inherit;font-size:14px;cursor:pointer}.lang button.on{background:#CDBEFF;color:#241B45;border-color:#CDBEFF}
h1{font-size:28px;margin:28px 0 4px}.meta{color:#C9C1EA;font-size:14px;margin:0 0 20px}
h2{font-size:18px;margin:26px 0 6px;color:#F2C878}p,li{font-size:15.5px;color:#E7E2FA}ul{padding-left:20px;margin:6px 0}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:14px;padding:12px 16px;margin:8px 0}
a{color:#CDBEFF}section[data-l]{display:none}section[data-l].on{display:block}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin:6px 0}td,th{border:1px solid rgba(255,255,255,.15);padding:6px 8px;text-align:left;vertical-align:top}th{background:rgba(255,255,255,.06)}"""
MARK='<svg width="32" height="32" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0F3D37"/><path d="M26.2 11.3 A10.5 10.5 0 1 0 29.6 15.6" fill="none" stroke="#F5F0E8" stroke-width="4" stroke-linecap="round"/><circle cx="28.6" cy="12.4" r="2.8" fill="#F2B64C"/></svg>'
JS="""<script>(function(){var q=new URLSearchParams(location.search).get('lang'),n=(navigator.language||'ko').slice(0,2),l=q||(['ko','en','es'].indexOf(n)>=0?n:'en');function s(x){document.documentElement.lang=x;document.querySelectorAll('section[data-l]').forEach(function(e){e.classList.toggle('on',e.dataset.l===x)});document.querySelectorAll('.lang button').forEach(function(b){b.classList.toggle('on',b.dataset.l===x)});document.title=document.querySelector('section[data-l="'+x+'"] h1').textContent+' · Raitis'}document.querySelectorAll('.lang button').forEach(function(b){b.onclick=function(){s(b.dataset.l);history.replaceState(null,'','?lang='+b.dataset.l)}});s(l)})()</script>"""
def page(secs):
    body=''.join(f'<section data-l="{l}">{h}</section>' for l,h in secs)
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Raitis</title><style>{CSS}</style></head><body><div class="w"><div class="top">{MARK}Raitis<div class="lang"><button data-l="ko">한국어</button><button data-l="en">English</button><button data-l="es">Español</button></div></div>{body}</div>{JS}</body></html>'
# ── 개인정보 보호책임자: 바꿀 때는 이 세 줄만 고친 뒤 python3 build.py ──
OFFICER = {
  "KO": "알로링크 대표 (개인정보 보호책임자)",
  "EN": "ALOLINK Representative (Privacy Officer)",
  "ES": "Representante de ALOLINK (responsable de privacidad)",
}
import privacy,terms,test
privacy.S=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN']).replace('{OFFICER_ES}',OFFICER['ES'])) for l,h in privacy.S]
open('privacy.html','w').write(page(privacy.S))
open('terms.html','w').write(page(terms.S))
open('test.html','w').write(page(test.S))
import os,re
site=os.environ.get('SITE')
if site:
    for f in ('privacy','terms','test'):
        t=open(f+'.html').read().replace('url(fonts/PretendardVariable.woff2)','url(../fonts/PretendardVariable.woff2)')
        open(os.path.join(site,'raitis',f+'.html'),'w').write(t)
print('ok')
