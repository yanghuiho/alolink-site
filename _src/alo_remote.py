KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">알로리모컨 · 알로링크 · 시행일: 출시일 · 2026년 12월 22일 작성 (초안 — 출시 전 법률 검토 후 확정, 기능이 바뀌면 함께 고침)</p>
<p>알로링크(이하 ‘회사’)는 알로리모컨 앱(이하 ‘앱’)을 운영하며 「개인정보 보호법」 등 관련 법령을 지킵니다. 알로리모컨은 큰 폰을 한 손으로 쓸 때, 화면 끝 구슬 하나로 뒤로·홈·스크롤·재생 같은 조작을 엄지로 편하게 하도록 돕는 앱입니다. 이 기능을 위해 안드로이드 접근성 기능을 쓰며, 처음 켤 때 그 이유를 안내하고 동의를 받습니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>앱에는 <b>인터넷 권한이 없습니다.</b> 어떤 정보도 폰 밖으로 보내지 않습니다.</li>
<li>화면 내용은 구슬을 쓸 때, 누를 버튼을 찾는 데만 폰 안에서 읽고 <b>저장하지 않습니다.</b></li>
<li>회원 가입·로그인이 없고, 광고와 광고 ID, 사용 분석 도구를 쓰지 않습니다.</li>
</ul></div>

<h2>1. 접근성 서비스를 쓰는 이유와 범위</h2>
<p>앱은 Android 접근성 서비스(AccessibilityService)를 씁니다. 이용자가 접근성 설정에서 직접 켜야만 동작하며, 언제든 끌 수 있습니다.</p>
<table>
<tr><th>하는 일</th><th>어떻게</th></tr>
<tr><td>구슬 띄우기</td><td>다른 앱 위에 구슬과 엄지 꽃(버튼 모음)을 띄웁니다.</td></tr>
<tr><td>화면 읽기</td><td>이용자가 구슬이나 꽃잎을 누를 때, 그 화면에서 ‘좋아요·전송·재생’처럼 누를 버튼의 위치와 이름을 찾기 위해 읽습니다. 지금 쓰는 앱의 종류(영상·쇼핑·채팅 등)를 알아 꽃잎을 맞추는 데에도 앱 이름표(패키지 이름)만 씁니다. 읽은 내용은 그 순간에만 쓰고 저장하지 않습니다.</td></tr>
<tr><td>대신 누르기·쓸기</td><td>이용자가 고른 동작(버튼 누르기, 위아래로 넘기기, 10초 앞뒤로 등)만 실행합니다. 이용자가 고르지 않은 동작을 스스로 하지 않습니다.</td></tr>
<tr><td>볼륨 키</td><td>볼륨 위·아래를 함께 눌렀는지만 확인해 구슬을 숨기거나 꺼냅니다. 키 입력을 기록하지 않습니다. 설정에서 끌 수 있습니다.</td></tr>
<tr><td>화면 글자 읽기</td><td>브라우저처럼 화면 속 버튼 이름을 알려 주지 않는 앱에서 이용자가 ‘리뷰 보기’ 같은 도구를 누를 때만, 그 순간의 화면을 한 장 찍어 폰 안에서 글자를 읽고 누를 자리를 찾습니다. 찍은 화면은 바로 버리며 저장하거나 보내지 않습니다. 글자 인식에는 Google의 ML Kit를 폰 안에서 쓰며, 인식 모델은 Google Play 서비스가 폰에 받아 둡니다. 화면 이미지는 Google로 보내지 않습니다.</td></tr>
<tr><td>캡처</td><td>이용자가 ‘캡처’를 누르면 폰의 기본 캡처 기능을 부릅니다. 사진은 폰 갤러리에 저장되며 앱은 그 사진을 따로 보관하거나 보내지 않습니다.</td></tr>
</table>
<p>비밀번호 입력칸처럼 보호된 내용은 읽지 않으며, 금융·결제 화면에서 대신 결제하지 않습니다.</p>

<h2>2. 폰 안에만 저장하는 것</h2>
<p>쥐는 손, 손 크기(꽃 크기), 구슬 크기·자리·투명도, 상황별로 바꾼 꽃잎, 진동·볼륨 키 사용 여부 같은 <b>설정값만</b> 폰 안에 저장합니다. 앱을 지우면 함께 지워집니다.</p>

<h2>3. 밖으로 나가는 정보</h2>
<p>없습니다. 앱은 인터넷 권한을 요청하지 않으므로 화면 내용·설정·사용 기록을 회사나 다른 곳으로 보낼 수 없습니다. 처리 위탁과 국외 이전도 없습니다.</p>
<p>‘서클 투 서치’를 누르면 폰에 들어 있는 Google의 ‘서클 투 서치’를 부릅니다. 그 뒤의 처리는 Google의 개인정보 처리방침을 따르며, 알로리모컨은 그 내용을 받지 않습니다.</p>

<h2>4. 쓰는 권한과 기능</h2>
<ul>
<li><b>접근성 서비스</b> — 위 1번의 일을 하는 데 필요합니다.</li>
<li><b>손전등</b> — ‘손전등’ 도구를 누를 때 카메라 플래시만 켜고 끕니다. 카메라로 찍지 않습니다.</li>
<li><b>진동</b> — 꽃잎을 고를 때 손끝 느낌을 줍니다.</li>
</ul>

