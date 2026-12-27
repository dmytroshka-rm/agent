from dc import *
# E01 Welcome
write('E01-Welcome.dc.html','E-01 Привітання',f'''
<div class="scr dark">
  <div class="row" style="justify-content: flex-end; padding: 8px 12px 0">
    <button class="ghost mute" aria-label="Мова: українська"><span class="ic sm i-globe"></span>Українська</button>
  </div>
  <div class="stack" style="flex: 1; align-items: center; justify-content: center; overflow: hidden; position: relative">
    <div style="position: absolute; width: 300px; height: 300px; border-radius: 150px; background: radial-gradient(circle, rgba(255,201,60,.18), rgba(255,201,60,0) 70%); top: 40px"></div>
    {lighthouse(style="transform: scale(1.55); transform-origin: 50% 100%; margin-top: 90px")}
  </div>
  <div class="stack" style="padding: 0 24px 32px; gap: 14px">
    <h1 class="d1" style="font-size: 38px; line-height: 44px">Побут без сорому</h1>
    <p class="lead">Маленькі справи, на кожну — відповідь одразу. А з твоїх днів складається серіал.</p>
    <div class="stack" style="gap: 6px; margin-top: 14px">
      <a href="E02-Tasks.dc.html" class="key beam">Почати</a>
      <a href="E22-Account.dc.html" class="ghost">У мене вже є акаунт</a>
    </div>
  </div>
</div>''',css=LH_CSS+'.lh .ray{animation:sweep 6s ease-in-out infinite}.lh .ray.l{animation:none;opacity:.5}')

# E02 Tasks
write('E02-Tasks.dc.html','E-02 Онбординг · справи',f'''
<div class="scr">
  {top_onb(3,'E01-Welcome.dc.html')}
  <div class="body">
    <div class="stack pad" style="gap: 10px; padding-top: 12px">
      <h1 class="d2">Що зараз дається найважче?</h1>
      <p class="s">Обери 3–5. Решту додаси, коли ці стануть легшими.</p>
    </div>
    <div class="pad" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; padding-top: 20px; padding-bottom: 20px">
      <sc-for list="{{{{items}}}}" as="t" hint-placeholder-count="10">
        <button class="tile" aria-pressed="{{{{t.on}}}}" onClick="{{{{t.toggle}}}}">
          <span class="ic {{{{t.icon}}}}"></span>
          <span>{{{{t.label}}}}</span>
          <span class="tick"><span class="ic sm i-check"></span></span>
        </button>
      </sc-for>
    </div>
  </div>
  <div class="stack pad" style="gap: 10px; padding-top: 12px; padding-bottom: 28px; border-top: 1.5px solid #DCE0E7; background: #F4F5F7">
    <p class="xs" role="status" style="text-align: center; color: {{{{hintC}}}}">{{{{hint}}}}</p>
    <a href="E02-Mode.dc.html" class="key">Далі</a>
  </div>
</div>''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { sel: { eat: true, shower: true, dishes: true } }; }
  renderVals() {
    const list = [['eat','Поїсти','i-bowl-food'],['shower','Душ','i-shower'],['teeth','Почистити зуби','i-tooth'],['clothes','Чистий одяг','i-t-shirt'],['dishes','Помити посуд','i-fork-knife'],['laundry','Прання','i-washing-machine'],['trash','Винести сміття','i-trash'],['bed','Застелити ліжко','i-bed'],['water','Випити води','i-drop'],['tidy','Прибрати 5 хвилин','i-broom']];
    const sel = this.state.sel;
    const n = Object.values(sel).filter(Boolean).length;
    const items = list.map(([id, label, icon]) => ({ label, icon, on: !!sel[id], toggle: () => this.setState({ sel: { ...sel, [id]: !sel[id] } }) }));
    let hint = 'Обрано ' + n + ' — гарний старт';
    if (n === 0) hint = 'Обери хоча б одну';
    if (n > 5) hint = 'Обрано ' + n + '. Можна, але з 3–5 легше втриматись';
    return { items, hint, hintC: n > 5 ? '#7A5300' : '#4A5468' };
  }
}''',css='''
.tile{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:14px;min-height:100px;padding:16px;border-radius:20px;border:2px solid #DCE0E7;background:#FFFFFF;cursor:pointer;text-align:left;font:600 16px/20px var(--text);color:var(--ink);box-shadow:0 4px 0 #DCE0E7;margin-bottom:4px;transition:transform .08s,box-shadow .08s,background .12s,border-color .12s}
.tile>.ic{color:var(--ink-2)}
.tile[aria-pressed="true"]{border-color:var(--ink);box-shadow:0 0 0 var(--ink);transform:translateY(4px);background:#FFF8E1}
.tile[aria-pressed="true"]>.ic{color:var(--ink)}
.tile .tick{position:absolute;top:12px;right:12px;width:28px;height:28px;border-radius:9px;background:var(--beam);color:var(--ink);display:flex;align-items:center;justify-content:center;opacity:0;transform:scale(.5);transition:opacity .12s,transform .18s cubic-bezier(.3,1.6,.5,1)}
.tile[aria-pressed="true"] .tick{opacity:1;transform:scale(1)}
.tile:focus-visible{outline:3px solid var(--link);outline-offset:3px}
''')

