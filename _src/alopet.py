# 알로펫(AloPet) 개인정보 처리방침 — 2026-12-30 작성 (초안, 출시 전 법률 검토 후 확정)
# 앱 코드 기준(alopet 저장소 0.4.3): 계정·광고 없음. 기록·사진은 폰 안. 대략 위치로 날씨·근처 병원(알로링크 중계 서버, 저장 안 함).
# 산책 중에만 정확한 위치(폰 안). 가족 방은 잠근 상자만 알로링크 서버(Cloudflare)에 120일. 글자 읽기는 기기 안 ML Kit.

P_KO = """
<h1>개인정보 처리방침</h1>
<p class="meta">알로펫(AloPet) · 알로링크 · 시행일: 출시일 · 2026년 12월 30일 작성 (초안 — 출시 전 법률 검토 후 확정)</p>
<p>알로링크(이하 ‘회사’)는 반려동물 기록 앱 알로펫(이하 ‘앱’)을 운영하며 「개인정보 보호법」 등 관련 법령을 지킵니다.</p>

<div class="card"><b>한눈에 보기</b><ul>
<li>회원가입·로그인이 없고 광고가 없습니다. 이름·전화번호·이메일을 받지 않습니다.</li>
<li>아이 기록과 사진은 이용자의 폰 안에 있습니다.</li>
<li>날씨와 근처 동물병원을 볼 때만 <b>대략 위치</b>를 회사 서버에 보내고, 서버는 그 위치를 저장하지 않습니다.</li>
<li>산책 경로는 산책하는 동안에만 정확한 위치로 재고, 폰 안에만 남깁니다.</li>
<li>가족과 함께 쓸 때 오가는 기록은 잠근 상태로만 서버를 거치며, 회사도 열어 볼 수 없습니다.</li>
</ul></div>

<h2>1. 처리하는 정보와 목적</h2>
<table>
<tr><th>정보</th><th>목적</th><th>어디에</th></tr>
<tr><td>아이 정보(이름·종·생일·체중 등), 밥·물·배변·산책·약·병원·지출 기록, 사진, 일기, 서류</td><td>기록하고 한눈에 보기</td><td>이용자의 폰 안</td></tr>
<tr><td>내가 정한 이름(별명 가능)</td><td>가족에게 누가 남긴 기록인지 보여 주기</td><td>이용자의 폰 안, 가족 방을 쓸 때는 잠근 상자 안</td></tr>
<tr><td>대략 위치(이용자가 허용할 때)</td><td>날씨, 근처 동물병원 목록</td><td>회사 서버로 보내 결과만 받고 저장하지 않음</td></tr>
<tr><td>정확한 위치(산책 기록을 켤 때만)</td><td>산책 경로·기분 지도, 자주 가는 곳 알림</td><td>이용자의 폰 안</td></tr>
<tr><td>영수증·접종 수첩 사진 속 글자</td><td>날짜·병원·금액 자동 채우기</td><td>이용자의 폰 안에서 읽고 기록에만 남김</td></tr>
<tr><td>앱 설정(테마·단위·알림·잠금)</td><td>앱 사용</td><td>이용자의 폰 안</td></tr>
</table>

<h2>2. 이용하는 권한</h2>
<ul>
<li>위치(선택): 대략 위치는 날씨·병원 찾기에, 정확한 위치는 산책 기록 중에만 씁니다. 산책 중에는 알림창에 기록 중임을 늘 표시합니다.</li>
<li>카메라·사진(선택): 이용자가 찍거나 고른 사진만 씁니다.</li>
<li>알림(선택): 약·접종 같은 일정 알림을 폰 안에서 예약합니다.</li>
<li>지문·얼굴(선택): 앱 잠금을 풀 때 폰이 확인합니다. 앱은 그 정보를 받지 않습니다.</li>
<li>인터넷: 날씨·병원 목록·지도·가족 방에 씁니다.</li>
</ul>

<h2>3. 지도</h2>
<p>지도는 한국에서는 네이버 지도, 외국에서는 구글 지도를 씁니다. 지도를 그리기 위해 보고 있는 지역의 지도 조각을 네이버·구글에 요청하며, 이 요청은 각 회사의 정책에 따라 처리됩니다. 산책 경로와 기분 기록 자체는 지도 회사나 회사 서버로 보내지 않습니다.</p>

<h2>4. 가족과 함께 쓰기</h2>
<p>가족 방을 만들면 폰이 열쇠를 만들고, 열쇠는 초대 링크 안에만 들어 있습니다. 기록은 폰에서 잠근 뒤 회사 서버에 맡겨지고, 같은 열쇠를 가진 가족 폰만 열 수 있습니다. 회사는 내용을 볼 수 없습니다. 맡긴 상자는 120일이 지나면 지워지고, 400일 동안 아무도 쓰지 않은 방은 통째로 지워집니다. 알로링크 앱이 있으면 초대 링크를 이용자가 고른 그룹 사람에게만 전할 수 있습니다.</p>

<p>병원에서 어떤 동물을 진료하는지 알려 주기를 누르면, 그 병원 이름·주소와 고른 동물 종류, 폰에서 만든 무작위 번호 8자리(같은 사람이 두 번 세지지 않게)만 서버로 갑니다. 이름·위치·아이 정보는 보내지 않습니다. 보호소 공고는 대략 위치로 시군구를 찾아 공공 자료를 받아 오며, 위치는 저장하지 않습니다.</p>

<h2>5. 백업</h2>
<p>폰의 구글 백업이 켜져 있으면 안드로이드가 앱의 기록·사진·설정을 이용자의 구글 계정에 자동으로 백업합니다(앱마다 25MB까지). 이 백업은 구글이 이용자의 계정으로 처리하며 회사는 볼 수 없습니다. 원하지 않으면 폰 설정에서 끌 수 있습니다. 따로 만드는 백업 파일은 이용자가 고른 곳에 저장되며, 회사는 그 파일을 받지 않습니다.</p>

<h2>6. 결제</h2>
<p>구독 결제는 구글 플레이가 처리합니다. 회사는 카드 등 결제 수단 정보를 받지 않습니다.</p>

<h2>7. 처리 위탁과 국외 이전</h2>
<table>
<tr><th>받는 곳</th><th>나라</th><th>하는 일</th><th>정보</th><th>보관</th></tr>
<tr><td>Cloudflare, Inc.</td><td>미국 등 (가까운 서버)</td><td>회사 서버 운영</td><td>대략 위치(병원·날씨 조회 때), 잠근 가족 기록 상자</td><td>위치는 저장하지 않음, 상자는 120일</td></tr>
</table>
<p>날씨는 회사 서버가 대략 위치(약 1km 단위)로 한국은 기상청, 외국은 노르웨이 기상청(MET Norway)에 물어 받아 옵니다. 이용자를 알아볼 수 있는 정보는 함께 보내지 않습니다. 동물병원 목록은 행정안전부 공개 자료를 서버가 미리 받아 둔 것이라, 병원을 찾을 때 위치가 다른 곳으로 가지 않습니다.</p>
<p>이용자가 앱에서 날씨·병원 찾기나 가족 방을 쓸 때 인터넷으로 전송됩니다. 원하지 않으면 해당 기능을 쓰지 않으면 됩니다. 그 밖에 회사는 이용자의 정보를 제3자에게 제공하지 않습니다. 전화·길찾기·보내기는 이용자가 누를 때 폰의 전화·지도·메시지 앱이 엽니다.</p>

<h2>8. 보유 기간과 파기</h2>
<ul>
<li>폰 안 기록은 이용자가 지우거나 앱을 삭제할 때까지 있습니다.</li>
<li>가족 방 상자는 120일 뒤, 쓰지 않는 방은 400일 뒤 저절로 지워집니다. 가족 방에서 나가면 그 폰의 열쇠가 지워집니다.</li>
</ul>

<h2>9. 이용자의 권리</h2>
<p>기록은 이용자의 폰 안에 있으므로 앱에서 언제든 보고 고치고 지울 수 있습니다. 문의는 아래 메일로 받습니다.</p>

<h2>10. 만 14세 미만 이용자</h2>
<p>앱은 나이를 묻지 않으며, 만 14세 미만 아동의 정보를 따로 모으지 않습니다.</p>

<h2>11. 안전 조치</h2>
<p>가족 기록은 폰에서 잠근 상태로만 보내고, 앱 잠금(지문·얼굴)을 제공합니다.</p>

<h2>12. 개인정보 보호책임자</h2>
<p>{OFFICER_KO} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>13. 바뀔 때</h2>
<p>이 방침이 바뀌면 시행 7일 전에 앱과 이 페이지에서 알립니다.</p>
"""

