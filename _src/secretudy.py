# 시크리터디(Secretudy) 개인정보 처리방침·이용약관 — 2026-12-22 작성 (초안, 출시 전 법률 검토 후 확정)
# 앱 코드 기준(secretudy 저장소 12.22): 폰 밖으로 나가는 것 = 중계 서버(학교 이름·학교 코드·날짜, 시험 연도), RevenueCat(구독), Expo(업데이트), 구글 ML Kit(글자 읽기 동작 정보). AI 기능은 아직 없음.
P_KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">시크리터디(Secretudy) · 알로링크 · 시행일: 출시일 · 2026년 12월 22일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<p>알로링크(이하 ‘회사’)는 학습 도우미 앱 시크리터디(이하 ‘앱’)를 운영하며 「개인정보 보호법」 등 관련 법령을 지킵니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>공부 계획과 기록, 오답·핵심노트 사진, 시험 범위·시간표, 학교·학년·반, 활동 모음은 <b>내 폰 안에만</b> 저장됩니다. 회사 서버에는 저장하지 않습니다.</li>
<li>회원가입이 없고 광고가 없습니다. 이름·전화번호·이메일을 받지 않습니다.</li>
<li>학교 시간표·학사일정을 받을 때만 <b>학교 이름 또는 학교 코드</b>가 회사 중계 서버를 거쳐 나이스(교육부)로 갑니다. 학년·반·이름은 보내지 않습니다.</li>
<li>사진 속 글자 읽기는 폰 안에서 합니다. 사진을 밖으로 보내지 않습니다.</li>
</ul></div>

<h2>1. 처리하는 정보와 목적</h2>
<table>
<tr><th>정보</th><th>목적</th><th>어디에</th></tr>
<tr><td>과목·교재·진도, 시험 날짜·범위·시간표, 공부 기록, 수행평가, 알림 설정, 활동 모음 글</td><td>공부 계획 짜기, 알림, 기록</td><td>이용자의 폰 안</td></tr>
<tr><td>오답·핵심노트·안내문 사진</td><td>오답노트·핵심노트, 글자 읽기(폰 안 처리)</td><td>이용자의 폰 안</td></tr>
<tr><td>학교·학년·반, 고른 시간표</td><td>학교 시간에 맞춘 계획·알림</td><td>이용자의 폰 안</td></tr>
<tr><td>학교 찾기에 쓴 학교 이름, 교육청 코드·학교 코드·날짜</td><td>학교 찾기, 그 학교 전체 시간표·학사일정 받기</td><td>회사 중계 서버(Cloudflare) → 나이스 교육정보 개방 포털. 저장·기록하지 않음</td></tr>
<tr><td>시험 연도(자격증 이용자)</td><td>국가자격 시험 일정 받기</td><td>회사 중계 서버 → 한국산업인력공단 공공데이터. 저장하지 않음</td></tr>
<tr><td>무작위 기기 번호, 구독 상품·구매 기록</td><td>구독 확인·복원</td><td>RevenueCat, 구글 플레이(또는 애플 앱스토어)</td></tr>
<tr><td>무작위 설치 번호, 앱·운영체제 버전, 업데이트 오류 기록</td><td>앱 업데이트 배포</td><td>Expo</td></tr>
<tr><td>기기 종류·앱 정보 등 글자 읽기 기능의 동작 정보(사진·글자 내용은 아님)</td><td>글자 읽기 기능 개선</td><td>Google(ML Kit)</td></tr>
</table>
<p>회사는 카드·결제 정보를 받지 않습니다. 중계 서버는 같은 질문을 잠시(최대 7일) 캐시해 다시 쓰며, 누가 물었는지는 남기지 않습니다.</p>

<h2>2. 이용하는 권한</h2>
<ul>
<li>카메라: 틀린 문제·핵심 내용·안내문을 찍을 때만 씁니다.</li>
<li>사진: 고른 사진을 오답노트·핵심노트에 넣을 때만 씁니다.</li>
<li>알림: 공부 시작·마감·하교·다음 주 미리 보기 알림을 폰 안에서 예약합니다.</li>
<li>인터넷: 학교 정보·시험 일정 받기, 구독 확인, 업데이트에 씁니다.</li>
</ul>

