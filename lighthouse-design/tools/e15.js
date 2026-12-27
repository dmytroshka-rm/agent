  renderVals() {
    const D = this.day(), c = this.ctx(), first = D.m === 'перший день';
    const st = first ? {} : { 1:'ok',2:'ok',3:'light',4:'ok',5:'no',6:'ok',7:'no',8:'ok',9:'ok',10:'ok',11:'pause',12:'ok',13:'no',
      14:'ok',15:'ok',16:'ok',17:'light',18:'ok',19:'ok',20:'fix',21:'ok',22:'light',23:'ok',24:'ok',25:'ok' };
    if (first) for (let d = 1; d <= 25; d++) st[d] = 'before';
    if (D.missed) st[25] = D.patched ? 'fix' : 'no';
    st[26] = D.pause ? 'pause today' : D.counted ? (D.m === 'легкий день' ? 'light today' : 'ok today') : 'today';
    if (c.pauseTo && (D.pause || D.pauseNext)) for (let d = 27; d <= Math.min(31, c.pauseTo); d++) st[d] = 'pause';
    const names = { ok: 'зараховано', light: 'легкий день', fix: 'залатано', pause: 'пауза', no: 'без зарахування', today: 'сьогодні', future: 'ще попереду', before: 'до початку' };
    const counted = (k) => /^(ok|light|fix)/.test(k || '');
    const pending = D.m === 'вчора пропущено', patching = D.m === 'латаю вчора' && !D.patched;
    let streak = 0;
    for (let d = 26; d >= 1; d--) { if (d === 26 && !counted(st[d])) continue; if (d === 25 && (pending || patching)) continue; if (/pause/.test(st[d])) continue; if (counted(st[d])) streak++; else break; }
    const month = Object.keys(st).filter((d) => d <= 26 && counted(st[d])).length;
    const cells = [{ k: 'empty', n: '', aria: '', role: 'presentation' }];
    for (let d = 1; d <= 31; d++) { const k = st[d] || 'future'; cells.push({ k, n: d, aria: d + ' грудня, ' + k.split(' ').map((x) => names[x]).join(', ') + (d === 25 && pending ? ', можна залатати' : ''), role: 'listitem' }); }
    while (cells.length % 7) cells.push({ k: 'empty', n: '', aria: '', role: 'presentation' });
    const f = (k, a, b, x) => k % 10 === 1 && k % 100 !== 11 ? a : ([2, 3, 4].includes(k % 10) && ![12, 13, 14].includes(k % 100) ? b : x);
    const tasksDone = (first ? 0 : 84) + D.n, left4 = Math.max(4 - D.n, 0);
    return { cells, streak, streakWord: f(streak, 'день', 'дні', 'днів') + ' поспіль', month, monthWord: f(month, 'день', 'дні', 'днів'), tasksDone, tasksWord: f(tasksDone, 'справа зроблена', 'справи зроблено', 'справ зроблено'),
      pending, patching, patchText: 'Ще ' + left4 + ' ' + f(left4, 'справа', 'справи', 'справ') + ' сьогодні, і 25 грудня теж зарахується' };
  }
}
