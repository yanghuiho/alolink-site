KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">알로링크 앱 · 알로링크 · 시행일: 출시일 · 2026년 12월 29일 고침 (초안 — 출시 전 법률 검토 후 확정)</p>
<p>알로링크(이하 ‘회사’)는 가족·모임의 위치 공유와 안부 확인, 재난 대비 앱 알로링크(이하 ‘앱’)를 운영하며 「개인정보 보호법」, 「위치정보의 보호 및 이용 등에 관한 법률」 등 관련 법령을 지킵니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>회원가입이 없고 광고가 없습니다. 이름 대신 별명을 써도 됩니다.</li>
<li>가족에게 보이는 내 위치·상태·다닌 길은 <b>그룹 열쇠로 잠가서</b> 서버를 거칩니다. 회사는 그 내용을 열어 볼 수 없습니다.</li>
<li>가족 전화번호, 구조 카드, 운전 기록 판단은 <b>내 폰 안에만</b> 있습니다. 구글 백업을 켜면 일부를 내 구글 드라이브에 저장합니다.</li>
<li>앱 오류 기록도 폰 안에 둡니다. ‘오류를 저절로 알리기’를 <b>직접 켠 경우에만</b> 앱 버전·폰 기종·안드로이드 버전·오류 난 자리를 회사에 보냅니다. 위치와 이름은 보내지 않습니다.</li>
<li>과속·기차 구분, 가까운 대피소, 재난 경보 고르기는 모두 폰 안에서 계산합니다. 이 때문에 위치를 서버로 보내지 않습니다.</li>
</ul></div>

<h2>1. 처리하는 정보와 목적</h2>
<table>
<tr><th>정보</th><th>목적</th><th>어디에 · 얼마나</th></tr>
<tr><td>별명, 위치, 배터리, 이동 모습(걷기·차 등), 안부 상태와 재난 때 직접 고른 필요한 것(다쳤어요·물·음식·약 등), 장소 도착·떠남, 오늘 다닌 길, 운전 요약</td><td>그룹 사람끼리 위치·안부 보기</td><td>그룹 열쇠로 잠근 채 회사 서버(Cloudflare). 다닌 길 30일, 그룹을 30일 안 쓰면 지움</td></tr>
<tr><td>빠른 답(괜찮아?·괜찮아요·가는 중·전화해 줘 등), 폰 찾기 신호(찾는 사람의 위치 포함)</td><td>그룹 사람끼리 짧은 신호 주고받기</td><td>그룹 열쇠로 잠근 채 서버, 7일</td></tr>
<tr><td>위치 보여 주기 링크의 위치</td><td>링크를 받은 사람이 내 위치 보기</td><td>링크 안 열쇠로 잠근 채 서버, 최대 24시간 또는 직접 끌 때까지</td></tr>
<tr><td>약속의 장소·시간·별명·위치</td><td>약속 사람끼리 어디쯤인지 보기</td><td>잠근 채 서버. 위치는 약속 1시간 전부터 2시간 뒤까지, ‘출발했어요’를 누른 사람만 보임. 끝나면 모두 지움. 웹으로 들어온 사람은 페이지를 연 동안만</td></tr>
<tr><td>위치가 멈춘 까닭(위치 꺼짐·권한 꺼짐·폰 꺼짐·인터넷 끊김)과 그 시각</td><td>가족이 왜 위치가 안 보이는지 알기</td><td>그룹 열쇠로 잠근 채 서버, 30일. 충격 센서 값과 하루 성적표는 폰 안에만</td></tr>
<tr><td>직접 고른 프로필 사진(작게 줄인 한 장)·그림·글자</td><td>지도와 목록에서 나를 알아보기</td><td>그룹 열쇠로 잠근 채 서버. 바꾸거나 그룹에서 나가면 지움. 다른 사람의 이름·사진을 내가 바꾼 것은 내 폰 안에만</td></tr>
<tr><td>조용한 SOS를 보낼 때의 위치, 직접 적은 내 모습, 위치 링크</td><td>말할 수 없을 때 가족에게 도움을 요청하고, 가족이 대신 신고하기</td><td>그룹 열쇠로 잠근 채 서버. 링크는 끄거나 6시간이 지나면 닫힘. 끄는 번호는 폰 안에만</td></tr>
<tr><td>그룹 안 역할(관리자·가족·손님)과 손님 기간, 들어오기를 기다리는 사람의 별명</td><td>초대 확인, 권한 지키기, 내보내기</td><td>역할은 무작위 번호로 서버에, 별명은 잠근 채. 나가면 지우고, 기다리는 신청은 7일 뒤 지움</td></tr>
<tr><td>재난 소식을 받을 지역(한국은 시·도, 그 밖은 약 500km 칸)</td><td>큰 재난 때 폰을 먼저 깨우기</td><td>Google Firebase의 알림 구독. 회사 서버에는 남지 않음</td></tr>
<tr><td>블루투스 스치기 흔적: 무작위 번호, 들은 곳(약 10m로 줄임), 시각, 배터리</td><td>통신이 끊긴 가족의 마지막 흔적을 근처 알로링크 폰이 전하기</td><td>서버, 72시간. 그 무작위 번호가 속한 그룹 사람에게만 보임</td></tr>
<tr><td>앱 오류 알림(직접 켠 경우에만): 앱 버전, 폰 기종, 안드로이드 버전, 오류 난 자리</td><td>고장을 찾아 고치기</td><td>서버, 30일. 누구의 폰인지는 남기지 않음. 앱에서 언제든 끔</td></tr>
<tr><td>알림 번호(푸시 토큰)</td><td>가족 소식이 왔을 때 폰 깨우기</td><td>서버 → Google Firebase. 그룹에서 나가면 지움</td></tr>
<tr><td>가족 전화번호(연락처에서 고른 것만), 구조 카드(지병·알레르기 등), 운전·이동 기록, 앱 멈춤 기록</td><td>전화 걸기, 구조 때 보여 주기, 내 기록 보기, 자동 점검</td><td>이용자의 폰 안. 운전·이동 기록 30일</td></tr>
</table>
<p>회사는 카드·결제 정보, 전화번호, 이름을 서버에 받지 않습니다. 블루투스로는 무작위 번호만 내보냅니다.</p>
<p><b>구글 계정 백업(직접 켠 경우에만):</b> 내 이름·사진, 그룹에 다시 들어가는 열쇠, 그룹과 장소, 설정, 지난 30일 이동 기록, 활동 기록, 가족 전화번호, 구조 카드(지병·알레르기 등 직접 적은 건강 정보)를 이용자 본인 구글 드라이브의 앱 전용 칸에 저장합니다. 회사 서버에는 저장하지 않으며, 앱은 드라이브의 다른 파일을 볼 수 없습니다. 앱의 설정에서 언제든 끄고 저장된 백업을 지울 수 있습니다. 구글에서 받은 정보는 백업과 되살리기에만 쓰고, 다른 곳에 넘기거나 광고에 쓰지 않습니다.</p>
<p><b>잃어버린 폰:</b> 새 폰에서 되살리면서 ‘잃어버렸어요’를 고르면, 옛 폰의 위치를 잠근 채 서버에 두어 그룹 사람만 볼 수 있습니다. 마지막 위치를 받은 때부터 7일 뒤에는 보이지 않으며, 찾았다고 누르거나 그룹에서 나가면 지웁니다.</p>