P_EN = """
<h1>Privacy Policy</h1>
<p class="meta">AloPet · ALOLINK · Effective: launch date · Written December 30, 2026 (draft — to be finalized after legal review)</p>
<p>ALOLINK (“we”) runs AloPet (the “app”), a pet record-keeping app, and complies with applicable privacy laws, including Korea's Personal Information Protection Act.</p>

<div class="card"><b>At a glance</b><ul>
<li>No sign-up, no login, no ads. We never ask for your name, phone number or email.</li>
<li>Your pets' records and photos stay on your phone.</li>
<li>Only when you check the weather or nearby vets does the app send your <b>approximate location</b> to our server, and the server does not store it.</li>
<li>Walk routes use your precise location only while a walk is being recorded, and stay on your phone.</li>
<li>Records shared with family pass through our server only in locked form. Even we cannot open them.</li>
</ul></div>

<h2>1. What we process and why</h2>
<table>
<tr><th>Information</th><th>Purpose</th><th>Where</th></tr>
<tr><td>Pet details (name, species, birthday, weight and so on); food, water, potty, walk, medicine, vet and expense records; photos, diary, documents</td><td>Keeping records and seeing them at a glance</td><td>On your phone</td></tr>
<tr><td>The name you choose (a nickname is fine)</td><td>Showing family who added a record</td><td>On your phone, and inside locked boxes when you use a family room</td></tr>
<tr><td>Approximate location (if you allow it)</td><td>Weather and a list of nearby vets</td><td>Sent to our server to get results; not stored</td></tr>
<tr><td>Precise location (only while recording a walk)</td><td>Walk routes, the mood map and favorite-spot alerts</td><td>On your phone</td></tr>
<tr><td>Text in photos of receipts and vaccination booklets</td><td>Auto-filling dates, clinics and amounts</td><td>Read on your phone and kept only in your records</td></tr>
<tr><td>App settings (theme, units, reminders, lock)</td><td>Using the app</td><td>On your phone</td></tr>
</table>

<h2>2. Permissions</h2>
<ul>
<li>Location (optional): approximate location for weather and finding vets; precise location only while recording a walk. During a walk, a notification always shows that recording is on.</li>
<li>Camera and photos (optional): only photos you take or pick.</li>
<li>Notifications (optional): reminders such as medicine and vaccinations are scheduled on your phone.</li>
<li>Fingerprint and face (optional): your phone checks them to unlock the app. The app never receives this data.</li>
<li>Internet: used for weather, vet lists, maps and family rooms.</li>
</ul>

<h2>3. Maps</h2>
<p>The app uses Naver Map in Korea and Google Maps elsewhere. To draw the map, it requests map tiles for the area you are viewing from Naver or Google, and each company handles those requests under its own policies. Your walk routes and mood records themselves are never sent to the map companies or to our server.</p>

<h2>4. Sharing with family</h2>
<p>When you create a family room, your phone makes a key that exists only inside the invite link. Records are locked on your phone before being left on our server, and only family phones with the same key can open them. We cannot see the contents. Stored boxes are deleted after 120 days, and a room nobody has used for 400 days is deleted entirely. If you have the ALOLINK app, you can pass the invite link only to the group members you choose.</p>

<p>When you tap to share which animals a clinic treats, only that clinic's name and address, the animal types you picked, and a random 8-character code made on your phone (so one person isn't counted twice) are sent to our server. No name, location or pet details are sent. Shelter notices use your approximate location only to find your district for public data, and the location is not stored.</p>

<h2>5. Backup</h2>
<p>If Google backup is on in your phone's settings, Android automatically backs up the app's records, photos and settings to your own Google account (up to 25 MB per app). Google handles this backup under your account, and we cannot see it. You can turn it off in your phone's settings. Backup files you make yourself are saved where you choose, and we never receive them.</p>

<h2>6. Payments</h2>
<p>Subscription payments are handled by Google Play. We never receive card or other payment details.</p>

<h2>7. Processors and international transfer</h2>
<table>
<tr><th>Recipient</th><th>Country</th><th>Role</th><th>Information</th><th>Retention</th></tr>
<tr><td>Cloudflare, Inc.</td><td>United States and other countries (nearest server)</td><td>Running our server</td><td>Approximate location (for vet and weather lookups); locked family record boxes</td><td>Location not stored; boxes for 120 days</td></tr>
</table>
<p>For weather, our server asks the Korea Meteorological Administration (in Korea) or the Norwegian Meteorological Institute, MET Norway (elsewhere), using your approximate location (to about 1 km). Nothing that identifies you is sent with it. The vet list is public data from Korea's Ministry of the Interior and Safety that our server downloads in advance, so your location goes nowhere else when you search for vets.</p>
<p>This data is sent over the internet when you use weather, vet search or a family room in the app. If you don't want this, simply don't use those features. Apart from this, we do not share your information with anyone. Calls, directions and sharing open your phone's own phone, map and messaging apps when you tap them.</p>

<h2>8. Retention and deletion</h2>
<ul>
<li>Records on your phone stay until you delete them or uninstall the app.</li>
<li>Family room boxes are deleted automatically after 120 days, and unused rooms after 400 days. Leaving a family room deletes the key on that phone.</li>
</ul>

<h2>9. Your rights</h2>
<p>Because your records are on your phone, you can view, correct and delete them in the app at any time. Questions are welcome at the email below.</p>

<h2>10. Children</h2>
<p>The app does not ask for your age and does not separately collect information from children under 14.</p>

<h2>11. Security</h2>
<p>Family records are sent only after being locked on your phone, and the app offers an app lock (fingerprint or face).</p>

<h2>12. Privacy officer</h2>
<p>{OFFICER_EN} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>13. Changes</h2>
<p>If this policy changes, we will let you know in the app and on this page 7 days before it takes effect.</p>
"""

