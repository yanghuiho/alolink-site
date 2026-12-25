KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">우넬마(Unelma) · 알로링크 · 시행일: 출시일 · 2026년 12월 21일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<p>알로링크(이하 ‘회사’)는 확언 앱 우넬마(이하 ‘앱’)를 운영하며 「개인정보 보호법」 등 관련 법령을 지킵니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>내 확언, 녹음한 내 목소리, 가족에게 받은 목소리, 기록은 <b>내 폰 안에만</b> 저장됩니다. 회사 서버에 저장하지 않습니다.</li>
<li>회원가입이 없고 광고가 없습니다.</li>
<li>AI 문장 추천을 누를 때만, 그 추천에 필요한 글이 AI로 갑니다(저장하지 않음).</li>
</ul></div>

<h2>1. 처리하는 정보와 목적</h2>
<table>
<tr><th>정보</th><th>목적</th><th>어디에</th></tr>
<tr><td>내가 쓴 확언·바라는 것, 날마다 들은 기록, 설정</td><td>확언 재생, 66일 기록</td><td>이용자의 폰 안</td></tr>
<tr><td>녹음한 내 목소리, 가족이 보내 준 목소리</td><td>잠들기 전 오디오 재생</td><td>이용자의 폰 안</td></tr>
<tr><td>AI 문장 추천을 누를 때 쓴 글(바라는 것·분야 등), 무작위 기기 번호</td><td>확언 문장 추천</td><td>회사 중계 서버(Cloudflare) → Anthropic(Claude). 저장·기록하지 않음</td></tr>
<tr><td>무작위 기기 번호, 구독 상품·구매 기록</td><td>구독 확인·복원</td><td>RevenueCat, 구글 플레이(또는 애플 앱스토어)</td></tr>
<tr><td>무작위 설치 번호, 앱·운영체제 버전, 업데이트 오류 기록</td><td>앱 업데이트 배포</td><td>Expo</td></tr>
</table>
<p>회사는 카드·결제 정보를 받지 않습니다. 중계 서버는 기기 번호로 하루 사용 횟수만 셉니다.</p>

<h2>2. 이용하는 권한</h2>
<ul><li>마이크: 내 목소리를 녹음할 때만 씁니다.</li><li>알림: 잠들기 전·아침 알림을 폰 안에서 예약합니다.</li><li>인터넷: AI 추천, 구독 확인, 업데이트, 목소리 모델 내려받기에 씁니다.</li></ul>

<h2>3. 처리 위탁과 국외 이전</h2>
<table>
<tr><th>받는 곳</th><th>나라</th><th>항목</th><th>목적</th></tr>
<tr><td>Cloudflare, Inc.</td><td>미국 등</td><td>AI 추천 요청 글, 무작위 기기 번호</td><td>중계 서버 운영</td></tr>
<tr><td>Anthropic, PBC</td><td>미국</td><td>AI 추천 요청 글</td><td>문장 추천</td></tr>
<tr><td>RevenueCat, Inc.</td><td>미국</td><td>무작위 기기 번호, 구매 기록</td><td>구독 관리</td></tr>
<tr><td>Expo (650 Industries, Inc.)</td><td>미국</td><td>무작위 설치 번호, 버전, 업데이트 오류</td><td>앱 업데이트</td></tr>
</table>
<p>모두 기능을 쓰는 순간 암호화 통신(HTTPS)으로 보내며, 받는 곳의 보관 정책을 따릅니다. 처음 알로미 목소리를 쓸 때 목소리 모델을 GitHub(미국)에서 내려받으며, 이때 이용자 정보는 보내지 않습니다(접속 주소만 전달).</p>

<h2>4. 보유 기간과 파기</h2>
<p>폰 안의 정보는 이용자가 지우거나 앱을 삭제할 때까지 보관되며, 앱을 지우면 바로 사라집니다. 구독 기록은 스토어와 RevenueCat의 정책에 따릅니다.</p>

<h2>5. 제3자 제공</h2>
<p>회사는 이용자의 정보를 제3자에게 제공하지 않습니다. 가족에게 목소리를 부탁하거나 나누는 것은 이용자가 고른 앱으로만 보내집니다.</p>