<h2>2. 위치정보</h2>
<ul>
<li>위치는 그룹에 들어 있고 ‘위치 보여 주기’를 켰을 때만 그룹 사람에게 보입니다. 언제든 가리거나 동네 정도로만 보이게 할 수 있습니다.</li>
<li>하루 안부: 가족이 부탁하고 이용자가 동의한 때에만 켜집니다. 폰은 잠금을 풀었는지, 통화 중인지, 걷거나 움직였는지를 폰 안에서만 보고, 부탁한 사람에게 “평소와 비슷한 패턴이에요” 또는 “안부해 보세요”만 잠근 채 보냅니다. 통화 상대와 내용, 본 화면, 있었던 곳은 이 알림에 들어가지 않습니다. 언제든 끌 수 있습니다.</li>
<li>내릴 곳 찾기: 정류장이나 버스 번호를 찾을 때는 찾는 말과 시·군 이름만 서버로 보냅니다. 이용자의 위치는 보내지 않으며, 누가 찾았는지 적지 않습니다.</li>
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
<tr><td>Google LLC (Firebase)</td><td>미국</td><td>알림 번호, 재난 소식 지역</td><td>폰 깨우기 알림, 재난 지역 알림</td></tr>
<tr><td>네이버클라우드 (지도)</td><td>한국</td><td>지도를 보는 곳의 좌표, 접속 주소</td><td>앱 안 한국 지도와 로드뷰, 약속 웹 페이지의 한국 지도</td></tr>
<tr><td>Google LLC (지도)</td><td>미국</td><td>지도를 보는 곳의 좌표, 접속 주소</td><td>앱 안 외국 지도, 링크·약속 웹 페이지의 구글 지도, 외국 로드뷰(구글 지도 앱)</td></tr>
</table>
<p>모두 암호화 통신(HTTPS)으로 보냅니다. 대피소 목록, 오프라인 지도, 제한속도·철길 자료를 받을 때는 이용자 정보를 보내지 않습니다.</p>

<h2>5. 보유 기간과 파기</h2>
<p>위 표의 기간이 지나면 서버에서 저절로 지웁니다. 그룹에서 나가면 내 상자와 알림 번호를 지웁니다. 폰 안의 정보는 앱을 지우면 함께 사라집니다.</p>

<h2>6. 제3자 제공</h2>
<p>회사는 이용자의 정보를 제3자에게 제공하지 않습니다. 단, SOS를 누르거나 이용자가 켠 만남 타이머·귀갓길·하루 안부에 답이 없으면 이용자가 정한 사람에게 이용자의 폰이 직접 문자(이름, 상황, 위치)를 보내고, 119 전화는 폰이 직접 겁니다.</p>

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
<p class="meta">ALOLINK app · ALOLINK · Effective on release · Updated December 29, 2026 (draft — finalized after legal review)</p>
<p>ALOLINK (“we”) runs the ALOLINK app (the “app”) for sharing location with family and groups, checking in on each other, and preparing for disasters. We follow Korea’s Personal Information Protection Act, the Location Information Act, and other applicable laws.</p>

