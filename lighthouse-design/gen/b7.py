from dc import *
SET_CSS='''
.grp{padding:22px 20px 0}
.grp h2{margin:0 0 4px}
.setrow{display:flex;align-items:center;gap:14px;min-height:58px;padding:6px 0;border-bottom:1.5px solid var(--line);text-decoration:none;color:inherit;width:100%;background:transparent;border-left:0;border-right:0;border-top:0;font:inherit;text-align:left;cursor:pointer}
.setrow:last-child{border-bottom:0}
.setrow .v{font:500 16px/22px var(--text);color:var(--ink-2)}
.setrow .ic.lead-ic{color:var(--ink-2)}
'''
STARS='''.stars{position:absolute;inset:0;background-image:radial-gradient(1.5px 1.5px at 40px 30px,#fff 98%,transparent),radial-gradient(1px 1px at 120px 70px,#C9D2E3 98%,transparent),radial-gradient(1.5px 1.5px at 210px 24px,#fff 98%,transparent),radial-gradient(1px 1px at 300px 90px,#C9D2E3 98%,transparent),radial-gradient(1px 1px at 350px 40px,#fff 98%,transparent),radial-gradient(1px 1px at 80px 120px,#9AA8C2 98%,transparent),radial-gradient(1.5px 1.5px at 260px 140px,#fff 98%,transparent);opacity:.8}'''
write('E19-Paywall.dc.html','E-19 Пейвол',f'''
<div class="scr dark">
  <div class="body">
    <header style="position: relative; height: 230px; flex: none; overflow: hidden; background: linear-gradient(180deg,#0F1A33,#1B2A4A)">
      <span class="stars"></span>
      <div class="row" style="position: relative; justify-content: space-between; padding: 8px 8px 0 12px">
        <a href="Main.dc.html" class="icon-btn" aria-label="Закрити"><span class="ic i-x"></span></a>
        <button class="ghost mute" style="font-size: 14px">Відновити покупки</button>
      </div>
      {lighthouse(style="position: absolute; left: 50%; margin-left: -56px; bottom: -8px")}
    </header>
    <div class="stack pad" style="gap: 8px; padding-top: 16px">
      <h1 class="d1">Твій серіал щонеділі</h1>
      <p class="lead">Історія, що росте з твоїх справ.</p>
    </div>
    <ul class="stack pad" style="list-style: none; margin: 0; gap: 12px; padding-top: 18px">
      <sc-for list="{{{{perks}}}}" as="p" hint-placeholder-count="5">
        <li class="row" style="gap: 14px"><span class="ic {{{{p.icon}}}}" style="color: #FFC93C"></span><span class="stack"><span style="font: 600 16px/22px Onest">{{{{p.t}}}}</span><span class="xs">{{{{p.d}}}}</span></span></li>
      </sc-for>
    </ul>
    <div class="stack pad" role="radiogroup" aria-label="План" style="gap: 10px; padding-top: 22px; padding-bottom: 12px">
      <sc-for list="{{{{plans}}}}" as="p" hint-placeholder-count="2">
        <button class="plan" role="radio" aria-checked="{{{{p.on}}}}" onClick="{{{{p.pick}}}}">
          <span class="radio"><span></span></span>
          <span class="stack grow"><span style="font: 600 17px/22px Onest">{{{{p.title}}}}</span><span class="xs">{{{{p.sub}}}}</span></span>
          <sc-if value="{{{{p.best}}}}" hint-placeholder-val="{{{{false}}}}"><span class="pill" style="background: #FFC93C; border-color: #FFC93C; color: #131B2E; min-height: 26px; font-size: 12px">вигідніше</span></sc-if>
        </button>
      </sc-for>
    </div>
  </div>
  <div class="stack pad" style="gap: 10px; padding-top: 10px; padding-bottom: 20px">
    <button class="key beam">Спробувати 7 днів безкоштовно</button>
    <p class="xs" style="text-align: center">Потім {{{{after}}}}. Нагадаю за 2 дні до оплати. Скасувати — в один дотик у налаштуваннях App Store.</p>
    <div class="row" style="justify-content: center; gap: 4px"><a href="#" class="ghost mute" style="font-size: 14px; min-height: 44px">Умови</a><a href="E23-Privacy.dc.html" class="ghost mute" style="font-size: 14px; min-height: 44px">Конфіденційність</a></div>
  </div>
</div>''',css=LH_CSS+STARS+'''
.plan{display:flex;align-items:center;gap:12px;min-height:64px;padding:12px 16px;border-radius:18px;border:2px solid #2E4372;background:#243760;color:#fff;cursor:pointer;text-align:left;font:inherit}
.plan[aria-checked="true"]{border-color:#FFC93C;box-shadow:inset 0 0 0 1px #FFC93C}
.plan:focus-visible{outline:3px solid #FFC93C;outline-offset:3px}
.radio{width:24px;height:24px;border-radius:12px;border:2.5px solid #9AA8C2;display:flex;align-items:center;justify-content:center;flex:none}
.radio span{width:12px;height:12px;border-radius:6px;background:#FFC93C;transform:scale(0);transition:transform .15s}
.plan[aria-checked="true"] .radio{border-color:#FFC93C}
.plan[aria-checked="true"] .radio span{transform:scale(1)}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { plan: 'year' }; }
  renderVals() {
    const perks = [
      { icon: 'i-film-strip', t: 'Нова серія щотижня', d: 'і фінал сезону з твоїм підсумком' },
      { icon: 'i-camera', t: 'Перевірка фото без обмежень', d: 'безкоштовно — одна на день' },
      { icon: 'i-list-checks', t: 'Маленькі кроки', d: 'для справ, з якими важко почати' },
      { icon: 'i-mask-happy', t: 'Ще два голоси', d: '«з гумором» і «суворий тренер»' },
      { icon: 'i-calendar-dots', t: 'Уся історія', d: 'а не лише останній місяць' }
    ];
    const P = [['year', 'Рік — 999 ₴', '≈ 83 ₴ на місяць', true, '999 ₴ на рік'], ['month', 'Місяць — 149 ₴', 'Оплата щомісяця', false, '149 ₴ на місяць']];
    const cur = this.state.plan;
    const plans = P.map(([id, title, sub, best, after]) => ({ title, sub, best, on: cur === id, pick: () => this.setState({ plan: id }) }));
    return { perks, plans, after: P.find((p) => p[0] === cur)[4] };
  }
}''')

