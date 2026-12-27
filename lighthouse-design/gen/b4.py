from dc import *
FORM_CSS='''
.fl{font:600 15px/20px var(--text);color:var(--ink);margin:0 0 10px}
.field{width:100%;min-height:60px;border-radius:18px;border:2px solid #857E72;border-color:#8A93A3;background:#fff;padding:0 16px;font:500 20px/26px var(--text);color:var(--ink)}
.field:focus{outline:none;border-color:var(--ink);box-shadow:0 0 0 4px rgba(47,79,181,.18)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border-radius:14px;border:2px solid var(--line);background:#fff;font:600 15px/20px var(--text);color:var(--ink);cursor:pointer}
.chip[aria-pressed="true"],.chip[aria-checked="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
.chip:focus-visible{outline:3px solid var(--link);outline-offset:2px}
.day{width:44px;height:44px;border-radius:22px;border:2px solid var(--line);background:#fff;font:600 14px/18px var(--text);color:var(--ink);cursor:pointer;padding:0}
.day[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
.sec{padding:22px 20px 0}
.setrow{display:flex;align-items:center;gap:14px;min-height:60px;padding:8px 0;border-bottom:1.5px solid var(--line);text-decoration:none;color:inherit}
'''
write('E08-Editor.dc.html','E-08 Редактор справи','''
<div class="scr">
  <div class="top" style="padding-right: 12px">
    <a href="Main.dc.html" class="ghost mute">Скасувати</a>
    <span class="title">Справа</span>
    <a href="E09-Templates.dc.html" class="ghost" style="color: #2F4FB5">Шаблони</a>
  </div>
  <div class="body" style="padding-bottom: 20px">
    <div class="sec">
      <label class="fl" for="nm">Що зробити</label>
      <input id="nm" class="field" value="Розвісити прання" maxlength="40">
      <p class="xs" style="margin-top: 8px">Почни з дії: «помити», «розвісити», «винести».</p>
    </div>
    <div class="sec">
      <p class="fl" id="whenL">Коли</p>
      <div class="chips" role="radiogroup" aria-labelledby="whenL">
        <sc-for list="{{when}}" as="a" hint-placeholder-count="4">
          <button class="chip" role="radio" aria-checked="{{a.on}}" onClick="{{a.pick}}"><span class="ic sm {{a.icon}}"></span>{{a.label}}</button>
        </sc-for>
      </div>
    </div>
    <div class="sec">
      <p class="fl">У які дні</p>
      <div class="row" style="justify-content: space-between">
        <sc-for list="{{days}}" as="d" hint-placeholder-count="7">
          <button class="day" aria-pressed="{{d.on}}" aria-label="{{d.full}}" onClick="{{d.toggle}}">{{d.label}}</button>
        </sc-for>
      </div>
    </div>
    <div class="sec">
      <a class="setrow" href="#" style="border-top: 1.5px solid #DCE0E7">
        <span class="ic i-bell" style="color: #4A5468"></span><span class="grow t" style="font-size: 16px">Нагадати</span><span class="t" style="font-size: 16px; font-weight: 600">о 19:00</span><span class="ic sm i-caret-right" style="color: #4A5468"></span>
      </a>
      <div class="setrow">
        <span class="ic i-clock" style="color: #4A5468"></span><span class="grow t" style="font-size: 16px">Займає</span>
        <div class="seg" style="width: 200px; padding: 3px"><button aria-pressed="true">5 хв</button><button>15</button><button>30</button><button>1 год</button></div>
      </div>
    </div>
    <div class="sec">
      <p class="fl" id="howL">Як відмічати</p>
      <div class="stack" role="radiogroup" aria-labelledby="howL" style="gap: 8px">
        <sc-for list="{{how}}" as="c" hint-placeholder-count="2">
          <button class="choice" role="radio" aria-checked="{{c.on}}" onClick="{{c.pick}}">
            <span class="ic {{c.icon}}"></span>
            <span class="stack grow"><span style="font: 600 16px/22px Onest">{{c.label}}</span><span class="xs">{{c.hint}}</span></span>
          </button>
        </sc-for>
      </div>
    </div>
    <div class="sec">
      <a class="setrow" href="E04-Task.dc.html" style="border-top: 1.5px solid #DCE0E7"><span class="ic i-list-checks" style="color: #4A5468"></span><span class="grow t" style="font-size: 16px">Розбити на маленькі кроки</span><span class="ic sm i-caret-right" style="color: #4A5468"></span></a>
      <button class="ghost mute" style="margin-top: 8px; margin-left: -14px"><span class="ic sm i-archive"></span>Прибрати в архів</button>
    </div>
  </div>
  <div class="pad" style="padding-top: 10px; padding-bottom: 24px; border-top: 1.5px solid #DCE0E7">
    <a href="Main.dc.html" class="key" style="width: 100%">Зберегти</a>
  </div>
</div>''',css=FORM_CSS,js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { when: 'evening', days: [1, 1, 1, 1, 1, 0, 0], how: 'tap' }; }
  renderVals() {
    const s = this.state;
    const W = [['morning', 'Після пробудження', 'i-sun-horizon'], ['lunch', 'Обід', 'i-fork-knife'], ['evening', 'Вечір', 'i-moon'], ['any', 'Будь-коли', 'i-clock']];
    const D = [['Пн', 'понеділок'], ['Вт', 'вівторок'], ['Ср', 'середа'], ['Чт', 'четвер'], ['Пт', 'пʼятниця'], ['Сб', 'субота'], ['Нд', 'неділя']];
    const H = [['tap', 'Просто кнопкою', 'Утримати — і зараховано. Я тобі вірю.', 'i-hand-tap'], ['photo', 'Показати фото', 'Гляну на результат і одразу видалю фото.', 'i-camera']];
    return {
      when: W.map(([id, label, icon]) => ({ label, icon, on: s.when === id, pick: () => this.setState({ when: id }) })),
      days: D.map(([label, full], i) => ({ label, full, on: !!s.days[i], toggle: () => { const d = s.days.slice(); d[i] = d[i] ? 0 : 1; this.setState({ days: d }); } })),
      how: H.map(([id, label, hint, icon]) => ({ label, hint, icon, on: s.how === id, pick: () => this.setState({ how: id }) }))
    };
  }
}''')

write('E09-Templates.dc.html','E-09 Шаблони','''
<div class="scr">
  <div class="top">
    <a href="E08-Editor.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a>
    <span class="title">Шаблони</span>
    <span style="width: 48px"></span>
  </div>
  <div class="stack pad" style="gap: 12px; padding-top: 4px">
    <label class="search"><span class="ic i-magnifying-glass" style="color: #4A5468"></span><input placeholder="Знайти: прання, пошта, вода" aria-label="Пошук шаблону"></label>
    <div class="seg" role="tablist">
      <sc-for list="{{cats}}" as="c" hint-placeholder-count="4"><button role="tab" aria-selected="{{c.on}}" aria-pressed="{{c.on}}" onClick="{{c.pick}}">{{c.label}}</button></sc-for>
    </div>
  </div>
  <div class="body pad" style="padding-top: 6px">
    <div class="list">
      <sc-for list="{{items}}" as="t" hint-placeholder-count="6">
        <div class="li">
          <span class="tic"><span class="ic {{t.icon}}"></span></span>
          <span class="stack grow"><span class="t" style="font-size: 16px">{{t.title}}</span><span class="xs">{{t.meta}}</span></span>
          <button class="add {{t.cls}}" onClick="{{t.toggle}}" aria-label="{{t.aria}}" aria-pressed="{{t.on}}"><span class="ic sm {{t.ic}}"></span></button>
        </div>
      </sc-for>
    </div>
  </div>