<h2>3. 백업</h2>
<p>안드로이드 폰에서 구글 계정 백업을 켜 두었다면, 폰의 기능으로 앱 기록이 이용자의 구글 계정에 함께 백업될 수 있습니다(아이폰은 iCloud). 이 백업은 회사가 아니라 이용자의 계정에 저장됩니다. 앱의 ‘기록 파일 보내기’는 이용자가 고른 곳으로만 파일을 보냅니다.</p>

<h2>4. 처리 위탁과 국외 이전</h2>
<table>
<tr><th>받는 곳</th><th>나라</th><th>항목</th><th>목적</th></tr>
<tr><td>Cloudflare, Inc.</td><td>미국 등</td><td>학교 이름 또는 학교 코드·날짜, 시험 연도, 접속 주소</td><td>중계 서버 운영</td></tr>
<tr><td>RevenueCat, Inc.</td><td>미국</td><td>무작위 기기 번호, 구매 기록</td><td>구독 관리</td></tr>
<tr><td>Expo (650 Industries, Inc.)</td><td>미국</td><td>무작위 설치 번호, 버전, 업데이트 오류</td><td>앱 업데이트</td></tr>
<tr><td>Google LLC</td><td>미국</td><td>글자 읽기 기능 동작 정보</td><td>ML Kit 기능 제공</td></tr>
</table>
<p>모두 기능을 쓰는 순간 암호화 통신(HTTPS)으로 보내며, 받는 곳의 보관 정책을 따릅니다. 나이스·한국산업인력공단에는 회사 중계 서버가 대신 묻고, 이용자의 기기 정보는 넘기지 않습니다.</p>

<h2>5. 보유 기간과 파기</h2>
<ul>
<li>폰 안의 정보: 이용자가 앱에서 지우거나 앱을 삭제할 때까지. 앱을 지우면 바로 사라집니다(계정 백업은 이용자의 계정 설정에 따름).</li>
<li>중계 서버: 저장하지 않으며, 같은 질문은 잠시(최대 7일) 캐시된 뒤 저절로 사라집니다.</li>
<li>구독 기록: 「전자상거래 등에서의 소비자보호에 관한 법률」에 따라 계약·청약철회 기록 5년, 대금결제 기록 5년, 소비자 불만·분쟁 기록 3년(스토어·RevenueCat에 보관).</li>
</ul>

<h2>6. 제3자 제공</h2>
<p>회사는 이용자의 정보를 제3자에게 제공하지 않습니다. 학부모·학교·학원과 연결하는 기능도 없습니다. 활동 모음 글 복사나 기록 파일 보내기는 이용자가 고른 곳으로만 보내집니다.</p>

<h2>7. 만 14세 미만 이용자</h2>
<p>앱은 중학생도 쓸 수 있습니다. 회사는 만 14세 미만 아동을 포함해 어떤 이용자의 개인정보도 회사 서버에 모으지 않으며, 위 표의 정보만 기능에 필요한 범위에서 처리합니다. 유료 구독은 스토어의 정책(보호자 동의·가족 결제 관리)을 따릅니다. 보호자는 아래 연락처로 문의할 수 있습니다.</p>

<h2>8. 이용자의 권리</h2>
<p>이용자와 법정대리인은 언제든 열람·정정·삭제·처리정지를 요청할 수 있습니다. 폰에 있는 정보는 앱에서 직접 고치고 지우며, 앱을 지우면 모두 사라집니다. 구독 기록 등 그 밖의 요청은 아래 연락처로 보내 주세요. 영업일 기준 10일 안에 답합니다.</p>

<h2>9. 안전 조치</h2>
<ul><li>서버와 주고받는 내용은 암호화(HTTPS)합니다.</li><li>나이스·공공데이터 인증키는 서버의 비밀값에만 두고 앱에 넣지 않습니다.</li><li>중계 서버에 접속 기록(로그)을 남기지 않습니다.</li></ul>

<h2>10. 개인정보 보호책임자</h2>
<p>책임자: {OFFICER_KO} · 이메일: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. 권익 침해 구제</h2>
<ul><li>개인정보분쟁조정위원회: 1833-6972 (www.kopico.go.kr)</li><li>개인정보침해신고센터: 118 (privacy.kisa.or.kr)</li><li>대검찰청: 1301 (www.spo.go.kr)</li><li>경찰청: 182 (ecrm.police.go.kr)</li></ul>