write('E20-Settings.dc.html','E-20 Профіль і налаштування','''
<div class="scr">
  <div class="body">
    <div class="pad" style="padding-top: 20px"><h1 class="d1">Профіль</h1></div>
    <div class="pad" style="padding-top: 16px">
      <a href="E21-Subscription.dc.html" class="row" style="gap: 14px; background: #1B2A4A; color: #FFFFFF; border-radius: 22px; padding: 16px; text-decoration: none">
        <span style="width: 44px; height: 44px; border-radius: 14px; background: #FFC93C; color: #131B2E; display: flex; align-items: center; justify-content: center; flex: none"><span class="ic i-crown"></span></span>
        <span class="stack grow"><span style="font: 600 16px/22px Onest">Premium · пробні дні</span><span class="xs" style="color: #C9D2E3">Ще 5 днів. Нагадаю до оплати</span></span>
        <span class="ic sm i-caret-right"></span>
      </a>
    </div>
    <sc-for list="{{groups}}" as="g" hint-placeholder-count="3">
      <section class="grp">
        <h2 class="over">{{g.title}}</h2>
        <div class="stack">
          <sc-for list="{{g.rows}}" as="r" hint-placeholder-count="3">
            <sc-if value="{{r.isSw}}" hint-placeholder-val="{{false}}">
              <div class="setrow"><span class="ic lead-ic {{r.icon}}"></span><span class="grow t" style="font-size: 16px">{{r.label}}</span><button class="sw" role="switch" aria-checked="{{r.on}}" aria-label="{{r.label}}" onClick="{{r.toggle}}"></button></div>
            </sc-if>
            <sc-if value="{{r.isLink}}" hint-placeholder-val="{{true}}">
              <a class="setrow" href="{{r.href}}"><span class="ic lead-ic {{r.icon}}"></span><span class="grow t" style="font-size: 16px">{{r.label}}</span><span class="v">{{r.value}}</span><span class="ic sm i-caret-right" style="color: #4A5468"></span></a>
            </sc-if>
          </sc-for>
        </div>
      </section>
    </sc-for>
    <div class="pad" style="padding-top: 18px; padding-bottom: 24px">
      <a href="E24-Crisis.dc.html" class="row" style="gap: 14px; background: #EFEBFA; border-radius: 20px; padding: 14px 16px; text-decoration: none; color: #3B3270">
        <span class="ic i-hand-heart"></span><span class="grow" style="font: 600 16px/22px Onest">Мені зараз важко</span><span class="ic sm i-caret-right"></span>
      </a>
    </div>
  </div>
  <dc-import name="TabBar" active="profile" hint-size="390px,84px"></dc-import>
</div>''',css=SET_CSS,js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { sound: true, vib: true, anim: true }; }
  renderVals() {
    const s = this.state;
    const L = (label, value, icon, href) => ({ isLink: true, isSw: false, label, value, icon, href: href || 'E20-Settings.dc.html' });
    const S = (k, label, icon) => ({ isLink: false, isSw: true, label, icon, on: !!s[k], toggle: () => this.setState({ [k]: !s[k] }) });
    return { groups: [
      { title: 'Як я нагадую', rows: [L('Наполегливість', 'Помірно', 'i-bell', 'E02-Mode.dc.html'), L('Мій розпорядок', '', 'i-sun-horizon', 'E10-Anchors.dc.html'), L('Ніч без сповіщень', '23:00–08:00', 'i-moon-stars', 'E10-Anchors.dc.html')] },
      { title: 'Відчуття', rows: [L('Голос', 'Дружній', 'i-chat-circle-text'), S('sound', 'Звук', 'i-speaker-high'), S('vib', 'Вібрація', 'i-vibrate'), S('anim', 'Анімації', 'i-sparkle'), L('Тема', 'Як у системі', 'i-moon')] },
      { title: 'Акаунт і дані', rows: [L('Акаунт', '', 'i-user', 'E22-Account.dc.html'), L('Конфіденційність', '', 'i-shield-check', 'E23-Privacy.dc.html'), L('Мова', 'Українська', 'i-globe'), L('Про додаток', '', 'i-info', 'E25-About.dc.html')] }
    ] };
  }
}''')

write('E21-Subscription.dc.html','E-21 Підписка','''
<div class="scr">
  <div class="top"><a href="E20-Settings.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a><span class="title">Підписка</span><span style="width: 48px"></span></div>
  <div class="body">
    <div class="pad" style="padding-top: 4px">
      <div class="stack" style="background: #1B2A4A; color: #FFFFFF; border-radius: 24px; padding: 20px; gap: 6px">
        <span class="pill" style="align-self: flex-start; background: #FFC93C; border-color: #FFC93C; color: #131B2E">Пробні дні</span>
        <span class="d2" style="margin-top: 8px">Premium · рік</span>
        <span class="s" style="color: #C9D2E3">Безкоштовно до 31 грудня</span>
      </div>
    </div>
    <div class="list pad" style="padding-top: 10px">
      <div class="li"><span class="grow">Потім</span><b>999 ₴ на рік</b></div>
      <div class="li"><span class="grow">Нагадаю про оплату</span><b>29 грудня</b></div>
      <div class="li"><span class="grow">Оплата через</span><b>App Store</b></div>
    </div>
    <section class="pad" style="padding-top: 18px; padding-bottom: 16px">
      <h2 class="d3">Якщо скасувати</h2>
      <ul class="stack" style="list-style: none; margin: 12px 0 0; padding: 0; gap: 12px">
        <li class="row" style="gap: 12px; align-items: flex-start"><span class="ic i-check-circle" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Справи, дні поспіль і календар залишаться</span></li>
        <li class="row" style="gap: 12px; align-items: flex-start"><span class="ic i-film-strip" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Серії, що вже вийшли, — твої назавжди</span></li>
        <li class="row" style="gap: 12px; align-items: flex-start"><span class="ic i-pause-circle" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Сезон стане на паузу і продовжиться з того ж місця</span></li>
        <li class="row" style="gap: 12px; align-items: flex-start"><span class="ic i-camera" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Перевірка фото — одна на день</span></li>
      </ul>
    </section>
  </div>
  <div class="stack pad" style="gap: 4px; padding-top: 10px; padding-bottom: 24px">
    <button class="key light">Керувати в App Store</button>
    <a href="E19-Paywall.dc.html" class="ghost">Змінити план</a>
  </div>
