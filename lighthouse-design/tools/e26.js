  constructor(p) { super(p); this.state = { v: 0 }; }
  renderVals() {
    const D = this.day(), T = this.tasks(), goal = D.goal, k = D.n;
    const lunch = D.ids.filter((id) => T[id].mo === 'lunch');
    const nowId = lunch.find((id) => !D.done[id] && !D.parked[id]);
    const C = 2 * Math.PI * 26, frac = D.pause ? 0 : Math.min(k / goal, 1);
    const dw = (x) => x % 10 === 1 && x % 100 !== 11 ? 'день' : ([2, 3, 4].includes(x % 10) && ![12, 13, 14].includes(x % 100) ? 'дні' : 'днів');
    const shown = Math.min(k, goal);
    return { cnt: shown, goal, cntShow: shown + ' з ' + goal, cntLock: shown + '/' + goal,
      dots: Array.from({ length: goal }, (_, i) => ({ c: i < k ? 'on' : '' })),
      nowLine: nowId ? 'Зараз: ' + T[nowId].low : D.counted ? 'День зараховано' : 'Обід позаду',
      streak: D.m === 'перший день' ? 'День 1' : D.streak + ' ' + dw(D.streak),
      ring: (C * frac).toFixed(1) + ' ' + C.toFixed(1),
      lockLine: D.pause ? 'Пауза до ' + D.pauseEnd : D.counted ? 'Сцену дня додано' : 'Ще ' + D.left + ' до сцени дня',
      rows: lunch.map((id) => ({ t: T[id].title, on: !!D.done[id], c: D.done[id] ? 'on' : '', toggle: () => { this.mark(id, D.done[id] ? '' : '13:41'); this.setState({ v: this.state.v + 1 }); } })) };
  }
}
