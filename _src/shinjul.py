# 신줄(SHINJUL) 개인정보 처리방침·이용약관 — 2026-12-22 작성 (초안, 출시 전 법률 검토 후 확정)
# 코드 기준(shinjul·allomi 저장소 12.22):
#  - 계정·계정 자료·책 파일·원고(60일)·그림 = 알로 중계 서버(Cloudflare Workers/KV)의 /sj/*
#  - 책 계산·AI 원고 = 구글 클라우드 Cloud Run(서울) → Anthropic Claude API(부를 이름 + 계산 결과)
#  - 보화 그림 = 엔진 → Google Gemini API(성별·계절·시간대·기운 상징만, 이름·생일 숫자는 보내지 않음) — 출시 때 켤 경우
#  - 이메일 인증 메일 = Resend · 결제 = 구글 플레이(영수증 확인) · 알림 = 폰 안 계산
#  - 계정 지우기(DELETE /sj/data) = 계정 자료·책·원고·그림 삭제

P_KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">신줄(SHINJUL) · 알로링크 · 시행일: 출시일 · 2026년 12월 22일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<p>알로링크(이하 ‘회사’)는 사주·점성학 앱 신줄(이하 ‘앱’)을 운영하며 「개인정보 보호법」과 유럽 GDPR 등 관련 법령을 지킵니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>책을 만들려면 <b>부를 이름, 태어난 날과 시각, 태어난 곳, 성별</b>이 필요합니다. 이름 풀이·번호 풀이·궁합을 고르면 그때만 실명·한자·전화번호·상대의 생일을 받습니다.</li>
<li>책 문장은 AI(Anthropic Claude)가 다듬습니다. 보내는 것은 부를 이름과 생일로 계산한 풀이 근거뿐이며, Anthropic은 API로 받은 자료를 AI 학습에 쓰지 않습니다.</li>
<li>매일 운세와 알림은 <b>폰 안에서</b> 계산합니다.</li>
<li>개인정보를 팔거나 광고 회사에 넘기지 않습니다. 광고가 없습니다.</li>
<li>‘내 정보 지우기’를 누르면 서버의 계정 자료·책·원고·그림을 바로 지웁니다.</li>
</ul></div>

<h2>1. 처리하는 정보와 목적</h2>
<table>
<tr><th>정보</th><th>목적</th><th>어디에</th></tr>
<tr><td>로그인 정보: 구글·카카오·애플 계정 식별값, 이메일(이메일 가입은 비밀번호를 되돌릴 수 없게 바꾼 값)</td><td>가입·로그인, 새 폰에서 되살리기</td><td>회사 서버(Cloudflare)</td></tr>
<tr><td>부를 이름, 태어난 날과 시각(모르면 비움), 태어난 곳, 성별</td><td>운명 지도 계산, 책·리포트·매일 운세 만들기</td><td>폰 안, 로그인하면 회사 서버에도 보관</td></tr>
<tr><td>실명·한자 이름(이름 풀이), 전화번호(번호 풀이), 궁합 상대의 부를 이름·생일·성별</td><td>고른 장만 만들기</td><td>폰 안, 그 장을 만들 때 회사 서버·책 계산 서버</td></tr>
<tr><td>앱 안 기록: 보관함, 설정, 직접 적은 메모(‘그해의 나’ 등), 가족 띠 목록(이름·태어난 해)</td><td>기록 유지, 폰을 바꿔도 이어 쓰기</td><td>폰 안, 로그인하면 회사 서버에도 보관</td></tr>
<tr><td>만든 책 파일, AI 원고</td><td>책 보기·되살리기, 만들다 끊겼을 때 다시 쓰지 않기</td><td>회사 서버. 원고는 60일 뒤 저절로 지움</td></tr>
<tr><td>구매 상품, 구글 플레이 구매 영수증(결제 확인 토큰)</td><td>결제 확인, 환불 처리, 새 폰에서 산 것 되살리기</td><td>회사 서버, 구글 플레이</td></tr>
<tr><td>구매자 식별값(계정과 이어진 무작위 코드)</td><td>리포트 무단 유출 확인(어느 계정의 리포트인지만 확인)</td><td>책 파일 안</td></tr>
<tr><td>알림 시각·내용</td><td>아침 한 줄·전날 알림</td><td>폰 안에서만 계산·예약</td></tr>
</table>
<p>회사는 카드·계좌 정보를 받지 않습니다. 결제는 구글 플레이(또는 애플 앱스토어)가 처리합니다.</p>

<h2>2. AI와 외부 처리</h2>
<table>
<tr><th>받는 곳</th><th>나라</th><th>항목</th><th>목적</th></tr>
<tr><td>Cloudflare, Inc.</td><td>미국 등</td><td>계정 정보, 계정 자료, 책 파일, 원고, 구매 기록, 접속 주소</td><td>회사 서버 운영</td></tr>
<tr><td>Google LLC (Cloud Run, 서울 지역)</td><td>대한민국</td><td>부를 이름, 생일·시각·곳·성별, 고른 장에 필요한 실명·한자·전화번호·상대 생일</td><td>책 계산</td></tr>
<tr><td>Anthropic, PBC</td><td>미국</td><td>부를 이름, 생일로 계산한 풀이 근거(나이·해·판정), 고민 조언을 고른 경우 고른 고민</td><td>책 문장 쓰기·다듬기·번역</td></tr>
<tr><td>Google LLC (Gemini API)</td><td>미국</td><td>성별, 태어난 계절·시간대, 기운을 나타내는 그림 상징(이름·생일 숫자는 보내지 않음)</td><td>보화 그림 만들기(그 기능을 쓸 때만)</td></tr>
<tr><td>Resend, Inc.</td><td>미국</td><td>이메일 주소, 인증 번호</td><td>이메일 가입·비밀번호 찾기 메일</td></tr>
<tr><td>Google LLC (Google Play)</td><td>미국</td><td>구매 영수증</td><td>결제 확인·환불 확인</td></tr>
<tr><td>카카오, Apple, Google</td><td>대한민국·미국</td><td>로그인 요청</td><td>소셜 로그인</td></tr>
</table>
<p>모두 그 기능을 쓰는 순간 암호화 통신(HTTPS)으로 보냅니다. Anthropic과 Google의 API는 받은 자료를 기본적으로 AI 학습에 쓰지 않습니다. 해외 이용자의 자료도 같은 곳에서 처리합니다.</p>

<h2>3. 이용하는 권한</h2>
<ul>
<li>알림: 아침 한 줄과 전날 알림을 폰 안에서 예약합니다. 폰을 다시 켜면 예약을 다시 겁니다.</li>
<li>인터넷: 로그인, 책 만들기, 결제 확인에 씁니다.</li>
<li>사진 저장: 배경화면 카드·그림을 이용자가 저장하기를 누를 때만 사진첩에 저장합니다.</li>
</ul>

<h2>4. 보유 기간과 파기</h2>
<ul>
<li>계정 자료·책·그림: 탈퇴하거나 ‘내 정보 지우기’를 누르면 바로 지웁니다.</li>
<li>AI 원고: 만든 뒤 60일이 지나면 저절로 지웁니다.</li>
<li>폰 안의 정보: 앱을 지우면 사라집니다.</li>
<li>결제 기록: 「전자상거래 등에서의 소비자보호에 관한 법률」에 따라 계약·청약철회 기록 5년, 대금결제 기록 5년, 소비자 불만·분쟁 기록 3년 보관합니다.</li>
</ul>

<h2>5. 제3자 제공</h2>
<p>회사는 이용자의 정보를 제3자에게 팔거나 제공하지 않습니다. 위 2번은 회사를 대신해 처리하는 곳(위탁)입니다. 법에 따른 요청이 있을 때만 예외로 합니다.</p>

