KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">알로미(Alomi) · 알로링크 · 시행일: 출시일 · 2026년 12월 21일 작성 (초안 — 출시 전 법률 검토 후 확정, 기능이 바뀌면 함께 고침)</p>
<p>알로링크(이하 ‘회사’)는 알로미 앱(이하 ‘앱’)을 운영하며 「개인정보 보호법」 등 관련 법령을 지킵니다. 알로미는 폰에 쌓이는 생활 기록을 폰 안에서 정리해 주는 개인 비서 앱입니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>정리된 기록(결제·택배·일정·건강·내 사람)은 <b>내 폰 안의 암호화된 저장소</b>에만 있습니다. 회사 서버에 기록을 저장하지 않습니다.</li>
<li>알림 원문, 개인 문자·메신저 내용은 저장하지도 AI로 보내지도 않습니다. 필요한 핵심만 남기고 원문은 바로 버립니다.</li>
<li>AI 기능은 따로 동의한 경우에만 쓰며, 보내기 전에 이름·전화번호·주소·카드번호를 폰 안에서 가립니다.</li>
<li>광고가 없고 광고 ID를 쓰지 않습니다.</li>
</ul></div>

<h2>1. 폰 안에서만 처리하는 정보</h2>
<table>
<tr><th>정보</th><th>어떻게</th></tr>
<tr><td>앱 알림 (카드·간편결제·배달·쇼핑·택배·예약 앱 등, 이용자가 고른 앱)</td><td>알림이 오는 순간 폰 안 규칙으로 금액·가게·날짜 같은 핵심만 뽑아 기록하고 원문은 버립니다. 앱별로 끌 수 있습니다.</td></tr>
<tr><td>문자·카톡 알림</td><td>방문·예약·진료·배송·회의·모임과 날짜·시각이 있을 때만 그 핵심(무슨 일·업체·때)을 남기고 나머지는 즉시 버립니다. 보낸 사람 이름·번호·원문은 남기지 않습니다. 카톡 대화는 기본 꺼짐입니다.</td></tr>
<tr><td>화면 읽기 (작은 알로미)</td><td>이용자가 누를 때만 화면을 읽고, 끝나면 바로 멈춥니다. 결과 카드에서 고른 것만 저장합니다. 금융 앱처럼 보호된 화면은 읽지 않습니다.</td></tr>
<tr><td>카드 끝 4자리</td><td>같은 카드사 카드를 나눠 보는 이름표로만 저장합니다. 카드번호·승인번호는 저장하지 않습니다.</td></tr>
<tr><td>내 사람 (이용자가 직접 넣은 이름·관계·기념일·번호)</td><td>폰 안에만 저장합니다.</td></tr>
<tr><td>전화 온 번호 (사람 브리핑을 켠 경우)</td><td>걸려 온 번호를 ‘내 사람’과 맞춰 보는 데만 쓰고 저장하지 않습니다. 연락처는 그 순간 그 번호의 이름 하나만 읽습니다.</td></tr>
<tr><td>헬스 커넥트·캘린더 (허락한 경우)</td><td>폰 안에서 읽어 오늘 할 일·기록에 씁니다.</td></tr>
<tr><td>백업</td><td>이용자가 고른 곳에 잠긴(암호화) 파일로 저장합니다. 회사는 백업 파일을 받지 않습니다.</td></tr>
<tr><td>알로미 노트</td><td>AI 기능에 동의한 경우 가린 기록으로 만든 짧은 생활 메모를 폰 안에 둡니다. ‘나 › 알로미 점검’에서 보고 지울 수 있습니다.</td></tr>
</table>

