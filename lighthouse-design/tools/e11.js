  renderVals() {
    const D = this.day(), first = D.m === 'перший день';
    const fw = (k) => k === 1 ? 'вогника' : 'вогників', sw = (k) => k === 1 ? 'сцена' : [2, 3, 4].includes(k) ? 'сцени' : 'сцен';
    const friOn = !D.missed || D.patched;
    let slots, lines, nextTitle, nextText;
    if (first) {
      const L = ['Сб', 'Нд', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб'];
      slots = L.map((b, i) => ({ b, c: i === 0 ? (D.counted ? 'on' : 'today') : '' }));
      lines = D.counted ? [{ d: 'Сб', t: 'Нова вартова вперше піднялась на маяк і запалила світло.' }] : [];
      nextTitle = 'Перша серія · 3 січня';
      nextText = D.counted ? 'Перша сцена вже є. Сцени збираються з 26 грудня до 2 січня.' : 'Сцени для першої серії збираються з 26 грудня до 2 січня. Сьогодні до першої бракує ' + D.left + ' ' + fw(D.left) + '.';
    } else {
      const sat = D.pause ? 'pause' : D.counted ? 'on' : 'today';
      slots = [['Пн', 'on'], ['Вт', 'on'], ['Ср', 'on'], ['Чт', 'on'], ['Пт', friOn ? 'on' : 'no'], ['Сб', sat], ['Нд', '']].map(([b, c]) => ({ b, c }));
      lines = [
        { d: 'Пн', t: 'Під яблуками в кошику Ліна знайшла стару карту рифу.' },
        { d: 'Вт', t: 'Бриз гавкав на чайок, а ті вкрали в нього сухарик.' },
        { d: 'Ср', t: 'На карті є позначка біля скелі Чайок.' },
        { d: 'Чт', t: 'Ліна полагодила старий бінокль.' }
      ].concat(friOn ? [{ d: 'Пт', t: 'Уночі з боку скелі щось блимнуло.' }] : []).concat(D.counted ? [{ d: 'Сб', t: 'Ліна відповіла трьома спалахами.' }] : []);
      nextTitle = 'Серія 3 · у неділю ввечері';
      nextText = D.pause ? 'Ти на паузі, серія почекає. Вийде, коли повернешся.' : (!friOn ? 'Сцени п’ятниці поки немає: цей день можна залатати до 4:00 ночі на неділю. ' : '') + (D.counted ? 'Сцену суботи додано. Серія вийде в неділю ввечері.' : 'Сьогодні до сцени бракує ' + D.left + ' ' + fw(D.left) + '. Серія вийде в неділю в будь-якому разі, коротша чи довша.');
    }
    const ready = slots.filter((x) => x.c === 'on').length;
    return { toWorlds: () => this.setRet('worlds', 'E11-Serial.dc.html'), ep1: () => this.setCtx({ ep: '1' }), ep2: () => this.setCtx({ ep: '2' }),
      first, notFirst: !first, week: first ? 'Сезон 1 · тиждень 1' : 'Сезон 1 · тиждень 3', nextTitle, nextText, slots, cols: slots.length,
      lines, hasLines: lines.length > 0, noLines: lines.length === 0,
      slotsAria: 'Готово ' + ready + ' ' + sw(ready) + ' з ' + slots.length + (D.missed && !D.patched && !first ? '. П’ятниця без сцени, її можна залатати' : '') };
  }
}