<h2>6. 다른 사람의 정보</h2>
<p>궁합·가족 띠처럼 다른 사람의 이름과 생일을 넣을 때는 그 사람의 동의를 받아 주세요. 넣은 정보는 그 기능에만 쓰고, 이용자가 지우면 함께 지웁니다.</p>

<h2>7. 어린이</h2>
<p>만 14세 미만(유럽은 만 16세 미만)은 보호자 동의 없이 가입할 수 없습니다. 보호자는 아래 연락처로 열람·삭제를 요청할 수 있습니다.</p>

<h2>8. 이용자의 권리</h2>
<p>언제든 보기·고치기·내려받기·지우기·처리정지를 요청할 수 있습니다. 앱의 ‘나 › 앱 정보 › 개인정보 한눈에 · 내 권리’에서 내 자료를 내려받거나 ‘내 정보 지우기’로 바로 지울 수 있고, 아래 연락처로도 요청할 수 있습니다. 영업일 기준 10일 안에 답합니다(유럽 이용자는 30일 안).</p>

<h2>9. 안전 조치</h2>
<ul><li>주고받는 내용은 모두 암호화(HTTPS)합니다.</li><li>서버 열쇠·AI 열쇠는 서버의 비밀값에만 두고 앱에 넣지 않습니다.</li><li>로그인 열쇠는 시간이 지나면 끝나며, 웹 로그인(카카오·애플)에서 앱으로 돌아올 때는 1분짜리 일회용 번호만 씁니다.</li><li>서버 저장소는 클라우드 업체가 암호화해 보관합니다.</li></ul>

<h2>10. 개인정보 보호책임자</h2>
<p>책임자: {OFFICER_KO} · 이메일: <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. 권익 침해 구제</h2>
<ul><li>개인정보분쟁조정위원회: 1833-6972 (www.kopico.go.kr)</li><li>개인정보침해신고센터: 118 (privacy.kisa.or.kr)</li><li>대검찰청: 1301 (www.spo.go.kr)</li><li>경찰청: 182 (ecrm.police.go.kr)</li></ul>

<h2>12. 방침의 변경</h2>
<p>이 방침이 바뀌면 시행 7일 전(이용자에게 불리하면 30일 전)에 앱과 이 페이지로 알립니다. 새 기능 때문에 밖으로 보내는 정보가 늘면 그 기능을 쓰기 전에 앱에서 먼저 묻습니다.</p>
<p><a href="terms.html?lang=ko">이용약관 보기 ›</a></p>
"""

P_EN = """
<h1>Privacy Policy</h1>
<p class="meta">SHINJUL · ALOLINK · Effective on release · Written December 22, 2026 (draft — finalized after legal review)</p>
<p>ALOLINK (“we”) operates SHINJUL (“the app”), a saju and astrology app, and complies with Korea’s Personal Information Protection Act, the EU GDPR and other applicable laws.</p>

<div class="card"><b>At a glance</b><ul>
<li>To make your book we need <b>the name you go by, your birth date and time, birthplace and gender</b>. Only if you choose name, number or compatibility readings do we ask for your full name, Chinese characters, phone number or the other person’s birthday.</li>
<li>AI (Anthropic’s Claude) writes and polishes the book. We send only the name you go by and the reading we calculated from your birthday. Anthropic does not train its models on data received through its API.</li>
<li>Your daily fortune and reminders are calculated <b>on your phone</b>.</li>
<li>We never sell your information or pass it to advertisers. There are no ads.</li>
<li>Tapping “Delete my data” immediately deletes your account data, books, drafts and images from our servers.</li>
</ul></div>

<h2>1. What we process and why</h2>
<table>
<tr><th>Data</th><th>Purpose</th><th>Where</th></tr>
<tr><td>Sign-in data: Google, Kakao or Apple account ID, email (for email sign-up, an irreversible hash of your password)</td><td>Sign-up, sign-in, restoring on a new phone</td><td>Our server (Cloudflare)</td></tr>
<tr><td>Name you go by, birth date and time (blank if unknown), birthplace, gender</td><td>Calculating your chart; making books, reports and daily fortunes</td><td>On your phone; also on our server when signed in</td></tr>
<tr><td>Full name and Chinese characters (name reading), phone number (number reading), a partner’s name, birthday and gender (compatibility)</td><td>Making only the chapter you chose</td><td>On your phone; our server and book engine when that chapter is made</td></tr>
<tr><td>In-app records: saved items, settings, notes you write, family zodiac list (names and birth years)</td><td>Keeping your records across phones</td><td>On your phone; also on our server when signed in</td></tr>
<tr><td>Your book files and AI drafts</td><td>Reading and restoring books; not rewriting if a build is interrupted</td><td>Our server. Drafts are deleted automatically after 60 days</td></tr>
<tr><td>Products bought, Google Play purchase receipt (purchase token)</td><td>Verifying payment, handling refunds, restoring purchases</td><td>Our server, Google Play</td></tr>
<tr><td>Buyer marker (a random code linked to your account)</td><td>Detecting leaked reports (shows only which account a report belongs to)</td><td>Inside book files</td></tr>
<tr><td>Reminder times and text</td><td>Morning line and day-before reminders</td><td>Calculated and scheduled on your phone only</td></tr>
</table>
<p>We never receive card or bank details. Payments are handled by Google Play (or the Apple App Store).</p>

<h2>2. AI and processors</h2>
<table>
<tr><th>Recipient</th><th>Country</th><th>Data</th><th>Purpose</th></tr>
<tr><td>Cloudflare, Inc.</td><td>USA and others</td><td>Account data, records, book files, drafts, purchase records, IP address</td><td>Running our server</td></tr>
<tr><td>Google LLC (Cloud Run, Seoul region)</td><td>South Korea</td><td>Name you go by, birth date, time, place and gender; full name, Chinese characters, phone number or partner’s birthday for the chapter you chose</td><td>Book calculation</td></tr>
<tr><td>Anthropic, PBC</td><td>USA</td><td>Name you go by; the reading calculated from your birthday (ages, years, findings); the concern you picked, if you chose concern advice</td><td>Writing, polishing and translating the book</td></tr>
<tr><td>Google LLC (Gemini API)</td><td>USA</td><td>Gender, season and time of day of birth, symbols for your elements (no name or birth date numbers)</td><td>Bohwa paintings (only when you use that feature)</td></tr>
<tr><td>Resend, Inc.</td><td>USA</td><td>Email address, verification code</td><td>Sign-up and password reset emails</td></tr>
<tr><td>Google LLC (Google Play)</td><td>USA</td><td>Purchase receipts</td><td>Verifying payments and refunds</td></tr>
<tr><td>Kakao, Apple, Google</td><td>South Korea, USA</td><td>Sign-in requests</td><td>Social sign-in</td></tr>
</table>
<p>Data is sent over encrypted connections (HTTPS) at the moment you use a feature. Anthropic’s and Google’s APIs do not use this data to train their models by default. Users outside Korea are served by the same providers.</p>

<h2>3. Permissions</h2>
<ul>
<li>Notifications: the morning line and day-before reminders, scheduled on your phone and rescheduled after a restart.</li>
<li>Internet: sign-in, making books, checking purchases.</li>
<li>Saving photos: only when you tap save on a wallpaper card or painting.</li>
</ul>

<h2>4. Retention and deletion</h2>
<ul>
<li>Account data, books and images: deleted immediately when you close your account or tap “Delete my data”.</li>
<li>AI drafts: deleted automatically 60 days after they are written.</li>
<li>Data on your phone: removed when you uninstall the app.</li>
<li>Payment records: kept as required by Korea’s Act on Consumer Protection in Electronic Commerce — contract and withdrawal records 5 years, payment records 5 years, complaint and dispute records 3 years.</li>
</ul>