<div class="card"><b>At a glance</b><ul>
<li>No sign-up and no ads. You can use a nickname instead of your name.</li>
<li>Your location, status and daily path shown to your group pass through our server <b>locked with your group’s key</b>. We cannot open them.</li>
<li>Family phone numbers, your rescue card and driving analysis stay <b>on your phone only</b>. If you turn on Google backup, some of your data is saved in your own Google Drive.</li>
<li>App error logs also stay on your phone. <b>Only if you turn on</b> “Send error reports” do we receive the app version, phone model, Android version and where the error happened. Your location and name are never sent.</li>
<li>Speeding and train detection, nearest shelters and disaster-alert matching are all computed on your phone, so your location is not sent to our server for them.</li>
</ul></div>

<h2>1. What we process and why</h2>
<table>
<tr><th>Information</th><th>Purpose</th><th>Where · how long</th></tr>
<tr><td>Nickname, location, battery, movement (walking, driving…), check-in status and the needs you choose in a disaster (injured, water, food, medicine…), place arrivals and departures, today’s path, driving summary</td><td>Letting group members see each other</td><td>Our server (Cloudflare), locked with the group key. Paths 30 days; a group unused for 30 days is deleted</td></tr>
<tr><td>Quick replies (Are you OK? · I’m OK · On my way · Call me…), find-my-phone signals (including the finder’s location)</td><td>Short signals between group members</td><td>Server, locked, 7 days</td></tr>
<tr><td>Location in a “show my location” link</td><td>Letting the link’s recipient see you</td><td>Server, locked with the key inside the link, up to 24 hours or until you stop it</td></tr>
<tr><td>Meetup place, time, nicknames and locations</td><td>Seeing where everyone is on the way to a meetup</td><td>Server, locked. Locations are visible only from 1 hour before to 2 hours after, and only for people who tapped “On my way”. Everything is deleted when it ends. Web guests share only while the page is open</td></tr>
<tr><td>Why location stopped (location off, permission off, phone off, no internet) and when</td><td>Letting family know why you are not visible</td><td>Server, locked with the group key, 30 days. Impact sensor values and the daily report stay on your phone</td></tr>
<tr><td>Profile photo you choose (one small image), emoji or letters</td><td>Recognizing you on the map and in lists</td><td>Server, locked with the group key. Deleted when you change it or leave the group. Names and photos you set for others stay on your phone</td></tr>
<tr><td>Location during a Silent SOS, the description you wrote, and a location link</td><td>Asking family for help when you cannot speak, so they can report for you</td><td>Server, locked with the group key. The link closes when you stop it or after 6 hours. Your stop code stays on your phone</td></tr>
<tr><td>Role in a group (admin, member, guest), guest period, nickname of people waiting to join</td><td>Approving invites, enforcing permissions, removing people</td><td>Roles are kept on the server under a random ID; nicknames are locked. Deleted when you leave; pending requests are deleted after 7 days</td></tr>
<tr><td>Region for disaster alerts (province in Korea, a cell of about 500 km elsewhere)</td><td>Waking your phone first in a major disaster</td><td>Google Firebase topic subscription. Not stored on our server</td></tr>
<tr><td>Bluetooth pass-by traces: random ID, where it was heard (rounded to about 10 m), time, battery</td><td>Letting nearby ALOLINK phones carry a family member’s last trace when their network is down</td><td>Server, 72 hours. Visible only to the group that random ID belongs to</td></tr>
<tr><td>Error reports (only if you turn them on): app version, phone model, Android version, where the error happened</td><td>Finding and fixing problems</td><td>Server, 30 days. We do not record whose phone it was. Turn off any time in the app</td></tr>
<tr><td>Notification token</td><td>Waking your phone when family news arrives</td><td>Server → Google Firebase. Deleted when you leave the group</td></tr>
<tr><td>Family phone numbers (only those you pick from contacts), rescue card (conditions, allergies…), driving and movement history, app crash log</td><td>Calling, showing rescuers, viewing your own history, self-check</td><td>On your phone only. Movement history 30 days</td></tr>
</table>
<p>Our server never receives card or payment details, phone numbers or names. Bluetooth broadcasts only a random ID.</p>
<p><b>Google account backup (only if you turn it on):</b> your name and photo, the keys to rejoin your groups, groups and places, settings, 30 days of movement history, activity records, family phone numbers and your rescue card (health details you entered) are saved in an app-only area of your own Google Drive. They are not stored on our server, and the app cannot see your other Drive files. You can turn it off and delete the saved backup in Settings at any time. Information received from Google is used only for backup and restore, and is never passed to others or used for ads.</p>
<p><b>Lost phone:</b> if you choose “I lost it” while restoring on a new phone, the old phone's location is kept locked on our server so that only your group can see it. It is no longer shown 7 days after the last location received, and is deleted when you mark it as found or leave the group.</p>

