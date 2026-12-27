from dc import *
write('E06-Result.dc.html','E-06 Результат перевірки','''
<div class="scr dark">
  <div class="row" style="justify-content: center; padding: 18px 20px 0; gap: 8px">
    <span class="ic sm i-shield-check" style="color: #9AA8C2"></span><span class="xs">{{privacy}}</span>
  </div>
  <div class="stack" style="flex: 1; align-items: center; justify-content: center; text-align: center; padding: 0 28px; gap: 18px">
    <div class="halo {{halo}}"><span class="badge {{badge}}"><span class="ic xl {{icon}}"></span></span></div>
    <h1 class="d1">{{title}}</h1>
    <p class="lead">{{comment}}</p>
    <sc-if value="{{story}}" hint-placeholder-val="{{true}}">
      <div class="row" style="gap: 12px; text-align: left; background: #243760; border-radius: 20px; padding: 14px 16px">
        <span class="ic i-lighthouse" style="color: #FFC93C"></span>
        <span class="s" style="color: #FFFFFF">На маяку засвітилось ще одне вікно. Ліна помітила світло з берега.</span>
      </div>
    </sc-if>
  </div>
  <div class="stack pad" style="gap: 6px; padding-bottom: 28px">
    <a href="{{primaryHref}}" class="key {{primaryCls}}">{{primary}}</a>
    <sc-if value="{{trust}}" hint-placeholder-val="{{false}}"><a href="Main.dc.html" class="ghost">Я це зробив — зарахувати</a></sc-if>
  </div>
</div>''',css='''
.halo{width:200px;height:200px;border-radius:100px;display:flex;align-items:center;justify-content:center}
.halo.lit{background:radial-gradient(circle,rgba(255,201,60,.42) 0,rgba(255,201,60,0) 70%);animation:beam .8s ease-out}
.badge{width:108px;height:108px;border-radius:36px;display:flex;align-items:center;justify-content:center;animation:pop .45s ease-out}
.badge.beam{background:var(--beam);color:var(--ink)}
.badge.calm{background:#243760;color:#C9D2E3}
''',props={"outcome":{"editor":"enum","options":["ok","unsure","no","offline"],"default":"ok"}},js='''
class Component extends DCLogic {
  renderVals() {
    const o = this.props.outcome ?? 'ok';
    const V = {
      ok: { title: 'Зараховано!', comment: 'Чотири чисті тарілки на сушарці. Ось це вечір.', icon: 'i-check', badge: 'beam', halo: 'lit', story: true, primary: 'Далі', primaryCls: 'beam', href: 'Main.dc.html', trust: false, privacy: 'Фото вже видалено' },
      unsure: { title: 'Зараховано', comment: 'Схоже на кухню, але посуд погано видно. Наступного разу — трохи ближче. Справа все одно твоя.', icon: 'i-check', badge: 'beam', halo: 'lit', story: true, primary: 'Далі', primaryCls: 'beam', href: 'Main.dc.html', trust: false, privacy: 'Фото вже видалено' },
      no: { title: 'Не розгледів посуд', comment: 'На фото, здається, екран. Спробуй ще раз — або просто скажи, що зробив.', icon: 'i-camera', badge: 'calm', halo: '', story: false, primary: 'Сфотографувати ще раз', primaryCls: 'light', href: 'E05-Camera.dc.html', trust: true, privacy: 'Фото вже видалено' },
      offline: { title: 'Зараховано', comment: 'Інтернету немає, тож фото я не перевіряю і не зберігаю. Вірю на слово.', icon: 'i-wifi-slash', badge: 'calm', halo: '', story: true, primary: 'Далі', primaryCls: 'beam', href: 'Main.dc.html', trust: false, privacy: 'Без інтернету · фото не збережено' }
    }[o];
    return { ...V, primaryHref: V.href };
  }
}''')

write('E07-Timer.dc.html','E-07 Таймер 2 хвилини','''
<div class="scr dark">
  <div class="top">
    <a href="E04-Task.dc.html" class="icon-btn" aria-label="Закрити"><span class="ic i-x"></span></a>
    <span class="title">Помити посуд</span>
    <span style="width: 48px"></span>
  </div>
  <div class="stack" style="flex: 1; align-items: center; justify-content: center; gap: 30px; padding: 0 24px; text-align: center">
    <div class="stack" style="gap: 10px">
      <h1 class="d2">{{head}}</h1>
      <p class="lead">{{text}}</p>
    </div>
    <div class="dial" role="timer" aria-label="Лишилось {{label}}">
      <svg aria-hidden="true" width="248" height="248" viewBox="0 0 248 248"><circle cx="124" cy="124" r="108" fill="none" stroke="#243760" stroke-width="18"></circle><circle cx="124" cy="124" r="108" fill="none" stroke="#FFC93C" stroke-width="18" stroke-linecap="round" stroke-dasharray="{{dash}}" transform="rotate(-90 124 124)"></circle></svg>
      <div class="stack" style="position: absolute; inset: 0; align-items: center; justify-content: center; gap: 2px">
        <span class="num" style="font-size: 56px; line-height: 60px">{{label}}</span>
        <span class="xs">{{sub}}</span>
      </div>
    </div>
  </div>
  <div class="stack pad" style="gap: 6px; padding-bottom: 28px">
    <button class="key {{btnCls}}" onClick="{{toggle}}">{{btn}}</button>
    <a href="Main.dc.html" class="ghost">Я вже закінчив</a>
  </div>
</div>''',css='.dial{position:relative;width:248px;height:248px}',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { left: 120, run: false }; this.t = null; }
  componentWillUnmount() { clearInterval(this.t); }
  tick() {
    clearInterval(this.t);
    this.t = setInterval(() => {
      const l = this.state.left - 1;
      if (l <= 0) { clearInterval(this.t); if (navigator.vibrate) navigator.vibrate([30, 60, 30]); this.setState({ left: 0, run: false }); }
      else this.setState({ left: l });
    }, 1000);
  }
  renderVals() {
    const { left, run } = this.state;
    const C = 2 * Math.PI * 108;
    const toggle = () => {
      if (left === 0) { this.setState({ left: 300, run: true }); this.tick(); return; }
      if (run) { clearInterval(this.t); this.setState({ run: false }); } else { this.setState({ run: true }); this.tick(); }
    };
    const total = left > 120 ? 300 : 120;
    const fin = left === 0;
    return { toggle,
      head: fin ? 'Ти почав. Це перемога' : 'Лише 2 хвилини',
      text: fin ? 'Можна зупинитись тут — початок уже рахується. Або ще трохи?' : 'Потім можна зупинитись: почати — це вже половина.',
      label: Math.floor(left / 60) + ':' + String(left % 60).padStart(2, '0'),
      dash: (C * (1 - left / total)).toFixed(1) + ' ' + C.toFixed(1),
      sub: fin ? 'готово' : (run ? 'іде' : 'на паузі'),
      btn: fin ? 'Ще 5 хвилин' : (run ? 'Пауза' : (left === 120 ? 'Почати' : 'Продовжити')),
      btnCls: run ? 'light' : 'beam' };
  }
}''')
