import json,html
CSS="""*{box-sizing:border-box}body{margin:0;font-family:Pretendard,-apple-system,'Segoe UI',Roboto,sans-serif;background:#140F29;color:#F2EEFF;line-height:1.7;word-break:keep-all}
@font-face{font-family:Pretendard;src:url(../fonts/PretendardVariable.woff2) format('woff2');font-weight:45 920}
.w{max-width:760px;margin:0 auto;padding:28px 20px 80px}.top{display:flex;align-items:center;gap:10px;font-weight:800;font-size:20px}
.lang{margin-left:auto;display:flex;gap:6px}.lang button{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);color:#F2EEFF;border-radius:99px;padding:5px 12px;font:inherit;font-size:14px;cursor:pointer}.lang button.on{background:#CDBEFF;color:#241B45;border-color:#CDBEFF}
h1{font-size:28px;margin:28px 0 4px}.meta{color:#C9C1EA;font-size:14px;margin:0 0 20px}
h2{font-size:18px;margin:26px 0 6px;color:#F2C878}p,li{font-size:15.5px;color:#E7E2FA}ul{padding-left:20px;margin:6px 0}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);border-radius:14px;padding:12px 16px;margin:8px 0}
a{color:#CDBEFF}section[data-l]{display:none}section[data-l].on{display:block}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin:6px 0}td,th{border:1px solid rgba(255,255,255,.15);padding:6px 8px;text-align:left;vertical-align:top}th{background:rgba(255,255,255,.06)}"""
MARK='<svg width="32" height="32" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0F3D37"/><path d="M26.2 11.3 A10.5 10.5 0 1 0 29.6 15.6" fill="none" stroke="#F5F0E8" stroke-width="4" stroke-linecap="round"/><circle cx="28.6" cy="12.4" r="2.8" fill="#F2B64C"/></svg>'
JS="""<script>(function(){var q=new URLSearchParams(location.search).get('lang'),n=(navigator.language||'ko').slice(0,2),l=q||(['ko','en','es'].indexOf(n)>=0?n:'en');function s(x){document.documentElement.lang=x;document.querySelectorAll('section[data-l]').forEach(function(e){e.classList.toggle('on',e.dataset.l===x)});document.querySelectorAll('.lang button').forEach(function(b){b.classList.toggle('on',b.dataset.l===x)});document.title=document.querySelector('section[data-l="'+x+'"] h1').textContent+' · '+APP}document.querySelectorAll('.lang button').forEach(function(b){b.onclick=function(){s(b.dataset.l);history.replaceState(null,'','?lang='+b.dataset.l)}});s(l)})()</script>"""
def page(secs,brand='ALOLINK',app='Raitis'):
    NAMES={'ko':'한국어','en':'English','ja':'日本語','zh':'繁體中文','es':'Español'};btns=''.join(f'<button data-l="{l}">{NAMES[l]}</button>' for l,_ in secs)
    body=''.join(f'<section data-l="{l}">{h}</section>' for l,h in secs)
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{app}</title><script>var APP="{app}"</script><style>{CSS}</style></head><body><div class="w"><div class="top">{brand}<div class="lang">{btns}</div></div>{body}</div>{JS}</body></html>'

OFFICER = {"KO": "알로링크 대표 (개인정보 보호책임자)", "EN": "ALOLINK Representative (Privacy Officer)", "ES": "Representante de ALOLINK (responsable de privacidad)"}
import os,sys,importlib
here=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,here);root=os.path.dirname(here)
for mod,app,label in (('alomi','Alomi','Alomi'),('unelma','Unelma','Unelma')):
    m=importlib.import_module(mod)
    secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN']).replace('{OFFICER_ES}',OFFICER['ES'])) for l,h in m.S]
    os.makedirs(os.path.join(root,mod),exist_ok=True)
    open(os.path.join(root,mod,'privacy.html'),'w').write(page(secs,brand='ALOLINK · '+label,app=app))
# 시크리터디(12.22): 한국어·영어만 — 스페인어 브라우저도 영어로(빈 화면이 되지 않게)
m=importlib.import_module('secretudy');os.makedirs(os.path.join(root,'secretudy'),exist_ok=True)
fix=lambda h:h.replace("['ko','en','es'].indexOf(n)>=0?n:'en'","['ko','en'].indexOf(n)>=0?n:'en'").replace("l=q||","l=(q&&['ko','en'].indexOf(q)>=0?q:null)||")
for f,secs,label in (('privacy',m.S,'Secretudy'),('terms',m.T,'Secretudy')):
    secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN'])) for l,h in secs]
    open(os.path.join(root,'secretudy',f+'.html'),'w').write(fix(page(secs,brand='ALOLINK · '+label,app='Secretudy')))