<h2>2. Location information</h2>
<ul>
<li>Your location is visible to your group only while you are in a group with sharing turned on. You can hide it, or show only your neighborhood, at any time.</li>
<li>Daily check-in: turned on only when a family member asks and you agree. Your phone looks, on the phone only, at whether it was unlocked, in a call, or moved, and sends the person who asked just “A day much like usual” or “Try checking in”, locked. Who you called, what you viewed and where you were are not part of this notice. You can turn it off anytime.</li>
<li>Finding your stop: when you search for a stop or bus number, only the search words and the name of the city or county go to our server. Your location is not sent, and we do not record who searched.</li>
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
<tr><td>Google LLC (Firebase)</td><td>USA</td><td>Notification token, disaster-alert region</td><td>Wake-up notifications, regional disaster alerts</td></tr>
<tr><td>NAVER Cloud Corp. (Maps)</td><td>South Korea</td><td>Coordinates of the area being viewed, IP address</td><td>Maps and street view in Korea in the app, and maps in Korea on meetup web pages</td></tr>
<tr><td>Google LLC (Maps)</td><td>USA</td><td>Coordinates of the area being viewed, IP address</td><td>Maps outside Korea in the app, on link and meetup web pages, and street view outside Korea (Google Maps app)</td></tr>
</table>
<p>All transfers use encrypted connections (HTTPS). Downloading the shelter list, offline maps, or speed-limit and rail data sends no user information.</p>

<h2>5. Retention and deletion</h2>
<p>Server data is deleted automatically after the periods above. Leaving a group deletes your box and notification token. Data on your phone is removed when you uninstall the app.</p>

<h2>6. Sharing with third parties</h2>
<p>We do not share your information with third parties. When you press SOS, or don't answer a meeting timer, trip home or daily check-in you turned on, your own phone texts the people you chose (your name, situation and location) and calls emergency services directly.</p>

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


