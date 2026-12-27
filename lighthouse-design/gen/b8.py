from dc import *
sw=[('#F4F5F7','Папір','Фон світлих екранів. Холодний, майже нейтральний — не кремовий.','#131B2E','15.7 : 1 з чорнилом'),
('#131B2E','Чорнило','Текст і головні кнопки на світлому.','#FFFFFF','15.7 : 1 на папері'),
('#4A5468','Друге чорнило','Підписи, час, другорядний текст.','#FFFFFF','7.0 : 1 на папері'),
('#1B2A4A','Ніч','Фокус: «Зараз», камера, серіал, шапка «Сьогодні».','#FFFFFF','14.2 : 1 з білим'),
('#FFC93C','Світло','Тільки зароблене: зроблена справа, зарахований день, нагорода.','#131B2E','11.2 : 1 з чорнилом'),
('#FFF1C7','Тепле світло','Тло сюжетних підказок і «залатаних» днів.','#7A5300','6.1 : 1 з бурштиновим текстом'),
('#E6E1F7','Лаванда','Легкий день і підтримка. Спокій, не тривога.','#4F3F9A','6.6 : 1 з лавандовим текстом'),
('#2F4FB5','Посилання','Текстові посилання і рамка фокусу.','#FFFFFF','6.6 : 1 на папері')]
swh=''.join(f'''<div class="sw2"><div class="chipc" style="background: {c}; color: {t}"><span class="num" style="font-size: 22px">Аа</span></div><div class="stack" style="gap: 4px"><span style="font: 600 17px/22px Onest">{n}</span><span class="xs">{c} · {r}</span><span class="s">{d}</span></div></div>''' for c,n,d,t,r in sw)
rules=[('Світло треба заробити','Жовтий — лише там, де людина щось зробила. Тоді його поява щоразу означає «ти молодець», а не просто прикрасу.'),
('Фізичні кнопки','Кнопки мають край і «натискаються» на 5 px. Для людей з СДУГ відчутна відповідь на дотик важлива так само, як сама справа.'),
('Утримати, а не тапнути','Відмітка — утриманням 0,8 с: випадково не спрацює, а наповнення кнопки дає відчуття дії. З увімкненим «Зменшити рух» або з клавіатури — одразу.'),
('Одна головна дія','На екрані одна заповнена кнопка. Решта — світлі або текстові.'),
('Темне — для фокусу','Темний фон вмикається там, де треба зосередитись на одному: «Зараз», камера, серія. Світлий — для огляду.'),
('Без червоного','Жодного червоного і хрестиків: червоне посилює відчуття провалу (Elliot & Maier, 2007). Пропущений день — просто число без кольору.'),
('Не лише колір','Стан завжди має ще й форму: заповнене коло, пунктир, квадрат, рамка (WCAG 1.4.1).'),
('Говорить «хтось»','Додаток говорить від першої особи: «я нагадаю», «я подивлюсь і видалю». Людина відчуває, що поруч хтось є.'),
('Цілі від 44 pt','Усе, що натискається, — не менше 44×44 pt (Apple HIG), головні кнопки — 58–76 pt.'),
('Контраст від 4,5 : 1','Увесь текст проходить WCAG AA; основний — 7 : 1 і вище.'),
('Списки, а не картки','Справи — рядки з лінією між ними. Картка лише там, де вона одна і головна на екрані.'),
('Рух має сенс','Анімації короткі (150–350 мс) і тільки на відповідь: вогник засвітився, картка виїхала. Є повне вимкнення.')]
rh=''.join(f'<div class="rule"><span style="font: 600 18px/24px Onest">{t}</span><span class="s">{d}</span></div>' for t,d in rules)
words=[('Довіра / Фото','Просто кнопкою / Показати фото'),('Якір, якорі дня','Момент дня, «Мій розпорядок»'),('Межа дня 04:00','«Мій день закінчується о 4 ранку»'),('Тиха пора','Ніч без сповіщень'),('Мета 2/3','«Ще 1 вогник — і день зараховано»'),('Стрік','Дні поспіль'),('Ремонт стріку','Залатати день'),('Активних справ: 12 з 30','— (ліміт видно лише при спробі перевищити)'),('Використано 4 з 30 днів паузи','— (правило в ТЗ, не на екрані)'),('Кадрів 4 з 6','Сцени: 4 заповнені слоти з 6'),('Розбив ШІ · Premium','Маленькі кроки'),('Завантажити дані (JSON)','Завантажити мої дані'),('Режим контролю: Суворий','Наполегливість: Суворо'),('Тон','Голос')]
wh=''.join(f'<div class="wrow"><span class="old">{a}</span><span class="ic sm i-arrow-right" style="color: #4A5468"></span><span class="new">{b}</span></div>' for a,b in words)
write('Foundations.dc.html','Основи дизайну',f'''
<div style="width: 1440px; background: #F4F5F7; color: #131B2E; font: 400 16px/24px Onest, system-ui, sans-serif; padding-bottom: 80px">
  <header class="hero">
    <div class="stack" style="gap: 18px; max-width: 760px; position: relative">
      <p class="over" style="color: #9AA8C2">Дизайн-основи · напрям «Світло вмикається»</p>
      <h1 class="d1" style="font-size: 64px; line-height: 70px; color: #FFFFFF">Кожна зроблена справа запалює вогник</h1>
      <p class="lead" style="font-size: 20px; line-height: 30px">Спокійна ніч навколо і тепле світло, яке людина заробляє сама. Фізичні кнопки, які натискаються. Голос, що відповідає одразу.</p>
    </div>
    {lighthouse(style="position: absolute; right: 180px; bottom: 0; transform: scale(2.2); transform-origin: 50% 100%")}
  </header>

  <section class="sec">
    <h2 class="d2">1. Кольори і як їх сприймають</h2>
    <p class="s" style="max-width: 820px; margin-top: 8px">Глибокий синій заспокоює і читається як «вечір, безпека» — знижує збудження (Valdez & Mehrabian, 1994). Тепле жовте — найпомітніший колір для ока і асоціюється зі світлом і нагородою. Поєднання синього й жовтого розрізняють люди з усіма поширеними типами дальтонізму.</p>
    <div class="grid4" style="margin-top: 24px">{swh}</div>
  </section>

  <section class="sec">
    <h2 class="d2">2. Стани дня в календарі</h2>
    <div class="row" style="gap: 40px; margin-top: 20px">
      <span class="row" style="gap: 10px"><i class="cell ok">12</i>зараховано</span>
      <span class="row" style="gap: 10px"><i class="cell light">17</i>легкий день</span>
      <span class="row" style="gap: 10px"><i class="cell fix">20</i>залатано</span>
      <span class="row" style="gap: 10px"><i class="cell pause">11</i>пауза</span>
      <span class="row" style="gap: 10px"><i class="cell">13</i>не зараховано — без кольору</span>
      <span class="row" style="gap: 10px"><i class="cell today">26</i>сьогодні</span>
    </div>
  </section>

  <section class="sec">
    <h2 class="d2">3. Шрифти</h2>
    <div class="row" style="gap: 60px; margin-top: 20px; align-items: flex-start">
      <div class="stack" style="gap: 8px; flex: 1"><span class="xs">Заголовки і числа · Unbounded 600 (зроблений за участі української спільноти, повна кирилиця)</span><span class="d1" style="font-size: 48px; line-height: 54px">Ще 1 вогник</span><span class="num" style="font-size: 48px">12 · 2:00 · 2 → 6</span></div>
      <div class="stack" style="gap: 8px; flex: 1"><span class="xs">Текст · Onest 400–700 (кирилиця, відкриті форми, добре читається дрібно)</span><span style="font: 500 20px/28px Onest">Помити посуд</span><span class="s">Швидкий теж рахується. Навіть 5 хвилин. Почни з дії: «помити», «розвісити», «винести».</span><span class="xs">Розміри: 40/34/26/19 заголовки · 17 основний · 15 підписи · 13 найдрібніший</span></div>
    </div>
  </section>

  <section class="sec">
    <h2 class="d2">4. Компоненти</h2>
    <div class="row" style="gap: 24px; margin-top: 24px; align-items: flex-start; flex-wrap: wrap">
      <div class="stack" style="gap: 12px; width: 340px"><span class="xs">Головна кнопка (одна на екран)</span><button class="key">Зберегти</button><button class="key beam">Залатати сьогодні</button><button class="key light">Показати фото</button><span class="xs">Натисни — кнопка опуститься на свій край</span></div>
      <div class="stack" style="gap: 12px; width: 340px"><span class="xs">Справа в списку: квадратна клавіша, що світиться</span>
        <div class="li" style="background: #FFFFFF; border-radius: 18px; padding: 10px 14px; border: 0"><button class="chk" aria-label="Зроблено: Поїсти"><span class="ic i-check"></span></button><span class="stack grow"><span class="t">Поїсти</span><span class="xs">20 хв</span></span></div>
        <div class="li" style="background: #FFFFFF; border-radius: 18px; padding: 10px 14px; border: 0"><button class="chk on" aria-label="Скасувати: Душ"><span class="ic i-check"></span></button><span class="stack grow"><span class="t" style="color: #4A5468">Душ</span><span class="xs">Зроблено о 08:12</span></span></div>
      </div>
      <div class="stack" style="gap: 12px; width: 340px; background: #1B2A4A; border-radius: 24px; padding: 18px; color: #FFFFFF"><span class="xs" style="color: #9AA8C2">«Зараз»: одна справа і утримання</span><button class="key beam" style="min-height: 72px">Утримуй, коли зроблено</button><div class="row" style="gap: 10px"><i class="lampd on"></i><i class="lampd on"></i><i class="lampd cur"></i><i class="lampd later"></i></div><span class="xs" style="color: #C9D2E3">зроблено · зроблено · зараз · відкладено</span></div>
    </div>
  </section>

  <section class="sec">
    <h2 class="d2">5. Правила</h2>
    <div class="grid3" style="margin-top: 22px">{rh}</div>
  </section>

  <section class="sec">
    <h2 class="d2">6. Слова: технічне в ТЗ → людське на екрані</h2>
    <p class="s" style="max-width: 820px; margin-top: 8px">Внутрішні назви, ліміти і лічильники лишаються в ТЗ. Людина бачить лише те, що їй допомагає прямо зараз.</p>
    <div class="grid2" style="margin-top: 18px">{wh}</div>
  </section>

  <section class="sec">
    <h2 class="d2">7. Що в макеті — приклад</h2>
    <p class="s" style="max-width: 900px; margin-top: 8px">Ціни (999 ₴ на рік, 149 ₴ на місяць), лінія підтримки для України (Лайфлайн Україна, 7333), ім’я Оля, тексти серій — приклади для макета. Назви додатку в макеті немає навмисно: її ще обирають (ТЗ, розділ 20.4).</p>
  </section>

  <section class="sec">
    <h2 class="d2">Джерела і референси</h2>
    <ul class="s" style="columns: 2; column-gap: 48px; margin-top: 12px; padding-left: 20px">
      <li>WCAG 2.2: 1.4.1 колір, 1.4.3 і 1.4.6 контраст, 2.5.8 розмір цілі, 2.3.3 анімація</li>
      <li>Apple Human Interface Guidelines: цілі 44 pt, тактильний відгук</li>
      <li>Elliot & Maier (2007): червоне в ситуації досягнення погіршує результат</li>
      <li>Valdez & Mehrabian (1994): насиченість і яскравість кольору та емоційний відгук</li>
      <li>Tiimo — сенсорний дизайн для нейровідмінних людей: менше подразників, без різких переходів</li>
      <li>Finch — розбори дизайну: персонаж і миттєвий відгук утримують щоденну звичку</li>
      <li>Supercharge.design, «60 ознак AI-slop в UI»: кремовий фон, Inter усюди, кільця прогресу, картки в картках</li>
      <li>Sweller — когнітивне навантаження; Hick — менше варіантів, швидше рішення</li>
      <li>Fitts — великі цілі біля великого пальця</li>
      <li>Kivetz (2006) — ефект близькості мети: «ще 1 вогник» мотивує сильніше за «1 з 3»</li>
      <li>Шрифти Unbounded і Onest, іконки Phosphor (MIT)</li>
    </ul>
  </section>
</div>''',css=LH_CSS+'''
.hero{position:relative;overflow:hidden;background:linear-gradient(180deg,#0F1A33,#1B2A4A);padding:80px 80px 90px;min-height:520px}
.hero .lead{color:#C9D2E3}
.sec{padding:56px 80px 0}
.grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 48px}
.sw2{display:flex;flex-direction:column;gap:12px}
.chipc{height:110px;border-radius:22px;display:flex;align-items:flex-end;padding:14px 16px;border:1.5px solid #DCE0E7}
.cell{width:44px;height:44px;border-radius:22px;display:inline-flex;align-items:center;justify-content:center;font:600 15px/20px Onest;font-style:normal;color:#4A5468;box-sizing:border-box}
.cell.ok{background:#FFC93C;color:#131B2E}
.cell.light{background:#E6E1F7;color:#4F3F9A;border:2px solid #4F3F9A}
.cell.fix{background:#FFF1C7;color:#131B2E;border:2px dashed #C99400}
.cell.pause{background:#E6E9EE;border-radius:12px}
.cell.today{border:2.5px solid #131B2E;color:#131B2E}
.rule{background:#FFFFFF;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:6px}
.wrow{display:flex;align-items:center;gap:14px;min-height:52px;border-bottom:1.5px solid #DCE0E7}
.old{flex:1;color:#4A5468;text-decoration:line-through;text-decoration-color:#9AA8C2}
.new{flex:1.3;font-weight:600}
.lampd{width:18px;height:18px;border-radius:9px;background:#2E4372;box-sizing:border-box}
.lampd.on{background:#FFC93C;box-shadow:0 0 10px 3px rgba(255,201,60,.55)}
.lampd.cur{background:transparent;border:3px solid #FFC93C}
.lampd.later{background:transparent;border:2px dashed #9AA8C2}
''',w=1440,h=3900)