</div>''',css='''
.search{display:flex;align-items:center;gap:10px;min-height:52px;padding:0 14px;border-radius:16px;background:#fff;border:2px solid var(--line)}
.search input{border:0;outline:0;flex:1;font:500 16px/22px var(--text);background:transparent;min-width:0}
.search:focus-within{border-color:var(--ink)}
.tic{width:44px;height:44px;border-radius:14px;background:#E9ECF1;color:var(--ink);display:flex;align-items:center;justify-content:center;flex:none}
.add{width:44px;height:44px;border-radius:14px;border:2px solid var(--ink);background:#fff;color:var(--ink);display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;box-shadow:0 3px 0 var(--ink);margin-bottom:3px;transition:transform .08s,box-shadow .08s}
.add.on{background:var(--beam);box-shadow:0 0 0 var(--ink);transform:translateY(3px)}
.add:focus-visible{outline:3px solid var(--link);outline-offset:2px}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { cat: 'home', added: { dishes: true } }; }
  renderVals() {
    const all = {
      home: [['dishes', 'Помити посуд', 'Увечері · 15 хв', 'i-fork-knife'], ['trash', 'Винести сміття', 'Увечері · 3 хв', 'i-trash'], ['wash', 'Запустити прання', 'Субота · 5 хв', 'i-washing-machine'], ['hang', 'Розвісити прання', 'Після прання · 5 хв', 'i-t-shirt'], ['bed', 'Застелити ліжко', 'Після пробудження · 2 хв', 'i-bed'], ['tidy', 'Прибрати 5 хвилин', 'Будь-коли · 5 хв', 'i-broom'], ['plants', 'Полити рослини', 'Неділя · 5 хв', 'i-plant']],
      body: [['shower', 'Душ', 'Після пробудження · 10 хв', 'i-bathtub'], ['teeth', 'Почистити зуби', 'Ранок і вечір · 3 хв', 'i-tooth'], ['clothes', 'Чистий одяг', 'Після пробудження · 2 хв', 'i-t-shirt'], ['walk', 'Вийти на вулицю', 'Будь-коли · 10 хв', 'i-person-simple-walk'], ['gym', 'Тренування', 'Пн, Ср, Пт · 1 год', 'i-barbell']],
      food: [['eat', 'Поїсти', 'Обід · 20 хв', 'i-bowl-food'], ['breakfast', 'Снідати', 'Після пробудження · 15 хв', 'i-coffee'], ['water', 'Випити води', 'Тричі на день · 1 хв', 'i-drop'], ['cook', 'Приготувати на завтра', 'Увечері · 30 хв', 'i-cooking-pot']],
      other: [['mail', 'Розібрати пошту', 'Пʼятниця · 10 хв', 'i-envelope'], ['bag', 'Зібрати сумку на завтра', 'Увечері · 5 хв', 'i-tote-simple']]
    };
    const s = this.state;
    const cats = [['home', 'Дім'], ['body', 'Тіло'], ['food', 'Їжа'], ['other', 'Інше']].map(([id, label]) => ({ label, on: s.cat === id, pick: () => this.setState({ cat: id }) }));
    const items = all[s.cat].map(([id, title, meta, icon]) => {
      const on = !!s.added[id];
      return { title, meta, icon, on, cls: on ? 'on' : '', ic: on ? 'i-check' : 'i-plus', aria: (on ? 'Додано: ' : 'Додати: ') + title, toggle: () => this.setState({ added: { ...s.added, [id]: !on } }) };
    });
    return { cats, items };
  }
}''')

write('E10-Anchors.dc.html','E-10 Мій розпорядок','''
<div class="scr">
  <div class="top">
    <a href="E20-Settings.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a>
    <span class="title">Мій розпорядок</span>
    <span style="width: 48px"></span>
  </div>
  <div class="body" style="padding-bottom: 24px">
    <p class="s pad" style="padding-top: 4px">Справи прив’язані до моментів дня. «Після кави» запам’ятовується краще, ніж «о 08:40».</p>
    <div class="stack pad" style="gap: 12px; padding-top: 18px">
      <sc-for list="{{moments}}" as="m" hint-placeholder-count="4">
        <section class="mom">
          <div class="row" style="gap: 12px">
            <span class="ic {{m.icon}}" style="color: #4A5468"></span>
            <span class="stack grow"><span style="font: 600 17px/22px Onest">{{m.title}}</span><span class="xs">{{m.time}}</span></span>
            <button class="icon-btn" aria-label="Змінити: {{m.title}}"><span class="ic sm i-pencil-simple"></span></button>
          </div>
          <ol class="order">
            <sc-for list="{{m.tasks}}" as="t" hint-placeholder-count="2"><li><span class="n">{{t.n}}</span><span class="grow">{{t.title}}</span><span class="ic sm i-dots-six-vertical" style="color: #8A93A3" aria-hidden="true"></span></li></sc-for>
          </ol>
        </section>
      </sc-for>
      <button class="ghost" style="align-self: flex-start; margin-left: -14px"><span class="ic i-plus"></span>Додати момент</button>
    </div>
    <div class="pad" style="padding-top: 10px">
      <a class="setrow" href="#" style="border-top: 1.5px solid #DCE0E7"><span class="ic i-moon-stars" style="color: #4A5468"></span><span class="stack grow"><span class="t" style="font-size: 16px">Ніч без сповіщень</span><span class="xs">Навіть у суворому режимі</span></span><span class="t" style="font-size: 16px; font-weight: 600">23:00–08:00</span></a>
      <a class="setrow" href="#"><span class="ic i-bed" style="color: #4A5468"></span><span class="stack grow"><span class="t" style="font-size: 16px">Мій день закінчується</span><span class="xs">Справи до цього часу — ще «сьогодні»</span></span><span class="t" style="font-size: 16px; font-weight: 600">о 4 ранку</span></a>
    </div>
  </div>
</div>''',css=FORM_CSS+'''
.mom{background:#fff;border-radius:22px;padding:12px 8px 8px 16px;border:1.5px solid var(--line)}
.order{list-style:none;margin:8px 0 0;padding:0 8px 0 0;display:flex;flex-direction:column}
.order li{display:flex;align-items:center;gap:12px;min-height:44px;border-top:1.5px solid var(--line);font:500 15px/20px var(--text)}
.order .n{width:24px;height:24px;border-radius:8px;background:#E9ECF1;font:600 13px/24px var(--text);text-align:center;flex:none}
''',js='''
class Component extends DCLogic {
  renderVals() {
    const M = [
      { title: 'Після пробудження', time: 'Будні 08:00 · вихідні 10:00', icon: 'i-sun-horizon', tasks: ['Душ', 'Чисті шкарпетки', 'Почистити зуби'] },
      { title: 'Обід', time: 'Щодня 13:30', icon: 'i-fork-knife', tasks: ['Поїсти'] },
      { title: 'Після роботи', time: 'Будні 18:30', icon: 'i-briefcase', tasks: ['Розібрати сумку'] },
      { title: 'Вечір', time: 'Щодня 19:00', icon: 'i-moon', tasks: ['Помити посуд', 'Розвісити прання'] }
    ];
    return { moments: M.map((m) => ({ ...m, tasks: m.tasks.map((title, i) => ({ title, n: i + 1 })) })) };
  }
}''')
