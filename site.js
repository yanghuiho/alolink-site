/* 홈페이지에서 누르는 것들. 서버로 보내는 것은 없다 */
{const $=s=>document.querySelector(s);
const f=$('#ask');if(f){const K='alo-ask',x=$('#txt'),m=$('#msg'),kind=()=>f.querySelector(':checked').value,MAIL='alolink.dev@gmail.com';
try{const s=JSON.parse(sessionStorage.getItem(K)||'null');if(s){x.value=s.x;const r=document.getElementById(s.t);if(r)r.checked=true}}catch(e){}
if(new URLSearchParams(location.search).get('t')==='news')$('#t-news').checked=true;
f.addEventListener('input',()=>{try{sessionStorage.setItem(K,JSON.stringify({x:x.value,t:f.querySelector(':checked').id}))}catch(e){}});
f.addEventListener('submit',e=>{e.preventDefault();if(!x.value.trim()&&!$('#t-news').checked){m.textContent='내용을 한 줄이라도 적어 주세요.';x.focus();return}
location.href=`mailto:${MAIL}?subject=${encodeURIComponent('[알로링크] '+kind())}&body=${encodeURIComponent(x.value)}`;m.textContent='메일 앱이 열리지 않으면 바로 위 버튼으로 복사해 보내 주세요.'});
$('#copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(`${MAIL}\n[알로링크] ${kind()}\n\n${x.value}`);m.textContent='복사했습니다. 메일에 붙여 넣어 보내 주세요.'}catch(e){m.textContent='복사하지 못했습니다. 이 주소로 보내 주세요: '+MAIL}})}}