<h2>5. Sharing</h2>
<p>We do not sell or give your information to third parties. The recipients in section 2 process data on our behalf. The only exception is a request we are legally required to follow.</p>

<h2>6. Other people’s information</h2>
<p>When you enter someone else’s name and birthday (compatibility, family list), please get their consent. We use it only for that feature and delete it when you do.</p>

<h2>7. Children</h2>
<p>Children under 14 (under 16 in the EU) cannot sign up without a parent’s consent. Parents can contact us below to access or delete their child’s data.</p>

<h2>8. Your rights</h2>
<p>You can ask to access, correct, download, delete or stop processing your data at any time. In the app, go to Me › App info › Privacy at a glance · your rights to download your data or delete it right away, or email us below. We reply within 10 business days (30 days for users in the EU). EU users may also complain to their local data protection authority.</p>

<h2>9. Security</h2>
<ul><li>All traffic is encrypted (HTTPS).</li><li>Server and AI keys are kept only as server secrets, never in the app.</li><li>Sign-in tokens expire; returning from web sign-in (Kakao, Apple) uses a one-time code valid for one minute.</li><li>Server storage is encrypted by the cloud provider.</li></ul>

<h2>10. Privacy officer</h2>
<p>{OFFICER_EN} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. Changes</h2>
<p>We will announce changes in the app and on this page at least 7 days before they take effect (30 days if they are unfavorable to you). If a new feature would send more data off your phone, the app will ask you first.</p>
<p><a href="terms.html?lang=en">Read the Terms of Use ›</a></p>
"""

P_JA = """
<h1>プライバシーポリシー</h1>
<p class="meta">SHINJUL・ALOLINK・施行日：リリース日・2026年12月22日作成（草案 — リリース前の法務確認後に確定）</p>
<p>ALOLINK（以下「当社」）は四柱推命・占星術アプリSHINJUL（以下「本アプリ」）を運営し、韓国の個人情報保護法、日本の個人情報保護法、EUのGDPRなど関係法令を守ります。</p>

<div class="card"><b>ひと目でわかるポイント</b><ul>
<li>本を作るには<b>呼び名、生年月日と時刻、出生地、性別</b>が必要です。名前・番号・相性の鑑定を選んだときだけ、本名・漢字・電話番号・相手の生年月日をお預かりします。</li>
<li>本の文章はAI（AnthropicのClaude）が仕上げます。送るのは呼び名と、生年月日から計算した鑑定の根拠だけです。AnthropicはAPIで受け取ったデータをAIの学習に使いません。</li>
<li>毎日の運勢と通知は<b>スマホの中で</b>計算します。</li>
<li>個人情報を売ったり広告会社に渡したりしません。広告はありません。</li>
<li>「わたしの情報を消す」を押すと、サーバーのアカウントデータ・本・原稿・絵をすぐに削除します。</li>
</ul></div>

<h2>1. 取り扱う情報と目的</h2>
<table>
<tr><th>情報</th><th>目的</th><th>保存場所</th></tr>
<tr><td>ログイン情報：Google・Kakao・Appleのアカウント識別子、メールアドレス（メール登録はパスワードを元に戻せない形に変換した値）</td><td>登録・ログイン、機種変更時の復元</td><td>当社サーバー（Cloudflare）</td></tr>
<tr><td>呼び名、生年月日と時刻（不明なら空欄）、出生地、性別</td><td>命式の計算、本・レポート・毎日の運勢づくり</td><td>スマホ内、ログイン時は当社サーバーにも</td></tr>
<tr><td>本名・漢字（名前鑑定）、電話番号（番号鑑定）、相性相手の呼び名・生年月日・性別</td><td>選んだ章だけを作る</td><td>スマホ内、その章を作るとき当社サーバー・本の計算サーバー</td></tr>
<tr><td>アプリ内の記録：保存したもの、設定、自分で書いたメモ、家族の干支リスト（名前・生まれ年）</td><td>記録の保持、機種変更後も続けて使う</td><td>スマホ内、ログイン時は当社サーバーにも</td></tr>
<tr><td>作った本のファイル、AI原稿</td><td>本の閲覧・復元、作成が中断したとき書き直さないため</td><td>当社サーバー。原稿は60日後に自動削除</td></tr>
<tr><td>購入した商品、Google Playの購入レシート（購入トークン）</td><td>支払い確認、返金対応、購入の復元</td><td>当社サーバー、Google Play</td></tr>
<tr><td>購入者識別値（アカウントにひもづくランダムなコード）</td><td>レポートの無断流出の確認（どのアカウントのものかだけを確認）</td><td>本のファイル内</td></tr>
<tr><td>通知の時刻と内容</td><td>朝のひと言・前日のお知らせ</td><td>スマホ内でのみ計算・予約</td></tr>
</table>
<p>当社はカード・口座情報を受け取りません。決済はGoogle Play（またはApple App Store）が行います。</p>

<h2>2. AIと外部委託</h2>
<table>
<tr><th>委託先</th><th>国</th><th>項目</th><th>目的</th></tr>
<tr><td>Cloudflare, Inc.</td><td>米国ほか</td><td>アカウントデータ、記録、本のファイル、原稿、購入記録、IPアドレス</td><td>当社サーバーの運用</td></tr>
<tr><td>Google LLC（Cloud Run・ソウルリージョン）</td><td>韓国</td><td>呼び名、生年月日・時刻・出生地・性別、選んだ章に必要な本名・漢字・電話番号・相手の生年月日</td><td>本の計算</td></tr>
<tr><td>Anthropic, PBC</td><td>米国</td><td>呼び名、生年月日から計算した鑑定の根拠（年齢・年・判定）、お悩みアドバイスを選んだ場合は選んだお悩み</td><td>本の文章の作成・仕上げ・翻訳</td></tr>
<tr><td>Google LLC（Gemini API）</td><td>米国</td><td>性別、生まれた季節・時間帯、気を表す絵のシンボル（名前・生年月日の数字は送りません）</td><td>宝画の絵づくり（その機能を使うときだけ）</td></tr>
<tr><td>Resend, Inc.</td><td>米国</td><td>メールアドレス、認証番号</td><td>メール登録・パスワード再設定メール</td></tr>
<tr><td>Google LLC（Google Play）</td><td>米国</td><td>購入レシート</td><td>支払い・返金の確認</td></tr>
<tr><td>Kakao、Apple、Google</td><td>韓国・米国</td><td>ログイン要求</td><td>ソーシャルログイン</td></tr>
</table>
<p>いずれも機能を使う瞬間に暗号化通信（HTTPS）で送ります。AnthropicとGoogleのAPIは、受け取ったデータを標準ではAIの学習に使いません。日本のお客さまのデータも同じ委託先で処理します（外国にある第三者への提供として、ここに委託先と国を示します）。</p>

<h2>3. 使う権限</h2>
<ul>
<li>通知：朝のひと言と前日のお知らせをスマホ内で予約します。再起動後は予約をかけ直します。</li>
<li>インターネット：ログイン、本の作成、購入確認に使います。</li>
<li>写真の保存：待ち受けカードや絵の保存を押したときだけ保存します。</li>
</ul>

<h2>4. 保存期間と削除</h2>
<ul>
<li>アカウントデータ・本・絵：退会または「わたしの情報を消す」ですぐに削除します。</li>
<li>AI原稿：作成から60日で自動削除します。</li>
<li>スマホ内の情報：アプリを削除すると消えます。</li>
<li>決済記録：韓国の電子商取引消費者保護法により、契約・申込撤回の記録5年、代金決済の記録5年、苦情・紛争の記録3年保管します。</li>
</ul>

<h2>5. 第三者提供</h2>
<p>当社はお客さまの情報を第三者に売ったり提供したりしません。2の委託先は当社に代わって処理する先です。法令に基づく要請がある場合のみ例外とします。</p>