<h2>6. 이용자의 권리</h2>
<p>앱 안에서 언제든 자기 정보를 보고, 고치고, 지울 수 있습니다. 그 밖의 요청은 아래 연락처로 보내 주세요. 영업일 기준 10일 안에 답합니다.</p>

<h2>7. 이용 나이</h2>
<p>만 14세 미만 아동의 개인정보를 알고서 처리하지 않습니다.</p>

<h2>8. 개인정보 보호책임자</h2>
<p>책임자: {OFFICER_KO} · 이메일: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>9. 권익 침해 구제</h2>
<ul><li>개인정보분쟁조정위원회: 1833-6972 (www.kopico.go.kr)</li><li>개인정보침해신고센터: 118 (privacy.kisa.or.kr)</li><li>대검찰청: 1301 (www.spo.go.kr)</li><li>경찰청: 182 (ecrm.police.go.kr)</li></ul>

<h2>10. 방침의 변경</h2>
<p>이 방침이 바뀌면 시행 7일 전에 앱과 이 페이지로 알립니다.</p>
"""

EN = """
<h1>Privacy Policy</h1>
<p class="meta">Unelma · ALOLINK · Effective on release · Written December 21, 2026 (draft — finalized after legal review)</p>
<p>ALOLINK (“we”) operates Unelma (“the app”), an affirmation app.</p>

<div class="card"><b>At a glance</b><ul>
<li>Your affirmations, your recorded voice, voices from family and your history are stored <b>only on your phone</b>. We don’t store them on our servers.</li>
<li>No sign-up, no ads.</li>
<li>Only when you tap AI suggestions is the text needed for that suggestion sent to AI (not stored).</li>
</ul></div>

<h2>1. Information we process and why</h2>
<table>
<tr><th>Information</th><th>Purpose</th><th>Where</th></tr>
<tr><td>Your affirmations and wishes, listening history, settings</td><td>Play affirmations, 66-day journey</td><td>On your phone</td></tr>
<tr><td>Your recorded voice, voices from family</td><td>Bedtime audio</td><td>On your phone</td></tr>
<tr><td>Text you enter when you tap AI suggestions, random device ID</td><td>Suggest affirmations</td><td>Our relay (Cloudflare) → Anthropic (Claude). Not stored or logged</td></tr>
<tr><td>Random device ID, subscription and purchase history</td><td>Check and restore subscriptions</td><td>RevenueCat, Google Play (or Apple App Store)</td></tr>
<tr><td>Random install ID, app and OS version, update error logs</td><td>Deliver app updates</td><td>Expo</td></tr>
</table>
<p>We never receive your card or payment details. Our relay only counts daily uses per device ID.</p>

<h2>2. Permissions</h2>
<ul><li>Microphone: only while you record your voice.</li><li>Notifications: bedtime and morning reminders scheduled on your phone.</li><li>Internet: AI suggestions, subscriptions, updates and downloading the voice model.</li></ul>

<h2>3. Service providers and international transfer</h2>
<p>Cloudflare, Inc. (relay), Anthropic, PBC (AI suggestions), RevenueCat, Inc. (subscriptions) and Expo / 650 Industries, Inc. (updates), all in the United States. Data is sent over HTTPS only when you use the feature. The voice model is downloaded once from GitHub (US); no personal information is sent.</p>

<h2>4. Retention, sharing and your rights</h2>
<p>Information on your phone stays until you delete it or uninstall the app. Subscription records follow the store’s and RevenueCat’s policies. We don’t share your information with third parties; voice requests to family go only through the app you choose. You can view, edit and delete your information in the app anytime; for other requests, email us — we reply within 10 business days.</p>

<h2>5. Children</h2>
<p>We do not knowingly process information from children under 14.</p>

<h2>6. Contact</h2>
<p>{OFFICER_EN} · Email: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>7. Changes</h2>
<p>We’ll notify you in the app and on this page at least 7 days before changes take effect.</p>
"""
S = [("ko", KO), ("en", EN)]