</div>''')

write('E22-Account.dc.html','E-22 Акаунт','''
<div class="scr">
  <div class="top"><a href="E20-Settings.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a></div>
  <div class="stack pad" style="flex: 1; gap: 14px; padding-top: 10px">
    <span style="width: 64px; height: 64px; border-radius: 22px; background: #1B2A4A; color: #FFC93C; display: flex; align-items: center; justify-content: center"><span class="ic lg i-cloud"></span></span>
    <h1 class="d1">Збережи прогрес</h1>
    <p class="lead">Дні поспіль, справи і серіал не загубляться, коли зміниш телефон. Без акаунта все працює — але тільки на цьому пристрої.</p>
  </div>
  <div class="stack pad" style="gap: 10px; padding-bottom: 24px">
    <button class="key" style="background: #000000; box-shadow: 0 5px 0 #3A3F46"><span class="ic i-apple-logo"></span>Продовжити з Apple</button>
    <button class="key light"><span class="ic i-google-logo"></span>Продовжити з Google</button>
    <a href="Main.dc.html" class="ghost mute">Поки без акаунта</a>
    <p class="xs" style="text-align: center">Пароля ми не бачимо, листів без потреби не пишемо. Дані зберігаються в ЄС.</p>
  </div>
</div>''')

write('E23-Privacy.dc.html','E-23 Конфіденційність','''
<div class="scr">
  <div class="top"><a href="E20-Settings.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a><span class="title">Конфіденційність</span><span style="width: 48px"></span></div>
  <div class="body">
    <div class="stack pad" style="gap: 18px; padding-top: 8px">
      <sc-for list="{{facts}}" as="f" hint-placeholder-count="4">
        <div class="row" style="gap: 14px; align-items: flex-start"><span class="fic"><span class="ic {{f.icon}}"></span></span><span class="stack" style="gap: 2px"><span style="font: 600 16px/22px Onest">{{f.t}}</span><span class="s">{{f.d}}</span></span></div>
      </sc-for>
    </div>
    <div class="pad" style="padding-top: 24px; padding-bottom: 20px">
      <div class="setrow" style="border-top: 1.5px solid #DCE0E7"><span class="stack grow"><span class="t" style="font-size: 16px">Анонімна статистика</span><span class="xs">Допомагає знаходити помилки. Без реклами</span></span><button class="sw" role="switch" aria-checked="{{an}}" aria-label="Анонімна статистика" onClick="{{toggle}}"></button></div>
      <button class="setrow"><span class="ic i-download-simple" style="color: #4A5468"></span><span class="grow t" style="font-size: 16px">Завантажити мої дані</span></button>
      <button class="setrow"><span class="ic i-film-strip" style="color: #4A5468"></span><span class="grow t" style="font-size: 16px">Почати серіал з чистого аркуша</span></button>
      <button class="key light" style="width: 100%; margin-top: 20px"><span class="ic sm i-trash"></span>Видалити акаунт і всі дані</button>
      <p class="xs" style="text-align: center; margin-top: 6px">Спершу попросимо підтвердити. Усе зникне протягом 30 днів.</p>
    </div>
  </div>
