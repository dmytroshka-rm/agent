  constructor(p) { super(p); this.state = { cat: 'home', q: '', n: 0 }; }
  renderVals() {
    const T = this.tasks(), c = this.ctx(), added = c.added || {}, s = this.state, have0 = this.day().ids;
    const A = [1, 1, 1, 1, 1, 1, 1], only = (...i) => [0, 1, 2, 3, 4, 5, 6].map((k) => (i.includes(k) ? 1 : 0));
    const NEW = {
      wash: ['Запустити прання', 'evening', 5, 'i-washing-machine', only(5)], plants: ['Полити рослини', 'any', 5, 'i-plant', only(6)],
      clothes: ['Вдягнути чисте', 'morning', 2, 'i-t-shirt', A], walk: ['Вийти на вулицю', 'any', 10, 'i-person-simple-walk', A], gym: ['Потренуватися', 'work', 60, 'i-barbell', only(0, 2, 4)],
      breakfast: ['Поснідати', 'morning', 15, 'i-coffee', A], cook: ['Приготувати на завтра', 'evening', 30, 'i-cooking-pot', A],
      mail: ['Розібрати пошту', 'any', 10, 'i-envelope', only(4)], bag: ['Зібрати сумку на завтра', 'evening', 5, 'i-tote-simple', A]
    };
    const CAT = { home: ['dishes', 'trash', 'wash', 'laundry', 'bed', 'tidy', 'plants'], body: ['shower', 'teeth', 'clothes', 'walk', 'gym'], food: ['eat', 'breakfast', 'water', 'cook'], other: ['mail', 'bag'] };
    const MOL = { morning: 'Після пробудження', lunch: 'Обід', work: 'Після роботи', evening: 'Увечері', any: 'Будь-коли' };
    const WH = { morning: 'Після пробудження, з 10:00', lunch: 'Обід, з 13:30', work: 'Після роботи, з 18:00', evening: 'Увечері, з 19:00', any: 'Будь-коли' };
    const DN = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Нд'];
    const info = (id) => { if (T[id] && !NEW[id]) return { title: T[id].title, mo: T[id].mo, mins: T[id].mins, icon: T[id].icon, days: T[id].days || A };
      const x = NEW[id]; return { title: x[0], mo: x[1], mins: x[2], icon: x[3], days: x[4] }; };
    const meta = (t) => { const d = t.days.every(Boolean) ? MOL[t.mo] : t.days.map((v, i) => (v ? DN[i] : '')).filter(Boolean).join(', '); return d + ' · ' + (t.mins >= 60 ? t.mins / 60 + ' год' : t.mins + ' хв'); };
    const q = s.q.trim().toLowerCase();
    const ids = q ? [].concat(...Object.values(CAT)).filter((id) => info(id).title.toLowerCase().includes(q)) : CAT[s.cat];
    const cats = [['home', 'Дім'], ['body', 'Тіло'], ['food', 'Їжа'], ['other', 'Інше']].map(([id, label]) => ({ label, on: !q && s.cat === id, pick: () => this.setState({ cat: id, q: '' }) }));
    const items = ids.map((id) => {
      const t = info(id), mine = !!added[id], have = !mine && have0.includes(id), on = have || mine;
      return { title: t.title, meta: have ? 'Уже у твоєму списку' : mine ? 'Додано · ' + meta(t) : meta(t), icon: t.icon, on, cls: on ? 'on' : '', ic: on ? 'i-check' : 'i-plus',
        aria: (have ? 'Уже в списку: ' : mine ? 'Прибрати: ' : 'Додати: ') + t.title,
        toggle: () => { if (have) return; const a = { ...(this.ctx().added || {}) };
          if (mine) delete a[id]; else a[id] = { title: t.title, low: t.title.charAt(0).toLowerCase() + t.title.slice(1), when: WH[t.mo], mins: t.mins, icon: t.icon, remind: 'з моментом дня', last: 'ще не було', steps: [], mo: t.mo, days: t.days, story: 'Цей вогник запалить одне з вікон маяка. Ліна вписує нову справу в журнал маяка.' };
          this.setCtx({ added: a }); this.setState({ n: s.n + (mine ? -1 : 1) }); } };
    });
    const n = Object.keys(added).length, today = Object.keys(added).filter((id) => (added[id].days || A)[5]).length;
    const f = (k, a, b, x) => k % 10 === 1 && k % 100 !== 11 ? a : ([2, 3, 4].includes(k % 10) && ![12, 13, 14].includes(k % 100) ? b : x);
    return { cats, items, empty: !items.length, notEmpty: !!items.length, q: s.q, search: (e) => this.setState({ q: e.target.value }),
      status: n ? 'Додано ' + n + ' ' + f(n, 'справу', 'справи', 'справ') + (today === n ? '. Вони вже на «Сьогодні»' : today ? '. ' + today + ' вже на «Сьогодні», решта у свій день' : '. З’являться у свій день') : '',
      own: () => this.setCtx({ editor: 'new' }), back: this.ret('templates', 'Main.dc.html') };
  }
}