<h2>2. 밖으로 나가는 정보</h2>
<table>
<tr><th>언제</th><th>무엇이</th><th>어디로</th></tr>
<tr><td>AI에게 물을 때 (AI 기능 동의자만)</td><td>질문과, 답에 필요한 기간·영역의 기록 — 이름·전화번호·주소·카드번호는 가린 뒤</td><td>회사 중계 서버(Cloudflare) → Anthropic(Claude). 저장·기록(로그)하지 않음</td></tr>
<tr><td>가까운 곳·값·시간을 물을 때</td><td>약 100m로 줄인 위치와 찾는 것(예: 주유소, 약국)</td><td>중계 서버 → 카카오(장소·길찾기), 한국석유공사 오피넷, 공공데이터포털 기관 API. AI에는 동네 이름만. 저장하지 않음</td></tr>
<tr><td>알로미 목소리로 읽어 줄 때 (일부 기능)</td><td>읽을 한두 문장(최대 300자)</td><td>중계 서버 → Google Cloud 음성 합성. 글·소리 저장하지 않음</td></tr>
<tr><td>날씨</td><td>시·군·구 이름, 그 위치의 대략 좌표</td><td>Open-Meteo(폰에서 바로)</td></tr>
<tr><td>출발 시각 계산</td><td>출발지·도착지의 대략 좌표</td><td>OSRM 공개 길찾기 서버(폰에서 바로)</td></tr>
<tr><td>먼저 알려 주기 (켠 경우)</td><td>시·도 이름, 항공편 번호·공항, 길 구간</td><td>중계 서버 → 기상특보·항공·길 정보 기관. 저장하지 않음</td></tr>
<tr><td>로그인 (구글)</td><td>구글이 주는 로그인 확인 값</td><td>중계 서버. 계정 번호는 되돌릴 수 없는 표시로 바꿔 하루 사용 횟수만 세고 2일 뒤 지움. 이메일은 서버에 남기지 않음</td></tr>
<tr><td>구독 확인</td><td>구글 플레이 구매 확인 값</td><td>중계 서버 → Google Play</td></tr>
<tr><td>앱이 멈췄을 때 (시험판)</td><td>앱 버전, 안드로이드 버전, 폰 모델, 오류 위치 줄 — 기록·글 없음</td><td>중계 서버, 30일 뒤 지움, 누가 보냈는지 남기지 않음</td></tr>
<tr><td>기능별 사용 횟수</td><td>날짜별 숫자만 (말·기록·위치 없음)</td><td>중계 서버, 90일 뒤 지움</td></tr>
</table>

<h2>3. 처리 위탁과 국외 이전</h2>
<table>
<tr><th>받는 곳</th><th>나라</th><th>목적</th></tr>
<tr><td>Cloudflare, Inc.</td><td>미국 등 (전 세계 서버)</td><td>중계 서버 운영</td></tr>
<tr><td>Anthropic, PBC</td><td>미국</td><td>AI 답변 (가린 글만)</td></tr>
<tr><td>Google LLC</td><td>미국</td><td>로그인 확인, 음성 합성, 구독 확인</td></tr>
<tr><td>Open-Meteo, OSRM</td><td>유럽 연합</td><td>날씨, 길 시간 (대략 좌표)</td></tr>
</table>
<p>모두 암호화 통신(HTTPS)으로 기능을 쓰는 순간에만 보내며, 위 받는 곳의 보관 정책을 따릅니다. AI 기능은 ‘나 › AI 기능’에서 언제든 끌 수 있습니다.</p>

<h2>4. 쓰지 않는 것</h2>
<p>문자 읽기 권한(READ_SMS), 메일 읽기, 접근성 서비스로 화면 읽기·대신 넘기기를 쓰지 않습니다. 진단·처방·약 용량 판단을 하지 않습니다.</p>

<h2>5. 보유 기간과 파기</h2>
<p>폰 안의 기록은 이용자가 지우거나 앱을 삭제할 때까지 보관됩니다. ‘나’ 화면의 ‘모두 지우기’ 또는 앱 삭제로 즉시 지워집니다. 서버에 있는 것은 오늘·어제 사용 횟수뿐이며, 계정 지우기를 하면 그것도 지웁니다.</p>

<h2>6. 이용자의 권리</h2>
<p>앱 안에서 언제든 기록을 보고, 고치고, 지울 수 있습니다. 그 밖의 요청은 아래 연락처로 보내 주세요. 영업일 기준 10일 안에 답합니다.</p>

<h2>7. 안전을 위한 조치</h2>
<ul><li>폰 안 기록은 Android Keystore 키로 암호화한 저장소에 둡니다.</li><li>밖으로 나가는 통신은 모두 암호화(HTTPS)됩니다.</li><li>API 키는 앱에 넣지 않고 중계 서버에만 둡니다.</li><li>다른 알로링크 앱과의 연동은 같은 서명을 가진 앱끼리만 됩니다.</li></ul>

<h2>8. 이용 나이</h2>
<p>만 14세 미만 아동의 개인정보를 알고서 처리하지 않습니다.</p>

<h2>9. 개인정보 보호책임자</h2>
<p>책임자: {OFFICER_KO} · 이메일: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>10. 권익 침해 구제</h2>
<ul><li>개인정보분쟁조정위원회: 1833-6972 (www.kopico.go.kr)</li><li>개인정보침해신고센터: 118 (privacy.kisa.or.kr)</li><li>대검찰청: 1301 (www.spo.go.kr)</li><li>경찰청: 182 (ecrm.police.go.kr)</li></ul>

<h2>11. 방침의 변경</h2>
<p>이 방침이 바뀌면 시행 7일 전에 앱과 이 페이지로 알립니다.</p>
"""

EN = """
<h1>Privacy Policy</h1>
<p class="meta">Alomi · ALOLINK · Effective on release · Written December 21, 2026 (draft — finalized after legal review, updated when features change)</p>
<p>ALOLINK (“we”) operates the Alomi app (“the app”), a personal assistant that organizes the everyday records on your phone — on your phone.</p>