</div>''',css=SET_CSS+'.fic{width:44px;height:44px;border-radius:14px;background:#E9ECF1;color:#131B2E;display:flex;align-items:center;justify-content:center;flex:none}',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { an: true }; }
  renderVals() {
    return { an: this.state.an, toggle: () => this.setState({ an: !this.state.an }), facts: [
      { icon: 'i-camera-slash', t: 'Фото ніде не зберігаються', d: 'Штучний інтелект дивиться на фото кілька секунд і забуває. Ні в нас, ні в галереї.' },
      { icon: 'i-smiley', t: 'Серіал без твого обличчя', d: 'Герой вигаданий. У сюжет іде лише суть справи: «чисті тарілки».' },
      { icon: 'i-lock', t: 'Дані — в ЄС, зашифровані', d: 'Не продаємо і не передаємо рекламодавцям.' },
      { icon: 'i-user-circle-plus', t: 'Ти керуєш', d: 'Можна завантажити все про себе або видалити назавжди.' }
    ] };
  }
}''')

write('E24-Crisis.dc.html','E-24 Підтримка','''
<div class="scr" style="background: #EFEBFA">
  <div class="top"><a href="E20-Settings.dc.html" class="icon-btn" aria-label="Закрити"><span class="ic i-x"></span></a></div>
  <div class="body">
    <div class="stack pad" style="gap: 12px">
      <h1 class="d1">Схоже, зараз дуже важко</h1>
      <p class="lead" style="color: #3B3270">Справи почекають. Поговорити з людиною, яка вміє допомагати, — це нормально і безкоштовно.</p>
    </div>
    <div class="stack pad" style="gap: 10px; padding-top: 20px">
      <a href="tel:7333" class="opt"><span class="oi" style="background: #4F3F9A; color: #FFFFFF"><span class="ic i-phone"></span></span><span class="stack grow"><span style="font: 600 17px/22px Onest">Подзвонити на лінію підтримки</span><span class="xs">Лайфлайн Україна · 7333 · цілодобово</span></span></a>
      <button class="opt"><span class="oi"><span class="ic i-chat-circle-text"></span></span><span class="grow" style="font: 600 17px/22px Onest">Написати людині, якій довіряю</span></button>
      <button class="opt"><span class="oi"><span class="ic i-wind"></span></span><span class="grow" style="font: 600 17px/22px Onest">Подихати разом 1 хвилину</span></button>
    </div>
    <p class="s pad" style="padding-top: 16px; color: #131B2E">Якщо є загроза життю — дзвони <a href="tel:112" style="font-weight: 700; color: #131B2E">112</a>.</p>
    <p class="xs pad" style="padding-top: 18px; color: #4F3F9A; display: flex; gap: 8px"><span class="ic sm i-heart"></span>Наступні 7 днів я нагадуватиму м’якше. Завтра просто спитаю, як ти.</p>
  </div>
  <div class="pad" style="padding-bottom: 24px"><a href="Main.dc.html" class="ghost" style="width: 100%; color: #3B3270">Повернутись до справ</a></div>
</div>''',css='''
.opt{display:flex;align-items:center;gap:14px;min-height:72px;padding:12px 14px;border-radius:20px;background:#FFFFFF;border:0;text-align:left;text-decoration:none;color:#131B2E;font:inherit;cursor:pointer;width:100%}
.opt:focus-visible{outline:3px solid #4F3F9A;outline-offset:3px}
.oi{width:48px;height:48px;border-radius:16px;background:#E6E1F7;color:#4F3F9A;display:flex;align-items:center;justify-content:center;flex:none}
''')