<h2>6. 他の人の情報</h2>
<p>相性や家族の干支のように他の人の名前と生年月日を入れるときは、その人の同意を得てください。その機能にだけ使い、お客さまが削除すると一緒に削除します。</p>

<h2>7. お子さま</h2>
<p>14歳未満（EUは16歳未満）は保護者の同意なしに登録できません。保護者の方は下記の連絡先から開示・削除を求めることができます。</p>

<h2>8. お客さまの権利</h2>
<p>いつでも開示・訂正・ダウンロード・削除・利用停止を求めることができます。アプリの「わたし › アプリ情報 › 個人情報をひと目で・わたしの権利」から自分のデータをダウンロードしたり、すぐに削除したりできます。下記の連絡先でも受け付け、10営業日以内にお答えします。</p>

<h2>9. 安全管理措置</h2>
<ul><li>通信はすべて暗号化（HTTPS）します。</li><li>サーバー・AIの鍵はサーバーの秘密値にだけ置き、アプリには入れません。</li><li>ログインの鍵には有効期限があり、Webログイン（Kakao・Apple）からアプリに戻るときは1分間だけ有効な使い捨て番号を使います。</li><li>サーバーの保存領域はクラウド事業者が暗号化して保管します。</li></ul>

<h2>10. 個人情報保護責任者</h2>
<p>{OFFICER_EN} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. ポリシーの変更</h2>
<p>このポリシーを変更するときは、施行の7日前（お客さまに不利な場合は30日前）にアプリとこのページでお知らせします。新しい機能でスマホの外に送る情報が増える場合は、その機能を使う前にアプリでお尋ねします。</p>
<p><a href="terms.html?lang=ja">利用規約を見る ›</a></p>
"""

P_ZH = """
<h1>隱私權政策</h1>
<p class="meta">SHINJUL・ALOLINK・生效日：上架日・2026年12月22日撰寫（草案 — 上架前經法律審閱後定稿）</p>
<p>ALOLINK（以下稱「本公司」）營運八字・占星應用程式SHINJUL（以下稱「本App」），並遵守韓國個人資料保護法、臺灣個人資料保護法、歐盟GDPR等相關法令。</p>

<div class="card"><b>重點一覽</b><ul>
<li>製作你的書需要<b>稱呼、出生日期與時間、出生地、性別</b>。只有在你選擇姓名、號碼或合盤解析時，才會請你提供本名、漢字、電話號碼或對方的生日。</li>
<li>書的文字由AI（Anthropic的Claude）撰寫與潤飾。我們只送出你的稱呼和從生日算出的解析依據。Anthropic不會用經API收到的資料訓練AI。</li>
<li>每日運勢與通知<b>在手機裡</b>計算。</li>
<li>我們不販賣個人資料，也不提供給廣告公司。App沒有廣告。</li>
<li>按下「刪除我的資料」，伺服器上的帳號資料、書、草稿與圖畫會立即刪除。</li>
</ul></div>

<h2>1. 處理的資料與目的</h2>
<table>
<tr><th>資料</th><th>目的</th><th>存放位置</th></tr>
<tr><td>登入資料：Google・Kakao・Apple帳號識別碼、電子郵件（以電子郵件註冊時，密碼以無法還原的方式轉換後保存）</td><td>註冊・登入、換手機時還原</td><td>本公司伺服器（Cloudflare）</td></tr>
<tr><td>稱呼、出生日期與時間（不知道可留空）、出生地、性別</td><td>排出命盤，製作書、報告與每日運勢</td><td>手機內，登入後也存於本公司伺服器</td></tr>
<tr><td>本名與漢字（姓名解析）、電話號碼（號碼解析）、合盤對象的稱呼・生日・性別</td><td>只製作你選的章節</td><td>手機內，製作該章節時傳到本公司伺服器與書的計算伺服器</td></tr>
<tr><td>App內紀錄：收藏、設定、自己寫的筆記、家人生肖清單（姓名・出生年）</td><td>保留紀錄，換手機也能接著用</td><td>手機內，登入後也存於本公司伺服器</td></tr>
<tr><td>製作好的書檔案、AI草稿</td><td>閱讀與還原書，製作中斷時不必重寫</td><td>本公司伺服器。草稿60天後自動刪除</td></tr>
<tr><td>購買的商品、Google Play購買收據（購買權杖）</td><td>確認付款、處理退款、還原購買</td><td>本公司伺服器、Google Play</td></tr>
<tr><td>購買者識別值（與帳號相連的隨機代碼）</td><td>確認報告是否外流（只確認屬於哪個帳號）</td><td>書檔案內</td></tr>
<tr><td>通知時間與內容</td><td>早晨一句話・前一天提醒</td><td>只在手機內計算與排程</td></tr>
</table>
<p>本公司不會收到信用卡或帳戶資料。付款由Google Play（或Apple App Store）處理。</p>

<h2>2. AI與委外處理</h2>
<table>
<tr><th>受託者</th><th>國家</th><th>項目</th><th>目的</th></tr>
<tr><td>Cloudflare, Inc.</td><td>美國等</td><td>帳號資料、紀錄、書檔案、草稿、購買紀錄、IP位址</td><td>營運本公司伺服器</td></tr>
<tr><td>Google LLC（Cloud Run・首爾區域）</td><td>韓國</td><td>稱呼，出生日期・時間・地點・性別，所選章節需要的本名・漢字・電話號碼・對方生日</td><td>計算書的內容</td></tr>
<tr><td>Anthropic, PBC</td><td>美國</td><td>稱呼、從生日算出的解析依據（年齡・年份・判定）、若選擇煩惱建議則包括所選的煩惱</td><td>撰寫・潤飾・翻譯書的文字</td></tr>
<tr><td>Google LLC（Gemini API）</td><td>美國</td><td>性別、出生季節與時段、代表五行氣場的圖畫符號（不送出姓名與生日數字）</td><td>製作寶畫（只在使用該功能時）</td></tr>
<tr><td>Resend, Inc.</td><td>美國</td><td>電子郵件地址、驗證碼</td><td>註冊與重設密碼郵件</td></tr>
<tr><td>Google LLC（Google Play）</td><td>美國</td><td>購買收據</td><td>確認付款與退款</td></tr>
<tr><td>Kakao、Apple、Google</td><td>韓國・美國</td><td>登入請求</td><td>社群登入</td></tr>
</table>
<p>都在使用該功能的當下以加密連線（HTTPS）傳送。Anthropic與Google的API預設不會用這些資料訓練AI。臺灣與香港使用者的資料也由同樣的受託者處理。</p>

<h2>3. 使用的權限</h2>
<ul>
<li>通知：在手機內排程早晨一句話與前一天提醒，重新開機後會重新排程。</li>
<li>網路：用於登入、製作書、確認購買。</li>
<li>儲存相片：只在你按下儲存桌布卡片或圖畫時儲存。</li>
</ul>

<h2>4. 保存期間與刪除</h2>
<ul>
<li>帳號資料・書・圖畫：退出會員或按下「刪除我的資料」時立即刪除。</li>
<li>AI草稿：撰寫後60天自動刪除。</li>
<li>手機內的資料：刪除App時一併消失。</li>
<li>付款紀錄：依韓國電子商務消費者保護法，契約・撤回紀錄保存5年，付款紀錄5年，消費者申訴・爭議紀錄3年。</li>
</ul>

<h2>5. 提供給第三方</h2>
<p>本公司不會販賣或提供你的資料給第三方。第2節的對象是代替本公司處理資料的受託者。只有依法須配合的要求才例外。</p>

<h2>6. 他人的資料</h2>
<p>輸入他人的姓名與生日（合盤、家人生肖）時，請先取得對方同意。這些資料只用於該功能，你刪除時也會一併刪除。</p>