P_ES = """
<h1>Política de privacidad</h1>
<p class="meta">AloPet · ALOLINK · En vigor: fecha de lanzamiento · Redactada el 30 de diciembre de 2026 (borrador — se cerrará tras revisión legal)</p>
<p>ALOLINK (“nosotros”) gestiona AloPet (la “app”), una app para llevar el registro de tus mascotas, y cumple la normativa de privacidad aplicable, incluida la Ley de Protección de Datos Personales de Corea.</p>

<div class="card"><b>En resumen</b><ul>
<li>Sin registro, sin inicio de sesión y sin anuncios. No te pedimos nombre, teléfono ni correo.</li>
<li>Los registros y las fotos de tus mascotas se quedan en tu teléfono.</li>
<li>Solo cuando consultas el tiempo o las clínicas cercanas, la app envía tu <b>ubicación aproximada</b> a nuestro servidor, que no la guarda.</li>
<li>Las rutas de paseo usan tu ubicación exacta solo mientras se graba un paseo y se quedan en tu teléfono.</li>
<li>Lo que compartes con tu familia pasa por nuestro servidor solo cifrado. Ni siquiera nosotros podemos abrirlo.</li>
</ul></div>

<h2>1. Qué tratamos y para qué</h2>
<table>
<tr><th>Información</th><th>Finalidad</th><th>Dónde</th></tr>
<tr><td>Datos de la mascota (nombre, especie, cumpleaños, peso, etc.); registros de comida, agua, necesidades, paseos, medicinas, veterinario y gastos; fotos, diario, documentos</td><td>Llevar el registro y verlo de un vistazo</td><td>En tu teléfono</td></tr>
<tr><td>El nombre que elijas (vale un apodo)</td><td>Mostrar a la familia quién añadió cada registro</td><td>En tu teléfono y, si usas una sala familiar, dentro de cajas cifradas</td></tr>
<tr><td>Ubicación aproximada (si la permites)</td><td>El tiempo y la lista de clínicas cercanas</td><td>Se envía a nuestro servidor para obtener el resultado; no se guarda</td></tr>
<tr><td>Ubicación exacta (solo mientras grabas un paseo)</td><td>Rutas, mapa de ánimo y avisos de lugares favoritos</td><td>En tu teléfono</td></tr>
<tr><td>Texto de fotos de recibos y cartillas de vacunación</td><td>Rellenar fechas, clínicas e importes</td><td>Se lee en tu teléfono y solo queda en tus registros</td></tr>
<tr><td>Ajustes de la app (tema, unidades, avisos, bloqueo)</td><td>Usar la app</td><td>En tu teléfono</td></tr>
</table>

<h2>2. Permisos</h2>
<ul>
<li>Ubicación (opcional): la aproximada para el tiempo y buscar clínicas; la exacta solo mientras grabas un paseo. Durante el paseo, una notificación indica siempre que se está grabando.</li>
<li>Cámara y fotos (opcional): solo las fotos que haces o eliges.</li>
<li>Notificaciones (opcional): los recordatorios de medicinas y vacunas se programan en tu teléfono.</li>
<li>Huella y cara (opcional): tu teléfono las comprueba para desbloquear la app. La app nunca recibe esos datos.</li>
<li>Internet: para el tiempo, la lista de clínicas, los mapas y las salas familiares.</li>
</ul>

<h2>3. Mapas</h2>
<p>La app usa Naver Map en Corea y Google Maps en el resto del mundo. Para dibujar el mapa, pide a Naver o a Google las teselas de la zona que estás viendo, y cada empresa trata esas peticiones según sus propias políticas. Tus rutas de paseo y tus registros de ánimo no se envían nunca a las empresas de mapas ni a nuestro servidor.</p>

<h2>4. Compartir con la familia</h2>
<p>Al crear una sala familiar, tu teléfono genera una clave que solo está dentro del enlace de invitación. Los registros se cifran en tu teléfono antes de dejarse en nuestro servidor, y solo los teléfonos de la familia con la misma clave pueden abrirlos. Nosotros no podemos ver el contenido. Las cajas guardadas se borran a los 120 días, y una sala que nadie usa durante 400 días se borra por completo. Si tienes la app ALOLINK, puedes pasar el enlace solo a las personas del grupo que elijas.</p>

<p>Cuando indicas qué animales atiende una clínica, solo se envían a nuestro servidor el nombre y la dirección de la clínica, los tipos de animal que eliges y un código aleatorio de 8 caracteres creado en tu teléfono (para no contar dos veces a la misma persona). No se envían nombres, ubicaciones ni datos de tu mascota. Los avisos de refugios usan tu ubicación aproximada solo para saber tu distrito y consultar datos públicos, y la ubicación no se guarda.</p>

<h2>5. Copias de seguridad</h2>
<p>Si la copia de seguridad de Google está activada en los ajustes del teléfono, Android guarda automáticamente los registros, las fotos y los ajustes de la app en tu propia cuenta de Google (hasta 25 MB por app). Google gestiona esa copia con tu cuenta y nosotros no podemos verla. Puedes desactivarla en los ajustes del teléfono. Las copias que haces tú se guardan donde elijas y nunca las recibimos.</p>

<h2>6. Pagos</h2>
<p>Los pagos de la suscripción los gestiona Google Play. No recibimos datos de tarjetas ni de otros medios de pago.</p>

<h2>7. Encargados y transferencia internacional</h2>
<table>
<tr><th>Destinatario</th><th>País</th><th>Función</th><th>Información</th><th>Conservación</th></tr>
<tr><td>Cloudflare, Inc.</td><td>Estados Unidos y otros países (el servidor más cercano)</td><td>Gestionar nuestro servidor</td><td>Ubicación aproximada (al consultar clínicas y el tiempo); cajas cifradas de registros familiares</td><td>La ubicación no se guarda; las cajas, 120 días</td></tr>
</table>
<p>Para el tiempo, nuestro servidor consulta a la Administración Meteorológica de Corea (en Corea) o al Instituto Meteorológico de Noruega, MET Norway (en otros países), con tu ubicación aproximada (a 1 km aprox.). No se envía nada que te identifique. La lista de clínicas son datos públicos del Ministerio del Interior y Seguridad de Corea que nuestro servidor descarga por adelantado, así que al buscar clínicas tu ubicación no va a ningún otro sitio.</p>
<p>Estos datos se envían por internet cuando usas el tiempo, la búsqueda de clínicas o una sala familiar. Si no lo quieres, basta con no usar esas funciones. Aparte de esto, no cedemos tu información a nadie. Las llamadas, las indicaciones y los envíos abren las apps de teléfono, mapas y mensajes de tu móvil cuando los pulsas.</p>

<h2>8. Conservación y borrado</h2>
<ul>
<li>Los registros de tu teléfono se quedan hasta que los borras o desinstalas la app.</li>
<li>Las cajas de la sala familiar se borran solas a los 120 días, y las salas sin uso a los 400 días. Al salir de una sala se borra la clave de ese teléfono.</li>
</ul>

<h2>9. Tus derechos</h2>
<p>Como tus registros están en tu teléfono, puedes verlos, corregirlos y borrarlos en la app cuando quieras. Puedes escribirnos al correo de abajo.</p>

<h2>10. Menores</h2>
<p>La app no pregunta la edad ni recoge por separado información de menores de 14 años.</p>

<h2>11. Seguridad</h2>
<p>Los registros familiares solo se envían después de cifrarse en tu teléfono, y la app ofrece bloqueo (huella o cara).</p>

<h2>12. Responsable de privacidad</h2>
<p>{OFFICER_ES} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>13. Cambios</h2>
<p>Si esta política cambia, te lo indicaremos en la app y en esta página 7 días antes de que entre en vigor.</p>
"""

