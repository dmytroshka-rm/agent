import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0,ROOT+'/tools')
from ed import Ed
e=Ed('E01-Welcome.dc.html')
e.r('<style>','<style>\n.dim{position:absolute;inset:0;background:rgba(19,27,46,.45);z-index:5}\n.sheet{position:absolute;left:0;right:0;bottom:0;z-index:6;background:var(--paper);color:var(--ink);border-radius:28px 28px 0 0;padding:10px 20px 28px;animation:rise .25s ease-out}\n.grab{width:40px;height:5px;border-radius:3px;background:#7D8699;margin:0 auto 12px}')
e.r('<button class="ghost mute" aria-label="Мова: українська"><span class="ic sm i-globe"></span>Українська</button>','<button class="ghost mute" aria-label="Мова: українська" onClick="{{openLang}}"><span class="ic sm i-globe"></span>Українська</button>')
e.r('<a href="E02-Tasks.dc.html" class="key white">Почати</a>','<a href="E02-Tasks.dc.html" class="key white" onClick="{{fresh}}">Почати</a>')
e.r('''  </div>
</div>
</x-dc>''','''  </div>
  <sc-if value="{{lang}}" hint-placeholder-val="{{false}}">
    <div class="dim" onClick="{{closeLang}}"></div>
    <div class="sheet" role="dialog" aria-label="Мова">
      <div class="grab"></div>
      <h2 class="d3" style="margin: 0 0 6px; color: #131B2E">Мова</h2>
      <p class="s" style="margin: 0 0 16px">Мову додатка змінюють у налаштуваннях iPhone: там є всі доступні мови, а додаток підлаштується сам.</p>
      <button class="key" style="width: 100%" onClick="{{closeLang}}">Відкрити налаштування iPhone</button>
      <button class="ghost mute" style="width: 100%; margin-top: 6px" onClick="{{closeLang}}">Закрити</button>
    </div>
  </sc-if>
</div>
</x-dc>''')
e.r("  renderVals() { return { acct: () => this.setCtx({ acct: 'welcome' }) }; }",
    "  constructor(p) { super(p); this.state = { lang: false }; }\n  renderVals() { return { acct: () => this.setCtx({ acct: 'welcome' }), fresh: () => { try { sessionStorage.setItem('lh.ctx', '{}'); } catch (e) {} },\n    lang: this.state.lang, openLang: () => this.setState({ lang: true }), closeLang: () => this.setState({ lang: false }) }; }")
e.save()

e=Ed('E02-Tasks.dc.html')
e.r('<a href="E02-Mode.dc.html" class="key">Далі</a>','<sc-if value="{{can}}" hint-placeholder-val="{{true}}"><a href="E02-Mode.dc.html" class="key" onClick="{{save}}">Далі</a></sc-if>\n    <sc-if value="{{cannot}}" hint-placeholder-val="{{false}}"><span class="key" role="link" aria-disabled="true" style="opacity: .4">Далі</span></sc-if>')
e.r("['shower','Душ','i-bathtub']","['shower','Душ','i-shower']")
e.r("['laundry','Прання','i-washing-machine']","['laundry','Розвісити прання','i-washing-machine']")
e.r("['water','Випити води','i-drop']","['water','Склянка води','i-drop']")
e.r("    let hint = n < 3 ? 'Обрано ' + n + '. Додай ще ' + (3 - n) + (n === 2 ? '' : '–' + (5 - n)) + ', щоб набиралась мета дня' : 'Обрано ' + n + ' — гарний старт';",
    "    let hint = n < 3 ? 'Обрано ' + n + '. Додай ще ' + (3 - n) + (n === 2 ? '' : '–' + (5 - n)) + ', щоб набиралась мета дня' : 'Обрано ' + n + '. Гарний старт';")
e.r("    return { items, hint, hintC: n > 5 ? '#7A5300' : '#4A5468' };",
    "    const order = list.map((x) => x[0]).filter((id) => sel[id]);\n    return { items, hint, hintC: n > 5 ? '#7A5300' : '#4A5468', can: n > 0, cannot: n === 0, save: () => this.setCtx({ chosen: order }) };")
e.save()
