module.exports = [
  async ({ open, click, log }) => { await open(/^E-01/); await click('button:has-text("Українська")'); await log('g01'); },
  async ({ open, click, log }) => { await open(/^E-11/); await click('a:has-text("Човен на світанку")'); for (let k = 0; k < 4; k++) await click('button[aria-label="Наступна сцена"]'); await log('g02'); },
  async ({ open, click, log }) => { await open(/^E-02 Онбординг · справи/); for (const t of ['Поїсти','Душ','Чисті шкарпетки','Помити посуд','Розвісити прання']) await click('button:has-text("' + t + '")'); await log('g03'); },
  async ({ open, click, log, bf }) => { await open(/^E-07/); await log('g04'); await open(/^E-06/); await log('g05'); await open(/^E-14/); await bf().locator('.choice').first().scrollIntoViewIfNeeded(); await log('g06'); },
];