<h2>7. 兒童</h2>
<p>未滿14歲（歐盟為未滿16歲）者須經法定代理人同意才能註冊。法定代理人可透過下方聯絡方式要求查閱或刪除。</p>

<h2>8. 你的權利</h2>
<p>你隨時可以要求查閱、更正、下載、刪除或停止處理你的資料。在App的「我 › App資訊 › 個人資料一覽・我的權利」可以下載自己的資料，或立即刪除；也可以寫信給我們，我們會在10個工作天內回覆。</p>

<h2>9. 安全措施</h2>
<ul><li>所有傳輸都加密（HTTPS）。</li><li>伺服器與AI的金鑰只存放在伺服器的秘密設定中，不放進App。</li><li>登入金鑰有期限；從網頁登入（Kakao・Apple）回到App時，只使用1分鐘有效的一次性代碼。</li><li>伺服器儲存空間由雲端業者加密保存。</li></ul>

<h2>10. 個人資料保護負責人</h2>
<p>{OFFICER_EN} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. 政策變更</h2>
<p>本政策變更時，會在生效7天前（對你不利時為30天前）透過App與本頁通知。若新功能會讓送出手機的資料增加，使用該功能前會先在App中詢問你。</p>
<p><a href="terms.html?lang=zh">查看使用條款 ›</a></p>
"""

P_ES = """
<h1>Política de privacidad</h1>
<p class="meta">SHINJUL · ALOLINK · Vigente desde el lanzamiento · Redactada el 22 de diciembre de 2026 (borrador; se cerrará tras la revisión legal)</p>
<p>ALOLINK (“nosotros”) gestiona SHINJUL (“la app”), una app de saju y astrología, y cumple la Ley de Protección de Información Personal de Corea, el RGPD de la UE y las demás leyes aplicables.</p>

<div class="card"><b>En resumen</b><ul>
<li>Para crear tu libro necesitamos <b>el nombre con el que te llaman, tu fecha y hora de nacimiento, tu lugar de nacimiento y tu género</b>. Solo si eliges las lecturas de nombre, número o compatibilidad te pedimos tu nombre completo, caracteres chinos, número de teléfono o el cumpleaños de la otra persona.</li>
<li>Una IA (Claude, de Anthropic) escribe y pule el libro. Solo enviamos tu nombre y la lectura calculada a partir de tu cumpleaños. Anthropic no entrena sus modelos con los datos que recibe por su API.</li>
<li>Tu fortuna diaria y los avisos se calculan <b>en tu teléfono</b>.</li>
<li>Nunca vendemos tu información ni la pasamos a anunciantes. No hay anuncios.</li>
<li>Al tocar “Eliminar mis datos” se borran al momento de nuestros servidores tus datos de cuenta, libros, borradores e imágenes.</li>
</ul></div>

<h2>1. Qué datos tratamos y para qué</h2>
<table>
<tr><th>Datos</th><th>Finalidad</th><th>Dónde</th></tr>
<tr><td>Datos de inicio de sesión: ID de cuenta de Google, Kakao o Apple, correo (si te registras con correo, un hash irreversible de tu contraseña)</td><td>Registro, inicio de sesión, recuperar todo en un teléfono nuevo</td><td>Nuestro servidor (Cloudflare)</td></tr>
<tr><td>Nombre con el que te llaman, fecha y hora de nacimiento (vacía si no la sabes), lugar de nacimiento, género</td><td>Calcular tu carta; crear libros, informes y fortunas diarias</td><td>En tu teléfono; también en nuestro servidor si inicias sesión</td></tr>
<tr><td>Nombre completo y caracteres chinos (lectura del nombre), número de teléfono (lectura del número), nombre, cumpleaños y género de la otra persona (compatibilidad)</td><td>Crear solo el capítulo que elegiste</td><td>En tu teléfono; en nuestro servidor y el motor del libro al crear ese capítulo</td></tr>
<tr><td>Registros en la app: guardados, ajustes, notas que escribes, lista de signos de tu familia (nombres y años de nacimiento)</td><td>Conservar tus registros al cambiar de teléfono</td><td>En tu teléfono; también en nuestro servidor si inicias sesión</td></tr>
<tr><td>Archivos de tus libros y borradores de IA</td><td>Leer y recuperar libros; no reescribir si se corta la creación</td><td>Nuestro servidor. Los borradores se borran solos a los 60 días</td></tr>
<tr><td>Productos comprados, recibo de compra de Google Play (token de compra)</td><td>Verificar pagos, gestionar reembolsos, restaurar compras</td><td>Nuestro servidor, Google Play</td></tr>
<tr><td>Marca del comprador (un código aleatorio vinculado a tu cuenta)</td><td>Detectar informes filtrados (solo indica a qué cuenta pertenece)</td><td>Dentro de los archivos del libro</td></tr>
<tr><td>Horas y texto de los avisos</td><td>Frase de la mañana y avisos del día anterior</td><td>Se calculan y programan solo en tu teléfono</td></tr>
</table>
<p>Nunca recibimos datos de tarjetas ni de cuentas bancarias. Los pagos los gestiona Google Play (o la App Store de Apple).</p>

<h2>2. IA y encargados del tratamiento</h2>
<table>
<tr><th>Destinatario</th><th>País</th><th>Datos</th><th>Finalidad</th></tr>
<tr><td>Cloudflare, Inc.</td><td>EE. UU. y otros</td><td>Datos de cuenta, registros, archivos de libros, borradores, compras, dirección IP</td><td>Operar nuestro servidor</td></tr>
<tr><td>Google LLC (Cloud Run, región de Seúl)</td><td>Corea del Sur</td><td>Nombre, fecha, hora y lugar de nacimiento, género; nombre completo, caracteres chinos, teléfono o cumpleaños de la otra persona para el capítulo elegido</td><td>Cálculo del libro</td></tr>
<tr><td>Anthropic, PBC</td><td>EE. UU.</td><td>Nombre con el que te llaman; la lectura calculada a partir de tu cumpleaños (edades, años, resultados); la preocupación elegida, si pediste consejo</td><td>Escribir, pulir y traducir el libro</td></tr>
<tr><td>Google LLC (Gemini API)</td><td>EE. UU.</td><td>Género, estación y momento del día en que naciste, símbolos de tus elementos (sin nombre ni cifras de la fecha)</td><td>Pinturas Bohwa (solo si usas esa función)</td></tr>
<tr><td>Resend, Inc.</td><td>EE. UU.</td><td>Correo, código de verificación</td><td>Correos de registro y de cambio de contraseña</td></tr>
<tr><td>Google LLC (Google Play)</td><td>EE. UU.</td><td>Recibos de compra</td><td>Verificar pagos y reembolsos</td></tr>
<tr><td>Kakao, Apple, Google</td><td>Corea del Sur, EE. UU.</td><td>Solicitudes de inicio de sesión</td><td>Inicio de sesión social</td></tr>
</table>
<p>Los datos se envían cifrados (HTTPS) en el momento en que usas cada función. Las API de Anthropic y Google no usan estos datos para entrenar sus modelos por defecto. Los usuarios fuera de Corea usan los mismos proveedores; las transferencias fuera del EEE se basan en las cláusulas contractuales tipo de cada proveedor.</p>

<h2>3. Permisos</h2>
<ul>
<li>Notificaciones: la frase de la mañana y los avisos del día anterior, programados en tu teléfono y reprogramados tras reiniciarlo.</li>
<li>Internet: iniciar sesión, crear libros, verificar compras.</li>
<li>Guardar fotos: solo cuando tocas guardar en una tarjeta de fondo o una pintura.</li>
</ul>