# E02 Mode
write('E02-Mode.dc.html','E-02 Онбординг · режим',f'''
<div class="scr">
  {top_onb(5,'E02-Tasks.dc.html')}
  <div class="body">
    <div class="stack pad" style="gap: 10px; padding-top: 12px">
      <h1 class="d2">Як наполегливо мені нагадувати?</h1>
      <p class="s">Коли справа зависає, я підштовхну. Обери, наскільки сильно.</p>
    </div>
    <div class="stack pad" role="radiogroup" aria-label="Наполегливість" style="gap: 12px; padding-top: 20px">
      <sc-for list="{{{{modes}}}}" as="m" hint-placeholder-count="3">
        <button class="choice" role="radio" aria-checked="{{{{m.on}}}}" onClick="{{{{m.pick}}}}" style="align-items: flex-start; padding: 16px">
          <span class="radio"><span></span></span>
          <span class="stack grow" style="gap: 4px">
            <span class="row" style="gap: 10px; justify-content: space-between"><span style="font: 600 18px/24px Onest">{{{{m.title}}}}</span><span class="lvl" aria-hidden="true"><i class="on"></i><i class="{{{{m.b2}}}}"></i><i class="{{{{m.b3}}}}"></i></span></span>
            <span class="s">{{{{m.text}}}}</span>
          </span>
        </button>
      </sc-for>
    </div>
    <p class="xs pad" style="padding-top: 16px; display: flex; gap: 8px; align-items: center"><span class="ic sm i-moon-stars"></span>Змінити можна будь-коли. Уночі я мовчу.</p>
  </div>
  <div class="pad" style="padding-top: 12px; padding-bottom: 28px">
    <a href="E02-Notifications.dc.html" class="key" style="width: 100%">Далі</a>
  </div>
</div>''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { mode: 'medium' }; }
  renderVals() {
    const data = [
      { id: 'soft', title: 'Мʼяко', lvl: 1, text: 'Одне нагадування, коли настає час справи. Увечері — спокійний підсумок.' },
      { id: 'medium', title: 'Помірно', lvl: 2, text: 'Якщо не вийшло — нагадаю ще раз і запропоную почати з 2 хвилин.' },
      { id: 'hard', title: 'Суворо', lvl: 3, text: 'Нагадаю до трьох разів і не відстану. Для тих, кому потрібен «хтось над душею».' }
    ];
    const cur = this.state.mode;
    return { modes: data.map((m) => ({ ...m, on: m.id === cur, b2: m.lvl >= 2 ? 'on' : '', b3: m.lvl >= 3 ? 'on' : '', pick: () => this.setState({ mode: m.id }) })) };
  }
}''',css='''
.radio{width:24px;height:24px;border-radius:12px;border:2.5px solid var(--line-2);display:flex;align-items:center;justify-content:center;flex:none;margin-top:1px}
.radio span{width:12px;height:12px;border-radius:6px;background:var(--ink);transform:scale(0);transition:transform .15s}
.choice[aria-checked="true"] .radio{border-color:var(--ink)}
.choice[aria-checked="true"] .radio span{transform:scale(1)}
.choice{box-shadow:0 4px 0 var(--line);margin-bottom:4px}
.choice[aria-checked="true"]{box-shadow:inset 0 0 0 1px var(--ink);transform:translateY(4px);background:#FFF8E1}
.choice:focus-visible{outline:3px solid var(--link);outline-offset:3px}
.lvl{display:flex;gap:3px;align-items:flex-end}
.lvl i{width:6px;border-radius:2px;background:var(--line-2)}
.lvl i:nth-child(1){height:8px}.lvl i:nth-child(2){height:13px}.lvl i:nth-child(3){height:18px}
.lvl i.on{background:var(--ink)}
''')