<h2>12. 방침의 변경</h2>
<p>이 방침이 바뀌면 시행 7일 전(이용자에게 불리하면 30일 전)에 앱과 이 페이지로 알립니다. 새 기능(예: AI로 손글씨·수식 읽기)이 생겨 밖으로 보내는 정보가 늘면, 그 기능을 쓰기 전에 앱에서 먼저 묻고 이 방침을 고칩니다.</p>
<p><a href="terms.html?lang=ko">이용약관 보기 ›</a></p>
"""

P_EN = """
<h1>Privacy Policy</h1>
<p class="meta">Secretudy · ALOLINK · Effective on release · Written December 22, 2026 (draft — finalized after legal review)</p>
<p>ALOLINK (“we”) operates the study helper app Secretudy (“the app”) and complies with the Personal Information Protection Act of Korea and other applicable laws.</p>

<div class="card"><b>At a glance</b><ul>
<li>Your study plans and records, photos of wrong answers and key notes, exam scopes and timetables, your school, grade and class, and your activity log are stored <b>only on your phone</b>. We do not store them on our servers.</li>
<li>No sign-up and no ads. We never ask for your name, phone number or email.</li>
<li>Only when you load a school timetable or calendar does a <b>school name or school code</b> pass through our relay server to NEIS (Korea’s Ministry of Education). Your grade, class and name are never sent.</li>
<li>Reading text in photos happens on your phone. Photos never leave it.</li>
</ul></div>

<h2>1. What we process and why</h2>
<table>
<tr><th>Data</th><th>Purpose</th><th>Where</th></tr>
<tr><td>Subjects, textbooks, progress, exam dates, scopes and timetables, study records, assignments, notification settings, activity log entries</td><td>Building your study plan, reminders, records</td><td>On your phone</td></tr>
<tr><td>Photos of wrong answers, key notes and school notices</td><td>Wrong-answer notes, key notes, on-device text reading</td><td>On your phone</td></tr>
<tr><td>School, grade, class, chosen timetable</td><td>Plans and reminders that fit your school day</td><td>On your phone</td></tr>
<tr><td>School name you search for; education office code, school code and dates</td><td>Finding your school; loading the whole school’s timetable and calendar</td><td>Our relay server (Cloudflare) → NEIS open data. Not stored or logged</td></tr>
<tr><td>Exam year (certificate track)</td><td>Loading national certificate exam dates</td><td>Our relay server → HRD Korea open data. Not stored</td></tr>
<tr><td>Random device ID, subscription product and purchase history</td><td>Verifying and restoring subscriptions</td><td>RevenueCat, Google Play (or the Apple App Store)</td></tr>
<tr><td>Random install ID, app and OS version, update error logs</td><td>Delivering app updates</td><td>Expo</td></tr>
<tr><td>Usage data for the text-reading feature, such as device type and app info (not your photos or their text)</td><td>Improving the text-reading feature</td><td>Google (ML Kit)</td></tr>
</table>
<p>We never receive card or payment details. The relay server briefly caches identical requests (up to 7 days) and does not record who asked.</p>

<h2>2. Permissions</h2>
<ul>
<li>Camera: only when you photograph a question, key notes or a school notice.</li>
<li>Photos: only when you pick a photo to add to your notes.</li>
<li>Notifications: study, deadline, after-school and week-ahead reminders, scheduled on your phone.</li>
<li>Internet: school data, exam dates, subscription checks and updates.</li>
</ul>

<h2>3. Backups</h2>
<p>If you have turned on Google account backup on your Android phone (or iCloud on iPhone), your phone may back up the app’s records to your own account. That backup lives in your account, not with us. The app’s “send records file” feature only sends the file where you choose.</p>