ES = """
<h1>Política de privacidad</h1>
<p class="meta">App ALOLINK · ALOLINK · Vigente desde el lanzamiento · Actualizada el 29 de diciembre de 2026 (borrador; se cerrará tras revisión legal)</p>
<p>ALOLINK (“nosotros”) gestiona la app ALOLINK (la “app”), que sirve para compartir la ubicación con la familia y los grupos, saber si los demás están bien y prepararse ante desastres. Cumplimos la Ley de Protección de Datos Personales de Corea, la Ley de Información de Ubicación y las demás leyes aplicables.</p>

<div class="card"><b>En resumen</b><ul>
<li>Sin registro y sin anuncios. Puedes usar un apodo en lugar de tu nombre.</li>
<li>Tu ubicación, tu estado y tu recorrido del día que ve tu grupo pasan por nuestro servidor <b>cerrados con la clave de tu grupo</b>. Nosotros no podemos abrirlos.</li>
<li>Los números de teléfono de tu familia, tu tarjeta de rescate y el análisis de conducción se quedan <b>solo en tu teléfono</b>. Si activas la copia en Google, parte de tus datos se guarda en tu propio Google Drive.</li>
<li>Los registros de errores también se quedan en tu teléfono. <b>Solo si activas</b> «Enviar informes de errores» recibimos la versión de la app, el modelo, la versión de Android y el punto del error. Nunca se envían tu ubicación ni tu nombre.</li>
<li>El exceso de velocidad, la detección de trenes, los refugios más cercanos y la comprobación de alertas de desastre se calculan en tu teléfono, así que tu ubicación no se envía a nuestro servidor para ello.</li>
</ul></div>

<h2>1. Qué tratamos y para qué</h2>
<table>
<tr><th>Información</th><th>Finalidad</th><th>Dónde · cuánto tiempo</th></tr>
<tr><td>Apodo, ubicación, batería, movimiento (a pie, en coche…), estado del “estoy bien” y lo que indiques necesitar en un desastre (herido, agua, comida, medicinas…), llegadas y salidas de lugares, recorrido de hoy, resumen de conducción</td><td>Que los miembros del grupo se vean entre sí</td><td>Nuestro servidor (Cloudflare), cerrado con la clave del grupo. Recorridos 30 días; un grupo sin usar durante 30 días se borra</td></tr>
<tr><td>Respuestas rápidas (¿Estás bien? · Estoy bien · Voy de camino · Llámame…), señales de buscar el teléfono (incluida la ubicación de quien busca)</td><td>Señales breves entre miembros del grupo</td><td>Servidor, cerrado, 7 días</td></tr>
<tr><td>Ubicación en un enlace de “mostrar mi ubicación”</td><td>Que quien recibe el enlace pueda verte</td><td>Servidor, cerrado con la clave incluida en el enlace, hasta 24 horas o hasta que lo detengas</td></tr>
<tr><td>Lugar, hora, apodos y ubicaciones de un encuentro</td><td>Ver por dónde va cada uno</td><td>Servidor, cerrado. Las ubicaciones se ven solo desde 1 hora antes hasta 2 horas después, y solo de quienes tocaron «Ya salí». Todo se borra al terminar. Los invitados web solo comparten mientras la página está abierta</td></tr>
<tr><td>Por qué se detuvo la ubicación (ubicación o permiso desactivado, teléfono apagado, sin internet) y cuándo</td><td>Que la familia sepa por qué no te ve</td><td>Servidor, cifrado con la clave del grupo, 30 días. Los datos del sensor de impacto y el informe del día quedan en tu teléfono</td></tr>
<tr><td>Foto de perfil que eliges (una imagen pequeña), emoji o letras</td><td>Reconocerte en el mapa y en las listas</td><td>Servidor, cifrada con la clave del grupo. Se borra al cambiarla o al salir del grupo. Los nombres y fotos que pones a otros quedan en tu teléfono</td></tr>
<tr><td>Ubicación durante un SOS silencioso, la descripción que escribiste y un enlace de ubicación</td><td>Pedir ayuda a la familia cuando no puedes hablar, para que avise por ti</td><td>Servidor, cifrado con la clave del grupo. El enlace se cierra al apagarlo o tras 6 horas. Tu código queda en tu teléfono</td></tr>
<tr><td>Rol en el grupo (administrador, miembro, invitado), plazo de los invitados y apodo de quien espera entrar</td><td>Aprobar invitaciones, aplicar permisos y quitar personas</td><td>Los roles se guardan en el servidor con un ID aleatorio; los apodos, cerrados. Se borran al salir; las solicitudes pendientes, a los 7 días</td></tr>
<tr><td>Región para alertas de desastre (provincia en Corea, una celda de unos 500 km en el resto)</td><td>Activar tu teléfono primero en un gran desastre</td><td>Suscripción a un tema de Google Firebase. No se guarda en nuestro servidor</td></tr>
<tr><td>Rastros de cruce por Bluetooth: ID aleatorio, dónde se captó (redondeado a unos 10 m), hora, batería</td><td>Que los teléfonos ALOLINK cercanos lleven el último rastro de un familiar cuando su red no funciona</td><td>Servidor, 72 horas. Solo lo ve el grupo al que pertenece ese ID aleatorio</td></tr>
<tr><td>Informes de errores (solo si los activas): versión de la app, modelo, versión de Android, punto del error</td><td>Encontrar y corregir fallos</td><td>Servidor, 30 días. No registramos de quién era el teléfono. Puedes desactivarlo en la app</td></tr>
<tr><td>Token de notificaciones</td><td>Activar tu teléfono cuando llegan noticias de la familia</td><td>Servidor → Google Firebase. Se borra al salir del grupo</td></tr>
<tr><td>Números de teléfono de la familia (solo los que eliges de tus contactos), tarjeta de rescate (enfermedades, alergias…), historial de conducción y movimiento, registro de fallos de la app</td><td>Llamar, mostrar a los equipos de rescate, ver tu propio historial, autocomprobación</td><td>Solo en tu teléfono. Historial de movimiento 30 días</td></tr>
</table>
<p>Nuestro servidor nunca recibe datos de tarjetas o pagos, números de teléfono ni nombres. El Bluetooth solo emite un ID aleatorio.</p>
<p><b>Copia en tu cuenta de Google (solo si la activas):</b> tu nombre y foto, las claves para volver a tus grupos, grupos y lugares, ajustes, 30 días de recorridos, tus actividades, los teléfonos de la familia y tu tarjeta de rescate (datos de salud que escribiste) se guardan en un área de tu propio Google Drive exclusiva de la app. No se guardan en nuestro servidor y la app no puede ver tus otros archivos de Drive. Puedes desactivarla y borrar la copia en Ajustes cuando quieras. La información recibida de Google solo se usa para copiar y recuperar; no se cede ni se usa para publicidad.</p>
<p><b>Móvil perdido:</b> si eliges «Lo perdí» al recuperar en un móvil nuevo, la ubicación del anterior se guarda cifrada en nuestro servidor y solo la ve tu grupo. Deja de mostrarse 7 días después de la última ubicación recibida y se borra al marcarlo como encontrado o al salir del grupo.</p>

<h2>2. Información de ubicación</h2>
<ul>
<li>Tu grupo solo ve tu ubicación mientras estás en un grupo con la opción de compartir activada. Puedes ocultarla, o mostrar solo tu barrio, en cualquier momento.</li>
<li>Aviso diario: solo se activa si un familiar lo pide y tú aceptas. Tu teléfono comprueba, solo en el propio teléfono, si se desbloqueó, si hay una llamada o si te moviste, y envía a quien lo pidió, de forma cifrada, solo «Un día parecido a los habituales» o «Ponte en contacto». No incluye con quién hablaste, qué miraste ni dónde estuviste. Puedes desactivarlo cuando quieras.</li>
<li>Buscar tu parada: al buscar una parada o un número de bus, solo se envían a nuestro servidor las palabras buscadas y el nombre de la ciudad o condado. No se envía tu ubicación ni se registra quién buscó.</li>
<li>El exceso de velocidad se calcula en tu teléfono con los límites de la red vial estándar del Ministerio de Territorio, Infraestructura y Transporte de Corea; los trenes y el metro, con datos de vías y estaciones descargados en tu teléfono. Solo el resultado entra en el resumen de conducción que ve tu grupo.</li>
<li>Cuando alguien usa buscar el teléfono, su ubicación actual viaja dentro de la señal cerrada hasta tu teléfono. Tu teléfono solo suena si esa persona está a menos de 30 m, y no guarda su ubicación.</li>
<li>Nuestro servidor recoge alertas de desastre de organismos públicos (Ministerio del Interior y Seguridad de Corea, Administración Meteorológica de Corea, USGS, GDACS); tu teléfono decide por sí mismo si una alerta afecta al lugar donde estás.</li>
</ul>

<h2>3. Permisos</h2>
<ul>
<li>Ubicación (incluido “permitir siempre”): mostrar a tu grupo dónde estás, avisos de lugares, vigilancia de actividad, búsqueda de refugios</li>
<li>Actividad física: saber si vas a pie o en coche</li>
<li>Bluetooth: transmisión por cruce (solo ID aleatorio)</li>
<li>Notificaciones y notificaciones a pantalla completa: “estoy bien”, SOS, pantallas de confirmación</li>
<li>Contactos: sin permiso; solo recibimos el número que eliges.</li>
</ul>

<h2>4. Encargados del tratamiento y transferencias internacionales</h2>
<table>
<tr><th>Destinatario</th><th>País</th><th>Datos</th><th>Finalidad</th></tr>
<tr><td>Cloudflare, Inc.</td><td>EE. UU. y otros</td><td>Datos de grupo cerrados, rastros de cruce, tokens de notificaciones, dirección IP</td><td>Funcionamiento del servidor de relevo</td></tr>
<tr><td>Google LLC (Firebase)</td><td>EE. UU.</td><td>Token de notificaciones, región de alertas de desastre</td><td>Notificaciones para activar el teléfono, alertas regionales de desastre</td></tr>
<tr><td>NAVER Cloud Corp. (mapas)</td><td>Corea del Sur</td><td>Coordenadas de la zona que se está viendo, dirección IP</td><td>Mapas y vista de calle de Corea en la app, y mapas de Corea en las páginas web de encuentros</td></tr>
<tr><td>Google LLC (Maps)</td><td>EE. UU.</td><td>Coordenadas de la zona que se está viendo, dirección IP</td><td>Mapas fuera de Corea en la app, en las páginas web de enlaces y encuentros, y Street View fuera de Corea (app Google Maps)</td></tr>
</table>
<p>Todas las transferencias usan conexiones cifradas (HTTPS). Descargar la lista de refugios, los mapas sin conexión o los datos de límites de velocidad y vías no envía ningún dato del usuario.</p>

<h2>5. Conservación y eliminación</h2>
<p>Los datos del servidor se borran automáticamente al terminar los plazos indicados. Al salir de un grupo se borran tu buzón y tu token de notificaciones. Los datos de tu teléfono se eliminan al desinstalar la app.</p>

<h2>6. Cesión a terceros</h2>
<p>No cedemos tu información a terceros. Cuando pulsas SOS, o si no respondes al temporizador de cita, la vuelta a casa o el control diario que activaste, es tu propio teléfono el que envía un SMS (nombre, situación y ubicación) a las personas que elegiste y llama directamente a emergencias.</p>

<h2>7. Tus derechos</h2>
<p>En la app puedes ocultar tu ubicación, salir de un grupo o borrar tu historial. Para cualquier otra cosa, escríbenos a la dirección de abajo; respondemos en un plazo de 10 días hábiles.</p>

<h2>8. Menores</h2>
<p>Para menores de 14 años, un padre, madre o tutor debe crear el grupo y configurar la app junto con ellos. No recogemos por separado información de menores.</p>

<h2>9. Responsable de privacidad</h2>
<p>Responsable: {OFFICER_ES} · Correo: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>10. Fuentes de datos</h2>
<p>Mapas © colaboradores de OpenStreetMap · Protomaps · Google. Límites de velocidad: datos estándar de nodos y enlaces del Ministerio de Territorio, Infraestructura y Transporte de Corea. Refugios: Ministerio del Interior y Seguridad de Corea. Alertas de desastre: Ministerio del Interior y Seguridad de Corea, Administración Meteorológica de Corea, USGS, GDACS.</p>

<h2>11. Cambios</h2>
<p>Anunciaremos los cambios en la app y en esta página 7 días antes de que entren en vigor.</p>
"""

