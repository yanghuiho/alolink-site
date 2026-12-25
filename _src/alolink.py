KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">알로링크 앱 · 알로링크 · 시행일: 출시일 · 2026년 12월 26일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<p>알로링크(이하 ‘회사’)는 가족·모임의 위치 공유와 안부 확인, 재난 대비 앱 알로링크(이하 ‘앱’)를 운영하며 「개인정보 보호법」, 「위치정보의 보호 및 이용 등에 관한 법률」 등 관련 법령을 지킵니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>회원가입이 없고 광고가 없습니다. 이름 대신 별명을 써도 됩니다.</li>
<li>가족에게 보이는 내 위치·상태·다닌 길은 <b>그룹 열쇠로 잠가서</b> 서버를 거칩니다. 회사는 그 내용을 열어 볼 수 없습니다.</li>
<li>가족 전화번호, 구조 카드, 운전 기록 판단, 앱 오류 기록은 <b>내 폰 안에만</b> 있습니다.</li>
<li>과속·기차 구분, 가까운 대피소, 재난 경보 고르기는 모두 폰 안에서 계산합니다. 이 때문에 위치를 서버로 보내지 않습니다.</li>
</ul></div>

<h2>1. 처리하는 정보와 목적</h2>
<table>
<tr><th>정보</th><th>목적</th><th>어디에 · 얼마나</th></tr>
<tr><td>별명, 위치, 배터리, 이동 모습(걷기·차 등), 안부 상태, 장소 도착·떠남, 오늘 다닌 길, 운전 요약</td><td>그룹 사람끼리 위치·안부 보기</td><td>그룹 열쇠로 잠근 채 회사 서버(Cloudflare). 다닌 길 7일, 그룹을 30일 안 쓰면 지움</td></tr>
<tr><td>빠른 답(괜찮아?·괜찮아요·가는 중·전화해 줘 등), 폰 찾기 신호(찾는 사람의 위치 포함)</td><td>그룹 사람끼리 짧은 신호 주고받기</td><td>그룹 열쇠로 잠근 채 서버, 7일</td></tr>
<tr><td>위치 보여 주기 링크의 위치</td><td>링크를 받은 사람이 내 위치 보기</td><td>링크 안 열쇠로 잠근 채 서버, 최대 24시간 또는 직접 끌 때까지</td></tr>
<tr><td>잠깐 모임의 위치·별명</td><td>정한 시간 동안만 모임 사람끼리 보기</td><td>잠근 채 서버, 최대 48시간. 웹으로 들어온 손님은 페이지를 연 동안만</td></tr>
<tr><td>블루투스 스치기 흔적: 무작위 번호, 들은 곳(약 10m로 줄임), 시각, 배터리</td><td>통신이 끊긴 가족의 마지막 흔적을 근처 알로링크 폰이 전하기</td><td>서버, 72시간. 그 무작위 번호가 속한 그룹 사람에게만 보임</td></tr>
<tr><td>알림 번호(푸시 토큰)</td><td>가족 소식이 왔을 때 폰 깨우기</td><td>서버 → Google Firebase. 그룹에서 나가면 지움</td></tr>
<tr><td>가족 전화번호(연락처에서 고른 것만), 구조 카드(지병·알레르기 등), 운전·이동 기록, 앱 멈춤 기록</td><td>전화 걸기, 구조 때 보여 주기, 내 기록 보기, 자동 점검</td><td>이용자의 폰 안. 운전·이동 기록 7일</td></tr>
</table>
<p>회사는 카드·결제 정보, 전화번호, 이름을 서버에 받지 않습니다. 블루투스로는 무작위 번호만 내보냅니다.</p>

<h2>2. 위치정보</h2>
<ul>
<li>위치는 그룹에 들어 있고 ‘위치 보여 주기’를 켰을 때만 그룹 사람에게 보입니다. 언제든 가리거나 동네 정도로만 보이게 할 수 있습니다.</li>
<li>과속은 폰에 받아 둔 국토교통부 표준노드링크 제한속도로, 기차·지하철은 폰에 받아 둔 철길·역 자료로 폰 안에서 판단합니다. 판단 결과는 가족에게 보이는 운전 요약에만 들어갑니다.</li>
<li>폰 찾기를 누르면 찾는 사람의 지금 위치가 잠긴 신호에 담겨 그 폰으로 갑니다. 받은 폰은 30m 안일 때만 울리고, 그 위치를 저장하지 않습니다.</li>
<li>재난 경보는 서버가 공공기관(행정안전부·기상청·USGS·GDACS)에서 받아 두고, 폰이 자기 위치에 해당하는지 스스로 고릅니다.</li>
</ul>