<div class="card"><b>At a glance</b><ul>
<li>Organized records (payments, deliveries, schedules, health, your people) are stored <b>only in an encrypted store on your phone</b>. We don’t keep records on our servers.</li>
<li>Original notifications and personal messages are never stored or sent to AI. Only the key facts are kept; the original is discarded right away.</li>
<li>AI features are used only with separate consent, and names, phone numbers, addresses and card numbers are masked on your phone first.</li>
<li>No ads, no advertising ID.</li>
</ul></div>

<h2>1. Processed only on your phone</h2>
<ul>
<li><b>App notifications</b> from apps you choose (cards, payments, delivery, shopping, parcels, bookings): key facts such as amount, store and date are extracted on the phone; the original is discarded. You can turn each app off.</li>
<li><b>Text and messenger notifications</b>: only appointments, deliveries and meetings with a date or time are kept (what, where, when); sender names, numbers and original text are not kept. Messenger chats are off by default.</li>
<li><b>Screen reading</b>: only while you tap it, stopped right after; you choose what to save. Protected screens such as banking apps are not read.</li>
<li><b>Last 4 digits of a card</b>: only as a label to tell cards apart. Full card and approval numbers are never stored.</li>
<li><b>Your people</b> (names, relationships, dates, numbers you enter) and <b>incoming call numbers</b> (if caller briefing is on — matched, not stored).</li>
<li><b>Backups</b>: saved as an encrypted file to a place you choose. We never receive it.</li>
<li><b>Health Connect and calendar</b> (if allowed), and <b>Alomi notes</b> (short masked life notes, viewable and deletable in ‘Me › Alomi check’).</li>
</ul>

<h2>2. What leaves your phone</h2>
<table>
<tr><th>When</th><th>What</th><th>Where</th></tr>
<tr><td>Asking AI (with consent)</td><td>Your question and the relevant records, masked</td><td>Our relay (Cloudflare) → Anthropic (Claude). Not stored or logged</td></tr>
<tr><td>Asking about nearby places, prices or times</td><td>Location rounded to about 100 m and what you’re looking for</td><td>Relay → Kakao, Opinet, Korean public data APIs. AI gets only the neighborhood name. Not stored</td></tr>
<tr><td>Reading aloud (some features)</td><td>One or two sentences (max 300 characters)</td><td>Relay → Google Cloud Text-to-Speech. Not stored</td></tr>
<tr><td>Weather</td><td>City/district name and approximate coordinates</td><td>Open-Meteo (directly)</td></tr>
<tr><td>Departure time</td><td>Approximate coordinates of start and destination</td><td>OSRM public routing server (directly)</td></tr>
<tr><td>Heads-up alerts (if on)</td><td>Province name, flight number and airport, route</td><td>Relay → weather, flight and traffic sources. Not stored</td></tr>
<tr><td>Sign-in (Google)</td><td>Google sign-in token</td><td>Relay. Account ID turned into an irreversible code to count daily use, deleted after 2 days. Email not kept</td></tr>
<tr><td>Subscription check</td><td>Google Play purchase token</td><td>Relay → Google Play</td></tr>
<tr><td>App crash (test builds)</td><td>App and Android version, phone model, error location lines — no records or text</td><td>Relay, deleted after 30 days, sender not kept</td></tr>
<tr><td>Feature usage counts</td><td>Daily numbers only</td><td>Relay, deleted after 90 days</td></tr>
</table>

<h2>3. Service providers and international transfer</h2>
<p>Cloudflare, Inc. (global; relay), Anthropic, PBC (US; AI, masked text only), Google LLC (US; sign-in, text-to-speech, subscriptions), Open-Meteo and OSRM (EU; weather and travel time). Data is sent over HTTPS only when you use the feature. You can turn AI off anytime in ‘Me › AI features’.</p>

<h2>4. What we don’t use</h2>
<p>No SMS-reading permission, no email reading, no accessibility service to read or scroll your screen. Alomi does not diagnose, prescribe or judge medication doses.</p>

<h2>5. Retention and deletion</h2>
<p>Records on your phone stay until you delete them or uninstall the app. ‘Delete all’ in Me or uninstalling erases them right away. Our server keeps only today’s and yesterday’s usage counts, which are also deleted when you delete your account.</p>

<h2>6. Your rights and security</h2>
<p>You can view, edit and delete your records in the app at any time. Records are encrypted with an Android Keystore key, all traffic uses HTTPS, API keys live only on our relay, and links with other ALOLINK apps work only between apps with the same signature.</p>

<h2>7. Children</h2>
<p>We do not knowingly process information from children under 14.</p>

<h2>8. Contact</h2>
<p>{OFFICER_EN} · Email: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>9. Changes</h2>
<p>We’ll notify you in the app and on this page at least 7 days before changes take effect.</p>
"""
S = [("ko", KO), ("en", EN)]