write('E25-About.dc.html','E-25 Про додаток','''
<div class="scr">
  <div class="top"><a href="E20-Settings.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a><span class="title">Про додаток</span><span style="width: 48px"></span></div>
  <div class="body">
    <div class="stack" style="align-items: center; gap: 12px; padding: 16px 24px 8px; text-align: center">
      <span style="width: 96px; height: 96px; border-radius: 28px; background: #1B2A4A; color: #FFC93C; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 8px rgba(255,201,60,.15)"><span class="ic xl i-lighthouse"></span></span>
      <span class="xs">Версія 1.0</span>
      <p class="lead" style="color: #131B2E">Для тих, кому важко почати. Без сорому і без червоних хрестиків.</p>
    </div>
    <div class="list pad" style="padding-top: 8px">
      <a class="li" href="#"><span class="grow">Умови використання</span><span class="ic sm i-caret-right" style="color: #4A5468"></span></a>
      <a class="li" href="E23-Privacy.dc.html"><span class="grow">Конфіденційність</span><span class="ic sm i-caret-right" style="color: #4A5468"></span></a>
      <a class="li" href="#"><span class="grow">Написати нам</span><span class="ic sm i-caret-right" style="color: #4A5468"></span></a>
      <a class="li" href="#"><span class="grow">Оцінити в App Store</span><span class="ic sm i-caret-right" style="color: #4A5468"></span></a>
    </div>
    <p class="xs pad" style="padding-top: 18px; padding-bottom: 24px">Додаток допомагає з побутом. Він не є медичним засобом і не замінює лікаря чи психолога.</p>
  </div>
</div>''')