<h2>3. 이용하는 권한</h2>
<ul>
<li>위치(항상 허용 포함): 가족에게 위치 보이기, 장소 도착 알림, 활동 중 지킴이, 대피소 찾기</li>
<li>신체 활동: 걷기·차 같은 이동 모습 알기</li>
<li>블루투스: 블루투스 스치기(무작위 번호만)</li>
<li>알림·전체 화면 알림: 안부 묻기, SOS, 확인 화면</li>
<li>연락처는 권한 없이, 이용자가 직접 고른 한 사람의 번호만 받습니다.</li>
</ul>

<h2>4. 처리 위탁과 국외 이전</h2>
<table>
<tr><th>받는 곳</th><th>나라</th><th>항목</th><th>목적</th></tr>
<tr><td>Cloudflare, Inc.</td><td>미국 등</td><td>잠긴 그룹 자료, 스치기 흔적, 알림 번호, 접속 주소</td><td>중계 서버 운영</td></tr>
<tr><td>Google LLC (Firebase)</td><td>미국</td><td>알림 번호</td><td>폰 깨우기 알림</td></tr>
<tr><td>Google LLC (지도)</td><td>미국</td><td>지도를 보는 곳의 좌표, 접속 주소</td><td>앱 안 구글 지도, 링크·모임 웹 페이지의 구글 지도, 거리 모습(구글 지도 앱)</td></tr>
</table>
<p>모두 암호화 통신(HTTPS)으로 보냅니다. 대피소 목록, 오프라인 지도, 제한속도·철길 자료를 받을 때는 이용자 정보를 보내지 않습니다.</p>

<h2>5. 보유 기간과 파기</h2>
<p>위 표의 기간이 지나면 서버에서 저절로 지웁니다. 그룹에서 나가면 내 상자와 알림 번호를 지웁니다. 폰 안의 정보는 앱을 지우면 함께 사라집니다.</p>

<h2>6. 제3자 제공</h2>
<p>회사는 이용자의 정보를 제3자에게 제공하지 않습니다. 단, SOS를 누르면 이용자가 정한 사람에게 이용자의 폰이 직접 문자를 보내고, 119 전화는 폰이 직접 겁니다.</p>

<h2>7. 이용자의 권리</h2>
<p>앱 안에서 위치를 가리거나, 그룹에서 나가거나, 기록을 지울 수 있습니다. 그 밖의 요청은 아래 연락처로 보내 주세요. 영업일 기준 10일 안에 답합니다.</p>

<h2>8. 이용 나이</h2>
<p>만 14세 미만 아동이 쓸 때는 보호자가 그룹을 만들고 함께 설정해야 합니다. 회사는 아동의 개인정보를 별도로 받지 않습니다.</p>

<h2>9. 개인정보 보호책임자</h2>
<p>책임자: {OFFICER_KO} · 이메일: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>10. 권익 침해 구제</h2>
<ul><li>개인정보분쟁조정위원회: 1833-6972 (www.kopico.go.kr)</li><li>개인정보침해신고센터: 118 (privacy.kisa.or.kr)</li><li>대검찰청: 1301 (www.spo.go.kr)</li><li>경찰청: 182 (ecrm.police.go.kr)</li></ul>

<h2>11. 자료 출처</h2>
<p>지도 © OpenStreetMap 기여자 · Protomaps · Google. 제한속도: 국토교통부 표준노드링크. 대피소: 행정안전부 민방위대피시설. 재난 경보: 행정안전부·기상청·USGS·GDACS.</p>

<h2>12. 방침의 변경</h2>
<p>이 방침이 바뀌면 시행 7일 전에 앱과 이 페이지로 알립니다.</p>
"""

EN = """
<h1>Privacy Policy</h1>
<p class="meta">ALOLINK app · ALOLINK · Effective on release · Written December 26, 2026 (draft — finalized after legal review)</p>
<p>ALOLINK (“we”) runs the ALOLINK app (the “app”) for sharing location with family and groups, checking in on each other, and preparing for disasters. We follow Korea’s Personal Information Protection Act, the Location Information Act, and other applicable laws.</p>

<div class="card"><b>At a glance</b><ul>
<li>No sign-up and no ads. You can use a nickname instead of your name.</li>
<li>Your location, status and daily path shown to your group pass through our server <b>locked with your group’s key</b>. We cannot open them.</li>
<li>Family phone numbers, your rescue card, driving analysis and app error logs stay <b>on your phone only</b>.</li>
<li>Speeding and train detection, nearest shelters and disaster-alert matching are all computed on your phone, so your location is not sent to our server for them.</li>
</ul></div>

