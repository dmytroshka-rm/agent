from dc import *
write('E15-Progress.dc.html','E-15 Прогрес','''
<div class="scr">
  <div class="body">
    <div class="pad" style="padding-top: 20px"><h1 class="d1">Прогрес</h1></div>
    <div class="stats pad">
      <div><span class="num">{{streak}}</span><span class="xs">днів поспіль</span></div>
      <div><span class="num">{{month}}</span><span class="xs">днів у грудні</span></div>
      <div><span class="num">86</span><span class="xs">справ зроблено</span></div>
    </div>
    <section class="pad" style="padding-top: 8px">
      <div class="row" style="justify-content: space-between">
        <h2 class="d3">Грудень</h2>
        <div class="row"><button class="icon-btn" aria-label="Попередній місяць"><span class="ic sm i-caret-left"></span></button><button class="icon-btn" aria-label="Наступний місяць" disabled style="opacity: .35"><span class="ic sm i-caret-right"></span></button></div>
      </div>
      <div class="cal" role="grid" aria-label="Грудень 2026">
        <span class="wd">Пн</span><span class="wd">Вт</span><span class="wd">Ср</span><span class="wd">Чт</span><span class="wd">Пт</span><span class="wd">Сб</span><span class="wd">Нд</span>
        <sc-for list="{{cells}}" as="c" hint-placeholder-count="35"><span class="cell {{c.k}}" role="gridcell" aria-label="{{c.aria}}">{{c.n}}</span></sc-for>
      </div>
      <div class="legend">
        <span><i class="cell ok"></i>зараховано</span><span><i class="cell light"></i>легкий день</span><span><i class="cell fix"></i>залатано</span><span><i class="cell pause"></i>пауза</span>
      </div>
    </section>
    <div class="row pad" style="gap: 10px; padding-top: 20px">
      <a href="E17-LightDay.dc.html" class="key light" style="flex: 1; min-height: 52px; font-size: 16px"><span class="ic sm i-feather"></span>Легкий день</a>
      <a href="E18-Pause.dc.html" class="key light" style="flex: 1; min-height: 52px; font-size: 16px"><span class="ic sm i-pause"></span>Пауза</a>
    </div>
    <a href="E16-Repair.dc.html" class="ghost" style="align-self: center; margin: 8px 0 20px; color: #2F4FB5">Що буде, якщо пропустити день</a>
  </div>
  <dc-import name="TabBar" active="progress" hint-size="390px,84px"></dc-import>
</div>''',css='''
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding-top:18px;padding-bottom:18px}
.stats>div{display:flex;flex-direction:column;gap:2px;padding-left:14px;border-left:1.5px solid var(--line)}
.stats>div:first-child{padding-left:0;border-left:0}
.stats .num{font-size:34px;line-height:40px}
.cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px 0;justify-items:center;margin-top:6px}
.wd{font:600 12px/16px var(--text);color:var(--ink-2);padding-bottom:4px}
.cell{width:42px;height:42px;border-radius:21px;display:flex;align-items:center;justify-content:center;font:600 15px/20px var(--text);color:var(--ink-2);box-sizing:border-box}
.cell.ok{background:var(--beam);color:var(--ink)}
.cell.light{background:var(--lav);color:var(--lav-ink);border:2px solid var(--lav-ink)}
.cell.fix{background:var(--beam-soft);color:var(--ink);border:2px dashed var(--beam-edge)}
.cell.pause{background:#E6E9EE;border-radius:12px;color:var(--ink-2)}
.cell.today{border:2.5px solid var(--ink);color:var(--ink);font-weight:700}
.cell.no{color:var(--ink-2);font-weight:500}
.cell.future{color:#6B7385;font-weight:400}
.cell.empty{visibility:hidden}
.legend{display:flex;flex-wrap:wrap;gap:10px 16px;margin-top:14px}
.legend span{display:flex;align-items:center;gap:6px;font:500 13px/18px var(--text);color:var(--ink-2)}
.legend .cell{width:18px;height:18px;border-radius:9px}
.legend .cell.pause{border-radius:5px}
''',js='''
class Component extends DCLogic {
  renderVals() {
    const st = { 1:'ok',2:'ok',3:'light',4:'ok',5:'no',6:'ok',7:'no',8:'ok',9:'ok',10:'ok',11:'pause',12:'ok',13:'no',
      14:'ok',15:'ok',16:'ok',17:'light',18:'ok',19:'ok',20:'fix',21:'ok',22:'light',23:'ok',24:'ok',25:'ok',26:'today' };
    const names = { ok: 'зараховано', light: 'легкий день', fix: 'залатано', pause: 'пауза', no: 'не зараховано', today: 'сьогодні', future: 'ще попереду' };
    const counted = (k) => k === 'ok' || k === 'light' || k === 'fix';
    let streak = 0;
    for (let d = 25; d >= 1; d--) { if (st[d] === 'pause') continue; if (counted(st[d])) streak++; else break; }
    const month = Object.values(st).filter(counted).length;
    const cells = [{ k: 'empty', n: '', aria: '' }];
    for (let d = 1; d <= 31; d++) { const k = st[d] || 'future'; cells.push({ k, n: d, aria: d + ' грудня, ' + names[k] }); }
    while (cells.length % 7) cells.push({ k: 'empty', n: '', aria: '' });
    return { cells, streak, month };
  }
}''')

