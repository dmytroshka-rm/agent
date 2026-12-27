from dc import *
HOLD_JS='''
    const finish = () => { clearInterval(this.t); if (navigator.vibrate) navigator.vibrate(30); this.setState({ done: true, p: 0 }); };
    const reduce = typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;
    const start = () => {
      if (this.state.done) { this.setState({ done: false }); return; }
      if (reduce) { finish(); return; }
      const t0 = Date.now(); clearInterval(this.t);
      this.t = setInterval(() => { const p = Math.min((Date.now() - t0) / 800, 1); if (p >= 1) finish(); else this.setState({ p }); }, 30);
    };
    const stop = () => { clearInterval(this.t); if (!this.state.done) this.setState({ p: 0 }); };
    const key = (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (this.state.done) this.setState({ done: false }); else finish(); } };
'''
HOLD_CSS='''
.hold{position:relative;overflow:hidden;width:100%;min-height:72px;font-size:18px}
.hold .fill{position:absolute;left:0;top:0;bottom:0;background:#2E4372}
.hold.beam .fill{background:#F5A800}
.hold .lbl{position:relative;display:flex;align-items:center;gap:10px}
'''
# E04 Task
write('E04-Task.dc.html','E-04 Картка справи',f'''
<div class="scr">
  <div class="top">
    <a href="Main.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a>
    <a href="E08-Editor.dc.html" class="icon-btn" aria-label="Змінити справу"><span class="ic i-pencil-simple"></span></a>
  </div>
  <div class="body">
    <div class="stack pad" style="gap: 16px; padding-top: 4px">
      <span style="width: 72px; height: 72px; border-radius: 24px; background: #1B2A4A; color: #FFC93C; display: flex; align-items: center; justify-content: center"><span class="ic lg i-cooking-pot"></span></span>
      <div class="stack" style="gap: 6px">
        <h1 class="d1">Помити посуд</h1>
        <p class="s">Увечері, з 19:00 · ≈ 15 хв</p>
      </div>
    </div>
    <section class="pad" style="padding-top: 26px">
      <h2 class="over" style="margin-bottom: 4px">Якщо важко почати — по кроку</h2>
      <div class="list">
        <sc-for list="{{{{steps}}}}" as="s" hint-placeholder-count="4">
          <button class="li tap" onClick="{{{{s.toggle}}}}" aria-pressed="{{{{s.on}}}}" style="min-height: 56px; gap: 14px">
            <span class="mini {{{{s.c}}}}"><span class="ic sm i-check"></span></span>
            <span class="{{{{s.tc}}}}" style="font: 500 16px/22px Onest">{{{{s.label}}}}</span>
          </button>
        </sc-for>
      </div>
    </section>
  </div>
  <div class="stack pad" style="gap: 10px; padding-top: 14px; padding-bottom: 20px">
    <button class="key hold {{{{holdCls}}}}" onPointerDown="{{{{start}}}}" onPointerUp="{{{{stop}}}}" onPointerLeave="{{{{stop}}}}" onKeyDown="{{{{key}}}}" aria-label="{{{{holdAria}}}}">
      <span class="fill" style="width: {{{{fill}}}}"></span>
      <span class="lbl"><span class="ic {{{{holdIcon}}}}"></span>{{{{holdLabel}}}}</span>
    </button>
    <div class="row" style="gap: 10px">
      <a href="E05-Camera.dc.html" class="key light" style="flex: 1; min-height: 52px; font-size: 16px"><span class="ic sm i-camera"></span>Показати фото</a>
      <a href="E07-Timer.dc.html" class="key light" style="flex: 1; min-height: 52px; font-size: 16px"><span class="ic sm i-timer"></span>Лише 2 хв</a>
    </div>
    <div class="row" style="justify-content: space-between">
      <button class="ghost mute" style="padding: 0 10px">Перенести</button>
      <a href="E17-LightDay.dc.html" class="ghost mute" style="padding: 0 10px">Легкий день</a>
      <button class="ghost mute" style="padding: 0 10px">Не сьогодні</button>
    </div>
  </div>
</div>''',css=HOLD_CSS+'''
.mini{width:30px;height:30px;border-radius:10px;border:2.5px solid var(--line-2);display:flex;align-items:center;justify-content:center;flex:none;color:var(--ink);background:#fff}
.mini .ic{opacity:0}
.mini.on{background:var(--beam);border-color:var(--ink)}
.mini.on .ic{opacity:1}
.struck{color:var(--ink-2);text-decoration:line-through;text-decoration-thickness:1.5px}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { st: { 0: true }, done: false, p: 0 }; this.t = null; }
  componentWillUnmount() { clearInterval(this.t); }
  renderVals() {''' + HOLD_JS + '''
    const labels = ['Зібрати посуд у раковину', 'Замочити сковорідку в гарячій воді', 'Помити чашки й тарілки', 'Витерти стіл — і все'];
    const st = this.state.st;
    const steps = labels.map((label, i) => ({ label, on: !!st[i], c: st[i] ? 'on' : '', tc: st[i] ? 'struck' : '', toggle: () => this.setState({ st: { ...st, [i]: !st[i] } }) }));
    const d = this.state.done;
    return { steps, start, stop, key,
      fill: Math.round(this.state.p * 100) + '%',
      holdCls: d ? 'beam down' : '',
      holdIcon: d ? 'i-check' : 'i-hand-tap',
      holdLabel: d ? 'Зроблено! Вогник є' : 'Утримуй, коли зроблено',
      holdAria: d ? 'Зроблено. Натисни, щоб скасувати' : 'Зроблено: утримуй кнопку' };
  }
}''')