<h2>4. Processors and international transfers</h2>
<table>
<tr><th>Recipient</th><th>Country</th><th>Data</th><th>Purpose</th></tr>
<tr><td>Cloudflare, Inc.</td><td>USA and others</td><td>School name or school code and dates, exam year, IP address</td><td>Running the relay server</td></tr>
<tr><td>RevenueCat, Inc.</td><td>USA</td><td>Random device ID, purchase history</td><td>Subscription management</td></tr>
<tr><td>Expo (650 Industries, Inc.)</td><td>USA</td><td>Random install ID, versions, update errors</td><td>App updates</td></tr>
<tr><td>Google LLC</td><td>USA</td><td>Text-reading feature usage data</td><td>Providing ML Kit</td></tr>
</table>
<p>All data is sent over encrypted connections (HTTPS) at the moment you use the feature and is kept according to each recipient’s policy. Our relay server queries NEIS and HRD Korea on your behalf and does not pass on your device information.</p>

<h2>5. Retention and deletion</h2>
<ul>
<li>Data on your phone: until you delete it in the app or uninstall the app, at which point it is removed (account backups follow your account settings).</li>
<li>Relay server: nothing is stored; identical requests are cached briefly (up to 7 days) and then expire.</li>
<li>Subscription records: kept as required by Korea’s Act on Consumer Protection in Electronic Commerce — contract and withdrawal records 5 years, payment records 5 years, complaint and dispute records 3 years (held by the store and RevenueCat).</li>
</ul>

<h2>6. Sharing with third parties</h2>
<p>We do not share your information with third parties. The app does not connect to parents, schools or academies. Copying your activity log or sending a records file goes only where you choose.</p>

<h2>7. Children under 14</h2>
<p>Middle school students may use the app. We do not collect any user’s personal information on our servers, including that of children under 14, and process only the data listed above as needed for each feature. Paid subscriptions follow the store’s policies (parental consent and family purchase controls). Parents and guardians can contact us at the address below.</p>

<h2>8. Your rights</h2>
<p>You and your legal guardian can ask to access, correct, delete or stop processing your data at any time. Data on your phone can be edited and deleted directly in the app, and uninstalling removes it all. For subscription records or other requests, email us below. We reply within 10 business days.</p>

<h2>9. Security</h2>
<ul><li>All traffic with our servers is encrypted (HTTPS).</li><li>API keys for NEIS and public data are kept only as server secrets, never in the app.</li><li>The relay server keeps no access logs.</li></ul>

