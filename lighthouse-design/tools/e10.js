  constructor(p) {
    super(p);
    const T = this.tasks(), ids = this.dayIds('звичайний'), by = (mo) => ids.filter((id) => T[id].mo === mo);
    this.state = { sheet: this.ctx().openNight ? { kind: 'night', title: 'Ніч без сповіщень' } : null, late: true, v: 0,
      order: { wake: by('morning'), lunch: by('lunch'), work: by('work'), eve: by('evening'), any: by('any') } };
  }
  renderVals() {
    const s = this.state, T = this.tasks(), c = this.ctx(), ar = Object.keys(c.archived || {}).filter((id) => T[id]);
    const M = [
      { id: 'wake', title: 'Після пробудження', time: 'Будні 08:00 · вихідні 10:00', t: '08:00', we: '10:00', icon: 'i-sun-horizon' },
      { id: 'lunch', title: 'Обід', time: 'Щодня 13:30', t: '13:30', we: '13:30', icon: 'i-fork-knife' },
      { id: 'work', title: 'Після роботи', time: 'Будні 18:00', t: '18:00', icon: 'i-briefcase' },
      { id: 'eve', title: 'Вечір', time: 'Щодня 19:00', t: '19:00', we: '19:00', icon: 'i-moon' },
      { id: 'any', title: 'Будь-коли', time: 'Без нагадування в певний час', t: '', icon: 'i-clock' }
    ];
    const up = (id, i) => () => { if (i === 0) return; const a = s.order[id].slice(); [a[i - 1], a[i]] = [a[i], a[i - 1]]; this.setState({ order: { ...s.order, [id]: a } }); };
    const sh = s.sheet;
    return {
      moments: M.filter((m) => m.id !== 'any' || s.order.any.length).map((m) => ({ ...m, empty: !s.order[m.id].length, hasTasks: !!s.order[m.id].length,
        edit: () => this.setState({ sheet: { kind: 'moment', title: 'Момент дня', name: m.title, time: m.t, we: m.we || '' } }),
        tasks: s.order[m.id].map((id, i) => ({ title: T[id].title, n: i + 1, first: i === 0, op: i === 0 ? '.35' : '1', up: up(m.id, i) })) })),
      archive: ar.map((id) => ({ title: T[id].title, back: () => { const a = { ...(this.ctx().archived || {}) }; delete a[id]; this.setCtx({ archived: a }); this.setState({ v: s.v + 1 }); } })),
      hasArchive: ar.length > 0, archiveTitle: 'Архів (' + ar.length + ')',
      add: () => this.setState({ sheet: { kind: 'moment', title: 'Новий момент', name: '', time: '07:30' } }),
      night: () => this.setState({ sheet: { kind: 'night', title: 'Ніч без сповіщень' } }),
      close: () => { if (this.ctx().openNight) this.setCtx({ openNight: false }); this.setState({ sheet: null }); },
      back: this.ret('anchors', 'E20-Settings.dc.html'),
      late: s.late, toggleLate: () => this.setState({ late: !s.late }),
      sheet: !!sh, sheetTitle: sh ? sh.title : '', isMoment: !!sh && sh.kind === 'moment', isNight: !!sh && sh.kind === 'night',
      sheetName: sh && sh.name || '', sheetTime: sh && sh.time || '', sheetWe: sh && sh.we || ''
    };
  }
}