# E05 Camera
write('E05-Camera.dc.html','E-05 Камера','''
<div class="scr dark" style="background: #0E1626">
  <div class="cam">
    <span class="blob" style="left: -40px; top: 120px; width: 260px; height: 200px; background: #3B4B66"></span>
    <span class="blob" style="right: -60px; top: 260px; width: 280px; height: 240px; background: #56657F"></span>
    <span class="blob" style="left: 40px; bottom: 120px; width: 300px; height: 160px; background: #2B3A55"></span>
    <div class="frame"><i class="c1"></i><i class="c2"></i><i class="c3"></i><i class="c4"></i></div>
  </div>
  <div class="row" style="position: relative; justify-content: space-between; padding: 12px 12px 0">
    <a href="E04-Task.dc.html" class="icon-btn" aria-label="Закрити камеру" style="background: rgba(14,22,38,.55)"><span class="ic i-x"></span></a>
    <span class="pill" style="background: rgba(14,22,38,.6); border-color: transparent">Помити посуд</span>
    <span style="width: 48px"></span>
  </div>
  <div class="stack" style="position: relative; margin-top: auto; padding: 0 24px 28px; gap: 18px; align-items: center; text-align: center; background: linear-gradient(180deg, rgba(14,22,38,0), #0E1626 34%)">
    <div class="stack" style="gap: 6px; padding-top: 40px">
      <p class="t" style="font-weight: 600">Покажи чисту раковину або сушарку</p>
      <p class="s">Тільки свіже фото. Я подивлюсь — і одразу його видалю.</p>
    </div>
    <div class="row" style="width: 100%; justify-content: space-between; align-items: center">
      <a href="Main.dc.html" class="ghost" style="width: 96px; padding: 0">Без фото</a>
      <a href="E06-Result.dc.html" class="shutter" aria-label="Сфотографувати"><span></span></a>
      <span style="width: 96px"></span>
    </div>
  </div>
</div>''',css='''
.cam{position:absolute;inset:0;overflow:hidden;filter:blur(18px)}
.cam .blob{position:absolute;border-radius:50%}
.frame{position:absolute;left:44px;right:44px;top:190px;height:340px;filter:none}
.frame i{position:absolute;width:36px;height:36px;border:4px solid #FFC93C}
.frame .c1{left:0;top:0;border-right:0;border-bottom:0;border-radius:14px 0 0 0}
.frame .c2{right:0;top:0;border-left:0;border-bottom:0;border-radius:0 14px 0 0}
.frame .c3{left:0;bottom:0;border-right:0;border-top:0;border-radius:0 0 0 14px}
.frame .c4{right:0;bottom:0;border-left:0;border-top:0;border-radius:0 0 14px 0}
.shutter{width:84px;height:84px;border-radius:42px;border:5px solid #FFFFFF;display:flex;align-items:center;justify-content:center}
.shutter span{width:64px;height:64px;border-radius:32px;background:#FFFFFF;transition:transform .08s}
.shutter:active span{transform:scale(.9)}
.shutter:focus-visible{outline:3px solid #FFC93C;outline-offset:4px}
''')
