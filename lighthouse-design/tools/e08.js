  constructor(p) { super(p); const isNew = this.ctx().editor === 'new', T = this.task(); const w = T.mo || 'evening';
    const near = [1, 2, 5, 10, 15, 20, 30].reduce((a, b) => Math.abs(b - T.mins) < Math.abs(a - T.mins) ? b : a, 5);
    this.state = { isNew, when: isNew ? 'any' : w, days: isNew ? [1, 1, 1, 1, 1, 1, 1] : (T.days || [1, 1, 1, 1, 1, 1, 1]).slice(), how: isNew ? 'tap' : (T.photo ? 'photo' : 'tap'), steps: false,
      mins: isNew ? 5 : near, rem: isNew ? 2 : 0, sheet: false, arch: false, name: isNew ? '' : T.title, err: false }; }
  renderVals() {
    const s = this.state;
    const W = [['morning', 'Після пробудження', 'i-sun-horizon'], ['lunch', 'Обід', 'i-fork-knife'], ['work', 'Після роботи', 'i-briefcase'], ['evening', 'Вечір', 'i-moon'], ['any', 'Будь-коли', 'i-clock']];
    const D = [['Пн', 'понеділок'], ['Вт', 'вівторок'], ['Ср', 'середа'], ['Чт', 'четвер'], ['Пт', 'пʼятниця'], ['Сб', 'субота'], ['Нд', 'неділя']];
    const H = [['tap', 'Утриманням', 'Утримай, і справу зараховано. Я тобі вірю.', 'i-hand-tap'], ['photo', 'Показати фото', 'Гляну на результат і одразу видалю фото.', 'i-camera']];
    const T = this.task(), isNew = s.isNew;
    const R = [['Коли настає момент дня', isNew ? 'з моментом дня' : T.remind], ['На годину пізніше', 'на годину пізніше'], ['Не нагадувати', 'не нагадувати']];
    return {
      head: isNew ? 'Нова справа' : 'Змінити справу', name: s.name, isEdit: !isNew && !s.arch, archived: s.arch, notArchived: !s.arch,
      typed: (e) => this.setState({ name: e.target.value, err: false }), err: s.err,
      saveAct: (e) => {
        const c = this.ctx(), nm = (s.name || '').trim();
        if (s.arch) { this.setCtx({ archived: { ...(c.archived || {}), [T.id]: true } }); return; }
        if (!nm) { if (e && e.preventDefault) e.preventDefault(); this.setState({ err: true }); return; }
        const WH = { morning: 'Після пробудження, з 10:00', lunch: 'Обід, з 13:30', work: 'Після роботи, з 18:00', evening: 'Увечері, з 19:00', any: 'Будь-коли' };
        const IC = { morning: 'i-sun-horizon', lunch: 'i-fork-knife', work: 'i-briefcase', evening: 'i-moon', any: 'i-check-circle' };
        const data = { title: nm, low: nm.charAt(0).toLowerCase() + nm.slice(1), when: WH[s.when], mins: s.mins, days: s.days.slice(), mo: s.when, photo: s.how === 'photo', remind: R[s.rem][1] };
        if (isNew) { const id = 'c' + Date.now(); this.setCtx({ added: { ...(c.added || {}), [id]: { ...data, icon: IC[s.when], last: 'ще не було', steps: [], story: 'Цей вогник запалить одне з вікон маяка. Ліна записує нову справу в журнал маяка.' } }, task: id }); }
        else this.setCtx({ edits: { ...(c.edits || {}), [T.id]: data } });
      },
      remind: R[s.rem][1], steps: isNew ? [] : T.steps,
      stepsNote: isNew ? 'Напиши, що зробити, і я запропоную 3–4 маленькі кроки. Кожен можна змінити.' : 'Кроки підказую я. Кожен можна змінити або прибрати.',
      cancel: isNew ? 'E09-Templates.dc.html' : 'E04-Task.dc.html', save: isNew || s.arch ? 'Main.dc.html' : 'E04-Task.dc.html', saveLabel: s.arch ? 'До списку' : isNew ? 'Додати справу' : 'Зберегти',
      toTpl: () => this.setRet('templates', 'E08-Editor.dc.html'),
      archive: () => this.setState({ arch: true }), unarchive: () => this.setState({ arch: false }),
      sheet: s.sheet, openRem: () => this.setState({ sheet: true }), closeRem: () => this.setState({ sheet: false }),
      rems: R.map(([label], i) => ({ label, on: s.rem === i, pick: () => this.setState({ rem: i, sheet: false }) })),
      durs: [1, 2, 5, 10, 15, 20, 30].map((n) => ({ n, on: s.mins === n, pick: () => this.setState({ mins: n }) })),
      stepsOn: s.steps, rot: s.steps ? 'rotate(180deg)' : 'none', toggleSteps: () => this.setState({ steps: !s.steps }),
      when: W.map(([id, label, icon]) => ({ label, icon, on: s.when === id, pick: () => this.setState({ when: id }) })),
      days: D.map(([label, full], i) => ({ label, full, on: !!s.days[i], toggle: () => { const d = s.days.slice(); d[i] = d[i] ? 0 : 1; this.setState({ days: d }); } })),
      how: H.map(([id, label, hint, icon]) => ({ label, hint, icon, on: s.how === id, pick: () => this.setState({ how: id }) }))
    };
  }
}