<h2>5. 보유 기간과 파기</h2>
<p>설정값은 이용자가 앱을 지울 때까지 폰 안에 있습니다. 앱 삭제나 앱 정보의 ‘데이터 지우기’로 즉시 지워집니다. 회사 서버에는 보관하는 정보가 없습니다.</p>

<h2>6. 이용자의 권리</h2>
<p>접근성 설정에서 언제든 서비스를 끌 수 있고, 앱 안에서 설정을 바꾸거나 처음대로 되돌릴 수 있습니다. 그 밖의 문의는 아래 연락처로 보내 주세요. 영업일 기준 10일 안에 답합니다.</p>

<h2>7. 이용 나이</h2>
<p>만 14세 미만 아동의 개인정보를 알고서 처리하지 않습니다. 앱은 개인정보를 모으지 않습니다.</p>

<h2>8. 개인정보 보호책임자</h2>
<p>책임자: {OFFICER_KO} · 이메일: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>9. 권익 침해 구제</h2>
<ul><li>개인정보분쟁조정위원회: 1833-6972 (www.kopico.go.kr)</li><li>개인정보침해신고센터: 118 (privacy.kisa.or.kr)</li><li>대검찰청: 1301 (www.spo.go.kr)</li><li>경찰청: 182 (ecrm.police.go.kr)</li></ul>

<h2>10. 방침의 변경</h2>
<p>이 방침이 바뀌면 시행 7일 전에 앱과 이 페이지로 알립니다.</p>
"""

EN = """
<h1>Privacy Policy</h1>
<p class="meta">Alo Remote · ALOLINK · Effective on release · Written December 22, 2026 (draft — finalized after legal review, updated when features change)</p>
<p>ALOLINK (“we”) operates Alo Remote (“the app”), an accessibility tool that helps people with limited hand use, or only one free hand, operate their phone — back, home, scrolling, playback and more — with a single orb at the edge of the screen.</p>

<div class="card"><b>At a glance</b><ul>
<li>The app has <b>no internet permission</b>. Nothing leaves your phone.</li>
<li>Screen content is read on your phone only while you use the orb, to find the button you want pressed. It is <b>never stored</b>.</li>
<li>No sign-up or login, no ads, no advertising ID, no analytics.</li>
</ul></div>

<h2>1. Why we use the Accessibility Service, and how</h2>
<p>The app uses Android’s AccessibilityService. It works only after you turn it on yourself in Accessibility settings, and you can turn it off anytime.</p>
<table>
<tr><th>What it does</th><th>How</th></tr>
<tr><td>Shows the orb</td><td>Draws the orb and the thumb flower (a ring of buttons) on top of other apps.</td></tr>
<tr><td>Reads the screen</td><td>When you touch the orb or a petal, it reads the current screen to find the position and name of the button you asked for, such as Like, Send or Play. To fit the petals to the kind of app you’re in (video, shopping, chat…), it uses only the app’s package name. What it reads is used in that moment and never stored.</td></tr>
<tr><td>Taps and swipes for you</td><td>Performs only the action you chose — pressing a button, scrolling, skipping 10 seconds, and so on. It never acts on its own.</td></tr>
<tr><td>Volume keys</td><td>Checks only whether volume up and down are pressed together, to hide or show the orb. Key presses are not recorded. You can turn this off.</td></tr>
<tr><td>Reads on-screen text</td><td>Only when you tap a tool such as Reviews in an app that doesn’t expose its button names (for example some browsers), it takes one screenshot of that moment and reads the text on your phone to find where to tap. The image is discarded right away — never stored or sent. Text recognition uses Google ML Kit on the device; the recognition model is downloaded to your phone by Google Play services. Screen images are not sent to Google.</td></tr>
<tr><td>Screenshot</td><td>When you tap Screenshot, it calls your phone’s built-in screenshot. The image is saved to your gallery; the app doesn’t keep or send it.</td></tr>
</table>
<p>Protected content such as password fields is not read, and the app never makes payments for you.</p>

<h2>2. Stored only on your phone</h2>
<p><b>Settings only</b>: your hand side, hand size (flower size), orb size, position and transparency, petals you changed for each situation, and vibration and volume-key options. They’re deleted when you uninstall the app.</p>

<h2>3. What leaves your phone</h2>
<p>Nothing. The app doesn’t request internet access, so it cannot send screen content, settings or usage to us or anyone else. There are no service providers and no international transfers.</p>
<p>Tapping Circle to Search opens Google’s Circle to Search on your phone. From there, Google’s privacy policy applies; Alo Remote receives nothing back.</p>

<h2>4. Permissions and features</h2>
<ul>
<li><b>Accessibility Service</b> — needed for everything in section 1.</li>
<li><b>Flashlight</b> — turns the camera flash on and off when you tap Flashlight. It never takes photos.</li>
<li><b>Vibration</b> — a light tap you can feel when choosing a petal.</li>
</ul>

<h2>5. Retention and deletion</h2>
<p>Settings stay on your phone until you uninstall the app or clear its data in App info. We keep nothing on any server.</p>

<h2>6. Your rights</h2>
<p>You can turn the service off in Accessibility settings at any time, and change or reset settings in the app. For anything else, contact us below; we reply within 10 business days.</p>

<h2>7. Children</h2>
<p>We don’t knowingly process personal information of children under 14. The app doesn’t collect personal information.</p>

<h2>8. Privacy officer</h2>
<p>{OFFICER_EN} · Email: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>9. Changes</h2>
<p>We’ll notify you in the app and on this page at least 7 days before changes take effect.</p>
"""
S = [("ko", KO), ("en", EN)]