<h2>4. Conservación y borrado</h2>
<ul>
<li>Datos de cuenta, libros e imágenes: se borran al momento si cierras tu cuenta o tocas “Eliminar mis datos”.</li>
<li>Borradores de IA: se borran solos 60 días después de escribirse.</li>
<li>Datos en tu teléfono: desaparecen al desinstalar la app.</li>
<li>Registros de pago: se guardan según la ley coreana de protección del consumidor en el comercio electrónico — contratos y desistimientos 5 años, pagos 5 años, quejas y disputas 3 años.</li>
</ul>

<h2>5. Cesión a terceros</h2>
<p>No vendemos ni cedemos tu información a terceros. Los destinatarios de la sección 2 tratan los datos por encargo nuestro. Solo hacemos una excepción ante una solicitud que la ley nos obligue a atender.</p>

<h2>6. Datos de otras personas</h2>
<p>Si introduces el nombre y el cumpleaños de otra persona (compatibilidad, lista familiar), pídele su consentimiento. Solo los usamos para esa función y se borran cuando tú los borras.</p>

<h2>7. Menores</h2>
<p>Los menores de 14 años (16 en la UE) no pueden registrarse sin el consentimiento de sus padres o tutores, que pueden escribirnos para acceder a sus datos o borrarlos.</p>

<h2>8. Tus derechos</h2>
<p>Puedes pedir en cualquier momento acceder, corregir, descargar, borrar o limitar el tratamiento de tus datos. En la app, ve a Yo › Información de la app › Privacidad de un vistazo · tus derechos para descargar tus datos o borrarlos al momento, o escríbenos. Respondemos en un plazo de 10 días hábiles (30 días para usuarios de la UE). Si estás en la UE, también puedes reclamar ante tu autoridad de protección de datos.</p>

<h2>9. Seguridad</h2>
<ul><li>Todo el tráfico va cifrado (HTTPS).</li><li>Las claves del servidor y de la IA se guardan solo como secretos del servidor, nunca en la app.</li><li>Las sesiones caducan; al volver a la app desde un inicio de sesión web (Kakao, Apple) se usa un código de un solo uso válido un minuto.</li><li>El almacenamiento del servidor lo cifra el proveedor de la nube.</li></ul>