# 신줄(12.22): 한국어·영어·일본어·번체 중국어·스페인어 — 브라우저 언어(zh-*는 번체)로 고르고, 없으면 영어
m=importlib.import_module('shinjul');os.makedirs(os.path.join(root,'shinjul'),exist_ok=True)
L5="['ko','en','ja','zh','es']"
fix5=lambda h:h.replace("['ko','en','es'].indexOf(n)>=0?n:'en'",L5+".indexOf(n)>=0?n:'en'").replace("l=q||","l=(q&&"+L5+".indexOf(q)>=0?q:null)||").replace('.lang{margin-left:auto;display:flex;gap:6px}','.lang{margin-left:auto;display:flex;flex-wrap:wrap;justify-content:flex-end;gap:6px}').replace('</style>','html:lang(ja) body,html:lang(zh) body{word-break:normal;line-break:strict}td,th{overflow-wrap:anywhere}</style>',1)
for f,secs in (('privacy',m.S),('terms',m.T)):
    secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN']).replace('{OFFICER_ES}',OFFICER['ES'])) for l,h in secs]
    open(os.path.join(root,'shinjul',f+'.html'),'w').write(fix5(page(secs,brand='ALOLINK · SHINJUL',app='SHINJUL')))
# 알로리모컨(12.22): 한국어·영어 — 폴더 alo-remote
m=importlib.import_module('alo_remote');os.makedirs(os.path.join(root,'alo-remote'),exist_ok=True)
secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN'])) for l,h in m.S]
open(os.path.join(root,'alo-remote','privacy.html'),'w').write(fix(page(secs,brand='ALOLINK · Alo Remote',app='Alo Remote')))
# 알로로그(12.25): 한국어·영어·스페인어·일본어 — 브라우저 언어로 고르고, 없으면 영어
m=importlib.import_module('alolog');os.makedirs(os.path.join(root,'alolog'),exist_ok=True)
L4="['ko','en','es','ja']"
fix4=lambda h:h.replace("['ko','en','es'].indexOf(n)>=0?n:'en'",L4+".indexOf(n)>=0?n:'en'").replace("l=q||","l=(q&&"+L4+".indexOf(q)>=0?q:null)||").replace('.lang{margin-left:auto;display:flex;gap:6px}','.lang{margin-left:auto;display:flex;flex-wrap:wrap;justify-content:flex-end;gap:6px}').replace('</style>','.top{flex-wrap:wrap;row-gap:10px}.top>.lang button{white-space:nowrap;word-break:keep-all}html:lang(ja) body{word-break:normal;line-break:strict}td,th{overflow-wrap:anywhere}</style>',1)
for f,secs in (('privacy',m.S),('terms',m.T)):
    secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN']).replace('{OFFICER_ES}',OFFICER['ES'])) for l,h in secs]
    open(os.path.join(root,'alolog',f+'.html'),'w').write(fix4(page(secs,brand='ALOLINK · Alolog',app='Alolog')))
print('built')
# 알로링크 앱(12.26): 한국어·영어·스페인어·일본어 — 폴더 alolink
m=importlib.import_module('alolink');os.makedirs(os.path.join(root,'alolink'),exist_ok=True)
secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN']).replace('{OFFICER_ES}',OFFICER['ES'])) for l,h in m.S]
open(os.path.join(root,'alolink','privacy.html'),'w').write(fix4(page(secs,brand='ALOLINK',app='ALOLINK')))
print('alolink built')
# 알로펫(12.30): 한국어·영어·스페인어·일본어 — 폴더 alopet
OFFICER['JA']='ALOLINK 代表（個人情報保護責任者）'
m=importlib.import_module('alopet');os.makedirs(os.path.join(root,'alopet'),exist_ok=True)
secs=[(l,h.replace('{OFFICER_KO}',OFFICER['KO']).replace('{OFFICER_EN}',OFFICER['EN']).replace('{OFFICER_ES}',OFFICER['ES']).replace('{OFFICER_JA}',OFFICER['JA'])) for l,h in m.S]
open(os.path.join(root,'alopet','privacy.html'),'w').write(fix4(page(secs,brand='ALOLINK · AloPet',app='AloPet')))
print('alopet built')