write('E16-Repair.dc.html','E-16 Латка на пропущений день','''
<div class="scr" style="background: #9AA3B5">
  <div style="flex: 1"></div>
  <section class="sheet" role="dialog" aria-label="Залатати вчорашній день">
    <span class="grab" aria-hidden="true"></span>
    <div class="row" style="gap: 10px; justify-content: center; padding-top: 8px" role="img" aria-label="24 грудня зараховано, 25 пропущено, 26 сьогодні">
      <span class="dd ok">24</span><span class="link"></span><span class="dd miss">25</span><span class="link"></span><span class="dd today">26</span>
    </div>
    <h1 class="d2" style="text-align: center; margin-top: 20px">Учора не склалося. Це можна залатати</h1>
    <p class="lead" style="text-align: center; margin-top: 10px">Зроби сьогодні на одну справу більше — <b style="color: #131B2E">4 замість 3</b>. Тоді вчорашній день зарахується, і твої 12 днів поспіль залишаться.</p>
    <div class="list" style="margin-top: 14px">
      <div class="li" style="min-height: 52px"><span class="ic i-clock" style="color: #4A5468"></span><span class="grow">Встигнути до ранку</span></div>
      <div class="li" style="min-height: 52px"><span class="ic i-calendar-check" style="color: #4A5468"></span><span class="grow">Латати можна раз на тиждень</span></div>
      <div class="li" style="min-height: 52px"><span class="ic i-heart" style="color: #4A5468"></span><span class="grow">Не вийде — історія все одно лишиться з тобою</span></div>
    </div>
    <div class="stack" style="gap: 4px; margin-top: 16px">
      <a href="Main.dc.html" class="key beam">Залатати сьогодні</a>
      <a href="E15-Progress.dc.html" class="ghost mute">Не зараз</a>
    </div>
  </section>
</div>''',css='''
.sheet{background:var(--paper);border-radius:32px 32px 0 0;padding:10px 20px 24px;animation:rise .3s ease-out}
.grab{display:block;width:44px;height:5px;border-radius:3px;background:var(--line-2);margin:0 auto 10px}
.dd{width:56px;height:56px;border-radius:28px;display:flex;align-items:center;justify-content:center;font:600 18px/24px var(--display)}
.dd.ok{background:var(--beam)}
.dd.miss{border:2.5px dashed var(--beam-edge);background:var(--beam-soft)}
.dd.today{border:3px solid var(--ink)}
.link{width:18px;height:3px;border-radius:2px;background:var(--line-2)}
''')

write('E17-LightDay.dc.html','E-17 Легкий день','''
<div class="scr" style="background: #EFEBFA">
  <div class="top"><a href="E15-Progress.dc.html" class="icon-btn" aria-label="Закрити"><span class="ic i-x"></span></a></div>
  <div class="body">
    <div class="stack pad" style="gap: 14px">
      <span style="width: 64px; height: 64px; border-radius: 22px; background: #4F3F9A; color: #FFFFFF; display: flex; align-items: center; justify-content: center"><span class="ic lg i-feather"></span></span>
      <h1 class="d1">Легкий день</h1>
      <p class="lead" style="color: #3B3270">Сьогодні вистачить однієї справи. Дні поспіль не обірвуться, а нагадування буде лише одне.</p>
    </div>
    <section class="pad" style="padding-top: 22px">
      <p class="fl" id="oneL" style="font: 600 15px/20px Onest; margin: 0 0 10px">Яку одну залишити?</p>
      <div class="stack" role="radiogroup" aria-labelledby="oneL" style="gap: 8px">
        <sc-for list="{{tasks}}" as="t" hint-placeholder-count="3">
          <button class="choice lavc" role="radio" aria-checked="{{t.on}}" onClick="{{t.pick}}"><span class="ic {{t.icon}}"></span><span class="grow" style="font: 600 16px/22px Onest">{{t.label}}</span><span class="ic sm i-check rk"></span></button>
        </sc-for>
      </div>
    </section>
    <section class="pad" style="padding-top: 20px; padding-bottom: 16px">
      <label for="why" style="font: 600 15px/20px Onest">Що заважає? <span class="xs" style="font-weight: 500">Можна не писати</span></label>
      <textarea id="why" rows="2" placeholder="Наприклад: болить голова" style="width: 100%; margin-top: 8px; border-radius: 16px; border: 2px solid #C9C0EA; background: #FFFFFF; padding: 12px 14px; font: 500 16px/22px Onest; resize: none"></textarea>
      <p class="xs" style="margin-top: 8px; color: #4F3F9A">Цього тижня є ще один легкий день.</p>
    </section>
  </div>
  <div class="pad" style="padding-top: 10px; padding-bottom: 24px">
    <a href="Main.dc.html" class="key" style="width: 100%; background: #4F3F9A; box-shadow: 0 5px 0 #2E2466">Зробити день легким</a>
  </div>
</div>''',css='''
.lavc{border-color:#D8D1F2}
.lavc .rk{opacity:0}
.lavc[aria-checked="true"]{border-color:#4F3F9A;box-shadow:inset 0 0 0 1px #4F3F9A;background:#FFFFFF}
.lavc[aria-checked="true"] .rk{opacity:1;color:#4F3F9A}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { pick: 'eat' }; }
  renderVals() {
    const L = [['eat', 'Поїсти', 'i-bowl-food'], ['dishes', 'Помити посуд', 'i-fork-knife'], ['laundry', 'Розвісити прання', 'i-t-shirt']];
    return { tasks: L.map(([id, label, icon]) => ({ label, icon, on: this.state.pick === id, pick: () => this.setState({ pick: id }) })) };
  }
}''')