<h2>10. Privacy officer</h2>
<p>{OFFICER_EN} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. Changes</h2>
<p>We will announce changes in the app and on this page at least 7 days before they take effect (30 days if they are unfavorable to you). If a new feature (for example, AI reading of handwriting or math) would send more data off your phone, the app will ask you first and we will update this policy before that feature is used.</p>
<p><a href="terms.html?lang=en">Read the Terms of Use ›</a></p>
"""

T_KO = """
<h1>이용약관</h1>
<p class="meta">시크리터디(Secretudy) · 알로링크 · 시행일: 출시일 · 2026년 12월 22일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<h2>1. 서비스</h2>
<p>시크리터디(알로링크 제공)는 중고생·공무원·자격증 수험생이 시험 날까지 빠짐없이 공부하도록 계획을 짜 주고, 오답·수행평가·일정을 한곳에서 챙기도록 돕는 학습 도우미 앱입니다.</p>
<h2>2. 계획과 안내</h2>
<p>앱이 짜는 계획·예측·시험 주간 배분·밤 계획은 이용자가 넣은 진도와 기록을 바탕으로 한 안내이며, 성적이나 합격을 보장하지 않습니다. 실제로 무엇을 얼마나 할지는 이용자가 판단합니다.</p>
<h2>3. 학교·시험 정보</h2>
<p>학교 시간표·학사일정은 나이스 교육정보 개방 포털, 국가자격 시험 일정은 한국산업인력공단 공공데이터에서 받아 오며, 학교나 기관이 바꾼 내용이 늦게 반영되거나 다를 수 있습니다. 시험 날짜·범위·시간표는 학교·기관의 공식 안내로 꼭 확인하세요. 안내문 사진에서 읽은 내용도 넣기 전에 확인해 주세요.</p>
<h2>4. 내 기록</h2>
<p>기록과 사진은 이용자의 폰 안에만 저장됩니다. 폰을 바꾸거나 앱을 지우면 기록이 사라질 수 있으니, 폰의 계정 백업을 켜 두거나 앱의 ‘기록 파일 보내기’로 따로 보관하세요.</p>
<h2>5. 활동 모음</h2>
<p>활동 모음은 이용자가 직접 쓴 한 줄을 모아 보여 주는 기능이며, 앱이 학교생활기록부 문장을 대신 써 주지 않습니다. 학교에 내는 글은 본인의 실제 활동을 바탕으로 직접 쓰세요.</p>
<h2>6. 무료와 프리미엄</h2>
<p>무료와 프리미엄(구독)이 있으며, 차이는 앱 안 ‘구독’ 화면의 표를 따릅니다.</p>
<h2>7. 구독과 14일 무료 체험</h2>
<ul>
<li>요금(부가세 포함): 중고 과정 월 7,900원 · 연 59,000원, 공시·자격증 과정 월 9,900원 · 연 79,000원.</li>
<li>처음 구독하는 이용자는 14일 동안 무료로 쓸 수 있습니다. 체험이 끝나기 전에 해지하지 않으면 체험이 끝나는 날 첫 결제가 됩니다. 체험이 끝나기 이틀 전에 앱에서 한 번 알립니다.</li>
<li>구독은 같은 기간(월 또는 연)으로 저절로 갱신됩니다. 해지는 다음 결제 24시간 전까지 구글 플레이 또는 앱스토어 구독 화면에서 합니다. 해지해도 이미 낸 기간이 끝날 때까지는 프리미엄을 쓸 수 있습니다.</li>
<li>결제와 환불은 결제한 스토어의 정책과 절차를 따릅니다. 회사는 카드·계좌 정보를 받지 않습니다.</li>
</ul>
<h2>8. 청약철회와 환불</h2>
<ul>
<li>결제 후 7일 안에 프리미엄 기능을 쓰지 않았다면 청약철회(전액 환불)를 요청할 수 있습니다.</li>
<li>연간 구독을 쓰다가 해지하는 경우, 이미 지난 달 수만큼을 뺀 금액의 환불을 스토어 절차로 요청할 수 있습니다.</li>
<li>환불 요청은 해당 스토어에서 하고, 도움이 필요하면 아래로 연락하세요.</li>
</ul>
<h2>9. 미성년자 결제</h2>
<p>만 19세 미만 미성년자가 법정대리인 동의 없이 결제하면 본인 또는 법정대리인이 그 결제를 취소할 수 있습니다. 만 14세 미만은 스토어의 가족 결제 승인 등 법정대리인 동의를 거쳐 결제합니다.</p>
<h2>10. 사진과 저작물</h2>
<p>이용자가 넣은 계획·기록·사진의 권리는 이용자에게 있습니다. 문제집·교재 등 다른 사람의 저작물을 찍은 사진은 본인의 공부에만 쓰고 공유·판매하지 마세요.</p>
<h2>11. 하지 않을 것</h2>
<p>앱을 뜯어 고치거나, 결제를 우회하거나, 중계 서버에 지나치게 많은 요청을 보내거나, 다른 사람의 학교 정보를 함부로 넣어 그 사람을 알아내려는 일을 하지 마세요.</p>
<h2>12. 서비스 바꾸기와 멈추기</h2>
<p>회사는 기능을 더하거나 바꿀 수 있고, 유료 기능을 줄이거나 서비스를 끝낼 때는 30일 전에 앱 안에서 알립니다. 서비스를 끝내면 남은 구독 기간만큼 스토어 절차로 환불합니다.</p>
<h2>13. 책임의 한계</h2>
<p>나이스·큐넷 등 공공 자료의 오류나 늦은 반영, 이용자 폰의 고장·분실로 생긴 손해는 회사의 고의나 중대한 과실이 없는 한 책임지지 않습니다. 법이 허용하지 않는 범위의 면책은 적용하지 않습니다.</p>
<h2>14. 약관 바꾸기와 분쟁</h2>
<p>약관을 바꾸면 시행 7일 전(이용자에게 불리하면 30일 전) 앱과 이 페이지로 알립니다. 이 약관은 대한민국 법을 따르며, 분쟁은 민사소송법에 따른 관할 법원에서 다룹니다. 부칙: 이 약관은 출시일부터 시행합니다.</p>
<h2>15. 문의</h2>
<p><a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>
"""

T_EN = """
<h1>Terms of Use</h1>
<p class="meta">Secretudy · ALOLINK · Effective on release · Written December 22, 2026 (draft — finalized after legal review)</p>
<h2>1. The service</h2>
<p>Secretudy (by ALOLINK) is a study helper app that builds a plan so middle and high school students, civil service candidates and certificate candidates cover everything before exam day, and keeps wrong answers, assignments and schedules in one place.</p>
<h2>2. Plans and guidance</h2>
<p>Plans, forecasts, exam-week schedules and night plans are guidance based on the progress and records you enter. They do not guarantee grades or passing. You decide what to study and how much.</p>
<h2>3. School and exam information</h2>
<p>School timetables and calendars come from Korea’s NEIS open data, and certificate exam dates from HRD Korea open data. Changes made by schools or agencies may appear late or differ. Always confirm exam dates, scopes and timetables with your school’s or agency’s official notices, and check anything read from a notice photo before you add it.</p>
<h2>4. Your records</h2>
<p>Your records and photos are stored only on your phone. If you change phones or uninstall the app they may be lost, so turn on your phone’s account backup or keep a copy with “send records file.”</p>
<h2>5. Activity log</h2>
<p>The activity log collects lines you write yourself. The app does not write school record (saenggibu) entries for you. Anything you submit to your school should be written by you, based on what you actually did.</p>
<h2>6. Free and Premium</h2>
<p>The app has a free tier and a Premium subscription. The differences are shown in the table on the in-app Subscription screen.</p>
<h2>7. Subscriptions and the 14-day free trial</h2>
<ul>
<li>Prices (VAT included): middle and high school plan ₩7,900/month or ₩59,000/year; civil service and certificate plan ₩9,900/month or ₩79,000/year.</li>
<li>First-time subscribers get 14 days free. Unless you cancel before the trial ends, your first payment is charged on the day it ends. The app reminds you once, two days before.</li>
<li>Subscriptions renew automatically for the same period (monthly or yearly). Cancel in Google Play or the App Store at least 24 hours before the next payment. After cancelling, Premium stays on until the paid period ends.</li>
<li>Payments and refunds follow the policies and procedures of the store you paid through. We never receive card or bank details.</li>
</ul>
<h2>8. Withdrawal and refunds</h2>
<ul>
<li>If you haven’t used any Premium features within 7 days of paying, you can withdraw for a full refund.</li>
<li>If you cancel a yearly subscription partway through, you can request a refund of the amount minus the months already used, through the store.</li>
<li>Request refunds through the store; contact us below if you need help.</li>
</ul>
<h2>9. Purchases by minors</h2>
<p>If a minor under 19 pays without a legal guardian’s consent, the minor or the guardian may cancel the payment. Users under 14 pay only with a guardian’s consent, such as the store’s family purchase approval.</p>
<h2>10. Photos and copyrighted material</h2>
<p>You own the plans, records and photos you add. Photos of other people’s copyrighted material, such as workbooks and textbooks, are for your own study only — don’t share or sell them.</p>
<h2>11. What not to do</h2>
<p>Don’t modify the app, bypass payment, send excessive requests to our relay server, or enter someone else’s school details to identify them.</p>
<h2>12. Changes to and ending the service</h2>
<p>We may add or change features. We will give 30 days’ notice in the app before reducing paid features or ending the service, and if the service ends, the remaining subscription period will be refunded through the store.</p>
<h2>13. Limitation of liability</h2>
<p>Except in cases of intent or gross negligence, we are not liable for errors or delays in public data such as NEIS or Q-Net, or for damage caused by a broken or lost phone. Disclaimers apply only to the extent the law allows.</p>
<h2>14. Changes to these terms and disputes</h2>
<p>We will announce changes in the app and on this page at least 7 days before they take effect (30 days if unfavorable to you). These terms are governed by the laws of the Republic of Korea, and disputes go to the court with jurisdiction under the Civil Procedure Act. These terms take effect on release.</p>
<h2>15. Contact</h2>
<p><a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>
"""

S = [('ko', P_KO), ('en', P_EN)]
T = [('ko', T_KO), ('en', T_EN)]
