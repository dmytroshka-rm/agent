  constructor(p) { super(p); this.state = { v: 0 }; }
  renderVals() {
    const D = this.day(), T = this.tasks(), goal = D.goal, k = D.n, first = D.m === 'перший день', light = D.m === 'легкий день';
    const of = (mo) => D.ids.filter((id) => T[id].mo === mo);
    let mo = 'lunch', rowsIds = of('lunch');
    if (light) { mo = 'light'; rowsIds = D.ids.filter((id) => id === D.light || D.done[id]); }
    else if (!rowsIds.length) { mo = ['work', 'evening', 'any', 'morning'].find((x) => of(x).length) || 'lunch'; rowsIds = of(mo); }
    const MOL = { lunch: 'Обід · зараз', light: 'Легкий день', work: 'Після роботи', evening: 'Вечір · з 19:00', any: 'Будь-коли', morning: 'Ранок' };
    const nowId = rowsIds.find((id) => !D.done[id] && !D.parked[id]);
    const C = 2 * Math.PI * 26, frac = D.pause ? 0 : Math.min(k / goal, 1);
    const f = (x, a, b, c) => x % 10 === 1 && x % 100 !== 11 ? a : ([2, 3, 4].includes(x % 10) && ![12, 13, 14].includes(x % 100) ? b : c);
    const shown = Math.min(k, goal);
    const aria = D.pause ? 'пауза до ' + D.pauseEnd : shown + ' ' + f(shown, 'вогник', 'вогники', 'вогників') + ' з ' + goal;
    return { aria, goal, pause: D.pause, notPause: !D.pause,
      cntShow: D.pause ? 'Пауза' : shown + ' з ' + goal, cntLock: shown + '/' + goal,
      dots: D.pause ? [] : Array.from({ length: goal }, (_, i) => ({ c: i < k ? 'on' : '' })),
      nowLine: D.pause ? 'до ' + D.pauseEnd : nowId ? 'Зараз: ' + T[nowId].low : D.counted ? 'День зараховано' : 'Усе на зараз зроблено',
      head: MOL[mo],
      streak: first ? 'День 1' : D.pause ? 'чекають' : D.streak + ' ' + f(D.streak, 'день', 'дні', 'днів'),
      ring: (C * frac).toFixed(1) + ' ' + C.toFixed(1),
      lockTitle: D.pause ? 'Серіал чекає' : first ? 'Перша серія · 3 січня' : 'Нова серія · неділя',
      lockLine: D.pause ? 'Пауза до ' + D.pauseEnd : D.counted ? 'Сцену дня додано' : 'Ще ' + D.left + ' до сцени дня',
      rows: rowsIds.map((id) => ({ t: T[id].title, on: !!D.done[id], c: D.done[id] ? 'on' : '', toggle: () => { this.mark(id, D.done[id] ? '' : '13:41'); this.setState({ v: this.state.v + 1 }); } })) };
  }
}