<h2>10. Responsable de privacidad</h2>
<p>{OFFICER_ES} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>11. Cambios</h2>
<p>Avisaremos de los cambios en la app y en esta página al menos 7 días antes de que entren en vigor (30 días si te perjudican). Si una función nueva enviara más datos fuera de tu teléfono, la app te lo preguntará antes.</p>
<p><a href="terms.html?lang=es">Ver las condiciones de uso ›</a></p>
"""

T_KO = """
<h1>이용약관</h1>
<p class="meta">신줄(SHINJUL) · 알로링크 · 시행일: 출시일 · 2026년 12월 22일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<h2>제1조 목적</h2>
<p>이 약관은 알로링크(이하 ‘회사’)가 제공하는 신줄 앱과 관련 서비스의 이용 조건과 절차, 회사와 이용자의 권리·의무를 정합니다.</p>
<h2>제2조 서비스의 성격</h2>
<p>신줄의 운세·책·리포트·개운법·꿈 풀이는 명리학·구성기학·점성학 등 전통 해석을 바탕으로 한 참고용 콘텐츠입니다. 특정한 결과나 효과를 약속하지 않습니다. 건강·법률·투자에 관한 결정은 전문가와 상의하세요.</p>
<h2>제3조 가입과 계정</h2>
<p>카카오·구글·애플·이메일로 가입합니다. 계정은 본인만 쓰고, 다른 사람에게 넘기거나 빌려줄 수 없습니다. 만 14세 미만은 보호자 동의가 필요합니다.</p>
<h2>제4조 유료 상품</h2>
<ul>
<li>책·리포트는 한 번 사면 계정에 남아 언제든 다시 볼 수 있습니다.</li>
<li>「이달의 신줄」은 매달(또는 매년) 저절로 결제되는 구독입니다. 해지는 다음 결제 24시간 전까지 구글 플레이(또는 앱스토어) 구독 화면에서 하며, 해지해도 이미 낸 기간이 끝날 때까지 씁니다.</li>
<li>가격과 구성은 앱의 상품 화면에 적힌 대로입니다. 결제와 환불은 결제한 스토어의 절차를 따릅니다.</li>
<li>책을 다 만든 뒤 엔진이나 글이 새로 나와도, 이미 산 책을 무료로 다시 만들어 주지는 않습니다. 만들다 끊겨 목차에 있는데 빠진 장은 무료로 채웁니다.</li>
</ul>
<h2>제5조 청약철회와 환불</h2>
<p>디지털 콘텐츠는 열어 보기 전이면 산 날부터 7일 안에 철회할 수 있습니다. 연 뒤에는 내용이 표시·광고와 다르거나 오류가 있을 때 환불합니다. 구독은 결제 후 7일 안에 쓰지 않았다면 전액 철회할 수 있습니다. 만 19세 미만이 법정대리인 동의 없이 결제한 경우 본인 또는 법정대리인이 취소할 수 있습니다.</p>
<h2>제6조 이용자의 의무</h2>
<p>다른 사람의 이름·생일로 책을 만들거나 궁합을 볼 때는 그 사람의 동의를 받습니다. 앱을 뜯어 고치거나, 결제를 우회하거나, 서버에 지나치게 많은 요청을 보내지 않습니다.</p>
<h2>제7조 콘텐츠 보호</h2>
<p>책·리포트·카드·부적·그림 등 회사가 만든 콘텐츠의 저작권은 회사에 있습니다. 이용자는 개인적인 열람과 이용(배경화면 사용 포함)을 위해서만 쓸 수 있고, 전부나 일부를 복제·배포·판매하거나 AI 학습·데이터 수집에 쓸 수 없습니다. 회사는 무단 유출을 확인하기 위해 콘텐츠에 구매자 식별 표식을 넣습니다. 위반이 확인되면 먼저 알리고 소명할 기회를 준 뒤 경고 → 신규 구매 제한 → 계정 정지 순서로 조치하며, 이 동안에도 이미 산 책을 볼 권리는 지킵니다.</p>
<h2>제8조 서비스 변경과 중단</h2>
<p>점검이나 개선을 위해 서비스를 잠시 멈출 수 있습니다. 중요한 변경은 7일 전, 유료 기능을 줄이거나 서비스를 끝낼 때는 30일 전에 앱 안에서 알립니다. 서비스를 끝내면 산 책은 내려받을 수 있게 하고, 남은 구독 기간은 스토어 절차로 환불합니다.</p>
<h2>제9조 책임의 한계</h2>
<p>회사는 이용자가 콘텐츠를 참고해 내린 결정의 결과에 책임지지 않습니다. 단, 회사의 고의나 중대한 과실로 생긴 손해는 예외이며, 법이 허용하지 않는 범위의 면책은 적용하지 않습니다.</p>
<h2>제10조 약관 변경과 분쟁</h2>
<p>약관을 바꾸면 시행 7일 전(이용자에게 불리하면 30일 전) 앱과 이 페이지로 알립니다. 이 약관은 대한민국 법을 따르며, 분쟁은 민사소송법에 따른 관할 법원에서 다룹니다. 다른 나라의 소비자 보호 법률이 정한 이용자의 권리는 그대로 지켜집니다.</p>
<h2>문의</h2>
<p>알로링크 · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a> · 부칙: 이 약관은 출시일부터 시행합니다.</p>
<p><a href="privacy.html?lang=ko">개인정보 처리방침 보기 ›</a></p>
"""

T_EN = """
<h1>Terms of Use</h1>
<p class="meta">SHINJUL · ALOLINK · Effective on release · Written December 22, 2026 (draft — finalized after legal review)</p>
<h2>1. Purpose</h2>
<p>These terms set out the conditions for using the SHINJUL app and related services provided by ALOLINK (“we”), and the rights and duties of us and our users.</p>
<h2>2. Nature of the service</h2>
<p>SHINJUL’s fortunes, books, reports, luck rituals and dream readings are reference content based on traditional interpretation such as saju, Nine Star Ki and astrology. We do not promise any particular result or effect. For decisions about health, law or money, consult a professional.</p>
<h2>3. Accounts</h2>
<p>You can sign up with Kakao, Google, Apple or email. Your account is for you alone and may not be transferred or lent. Children under 14 need a parent’s consent.</p>
<h2>4. Paid products</h2>
<ul>
<li>Books and reports stay in your account after purchase, and you can read them again at any time.</li>
<li>“SHINJUL Monthly” is a subscription that renews automatically each month (or year). Cancel at least 24 hours before the next charge in the Google Play (or App Store) subscriptions screen; you keep access until the paid period ends.</li>
<li>Prices and contents are as shown on the product screen in the app. Payments and refunds follow the store’s procedures.</li>
<li>If our engine or writing improves after your book is made, we do not rebuild books already bought for free. If a chapter listed in your book’s contents is missing because a build was interrupted, we fill it in for free.</li>
</ul>
<h2>5. Withdrawal and refunds</h2>
<p>You may withdraw a digital content purchase within 7 days if you have not opened it. After opening, we refund if the content differs from what was described or has errors. A subscription can be fully withdrawn within 7 days if you have not used it. Consumer rights under the laws of your country are not affected.</p>
<h2>6. Your obligations</h2>
<p>Get a person’s consent before making a book or compatibility reading with their name and birthday. Do not modify the app, bypass payments or send excessive requests to our servers.</p>
<h2>7. Content protection</h2>
<p>We own the copyright in content we create, including books, reports, cards, talismans and paintings. You may use it only for personal viewing and use (including as wallpaper), and may not copy, distribute or sell it in whole or part, or use it for AI training or data collection. Content carries a buyer marker so we can detect leaks. If a breach is confirmed we notify you and let you respond first, then act in steps: warning, limits on new purchases, account suspension. You keep the right to read books you already bought.</p>
<h2>8. Changes and suspension</h2>
<p>We may pause the service briefly for maintenance or improvements. We give 7 days’ notice in the app for important changes, and 30 days’ notice before reducing paid features or ending the service. If the service ends, we let you download books you bought and refund the rest of your subscription through the store.</p>
<h2>9. Limitation of liability</h2>
<p>We are not responsible for the outcome of decisions you make with reference to our content, except for damage caused by our intent or gross negligence, and only to the extent the law allows.</p>
<h2>10. Changes to terms and disputes</h2>
<p>We announce changes in the app and on this page 7 days before they take effect (30 days if they are unfavorable to you). These terms are governed by the laws of the Republic of Korea, and disputes go to the competent court under Korea’s Civil Procedure Act. Mandatory consumer protections in your country still apply.</p>
<h2>Contact</h2>
<p>ALOLINK · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a> · These terms take effect on release.</p>
<p><a href="privacy.html?lang=en">Read the Privacy Policy ›</a></p>
"""

T_JA = """
<h1>利用規約</h1>
<p class="meta">SHINJUL・ALOLINK・施行日：リリース日・2026年12月22日作成（草案 — リリース前の法務確認後に確定）</p>
<h2>第1条 目的</h2>
<p>この規約は、ALOLINK（以下「当社」）が提供するSHINJULアプリと関連サービスの利用条件、当社と利用者の権利・義務を定めます。</p>
<h2>第2条 サービスの性格</h2>
<p>SHINJULの運勢・本・レポート・開運法・夢占いは、四柱推命・九星気学・占星術などの伝統的な解釈にもとづく参考コンテンツです。特定の結果や効果を約束するものではありません。健康・法律・投資に関する判断は専門家にご相談ください。</p>
<h2>第3条 登録とアカウント</h2>
<p>Kakao・Google・Apple・メールで登録できます。アカウントはご本人だけが使い、他人に譲ったり貸したりできません。14歳未満の方は保護者の同意が必要です。</p>
<h2>第4条 有料商品</h2>
<ul>
<li>本・レポートは一度購入するとアカウントに残り、いつでも読み返せます。</li>
<li>「今月のSHINJUL」は毎月（または毎年）自動で更新される定期購読です。次の請求の24時間前までにGoogle Play（またはApp Store）の定期購読画面で解約でき、解約後も支払い済みの期間が終わるまで使えます。</li>
<li>価格と内容はアプリの商品画面の表示のとおりです。決済と返金は購入したストアの手続きに従います。</li>
<li>本の完成後にエンジンや文章が新しくなっても、購入済みの本を無料で作り直すことはありません。作成が中断して目次にあるのに抜けている章は無料で補います。</li>
</ul>
<h2>第5条 申込みの撤回と返金</h2>
<p>デジタルコンテンツは開く前であれば購入日から7日以内に撤回できます。開いた後は、表示・広告と内容が違う場合や誤りがある場合に返金します。定期購読は購入後7日以内に使っていなければ全額撤回できます。お住まいの国の消費者保護法上の権利は影響を受けません。</p>
<h2>第6条 利用者の義務</h2>
<p>他の人の名前・生年月日で本を作ったり相性を見たりするときは、その人の同意を得てください。アプリの改造、決済の回避、サーバーへの過剰なリクエストはしないでください。</p>
<h2>第7条 コンテンツの保護</h2>
<p>本・レポート・カード・お札・絵など当社が作ったコンテンツの著作権は当社にあります。個人的な閲覧と利用（待ち受けとしての利用を含む）にのみ使え、全部または一部の複製・配布・販売、AIの学習・データ収集への利用はできません。無断流出を確認するため、コンテンツには購入者識別の印を入れます。違反を確認した場合はまずお知らせして説明の機会を設け、警告 → 新規購入の制限 → アカウント停止の順に対応します。その間も購入済みの本を読む権利は守ります。</p>
<h2>第8条 サービスの変更と中止</h2>
<p>点検や改善のため一時的にサービスを止めることがあります。重要な変更は7日前、有料機能の縮小やサービス終了は30日前にアプリでお知らせします。サービスを終了する場合は購入した本をダウンロードできるようにし、残りの定期購読期間はストアの手続きで返金します。</p>
<h2>第9条 責任の制限</h2>
<p>利用者がコンテンツを参考にして行った判断の結果について、当社は責任を負いません。ただし当社の故意または重大な過失による損害は除き、法律が認めない範囲の免責は適用しません。</p>
<h2>第10条 規約の変更と紛争</h2>
<p>規約を変更するときは施行の7日前（利用者に不利な場合は30日前）にアプリとこのページでお知らせします。この規約は大韓民国の法律に従い、紛争は韓国の民事訴訟法による管轄裁判所で扱います。お住まいの国の強行的な消費者保護規定は引き続き適用されます。</p>
<h2>お問い合わせ</h2>
<p>ALOLINK · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a> · 附則：この規約はリリース日から施行します。</p>
<p><a href="privacy.html?lang=ja">プライバシーポリシーを見る ›</a></p>
"""

T_ZH = """
<h1>使用條款</h1>
<p class="meta">SHINJUL・ALOLINK・生效日：上架日・2026年12月22日撰寫（草案 — 上架前經法律審閱後定稿）</p>
<h2>第1條 目的</h2>
<p>本條款規定ALOLINK（以下稱「本公司」）提供的SHINJUL App及相關服務的使用條件，以及本公司與使用者的權利與義務。</p>
<h2>第2條 服務的性質</h2>
<p>SHINJUL的運勢、書、報告、開運法與解夢，是以八字、九星氣學、占星等傳統解讀為基礎的參考內容，不保證任何特定結果或效果。有關健康、法律、投資的決定，請諮詢專業人士。</p>
<h2>第3條 註冊與帳號</h2>
<p>可用Kakao、Google、Apple或電子郵件註冊。帳號僅限本人使用，不得轉讓或出借。未滿14歲者需經法定代理人同意。</p>
<h2>第4條 付費商品</h2>
<ul>
<li>書與報告購買後會保留在帳號中，隨時可以重看。</li>
<li>「本月SHINJUL」是每月（或每年）自動續訂的訂閱。請在下次扣款前24小時於Google Play（或App Store）的訂閱畫面取消；取消後仍可使用到已付費期間結束。</li>
<li>價格與內容以App商品畫面所示為準。付款與退款依購買商店的程序辦理。</li>
<li>書完成後即使引擎或文字更新，也不會免費重新製作已購買的書。若因製作中斷，目錄中有但缺少的章節，會免費補上。</li>
</ul>
<h2>第5條 撤回與退款</h2>
<p>數位內容在開啟前，可於購買日起7天內撤回。開啟後，若內容與標示・廣告不符或有錯誤，將予以退款。訂閱若在付款後7天內未使用，可全額撤回。你所在國家消費者保護法規定的權利不受影響。</p>
<h2>第6條 使用者的義務</h2>
<p>以他人的姓名與生日製作書或查看合盤時，請先取得對方同意。不得改造App、規避付款，或對伺服器發送過量請求。</p>
<h2>第7條 內容保護</h2>
<p>書、報告、卡片、符咒、圖畫等本公司製作之內容的著作權屬於本公司。使用者僅能為個人閱覽與使用（包括設為桌布）而使用，不得全部或部分重製、散布、販售，或用於AI訓練與資料蒐集。為確認未經授權的外流，內容中會加入購買者識別標記。確認違規時，會先通知並給予說明機會，再依序採取警告 → 限制新購買 → 停用帳號。期間仍保障你閱讀已購買之書的權利。</p>
<h2>第8條 服務變更與中止</h2>
<p>為了檢修或改善，服務可能暫停。重要變更會在7天前、縮減付費功能或終止服務會在30天前於App內通知。若終止服務，會讓你下載已購買的書，剩餘的訂閱期間依商店程序退款。</p>
<h2>第9條 責任限制</h2>
<p>使用者參考內容所作決定的結果，本公司不負責任。但因本公司故意或重大過失造成的損害除外，法律不允許的免責亦不適用。</p>
<h2>第10條 條款變更與爭議</h2>
<p>變更條款時，會在生效7天前（對使用者不利時為30天前）透過App與本頁通知。本條款以大韓民國法律為準據法，爭議由依韓國民事訴訟法有管轄權的法院處理。你所在國家強制適用的消費者保護規定仍然有效。</p>
<h2>聯絡我們</h2>
<p>ALOLINK · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a> · 附則：本條款自上架日起生效。</p>
<p><a href="privacy.html?lang=zh">查看隱私權政策 ›</a></p>
"""

T_ES = """
<h1>Condiciones de uso</h1>
<p class="meta">SHINJUL · ALOLINK · Vigentes desde el lanzamiento · Redactadas el 22 de diciembre de 2026 (borrador; se cerrarán tras la revisión legal)</p>
<h2>1. Objeto</h2>
<p>Estas condiciones regulan el uso de la app SHINJUL y sus servicios, ofrecidos por ALOLINK (“nosotros”), y los derechos y deberes de ambas partes.</p>
<h2>2. Naturaleza del servicio</h2>
<p>Las fortunas, libros, informes, rituales de suerte y lecturas de sueños de SHINJUL son contenido de referencia basado en interpretaciones tradicionales como el saju, las Nueve Estrellas Ki y la astrología. No prometemos ningún resultado ni efecto concreto. Para decisiones de salud, legales o de dinero, consulta a un profesional.</p>
<h2>3. Cuentas</h2>
<p>Puedes registrarte con Kakao, Google, Apple o correo. Tu cuenta es solo para ti y no puedes cederla ni prestarla. Los menores de 14 años necesitan el consentimiento de sus padres o tutores.</p>
<h2>4. Productos de pago</h2>
<ul>
<li>Los libros e informes quedan en tu cuenta tras la compra y puedes volver a leerlos cuando quieras.</li>
<li>“SHINJUL Mensual” es una suscripción que se renueva sola cada mes (o cada año). Cancélala al menos 24 horas antes del siguiente cobro en la pantalla de suscripciones de Google Play (o App Store); seguirás teniendo acceso hasta que acabe el periodo pagado.</li>
<li>Los precios y el contenido son los que muestra la pantalla del producto en la app. Los pagos y reembolsos siguen los procedimientos de la tienda.</li>
<li>Si nuestro motor o nuestros textos mejoran después de crear tu libro, no rehacemos gratis los libros ya comprados. Si falta un capítulo del índice porque se cortó la creación, lo completamos gratis.</li>
</ul>
<h2>5. Desistimiento y reembolsos</h2>
<p>Puedes desistir de una compra de contenido digital en un plazo de 7 días si no lo has abierto. Una vez abierto, reembolsamos si el contenido no coincide con lo anunciado o tiene errores. Una suscripción puede anularse por completo en 7 días si no la has usado. Esto no afecta a los derechos que te reconozcan las leyes de consumo de tu país.</p>
<h2>6. Tus obligaciones</h2>
<p>Pide el consentimiento de una persona antes de crear un libro o una lectura de compatibilidad con su nombre y cumpleaños. No modifiques la app, no eludas los pagos ni envíes peticiones excesivas a nuestros servidores.</p>
<h2>7. Protección del contenido</h2>
<p>Los derechos de autor del contenido que creamos (libros, informes, tarjetas, talismanes y pinturas) son nuestros. Solo puedes usarlo para verlo y usarlo personalmente (también como fondo de pantalla); no puedes copiarlo, distribuirlo ni venderlo, total o parcialmente, ni usarlo para entrenar IA o recopilar datos. El contenido lleva una marca del comprador para detectar filtraciones. Si se confirma un incumplimiento, primero te avisamos y te dejamos explicarte; después actuamos por pasos: aviso, límite a nuevas compras, suspensión de la cuenta. Siempre conservas el derecho a leer los libros que ya compraste.</p>
<h2>8. Cambios e interrupción</h2>
<p>Podemos pausar el servicio brevemente por mantenimiento o mejoras. Avisamos en la app con 7 días de antelación de los cambios importantes y con 30 días antes de reducir funciones de pago o cerrar el servicio. Si el servicio cierra, podrás descargar los libros que compraste y te reembolsaremos el resto de la suscripción a través de la tienda.</p>
<h2>9. Limitación de responsabilidad</h2>
<p>No respondemos de las decisiones que tomes basándote en nuestro contenido, salvo por daños causados con dolo o negligencia grave por nuestra parte, y siempre dentro de lo que permita la ley.</p>
<h2>10. Cambios en las condiciones y disputas</h2>
<p>Avisamos de los cambios en la app y en esta página 7 días antes de que entren en vigor (30 días si te perjudican). Estas condiciones se rigen por las leyes de la República de Corea, y las disputas corresponden al tribunal competente según la Ley de Procedimiento Civil de Corea. Las protecciones obligatorias al consumidor de tu país se siguen aplicando.</p>
<h2>Contacto</h2>
<p>ALOLINK · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a> · Estas condiciones entran en vigor con el lanzamiento.</p>
<p><a href="privacy.html?lang=es">Ver la política de privacidad ›</a></p>
"""

S = [('ko', P_KO), ('en', P_EN), ('ja', P_JA), ('zh', P_ZH), ('es', P_ES)]
T = [('ko', T_KO), ('en', T_EN), ('ja', T_JA), ('zh', T_ZH), ('es', T_ES)]