write('E26-Widget.dc.html','E-26 Віджети','''
<div class="scr" style="background: linear-gradient(170deg,#3A5288 0%,#7C8FC4 55%,#F2A77A 100%)">
  <div class="stack" style="padding: 40px 22px 0; gap: 22px">
    <div class="row" style="gap: 18px; align-items: flex-start">
      <div class="w sm" aria-label="Віджет: 2 вогники з 3">
        <div class="row" style="justify-content: space-between"><span class="ic i-lighthouse" style="color: #FFC93C"></span><span class="xs" style="color: #C9D2E3">сьогодні</span></div>
        <span class="num" style="font-size: 34px; line-height: 38px; margin-top: auto">2 з 3</span>
        <div class="row" style="gap: 5px"><i class="dot on"></i><i class="dot on"></i><i class="dot"></i></div>
        <span class="xs" style="color: #C9D2E3">Далі: посуд, 19:00</span>
      </div>
      <div class="stack" style="gap: 12px; color: #FFFFFF; padding-top: 6px">
        <span class="app"><span class="ic lg i-lighthouse" style="color: #FFC93C"></span></span>
        <span class="xs" style="color: #FFFFFF; text-align: center; width: 64px">Маяк</span>
      </div>
    </div>
    <div class="w md">
      <div class="row" style="justify-content: space-between"><span style="font: 600 15px/20px Onest">Вечір</span><span class="xs" style="color: #C9D2E3"><span class="ic sm i-flame" style="color: #FFC93C; vertical-align: -3px"></span> 12 днів</span></div>
      <sc-for list="{{rows}}" as="r" hint-placeholder-count="3">
        <button class="wrow" onClick="{{r.toggle}}" aria-pressed="{{r.on}}"><span class="wchk {{r.c}}"><span class="ic sm i-check"></span></span><span class="grow" style="text-align: left">{{r.t}}</span></button>
      </sc-for>
    </div>
    <p class="over" style="color: #FFFFFF; margin-top: 8px">Екран блокування</p>
    <div class="row" style="gap: 12px">
      <div class="lock round" aria-label="2 з 3"><span class="num" style="font-size: 18px">2/3</span></div>
      <div class="lock rect"><span style="font: 600 14px/18px Onest">Нова серія · неділя</span><span style="font: 400 13px/18px Onest; opacity: .85">Ще 2 справи до сцени</span></div>
    </div>
  </div>
</div>''',css='''
.w{background:rgba(27,42,74,.92);color:#fff;border-radius:26px;padding:14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 10px 30px rgba(15,26,51,.3)}
.w.sm{width:158px;height:158px}
.w.md{width:100%}
.dot{width:12px;height:12px;border-radius:6px;background:#2E4372}
.dot.on{background:#FFC93C;box-shadow:0 0 8px 2px rgba(255,201,60,.55)}
.app{width:64px;height:64px;border-radius:16px;background:#1B2A4A;display:flex;align-items:center;justify-content:center}
.wrow{display:flex;align-items:center;gap:12px;min-height:44px;background:transparent;border:0;color:#fff;font:500 15px/20px var(--text);cursor:pointer;padding:0}
.wchk{width:26px;height:26px;border-radius:9px;border:2px solid #9AA8C2;display:flex;align-items:center;justify-content:center;color:#131B2E}
.wchk .ic{opacity:0}
.wchk.on{background:#FFC93C;border-color:#FFC93C}
.wchk.on .ic{opacity:1}
.lock{background:rgba(255,255,255,.22);backdrop-filter:blur(8px);color:#fff;border-radius:18px;display:flex}
.lock.round{width:64px;height:64px;border-radius:32px;align-items:center;justify-content:center;border:4px solid rgba(255,201,60,.9)}
.lock.rect{flex-direction:column;justify-content:center;padding:0 14px;height:64px;flex:1}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { d: { eat: true } }; }
  renderVals() {
    const d = this.state.d;
    return { rows: [['eat', 'Поїсти'], ['dishes', 'Помити посуд'], ['laundry', 'Розвісити прання']].map(([id, t]) => ({ t, on: !!d[id], c: d[id] ? 'on' : '', toggle: () => this.setState({ d: { ...d, [id]: !d[id] } }) })) };
  }
}''')