P_JA = """
<h1>プライバシーポリシー</h1>
<p class="meta">AloPet（アロペット）· ALOLINK · 施行日：リリース日 · 2026年12月30日作成（草案 — リリース前に法的確認のうえ確定）</p>
<p>ALOLINK（以下「当社」）は、ペットの記録アプリ AloPet（以下「本アプリ」）を運営し、韓国の個人情報保護法をはじめとする関係法令を守ります。</p>

<div class="card"><b>ひと目でわかるまとめ</b><ul>
<li>会員登録・ログイン・広告はありません。名前・電話番号・メールアドレスはお聞きしません。</li>
<li>ペットの記録と写真は、利用者のスマートフォンの中にあります。</li>
<li>天気や近くの動物病院を見るときだけ、<b>おおよその位置</b>を当社サーバーに送ります。サーバーはその位置を保存しません。</li>
<li>散歩ルートは、散歩を記録している間だけ正確な位置で測り、スマートフォンの中にだけ残します。</li>
<li>家族と共有する記録は、鍵をかけた状態でのみサーバーを通ります。当社も中身を見ることはできません。</li>
</ul></div>

<h2>1. 取り扱う情報と目的</h2>
<table>
<tr><th>情報</th><th>目的</th><th>保存場所</th></tr>
<tr><td>ペットの情報（名前・種類・誕生日・体重など）、ごはん・水・トイレ・散歩・薬・病院・支出の記録、写真、日記、書類</td><td>記録して、ひと目で確認する</td><td>利用者のスマートフォンの中</td></tr>
<tr><td>利用者が決めた名前（ニックネーム可）</td><td>誰が残した記録かを家族に表示する</td><td>スマートフォンの中。家族ルームを使う場合は鍵付きの箱の中</td></tr>
<tr><td>おおよその位置（許可した場合）</td><td>天気、近くの動物病院の一覧</td><td>当社サーバーに送って結果だけを受け取り、保存しない</td></tr>
<tr><td>正確な位置（散歩を記録するときだけ）</td><td>散歩ルート・気分マップ、よく行く場所のお知らせ</td><td>利用者のスマートフォンの中</td></tr>
<tr><td>レシート・ワクチン手帳の写真の文字</td><td>日付・病院・金額の自動入力</td><td>スマートフォンの中で読み取り、記録にだけ残す</td></tr>
<tr><td>アプリの設定（テーマ・単位・通知・ロック）</td><td>アプリの利用</td><td>利用者のスマートフォンの中</td></tr>
</table>

<h2>2. 利用する権限</h2>
<ul>
<li>位置情報（任意）：おおよその位置は天気と病院探しに、正確な位置は散歩の記録中だけに使います。散歩中は、記録していることを通知に常に表示します。</li>
<li>カメラ・写真（任意）：利用者が撮った写真、選んだ写真だけを使います。</li>
<li>通知（任意）：薬やワクチンなどのお知らせを、スマートフォンの中で予約します。</li>
<li>指紋・顔（任意）：アプリのロックを解除するときにスマートフォンが確認します。本アプリはその情報を受け取りません。</li>
<li>インターネット：天気、病院の一覧、地図、家族ルームに使います。</li>
</ul>

<h2>3. 地図</h2>
<p>地図は、韓国では NAVER 地図、それ以外の国では Google マップを使います。地図を表示するため、見ている地域の地図データを NAVER または Google に要求し、その要求は各社のポリシーに従って処理されます。散歩ルートや気分の記録そのものは、地図会社にも当社サーバーにも送りません。</p>

<h2>4. 家族と一緒に使う</h2>
<p>家族ルームを作ると、スマートフォンが鍵を作ります。鍵は招待リンクの中にだけ入っています。記録はスマートフォンで鍵をかけてから当社サーバーに預けられ、同じ鍵を持つ家族のスマートフォンだけが開けます。当社は中身を見られません。預けた箱は120日たつと削除され、400日間だれも使っていないルームは丸ごと削除されます。ALOLINK アプリがあれば、招待リンクを利用者が選んだグループのメンバーにだけ届けられます。</p>

<p>病院がどの動物を診ているかを知らせるときは、その病院の名前・住所、選んだ動物の種類、スマートフォンで作った8文字のランダムな番号（同じ人が二重に数えられないため）だけをサーバーに送ります。名前・位置・ペットの情報は送りません。保護施設の公告は、おおよその位置で市区郡を調べて公開データを取得するだけで、位置は保存しません。</p>

<h2>5. バックアップ</h2>
<p>スマートフォンの Google バックアップがオンになっていると、Android が本アプリの記録・写真・設定を利用者の Google アカウントに自動でバックアップします（アプリごとに25MBまで）。このバックアップは Google が利用者のアカウントで処理し、当社は見ることができません。スマートフォンの設定でオフにできます。ご自身で作るバックアップファイルは利用者が選んだ場所に保存され、当社は受け取りません。</p>

<h2>6. 支払い</h2>
<p>サブスクリプションの支払いは Google Play が処理します。当社はカードなどの支払い情報を受け取りません。</p>

<h2>7. 委託と国外移転</h2>
<table>
<tr><th>受け取る先</th><th>国</th><th>役割</th><th>情報</th><th>保存期間</th></tr>
<tr><td>Cloudflare, Inc.</td><td>米国など（最寄りのサーバー）</td><td>当社サーバーの運営</td><td>おおよその位置（病院・天気の検索時）、鍵付きの家族記録の箱</td><td>位置は保存しない。箱は120日</td></tr>
</table>
<p>天気は、当社サーバーがおおよその位置（約1km単位）で、韓国では韓国気象庁、それ以外の国ではノルウェー気象研究所（MET Norway）に問い合わせて取得します。利用者を特定できる情報は一緒に送りません。動物病院の一覧は、韓国行政安全部の公開データを当社サーバーが前もって取得したものなので、病院を探すときに位置がほかへ送られることはありません。</p>
<p>アプリで天気・病院探し・家族ルームを使うときに、インターネットで送信されます。望まない場合は、その機能を使わなければ送信されません。これ以外に、当社が利用者の情報を第三者に提供することはありません。電話・道案内・送信は、利用者が押したときにスマートフォンの電話・地図・メッセージアプリが開きます。</p>

<h2>8. 保存期間と削除</h2>
<ul>
<li>スマートフォンの中の記録は、利用者が削除するかアプリを削除するまで残ります。</li>
<li>家族ルームの箱は120日後、使われていないルームは400日後に自動で削除されます。家族ルームから抜けると、そのスマートフォンの鍵が削除されます。</li>
</ul>

<h2>9. 利用者の権利</h2>
<p>記録は利用者のスマートフォンの中にあるため、アプリでいつでも確認・修正・削除できます。お問い合わせは下のメールで受け付けます。</p>

<h2>10. 14歳未満の利用者</h2>
<p>本アプリは年齢を尋ねず、14歳未満の子どもの情報を別に集めることはありません。</p>

<h2>11. 安全対策</h2>
<p>家族の記録はスマートフォンで鍵をかけた状態でのみ送り、アプリのロック（指紋・顔）を用意しています。</p>

<h2>12. 個人情報保護責任者</h2>
<p>{OFFICER_JA} · <a href="mailto:alolink.dev@gmail.com">alolink.dev@gmail.com</a></p>

<h2>13. 変更について</h2>
<p>このポリシーを変更する場合は、施行の7日前にアプリとこのページでお知らせします。</p>
"""

S = [('ko', P_KO), ('en', P_EN), ('es', P_ES), ('ja', P_JA)]
