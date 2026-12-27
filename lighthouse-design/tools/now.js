  constructor(p) { super(p); this.state = this.initial(); this.t = null; this.nt = null; }
  scope() {
    const D = this.day(), T = this.tasks();
    if (D.m === 'легкий день') return [D.light];
    return D.ids.filter((id) => T[id] && T[id].mo === 'lunch');
  }
  initial() {
    const D = this.day(), all = this.scope().filter((id) => !D.parked[id]);
    return { all, queue: all.filter((id) => !D.done[id]), deferred: [], p: 0, step: 0, note: '', last: null };
  }
  componentWillUnmount() { clearInterval(this.t); clearTimeout(this.nt); }
  renderVals() {
    const T = this.tasks(), D = this.day(), m = D.m;
    const s = this.state, all = s.all;
    const cur = s.queue[0];
    const left = s.queue.reduce((a, id) => a + T[id].mins, 0);
    const note = (text) => { clearTimeout(this.nt); this.nt = setTimeout(() => this.setState({ note: '', last: null }), 5000); return text; };
    const snap = (kind) => ({ kind, id: this.state.queue[0], queue: this.state.queue.slice(), deferred: this.state.deferred.slice() });
    const finish = () => {
      clearInterval(this.t);
      const st = this.state;
      if (!st.queue.length) return;
      if (navigator.vibrate) navigator.vibrate(30);
      const last = snap('done');
      this.mark(st.queue[0], '13:41');
      const k = this.day().n;
      this.setState({ queue: st.queue.slice(1), p: 0, step: st.step + 1, last, note: note(this.fireText(k, m)) });
    };
    const start = () => {
      const t0 = Date.now(); clearInterval(this.t);
      this.t = setInterval(() => { const p = Math.min((Date.now() - t0) / 800, 1); if (p >= 1) finish(); else this.setState({ p }); }, 30);
    };
    const stop = () => { clearInterval(this.t); if (this.state.p < 1 && this.state.p > 0) this.setState({ p: 0 }); };
    const click = (e) => { if (e && e.detail === 0) finish(); };
    const undo = () => {
      const st = this.state, L = st.last; if (!L) return; clearTimeout(this.nt);
      if (L.kind === 'done') this.mark(L.id, '');
      if (L.kind === 'skip') this.park(L.id, null);
      this.setState({ queue: L.queue, deferred: L.deferred, all: L.kind === 'skip' ? st.all.concat(st.all.includes(L.id) ? [] : [L.id]) : st.all, last: null, note: '', step: st.step + 1 });
    };
    const later = () => {
      const last = snap('later');
      if (s.queue.length < 2) { this.setState({ queue: [], deferred: s.deferred.concat(cur), step: s.step + 1, last, note: note('«' + T[cur].title + '» лишається у списку') }); return; }
      this.setState({ queue: s.queue.slice(1).concat(cur), deferred: s.deferred.concat(cur), step: s.step + 1, last, note: note('«' + T[cur].title + '» тепер в кінці черги') });
    };
    const skip = () => { const last = snap('skip'); this.park(cur, 'skip'); this.setState({ queue: s.queue.slice(1), step: s.step + 1, last, note: note(m === 'пауза' ? 'Добре, сьогодні без неї' : 'Добре, сьогодні без неї. Дні поспіль не постраждають') }); };
    const skipped = all.filter((id) => D.parked[id] === 'skip');
    const lamps = all.filter((id) => !skipped.includes(id)).map((id) => ({
      c: D.done[id] ? 'done' : id === cur ? 'cur' : s.deferred.includes(id) ? 'later' : ''
    }));
    const active = !!cur, c = active ? T[cur] : T[all[0] || 'eat'], nxt = s.queue[1];
    const d = all.filter((id) => D.done[id]).length, total = all.length - skipped.length;
    const waiting = all.filter((id) => !D.done[id] && !skipped.includes(id)).length;
    const word = (k) => k === 1 ? 'справа чекає' : 'справи чекають';
    const fw = (k) => k === 1 ? 'вогник' : 'вогники';
    const lightMode = m === 'легкий день';
    let finTitle, summary;
    if (d === 0) { finTitle = lightMode ? 'Сьогодні без цієї справи' : 'Сьогодні без обідніх справ'; summary = 'Так теж буває. Справи в списку, якщо захочеш повернутися.'; }
    else {
      finTitle = lightMode ? 'Легкий день зараховано' : 'Обід позаду';
      const tail = m === 'пауза' ? ' На паузі це просто бонус.' : D.counted ? ' День зараховано.' : ' До зарахованого дня ще ' + D.left + ' ' + fw(D.left) + '.';
      summary = 'Зроблено ' + d + (lightMode ? '.' : ' з ' + total + '.') + tail + (waiting && !lightMode ? ' Ще ' + waiting + ' ' + word(waiting) + ' у списку, без поспіху.' : '');
    }
    const holding = s.p > 0;
    const L = s.last;
    return {
      active, finished: !active, lamps, step: s.step,
      over: lightMode ? 'Легкий день · зараз' : 'Обід · зараз',
      lampsLabel: (lightMode ? 'Справа легкого дня' : 'Справи обіду') + ': зроблено ' + d + ' з ' + total,
      counter: active ? 'ще близько ' + left + ' хв' : '',
      title: c.title, mins: c.mins, icon: c.icon, hint: c.hint || '', photo: !!c.photo,
      lead: d === 0 ? (lightMode ? 'Лише одна справа' : 'Почнемо з першої') : 'Добре. Далі',
      holdLabel: holding ? 'Тримай…' : 'Утримуй, коли зроблено',
      next: s.note || (nxt ? 'Потім: ' + T[nxt].title.toLowerCase() : lightMode ? 'Більше сьогодні нічого не треба' : 'Це остання з обідніх'),
      noteColor: s.note ? '#FFFFFF' : '#9AA8C2',
      fill: Math.round(s.p * 100) + '%', down: holding ? 'down' : '',
      finTitle, summary, anyDone: d > 0, noneDone: d === 0, story: lightMode ? 'Ліна сьогодні теж відпочиває: читає на галереї маяка.' : 'Ліна пообідала на галереї маяка і помахала човну.',
      start, stop, click, later, skip, finish, undo, go: () => this.setCtx({ task: cur, from: 'now' }),
      lastDone: !cur && !!L, noLast: !(!cur && !!L), lastTitle: L && T[L.id] ? (L.kind === 'done' ? 'Скасувати «' + T[L.id].title + '»' : L.kind === 'skip' ? 'Повернути «' + T[L.id].title + '»' : 'Повернути «' + T[L.id].title + '» в чергу') : '',
      canUndo: !!L && !!s.note,
      reset: () => this.setState(this.initial())
    };
  }
}