JA = """
<h1>プライバシーポリシー</h1>
<p class="meta">ALOLINKアプリ · ALOLINK · 公開日から適用 · 2026年12月29日更新（草案。法務確認後に確定）</p>
<p>ALOLINK（以下「当社」）は、家族やグループとの位置共有、お互いの安否確認、災害への備えのためのアプリ「ALOLINK」（以下「本アプリ」）を運営しています。当社は韓国の個人情報保護法、位置情報法その他の関係法令を守ります。</p>

<div class="card"><b>ひと目でわかるポイント</b><ul>
<li>会員登録も広告もありません。本名の代わりにニックネームを使えます。</li>
<li>グループに見せる位置・状態・今日の移動経路は、<b>グループの鍵でかけたまま</b>当社のサーバーを通ります。当社は中身を開けません。</li>
<li>家族の電話番号、救助カード、運転の分析は<b>あなたのスマホの中だけ</b>に保存されます。Googleバックアップをオンにすると、一部を自分のGoogleドライブに保存します。</li>
<li>アプリのエラー記録もスマホの中に保存されます。「エラーを自動で送信」を<b>自分でオンにした場合のみ</b>、アプリ版・機種・Android版・エラー箇所を当社に送ります。位置や名前は送りません。</li>
<li>速度超過・列車の判定、近くの避難所探し、災害警報が今いる場所に当たるかどうかは、すべてスマホの中で計算するため、そのために位置をサーバーへ送ることはありません。</li>
</ul></div>

<h2>1. 扱う情報と目的</h2>
<table>
<tr><th>情報</th><th>目的</th><th>保存先・期間</th></tr>
<tr><td>ニックネーム、位置、バッテリー、移動の様子（徒歩・運転など）、安否の状態と、災害時に自分で選んだ必要なもの（けが・水・食べ物・薬など）、場所への到着・出発、今日の経路、運転のまとめ</td><td>グループのメンバー同士で見られるようにするため</td><td>当社サーバー（Cloudflare）、グループの鍵でかけて保存。経路は30日、30日使われないグループは削除</td></tr>
<tr><td>クイック返信（大丈夫？・大丈夫です・向かっています・電話してなど）、スマホを探す合図（探す人の位置を含む）</td><td>グループのメンバー間の短い合図</td><td>サーバー、鍵付き、7日</td></tr>
<tr><td>「位置を見せる」リンクの位置</td><td>リンクを受け取った人があなたを見られるようにするため</td><td>サーバー、リンク内の鍵でかけて保存、最長24時間またはあなたが止めるまで</td></tr>
<tr><td>約束の場所・時間・ニックネーム・位置</td><td>約束に向かう人どうしが今どこかを見るため</td><td>サーバー、鍵付き。位置は1時間前から2時間後まで、「出発しました」を押した人だけ表示。終わるとすべて削除。Webの参加者はページを開いている間だけ共有</td></tr>
<tr><td>位置が止まった理由（位置情報オフ・許可オフ・電源オフ・ネット切断）とその時刻</td><td>なぜ位置が見えないかを家族が知るため</td><td>グループの鍵でロックしてサーバーに30日。衝撃センサーの値と1日のレポートはスマホの中だけ</td></tr>
<tr><td>自分で選んだプロフィール写真（小さくした1枚）・絵文字・文字</td><td>地図や一覧で見分けるため</td><td>グループの鍵でロックしてサーバーに保存。変更またはグループを抜けると削除。他の人に付けた名前・写真は自分のスマホの中だけ</td></tr>
<tr><td>サイレントSOS中の位置、自分で書いた特徴、位置リンク</td><td>話せない時に家族へ助けを求め、家族が代わりに通報できるようにするため</td><td>グループの鍵でロックしてサーバーに保存。リンクは止めるか6時間で閉じる。止める番号はスマホの中だけ</td></tr>
<tr><td>グループでの役割（管理者・メンバー・ゲスト）とゲストの期間、参加待ちの人のニックネーム</td><td>招待の承認、権限の管理、退出させるため</td><td>役割はランダムな番号でサーバーに、ニックネームは鍵付きで保存。抜けると削除、参加待ちは7日後に削除</td></tr>
<tr><td>災害情報を受け取る地域（韓国は市・道、それ以外は約500kmの区画）</td><td>大きな災害のとき先にスマホを起こすため</td><td>Google Firebaseの通知購読。当社サーバーには残りません</td></tr>
<tr><td>Bluetoothのすれ違い記録：ランダムID、受信した場所（約10mに丸める）、時刻、バッテリー</td><td>家族の通信が途切れたとき、近くのALOLINKスマホが最後の手がかりを運ぶため</td><td>サーバー、72時間。そのランダムIDが属するグループだけが見られます</td></tr>
<tr><td>エラー報告（自分でオンにした場合のみ）：アプリ版、機種、Android版、エラー箇所</td><td>不具合を見つけて直すため</td><td>サーバー、30日間。誰のスマホかは記録しません。アプリでいつでもオフにできます</td></tr>
<tr><td>通知トークン</td><td>家族からの知らせが届いたときにスマホを起こすため</td><td>サーバー → Google Firebase。グループを抜けると削除</td></tr>
<tr><td>家族の電話番号（連絡先から選んだものだけ）、救助カード（持病・アレルギーなど）、運転・移動の記録、アプリのクラッシュ記録</td><td>電話をかける、救助隊に見せる、自分の記録を見る、自己点検</td><td>スマホの中だけ。移動の記録は30日</td></tr>
</table>
<p>当社サーバーはカード・決済情報、電話番号、名前を一切受け取りません。Bluetoothで送るのはランダムIDだけです。</p>
<p><b>Googleアカウントへのバックアップ（自分でオンにした場合のみ）：</b>名前と写真、グループに戻るための鍵、グループと場所、設定、30日間の移動記録、活動記録、家族の電話番号、救助カード（ご自身で入力した健康情報）を、ご自身のGoogleドライブのアプリ専用領域に保存します。当社サーバーには保存せず、アプリはドライブのほかのファイルを見られません。設定からいつでもオフにし、保存済みのバックアップを消せます。Googleから受け取った情報はバックアップと復元にだけ使い、他者への提供や広告には使いません。</p>
<p><b>なくしたスマホ：</b>新しいスマホで元に戻すときに「なくしました」を選ぶと、前のスマホの位置をロックしたままサーバーに置き、グループの人だけが見られます。最後の位置を受け取ってから7日後に表示されなくなり、見つかったと押すかグループを抜けると削除します。</p>

<h2>2. 位置情報</h2>
<ul>
<li>あなたの位置がグループに見えるのは、共有をオンにしたグループに入っている間だけです。いつでも隠したり、町名だけ見せたりできます。</li>
<li>毎日の安否：家族がお願いし、ご本人が同意したときだけオンになります。ロックを解除したか、通話中か、歩いたり動いたりしたかをスマホの中だけで確認し、お願いした人に「いつもと同じような一日です」または「連絡してみてください」だけを鍵をかけて送ります。通話の相手や内容、見た画面、居場所は含まれません。いつでもオフにできます。</li>
<li>降りる場所の検索：停留所やバス番号を検索するとき、検索した言葉と市・郡の名前だけをサーバーに送ります。位置は送らず、誰が検索したかも記録しません。</li>
<li>速度超過は、韓国国土交通部の標準道路網の制限速度をもとにスマホの中で判定し、列車・地下鉄はスマホに入れた線路・駅のデータで判定します。グループが見る運転のまとめには結果だけが入ります。</li>
<li>誰かが「スマホを探す」を使うと、その人の今の位置が鍵付きの合図に入ってあなたのスマホに届きます。その人が30m以内にいるときだけ音が鳴り、位置は残しません。</li>
<li>当社サーバーは公的機関（韓国行政安全部、韓国気象庁、USGS、GDACS）の災害警報を集め、その警報が今いる場所に当たるかどうかはスマホが自分で判断します。</li>
</ul>

<h2>3. 権限</h2>
<ul>
<li>位置（「常に許可」を含む）：グループに位置を見せる、場所のお知らせ、外出の見守り、避難所探し</li>
<li>身体活動：歩いているか運転しているかを知るため</li>
<li>Bluetooth：すれ違いの中継（ランダムIDのみ）</li>
<li>通知・全画面通知：安否確認、SOS、確認画面</li>
<li>連絡先：権限は使いません。あなたが選んだ番号ひとつだけを受け取ります。</li>
</ul>

<h2>4. 委託先と国外への移転</h2>
<table>
<tr><th>移転先</th><th>国</th><th>項目</th><th>目的</th></tr>
<tr><td>Cloudflare, Inc.</td><td>米国ほか</td><td>鍵付きのグループデータ、すれ違い記録、通知トークン、IPアドレス</td><td>中継サーバーの運営</td></tr>
<tr><td>Google LLC (Firebase)</td><td>米国</td><td>通知トークン、災害情報の地域</td><td>スマホを起こす通知、地域の災害通知</td></tr>
<tr><td>NAVER Cloud Corp.（地図）</td><td>韓国</td><td>表示している地域の座標、IPアドレス</td><td>アプリ内の韓国の地図とストリートビュー、約束のWebページの韓国の地図</td></tr>
<tr><td>Google LLC (Maps)</td><td>米国</td><td>表示している地域の座標、IPアドレス</td><td>アプリ内の韓国以外の地図、リンク・待ち合わせのWebページのGoogleマップ、韓国以外のストリートビュー（Googleマップアプリ）</td></tr>
</table>
<p>すべての移転は暗号化された通信（HTTPS）で行います。避難所リスト、オフライン地図、制限速度・線路データのダウンロードでは利用者の情報を送りません。</p>

<h2>5. 保存期間と削除</h2>
<p>サーバーのデータは上の期間が過ぎると自動で削除されます。グループを抜けると、あなたの保管箱と通知トークンが削除されます。スマホの中のデータはアプリを削除すると消えます。</p>

<h2>6. 第三者への提供</h2>
<p>あなたの情報を第三者に提供しません。SOSを押したとき、またはオンにした待ち合わせタイマー・帰り道・毎日の見守りに返事がないとき、あなた自身のスマホが選んだ人にSMS（名前・状況・位置）を送り、緊急通報先に直接電話をかけます。</p>

<h2>7. あなたの権利</h2>
<p>アプリの中で位置を隠す、グループを抜ける、記録を消すことができます。そのほかのことは下記までご連絡ください。10営業日以内にお返事します。</p>

<h2>8. 子ども</h2>
<p>14歳未満のお子さまは、保護者がグループを作り、一緒にアプリを設定してください。お子さまの情報を別に集めることはありません。</p>

<h2>9. 個人情報保護責任者</h2>
<p>責任者：ALOLINK代表（個人情報保護責任者） · メール：<a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>10. データの出典</h2>
<p>地図 © OpenStreetMap contributors · Protomaps · Google。制限速度：韓国国土交通部 標準ノードリンクデータ。避難所：韓国行政安全部。災害警報：韓国行政安全部、韓国気象庁、USGS、GDACS。</p>

<h2>11. 変更</h2>
<p>変更は、適用の7日前にアプリとこのページでお知らせします。</p>
"""

S = [("ko", KO), ("en", EN), ("es", ES), ("ja", JA)]