write('E18-Pause.dc.html','E-18 Пауза','''
<div class="scr">
  <div class="top"><a href="E15-Progress.dc.html" class="icon-btn" aria-label="Закрити"><span class="ic i-x"></span></a></div>
  <div class="body">
    <div class="stack pad" style="gap: 14px">
      <span style="width: 64px; height: 64px; border-radius: 22px; background: #E6E9EE; color: #131B2E; display: flex; align-items: center; justify-content: center"><span class="ic lg i-pause"></span></span>
      <h1 class="d1">Пауза</h1>
      <p class="lead">Хвороба, поїздка, важкий період — буває. На паузі дні не рахуються, а твої дні поспіль просто чекають.</p>
    </div>
    <section class="pad" style="padding-top: 26px">
      <div class="stepper">
        <button class="key light sq" onClick="{{minus}}" aria-label="Менше днів" disabled="{{minDis}}" style="opacity: {{minOp}}"><span class="ic i-minus"></span></button>
        <div class="stack" style="align-items: center" aria-live="polite"><span class="num" style="font-size: 56px; line-height: 60px">{{days}}</span><span class="t">{{word}}</span></div>
        <button class="key light sq" onClick="{{plus}}" aria-label="Більше днів" disabled="{{maxDis}}" style="opacity: {{maxOp}}"><span class="ic i-plus"></span></button>
      </div>
      <p class="s" style="text-align: center; margin-top: 10px">З сьогодні до {{until}}</p>
    </section>
    <ul class="stack pad" style="list-style: none; margin: 0; gap: 14px; padding-top: 26px; padding-bottom: 16px">
      <li class="row" style="gap: 14px; align-items: flex-start"><span class="ic i-bell-slash" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Нагадування вимкнуться і самі повернуться</span></li>
      <li class="row" style="gap: 14px; align-items: flex-start"><span class="ic i-film-strip" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Серіал почекає — серія вийде, коли повернешся</span></li>
      <li class="row" style="gap: 14px; align-items: flex-start"><span class="ic i-check-circle" style="color: #4A5468"></span><span class="s" style="color: #131B2E">Відмічати справи можна й на паузі, якщо захочеш</span></li>
    </ul>
  </div>
  <div class="pad" style="padding-top: 10px; padding-bottom: 24px">
    <a href="E15-Progress.dc.html" class="key" style="width: 100%">Поставити на паузу</a>
  </div>
</div>''',css='''
.stepper{display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:24px;padding:16px;border:1.5px solid var(--line)}
.sq{width:60px;min-height:60px;padding:0}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { d: 3 }; }
  renderVals() {
    const d = this.state.d;
    const word = d === 1 ? 'день' : (d >= 2 && d <= 4 ? 'дні' : 'днів');
    const months = ['січня', 'лютого', 'березня', 'квітня', 'травня', 'червня', 'липня', 'серпня', 'вересня', 'жовтня', 'листопада', 'грудня'];
    const end = new Date(2026, 11, 26 + d - 1);
    return { days: d, word, until: end.getDate() + ' ' + months[end.getMonth()] + ' включно',
      minDis: d <= 1, maxDis: d >= 14, minOp: d <= 1 ? 0.4 : 1, maxOp: d >= 14 ? 0.4 : 1,
      minus: () => this.setState({ d: Math.max(1, d - 1) }), plus: () => this.setState({ d: Math.min(14, d + 1) }) };
  }
}''')