<h2>1. What we process and why</h2>
<table>
<tr><th>Information</th><th>Purpose</th><th>Where · how long</th></tr>
<tr><td>Nickname, location, battery, movement (walking, driving…), check-in status, place arrivals and departures, today’s path, driving summary</td><td>Letting group members see each other</td><td>Our server (Cloudflare), locked with the group key. Paths 7 days; a group unused for 30 days is deleted</td></tr>
<tr><td>Quick replies (Are you OK? · I’m OK · On my way · Call me…), find-my-phone signals (including the finder’s location)</td><td>Short signals between group members</td><td>Server, locked, 7 days</td></tr>
<tr><td>Location in a “show my location” link</td><td>Letting the link’s recipient see you</td><td>Server, locked with the key inside the link, up to 24 hours or until you stop it</td></tr>
<tr><td>Location and nickname in a short meetup</td><td>Seeing each other only for the set time</td><td>Server, locked, up to 48 hours. Web guests share only while the page is open</td></tr>
<tr><td>Bluetooth pass-by traces: random ID, where it was heard (rounded to about 10 m), time, battery</td><td>Letting nearby ALOLINK phones carry a family member’s last trace when their network is down</td><td>Server, 72 hours. Visible only to the group that random ID belongs to</td></tr>
<tr><td>Notification token</td><td>Waking your phone when family news arrives</td><td>Server → Google Firebase. Deleted when you leave the group</td></tr>
<tr><td>Family phone numbers (only those you pick from contacts), rescue card (conditions, allergies…), driving and movement history, app crash log</td><td>Calling, showing rescuers, viewing your own history, self-check</td><td>On your phone only. Movement history 7 days</td></tr>
</table>
<p>Our server never receives card or payment details, phone numbers or names. Bluetooth broadcasts only a random ID.</p>

<h2>2. Location information</h2>
<ul>
<li>Your location is visible to your group only while you are in a group with sharing turned on. You can hide it, or show only your neighborhood, at any time.</li>
<li>Speeding is judged on your phone against speed limits from Korea’s Ministry of Land, Infrastructure and Transport standard road network; trains and subways against rail and station data downloaded to your phone. Only the result goes into the driving summary your group sees.</li>
<li>When someone uses find-my-phone, their current location travels inside the locked signal to your phone. Your phone rings only if they are within 30 m, and does not keep their location.</li>
<li>Our server collects disaster alerts from public agencies (Korea’s Ministry of the Interior and Safety, Korea Meteorological Administration, USGS, GDACS); your phone decides on its own whether an alert covers where you are.</li>
</ul>

<h2>3. Permissions</h2>
<ul>
<li>Location (including “allow all the time”): showing your group where you are, place alerts, activity guard, finding shelters</li>
<li>Physical activity: knowing whether you are walking or driving</li>
<li>Bluetooth: pass-by relay (random ID only)</li>
<li>Notifications and full-screen notifications: check-ins, SOS, confirmation screens</li>
<li>Contacts: no permission; we receive only the one number you pick.</li>
</ul>

<h2>4. Processors and transfers abroad</h2>
<table>
<tr><th>Recipient</th><th>Country</th><th>Items</th><th>Purpose</th></tr>
<tr><td>Cloudflare, Inc.</td><td>USA and others</td><td>Locked group data, pass-by traces, notification tokens, IP address</td><td>Running the relay server</td></tr>
<tr><td>Google LLC (Firebase)</td><td>USA</td><td>Notification token</td><td>Wake-up notifications</td></tr>
<tr><td>Google LLC (Maps)</td><td>USA</td><td>Coordinates of the area being viewed, IP address</td><td>Google Maps in the app, on link and meetup web pages, and street view (Google Maps app)</td></tr>
</table>
<p>All transfers use encrypted connections (HTTPS). Downloading the shelter list, offline maps, or speed-limit and rail data sends no user information.</p>

<h2>5. Retention and deletion</h2>
<p>Server data is deleted automatically after the periods above. Leaving a group deletes your box and notification token. Data on your phone is removed when you uninstall the app.</p>

<h2>6. Sharing with third parties</h2>
<p>We do not share your information with third parties. When you press SOS, your own phone texts the people you chose and calls emergency services directly.</p>

<h2>7. Your rights</h2>
<p>In the app you can hide your location, leave a group, or delete your history. For anything else, contact us below; we reply within 10 business days.</p>

<h2>8. Children</h2>
<p>For children under 14, a parent or guardian should create the group and set up the app with them. We do not separately collect children’s information.</p>

<h2>9. Privacy officer</h2>
<p>Officer: {OFFICER_EN} · Email: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>10. Data sources</h2>
<p>Maps © OpenStreetMap contributors · Protomaps · Google. Speed limits: Korea Ministry of Land, Infrastructure and Transport standard node-link data. Shelters: Korea Ministry of the Interior and Safety. Disaster alerts: Korea Ministry of the Interior and Safety, Korea Meteorological Administration, USGS, GDACS.</p>

<h2>11. Changes</h2>
<p>We will announce changes in the app and on this page 7 days before they take effect.</p>
"""

S = [("ko", KO), ("en", EN)]
