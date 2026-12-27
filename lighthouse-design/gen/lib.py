LIB = r'''
  ctx() { try { return JSON.parse(sessionStorage.getItem('lh.ctx') || '{}'); } catch (e) { return {}; } }
  setCtx(o) { try { sessionStorage.setItem('lh.ctx', JSON.stringify(Object.assign(this.ctx(), o))); } catch (e) {} }
  mark(id, t) { const c = this.ctx().counted || {}; c[id] = t || ''; this.setCtx({ counted: c }); }
  tasks() { const B = {
    shower: { title: 'Душ', low: 'душ', when: 'Після пробудження, з 10:00', mins: 10, icon: 'i-shower', remind: 'о 10:00', last: 'учора, 10:30',
      steps: ['Взяти рушник і чисту білизну', 'Увімкнути теплу воду', 'Помитися, голову можна не мити', 'Вдягнути чисте'], story: 'Цей вогник запалить одне з вікон маяка. Ліна вмивається морською водою і сміється від холоду.', mo: 'morning', days: [1, 1, 1, 1, 1, 1, 1] },
    socks: { title: 'Чисті шкарпетки', low: 'чисті шкарпетки', when: 'Після пробудження, з 10:00', mins: 2, icon: 'i-sock', remind: 'о 10:00', last: 'учора, 10:40',
      steps: ['Знайти чисту пару', 'Брудні одразу в кошик', 'Вдягнути'], story: 'Цей вогник запалить одне з вікон маяка. Ліна знайшла на горищі теплі шкарпетки в смужку.', mo: 'morning', days: [1, 1, 1, 1, 1, 1, 1] },
    eat: { title: 'Поїсти', low: 'поїсти', when: 'Обід, з 13:30', mins: 20, icon: 'i-bowl-food', remind: 'о 13:30', last: 'учора, 14:10', photo: true,
      steps: ['Подивитись, що вже є', 'Розігріти або зробити бутерброд', 'Сісти й поїсти', 'Тарілку в раковину'], story: 'Цей вогник запалить одне з вікон маяка. Ліна накриває стіл на двох: собі й Бризу.', mo: 'lunch', days: [1, 1, 1, 1, 1, 1, 1], hint: 'Будь-що тепле або те, що вже є. Бутерброд теж рахується.',
      cam: 'Покажи тарілку з їжею', ok: 'Бачу тарілку з гарячим. Смачного.', unsure: 'Схоже на їжу, але погано видно. Наступного разу трохи ближче. Справа все одно твоя.',
      noT: 'Не бачу їжі', no: 'На цьому фото їжі не видно. Можна спробувати ще раз або просто зарахувати.' },
    water: { title: 'Склянка води', low: 'склянка води', when: 'Обід, з 13:30', mins: 1, icon: 'i-drop', remind: 'о 13:30', last: 'учора, 13:45',
      steps: ['Взяти склянку', 'Налити води', 'Випити'], story: 'Цей вогник запалить одне з вікон маяка. Бриз п’є з миски поруч.', mo: 'lunch', days: [1, 1, 1, 1, 1, 1, 1], hint: 'Одна склянка. Можна просто з‑під фільтра.' },
    air: { title: 'Провітрити кімнату', low: 'провітрити кімнату', when: 'Обід, з 13:30', mins: 5, icon: 'i-wind', remind: 'о 13:30', last: 'позавчора',
      steps: ['Відчинити вікно', 'Піти поїсти, поки провітрюється', 'Зачинити вікно'], story: 'Цей вогник запалить одне з вікон маяка. Ліна відчиняє віконниці назустріч морю.', mo: 'lunch', days: [1, 1, 1, 1, 1, 1, 1], hint: 'Відчинити вікно і піти поїсти. Повітря зробить решту.' },
    dishes: { title: 'Помити посуд', low: 'помити посуд', when: 'Увечері, з 19:00', mins: 15, icon: 'i-cooking-pot', remind: 'о 19:00', last: 'учора, 20:40', photo: true,
      steps: ['Зібрати посуд у раковину', 'Замочити сковорідку в гарячій воді', 'Помити чашки й тарілки', 'Витерти стіл'], story: 'Цей вогник запалить одне з вікон маяка. Ліна якраз ставить чайник.', mo: 'evening', days: [1, 1, 1, 1, 1, 1, 1],
      cam: 'Покажи чисту раковину або сушарку', ok: 'Чотири чисті тарілки на сушарці. Гарний вечір.', unsure: 'Схоже на кухню, але посуд погано видно. Наступного разу трохи ближче. Справа все одно твоя.',
      noT: 'Не бачу посуду', no: 'На цьому фото тарілок не видно. Можна спробувати ще раз або просто зарахувати.' },
    laundry: { title: 'Розвісити прання', low: 'розвісити прання', when: 'Увечері, з 19:00', mins: 5, icon: 'i-washing-machine', remind: 'о 19:00', last: 'у середу',
      steps: ['Дістати прання з машинки', 'Струсити кожну річ', 'Розвісити, спершу великі речі'], story: 'Цей вогник запалить одне з вікон маяка. Ліна вішає прання на вітрі.', mo: 'evening', days: [0, 0, 1, 0, 0, 1, 0] },
    teeth: { title: 'Почистити зуби', low: 'почистити зуби', when: 'Після пробудження, з 10:00', mins: 2, icon: 'i-tooth', remind: 'о 10:00', last: 'учора, 10:15', mo: 'morning', days: [1, 1, 1, 1, 1, 1, 1],
      steps: ['Взяти щітку', 'Дві хвилини, можна під музику'], story: 'Цей вогник запалить одне з вікон маяка. Бриз позіхає так широко, що видно всі зуби.' },
    bed: { title: 'Застелити ліжко', low: 'застелити ліжко', when: 'Після пробудження, з 10:00', mins: 2, icon: 'i-bed', remind: 'о 10:00', last: 'позавчора', mo: 'morning', days: [1, 1, 1, 1, 1, 1, 1],
      steps: ['Розправити ковдру', 'Подушку нагору'], story: 'Цей вогник запалить одне з вікон маяка. Ліна розправляє ковдру, а Бриз одразу на неї стрибає.' },
    trash: { title: 'Винести сміття', low: 'винести сміття', when: 'Увечері, з 19:00', mins: 2, icon: 'i-trash', remind: 'о 19:00', last: 'у четвер', mo: 'evening', days: [1, 0, 0, 1, 0, 1, 0],
      steps: ['Зав’язати пакет', 'Винести, коли йдеш надвір'], story: 'Цей вогник запалить одне з вікон маяка. Ліна несе відро до причалу, чайки проводжають її поглядом.' },
    tidy: { title: 'Прибрати 5 хвилин', low: 'прибрати 5 хвилин', when: 'Увечері, з 19:00', mins: 5, icon: 'i-broom', remind: 'о 19:00', last: 'у середу', mo: 'evening', days: [1, 1, 1, 1, 1, 1, 1],
      steps: ['Увімкнути таймер на 5 хвилин', 'Прибрати те, що перед очима'], story: 'Цей вогник запалить одне з вікон маяка. Ліна змітає пісок з порога, поки закипає чайник.' }
  }; const c = this.ctx(); const ad = c.added || {}; Object.keys(ad).forEach((k) => { B[k] = B[k] ? { ...B[k], days: ad[k].days || B[k].days, mo: ad[k].mo || B[k].mo } : ad[k]; }); Object.keys(c.edits || {}).forEach((k) => { if (B[k]) B[k] = { ...B[k], ...c.edits[k] }; }); return B; }
  task() { const T = this.tasks(); const id = this.ctx().task; return T[id] ? { id, ...T[id] } : { id: 'dishes', ...T.dishes }; }
  st(m) { const c = this.ctx(); let first = !!c.first || c.day === 'перший день', yd = c.yday || (c.day === 'вчора пропущено' ? 'missed' : c.day === 'латаю вчора' ? 'patching' : null), dm = c.day === 'легкий день' || c.day === 'пауза' ? c.day : 'звичайний';
    if (m === 'перший день') first = true; else if (m === 'вчора пропущено') yd = 'missed'; else if (m === 'латаю вчора') yd = 'patching'; else if (m === 'легкий день' || m === 'пауза') dm = m;
    if (first) yd = null; return { first, yd, dm }; }
  mode(m) { const s = this.st(m); return s.dm !== 'звичайний' ? s.dm : s.first ? 'перший день' : s.yd === 'patching' ? 'латаю вчора' : s.yd === 'missed' ? 'вчора пропущено' : 'звичайний'; }
  sub(force) { const c = this.ctx(); if (force === 'trial') return { k: 'trial', plan: c.trialPlan || 'year', end: '10 січня', pay: '11 січня', remind: '9 січня' }; if (force === 'expired') return { k: 'expired' }; if (c.plan) return { k: 'paid', plan: c.plan, next: c.plan === 'month' ? '26 січня' : '26 грудня 2027' };
    if (c.sub === 'expired') return { k: 'expired' }; if (c.sub === 'trial') return { k: 'trial', plan: c.trialPlan || 'year', end: '10 січня', pay: '11 січня', remind: '9 січня' };
    if (this.st().first || c.serialReset) return { k: 'intro', plan: c.trialPlan || 'year', start: '3 січня', end: '10 січня', pay: '11 січня', remind: '9 січня' };
    return { k: 'paid', plan: 'year', next: '21 грудня 2027', implicit: true }; }
  scenes(D) { D = D || this.day(); if (D.first) return { ready: D.counted ? 1 : 0, total: 8 }; const fri = !D.missed || D.patched; return { ready: 4 + (fri ? 1 : 0) + (D.counted ? 1 : 0) + (D.pause ? 0 : 0), total: 7 }; }
  dayIds(m) { const c = this.ctx(), S = this.st(m); const T = this.tasks(), ar = c.archived || {}; const add = Object.keys(c.added || {}).filter((k) => (T[k].days || [1, 1, 1, 1, 1, 1, 1])[5]);
    let ids; if (S.first) { const ch = (c.chosen || []).filter((k) => T[k]); ids = ch.length ? ch : ['shower', 'socks', 'eat', 'dishes', 'laundry']; } else ids = ['shower', 'socks', 'eat', 'water', 'air', 'dishes', 'laundry'];
    return ids.concat(add.filter((k) => !ids.includes(k))).filter((k) => !ar[k]); }
  goalOf(m) { const S = this.st(m); return S.dm === 'легкий день' ? 1 : S.first ? Math.max(1, Math.min(3, this.dayIds(m).length)) : 3; }
  dayDone(m) { const base = this.st(m).first ? {} : { shower: '10:12', socks: '10:20' }; const c = this.ctx().counted || {}; const d = { ...base }; Object.keys(c).forEach((k) => { if (c[k]) d[k] = c[k]; else delete d[k]; }); return d; }
  day(m, extra) {
    const S = this.st(m); m = this.mode(m); const c = this.ctx();
    const done = { ...this.dayDone(m), ...(extra || {}) }; Object.keys(done).forEach((k) => { if (!done[k]) delete done[k]; });
    const ids = this.dayIds(m), n = ids.filter((k) => done[k]).length;
    const goal = this.goalOf(m), pause = S.dm === 'пауза', first = S.first, counted = !pause && n >= goal;
    const missed = !!S.yd, patching = S.yd === 'patching', patched = patching && S.dm === 'звичайний' && n >= 4;
    const streak = first ? (counted ? 1 : 0) : pause ? (missed ? 11 : 12) : 11 + (missed ? (patched ? 1 : 0) : 1) + (counted ? 1 : 0);
    return { m, dm: S.dm, first, light: c.lightTask || 'eat', isLight: S.dm === 'легкий день', done, ids, n, goal, pause, counted, missed, patching, patched, streak, left: Math.max(goal - n, 0), parked: c.parked || {},
      pauseEnd: c.pauseEnd || '28 грудня', pauseNext: S.dm !== 'пауза' && !!c.pauseNext };
  }
  fireText(k, m) {
    const S = this.st(m), goal = this.goalOf(m);
    if (S.dm === 'пауза') return 'Зроблено. На паузі це просто приємний бонус';
    if (S.yd === 'patching' && S.dm === 'звичайний') return k < 3 ? 'Є вогник. Ще ' + (3 - k) + ' до зарахованого дня' : k === 3 ? 'Сьогодні зараховано. Ще 1, і 25 грудня теж' : k === 4 ? '25 грудня залатано. Дні поспіль не обірвалися' : 'Ще один вогник. Обидва дні вже зараховано';
    const l = goal - k; return l > 0 ? 'Є вогник. Ще ' + l + ' до зарахованого дня' : l === 0 ? (S.dm === 'легкий день' ? 'Легкий день зараховано' : S.first ? 'Маяк засвітився. Перший день зараховано' : 'Маяк засвітився. День зараховано') : 'Ще один вогник. День уже зараховано';
  }
  park(id, v) { const p = this.ctx().parked || {}; if (v) p[id] = v; else delete p[id]; this.setCtx({ parked: p }); }
  ret(k, d) { return (this.ctx().ret || {})[k] || d; }
  setRet(k, v) { const r = this.ctx().ret || {}; r[k] = v; this.setCtx({ ret: r }); }
  backHref() { const f = this.ctx().from; return f === 'now' ? 'E03a-Now.dc.html' : f === 'task' ? 'E04-Task.dc.html' : 'Main.dc.html'; }
'''
def inject(s):
    a = 'class Component extends DCLogic {'
    assert s.count(a) == 1
    if 'ctx() { try' in s:
        i = s.index('\n  ctx() { try'); j = s.index("  backHref() {", i); j = s.index('\n', j) + 1
        s = s[:i] + s[j:]
    return s.replace(a, a + LIB, 1)
