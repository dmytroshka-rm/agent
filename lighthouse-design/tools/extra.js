  mode() { return this.ctx().day || 'звичайний'; }
  dayIds(m) { const c = this.ctx(); const T = this.tasks(); if (m === 'перший день') { const ch = (c.chosen || []).filter((k) => T[k]); return ch.length ? ch : ['shower', 'socks', 'eat', 'dishes', 'laundry']; } return ['shower', 'socks', 'eat', 'water', 'air', 'dishes', 'laundry']; }
  dayDone(m) { const base = (m === 'перший день' || m === 'легкий день') ? {} : { shower: '10:12', socks: '10:20' }; const c = this.ctx().counted || {}; const d = { ...base }; Object.keys(c).forEach((k) => { if (c[k]) d[k] = c[k]; else delete d[k]; }); return d; }
  day(m, extra) {
    m = m || this.mode(); const c = this.ctx();
    const done = { ...this.dayDone(m), ...(extra || {}) }; Object.keys(done).forEach((k) => { if (!done[k]) delete done[k]; });
    const ids = this.dayIds(m), n = ids.filter((k) => done[k]).length;
    const goal = m === 'легкий день' ? 1 : 3, pause = m === 'пауза', counted = !pause && n >= goal;
    const missed = m === 'латаю вчора' || m === 'вчора пропущено', patched = m === 'латаю вчора' && n >= 4;
    const streak = m === 'перший день' ? (counted ? 1 : 0) : pause ? 12 : 11 + (missed ? (patched ? 1 : 0) : 1) + (counted ? 1 : 0);
    return { m, done, ids, n, goal, pause, counted, missed, patched, streak, left: Math.max(goal - n, 0), parked: c.parked || {},
      light: c.lightTask || 'eat', pauseEnd: c.pauseEnd || '28 грудня' };
  }
  fireText(k, m) {
    m = m || this.mode(); const goal = m === 'легкий день' ? 1 : 3;
    if (m === 'пауза') return 'Зроблено. На паузі це просто приємний бонус';
    if (m === 'латаю вчора') return k < 3 ? 'Є вогник. Ще ' + (3 - k) + ' до зарахованого дня' : k === 3 ? 'Сьогодні зараховано. Ще 1, і 25 грудня теж' : k === 4 ? '25 грудня залатано. Дні поспіль не обірвалися' : 'Ще один вогник. Обидва дні вже зараховано';
    const l = goal - k; return l > 0 ? 'Є вогник. Ще ' + l + ' до зарахованого дня' : l === 0 ? (m === 'легкий день' ? 'Легкий день зараховано' : 'Маяк засвітився. День зараховано') : 'Ще один вогник. День уже зараховано';
  }
  park(id, v) { const p = this.ctx().parked || {}; if (v) p[id] = v; else delete p[id]; this.setCtx({ parked: p }); }
  ret(k, d) { return (this.ctx().ret || {})[k] || d; }
  setRet(k, v) { const r = this.ctx().ret || {}; r[k] = v; this.setCtx({ ret: r }); }