# E02 Notifications
write('E02-Notifications.dc.html','E-02 Онбординг · сповіщення',f'''
<div class="scr">
  {top_onb(7,'E02-Mode.dc.html')}
  <div class="body">
    <div class="stack pad" style="gap: 10px; padding-top: 12px">
      <h1 class="d2">Нагадування, які не дратують</h1>
      <p class="s">Ось таке прийде, коли настане час. Відмітити справу можна прямо з нього.</p>
    </div>
    <div class="pad" style="padding-top: 20px">
      <div style="background: #1B2A4A; border-radius: 28px; padding: 22px 14px 18px">
        <div style="background: rgba(255,255,255,.94); border-radius: 20px; padding: 12px 14px; color: #131B2E">
          <div class="row" style="gap: 10px">
            <span style="width: 34px; height: 34px; border-radius: 9px; background: #1B2A4A; color: #FFC93C; display: flex; align-items: center; justify-content: center; flex: none"><span class="ic sm i-lighthouse"></span></span>
            <span class="stack grow"><span class="row" style="justify-content: space-between"><span style="font: 600 15px/20px Onest">Помити посуд</span><span class="xs">зараз</span></span><span style="font: 400 15px/20px Onest">Чотири тарілки — це 5 хвилин. Почнемо?</span></span>
          </div>
        </div>
        <div class="row" style="gap: 8px; margin-top: 8px">
          <span style="flex: 1; min-height: 44px; border-radius: 14px; background: rgba(255,255,255,.88); display: flex; align-items: center; justify-content: center; font: 600 15px/20px Onest; color: #131B2E">Готово</span>
          <span style="flex: 1; min-height: 44px; border-radius: 14px; background: rgba(255,255,255,.88); display: flex; align-items: center; justify-content: center; font: 600 15px/20px Onest; color: #131B2E">Почати з 2 хв</span>
        </div>
      </div>
    </div>
    <ul class="stack pad" style="list-style: none; margin: 0; padding-top: 22px; gap: 16px">
      <li class="row" style="gap: 14px"><span class="ic i-bell" style="color: #4A5468"></span><span class="t" style="font-size: 16px">Кілька на день, не більше</span></li>
      <li class="row" style="gap: 14px"><span class="ic i-moon-stars" style="color: #4A5468"></span><span class="t" style="font-size: 16px">Уночі — тиша</span></li>
      <li class="row" style="gap: 14px"><span class="ic i-leaf" style="color: #4A5468"></span><span class="t" style="font-size: 16px">Коли справа стає звичкою — рідше</span></li>
    </ul>
  </div>
  <div class="stack pad" style="gap: 4px; padding-top: 12px; padding-bottom: 24px">
    <a href="Main.dc.html" class="key">Увімкнути нагадування</a>
    <a href="Main.dc.html" class="ghost mute">Не зараз</a>
  </div>
</div>''')
