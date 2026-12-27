  constructor(props) {
    super(props);
    this.state = { v: 0, hold: null, p: 0, toast: null, all: false };
    this.t = null; this.tt = null;
  }
  componentWillUnmount() { clearInterval(this.t); clearTimeout(this.tt); }
  renderVals() {
    const pd = this.props.day, propMode = pd && pd !== 'як зараз' ? pd : null;
    const m = propMode || this.mode();
    const T = this.tasks();
    const s = this.state;
    const D = this.day(m), done = D.done;
    const light = m === 'легкий день', pause = m === 'пауза', patch = m === 'латаю вчора', first = m === 'перший день', missed = m === 'вчора пропущено';
    const bump = () => this.setState({ v: this.state.v + 1 });
    const persist = () => { if (propMode && this.ctx().day !== propMode) this.setCtx({ day: propMode }); };
    const MO = [['morning', 'Після пробудження', 'з 10:00', 'i-sun-horizon'], ['lunch', 'Обід', 'з 13:30', 'i-fork-knife'], ['evening', 'Вечір', 'з 19:00', 'i-moon']];
    let ids = D.ids;
    if (light && !s.all) ids = [D.light];
    const word = (k) => k % 10 === 1 && k % 100 !== 11 ? 'вогник' : ([2, 3, 4].includes(k % 10) && ![12, 13, 14].includes(k % 100) ? 'вогники' : 'вогників');
    const show = (toast) => { clearTimeout(this.tt); this.setState({ toast }); this.tt = setTimeout(() => this.setState({ toast: null }), 5000); };
    const finish = (id) => {
      clearInterval(this.t);
      if (navigator.vibrate) navigator.vibrate(30);
      persist(); this.mark(id, '13:41'); this.park(id, null);
      const k = this.day(m).n;
      this.setState({ hold: null, p: 0, v: this.state.v + 1 });
      show({ id, text: this.fireText(k, m), dot: '#FFC93C', act: 'Скасувати' });
    };
    const stop = () => { clearInterval(this.t); if (this.state.hold) this.setState({ hold: null, p: 0 }); };
    const groups = MO.map(([mo, title, time, icon]) => ({ title, time, icon, now: mo === 'lunch', tasks: ids.filter((id) => T[id] && T[id].mo === mo).map((id) => {
      const t = T[id], d = !!done[id], holding = s.hold === id, pk = D.parked[id];
      const doneToast = () => show({ id, text: '«' + t.title + '» уже зроблено', dot: '#C9D2E3', act: 'Зняти відмітку' });
      return { id, title: t.title, icon: t.icon, done: d, notDone: !d, photo: !!t.photo && !d && !pk, on: d ? 'on' : '', tc: d || pk ? 'done-t' : '',
        isParked: !!pk && !d, down: holding ? 'down' : '', fill: holding ? Math.round(s.p * 100) + '%' : '0%',
        meta: holding ? 'Утримуй…' : d ? 'Зроблено о ' + done[id] : pk === 'skip' ? 'Сьогодні без неї' : pk === 'postpone' ? 'Перенесено на завтра' : t.mins + ' хв',
        mark: () => finish(id),
        unpark: () => { persist(); this.park(id, null); bump(); },
        open: () => { persist(); this.setCtx({ task: id, from: 'main' }); }, cam: () => { persist(); this.setCtx({ task: id, from: 'main' }); },
        start: () => {
          if (d) return;
          const t0 = Date.now(); clearInterval(this.t);
          this.setState({ hold: id, p: 0 });
          this.t = setInterval(() => { const p = Math.min((Date.now() - t0) / 800, 1); if (p >= 1) finish(id); else this.setState({ p }); }, 30);
        },
        click: (e) => { if (d) { doneToast(); return; } if (e && e.detail === 0) finish(id); } };
    }) })).filter((g) => g.tasks.length);
    const undo = () => { const id = s.toast && s.toast.id; clearTimeout(this.tt); persist(); this.mark(id, ''); this.setState({ toast: null, v: this.state.v + 1 }); };
    const n = D.n, goal = D.goal, left = D.left, counted = D.counted;
    const frac = pause ? 0 : Math.min(n / goal, 1);
    let epTitle = 'У неділю нова серія', epSub;
    if (first) { epTitle = 'Перша серія вийде 3 січня'; epSub = 'Кожен зарахований день стане в ній сценою'; }
    else if (pause) { epTitle = 'Серіал чекає'; epSub = 'Нова серія вийде, коли повернешся'; }
    else epSub = counted ? 'Сцену дня додано · 6 сцен з 7' : 'Сцена дня з’явиться після ' + (goal === 1 ? 'першого' : 'третього') + ' вогника';
    const dw = (k) => k % 10 === 1 && k % 100 !== 11 ? 'день' : ([2, 3, 4].includes(k % 10) && ![12, 13, 14].includes(k % 100) ? 'дні' : 'днів');
    const pill = first ? 'День 1' : light ? 'Легкий день' : pause ? 'Пауза до ' + D.pauseEnd : patch && !D.patched ? 'Латаю 25 грудня' : D.streak + ' ' + dw(D.streak) + ' поспіль';
    const pillIcon = first ? 'i-sparkle' : light ? 'i-feather' : pause ? 'i-pause' : patch && !D.patched ? 'i-bandaids' : 'i-flame';
    const lav = light || pause;
    let headline, sub;
    if (pause) { headline = 'Ти на паузі'; sub = 'Дні не рахуються. Справи тут, якщо захочеш'; }
    else if (patch) {
      if (n < 3) { headline = 'Ще ' + (3 - n) + ' ' + word(3 - n); sub = 'Тоді сьогодні зараховано, а четвертий залатає 25 грудня'; }
      else if (n === 3) { headline = 'Сьогодні зараховано'; sub = 'Ще 1 вогник, і 25 грудня теж'; }
      else { headline = 'Готово'; sub = 'Обидва дні зараховано, дні поспіль не обірвалися'; }
    }
    else if (left > 0) { headline = 'Ще ' + left + ' ' + word(left); sub = first ? 'Сьогодні перший день. Набери 3, і маяк засвітиться' : light ? 'Сьогодні досить однієї справи' : 'до зарахованого дня'; }
    else { headline = 'Готово'; sub = light ? 'Легкий день зараховано. Відпочивай' : 'День зараховано, маяк світить. Решта за бажанням'; }
    const hiddenN = D.ids.length - 1;
    const pw = (k) => k % 10 === 1 && k % 100 !== 11 ? 'справа повернеться' : ([2, 3, 4].includes(k % 10) && ![12, 13, 14].includes(k % 100) ? 'справи повернуться' : 'справ повернуться');
    return {
      groups, goal, stop, undo, persist,
      hidden: light && !s.all, hiddenN: hiddenN + ' ' + pw(hiddenN) + ' завтра. Якщо захочеш, вони тут',
      showAll: () => this.setState({ all: true }),
      missedBanner: missed,
      canEndMode: light || pause, endModeLabel: pause ? 'Завершити паузу' : 'Повернути звичайний день',
      endMode: () => { this.setCtx({ day: 'звичайний' }); this.setState({ all: false, v: this.state.v + 1 }); },
      addTask: () => { persist(); this.setCtx({ editor: 'new' }); this.setRet('templates', 'Main.dc.html'); },
      crisis: () => { persist(); this.setRet('crisis', 'Main.dc.html'); },
      w1: frac >= 1 / 3 - 0.001 ? 'on' : '', w2: frac >= 2 / 3 - 0.001 ? 'on' : '', w3: frac >= 0.999 ? 'on' : '',
      lamp: frac >= 0.999 ? 'on' : '', complete: frac >= 0.999,
      lhLabel: pause ? 'на паузі' : frac >= 0.999 ? 'світить, день зараховано' : 'засвічено ' + Math.min(n, goal) + ' з ' + goal,
      headline, sub, pill, pillIcon,
      pillCls: lav ? 'lavp' : '',
      pillStyle: lav ? '' : 'background: #243760; border-color: #2E4372; color: #FFFFFF',
      pillIconStyle: lav ? '' : first ? 'color: #C9D2E3' : 'color: #FFC93C',
      epTitle, epSub,
      showToast: !!s.toast, toast: s.toast ? s.toast.text : '', toastDot: s.toast ? s.toast.dot : '#FFC93C', canUndo: !!s.toast, actLabel: s.toast ? s.toast.act : 'Скасувати'
    };
  }
}