write('E27-Home.dc.html','E-27 Спільний дім','''
<div class="scr">
  <div class="top"><a href="E20-Settings.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a><span class="title">Наш дім</span><button class="ghost" style="color: #2F4FB5"><span class="ic sm i-share-network"></span>Запросити</button></div>
  <div class="body">
    <section class="pad" style="padding-top: 6px">
      <h2 class="over">Цей тиждень</h2>
      <div class="stack" style="gap: 14px; margin-top: 12px">
        <sc-for list="{{people}}" as="p" hint-placeholder-count="2">
          <div class="row" style="gap: 12px"><span class="av" style="background: {{p.bg}}; color: {{p.fg}}">{{p.ini}}</span><span class="stack grow" style="gap: 6px"><span class="row" style="justify-content: space-between"><span style="font: 600 16px/22px Onest">{{p.name}}</span><span class="xs">{{p.score}}</span></span><span class="bar"><i style="width: {{p.w}}"></i></span></span></div>
        </sc-for>
      </div>
      <p class="xs" style="margin-top: 14px; display: flex; gap: 8px"><span class="ic sm i-eye"></span>Інші бачать лише, скільки зроблено. Фото й особисті справи — тільки твої.</p>
    </section>
    <section class="pad" style="padding-top: 22px; padding-bottom: 20px">
      <h2 class="d3">Спільні справи</h2>
      <div class="list" style="margin-top: 6px">
        <sc-for list="{{chores}}" as="c" hint-placeholder-count="4">
          <div class="li"><span class="stack grow"><span class="t" style="font-size: 16px">{{c.t}}</span><span class="xs">{{c.m}}</span></span><button class="av btn" style="background: {{c.bg}}; color: {{c.fg}}" onClick="{{c.swap}}" aria-label="{{c.aria}}">{{c.who}}</button></div>
        </sc-for>
      </div>
      <p class="xs" style="margin-top: 8px">Торкнись кружечка, щоб передати справу.</p>
    </section>
  </div>
</div>''',css='''
.av{width:44px;height:44px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:700 14px/18px var(--text);flex:none;border:0}
.av.btn{cursor:pointer}
.av.btn:focus-visible{outline:3px solid var(--link);outline-offset:2px}
.bar{height:10px;border-radius:5px;background:#E6E9EE;overflow:hidden;display:block}
.bar i{display:block;height:100%;border-radius:5px;background:var(--beam)}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { a: { dishes: 'me', trash: 'o', laundry: 'me', floor: 'o' } }; }
  renderVals() {
    const a = this.state.a;
    const list = [['dishes', 'Помити посуд', 'Щодня · 19:00'], ['trash', 'Винести сміття', 'Пн, Чт'], ['laundry', 'Прання', 'Субота'], ['floor', 'Помити підлогу', 'Неділя']];
    const chores = list.map(([id, t, m]) => {
      const me = a[id] === 'me';
      return { t, m, who: me ? 'Ти' : 'О', bg: me ? '#1B2A4A' : '#E6E1F7', fg: me ? '#FFFFFF' : '#4F3F9A',
        aria: t + ': відповідає ' + (me ? 'ти' : 'Оля') + '. Натисни, щоб передати',
        swap: () => this.setState({ a: { ...a, [id]: me ? 'o' : 'me' } }) };
    });
    return { chores, people: [
      { ini: 'Ти', name: 'Ти', score: '6 з 8', w: '75%', bg: '#1B2A4A', fg: '#FFFFFF' },
      { ini: 'О', name: 'Оля', score: '5 з 7', w: '71%', bg: '#E6E1F7', fg: '#4F3F9A' }
    ] };
  }
}''')
