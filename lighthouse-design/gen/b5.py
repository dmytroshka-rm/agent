from dc import *
SKY='''
.sky{position:relative;overflow:hidden;background:linear-gradient(180deg,#0F1A33 0%,#1B2A4A 70%,#243760 100%)}
.stars{position:absolute;inset:0;background-image:radial-gradient(1.5px 1.5px at 40px 30px,#fff 98%,transparent),radial-gradient(1px 1px at 120px 70px,#C9D2E3 98%,transparent),radial-gradient(1.5px 1.5px at 210px 24px,#fff 98%,transparent),radial-gradient(1px 1px at 300px 90px,#C9D2E3 98%,transparent),radial-gradient(1px 1px at 350px 40px,#fff 98%,transparent),radial-gradient(1px 1px at 80px 120px,#9AA8C2 98%,transparent),radial-gradient(1.5px 1.5px at 260px 140px,#fff 98%,transparent);opacity:.8}
'''
# E11 Serial
write('E11-Serial.dc.html','E-11 Серіал',f'''
<div class="scr">
  <div class="body">
    <header class="sky" style="height: 300px; border-radius: 0 0 32px 32px; flex: none">
      <span class="stars"></span>
      <div class="row" style="position: relative; justify-content: space-between; padding: 12px 12px 0 20px">
        <p class="xs" style="color: #9AA8C2">Сезон 1 · тиждень 3</p>
        <a href="E14-Worlds.dc.html" class="ghost" style="color: #FFFFFF; min-height: 44px"><span class="ic sm i-planet"></span>Світи</a>
      </div>
      <h1 class="d1" style="position: relative; color: #FFFFFF; padding: 6px 20px 0; max-width: 240px">Маяк на краю моря</h1>
      {lighthouse(w1='on',w2='on',w3='',lamp='on',rays=True,style='position: absolute; right: 18px; bottom: 0')}
    </header>

    <section class="pad" style="padding-top: 20px">
      <div class="next">
        <div class="row" style="justify-content: space-between; gap: 12px">
          <span class="stack"><span class="over">Наступна серія</span><span style="font: 600 18px/24px Onest">Серія 3 · у неділю ввечері</span></span>
          <span class="ic lg i-film-strip" style="color: #7A5300"></span>
        </div>
        <div class="slots" role="img" aria-label="Готово 4 сцени з 6">
          <i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i><i></i>
        </div>
        <p class="s">Ще 2 справи — і буде ще дві сцени. Серія вийде в будь-якому разі, просто коротша.</p>
      </div>
    </section>

    <section class="pad" style="padding-top: 24px">
      <h2 class="d3" style="margin-bottom: 8px">Що сталося цього тижня</h2>
      <ol class="tl">
        <sc-for list="{{{{lines}}}}" as="l" hint-placeholder-count="3"><li><span class="d">{{{{l.d}}}}</span><span class="s" style="color: #131B2E">{{{{l.t}}}}</span></li></sc-for>
      </ol>
    </section>

    <section class="pad" style="padding-top: 16px; padding-bottom: 24px">
      <h2 class="d3" style="margin-bottom: 4px">Серії сезону</h2>
      <div class="list">
        <a href="E12-Episode.dc.html" class="li"><span class="thumb" style="background: linear-gradient(160deg,#2E4372,#0F1A33)"><span class="ic i-play"></span></span><span class="stack grow"><span class="t" style="font-size: 16px">1. Новий вартовий</span><span class="xs">4 сцени · переглянуто</span></span></a>
        <a href="E12-Episode.dc.html" class="li"><span class="thumb" style="background: linear-gradient(160deg,#F2B880,#3A5288)"><span class="ic i-play"></span></span><span class="stack grow"><span class="t" style="font-size: 16px">2. Човен на світанку</span><span class="xs">6 сцен · переглянуто</span></span></a>
      </div>
    </section>
  </div>
  <dc-import name="TabBar" active="serial" hint-size="390px,84px"></dc-import>
</div>''',css=SKY+LH_CSS+'''
.next{background:var(--beam-soft);border-radius:24px;padding:18px;display:flex;flex-direction:column;gap:14px}
.slots{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:6px}
.slots i{height:40px;border-radius:10px;border:2px dashed #C99400}
.slots i.on{border:0;background:var(--night);box-shadow:inset 0 -6px 0 #FFC93C}
.tl{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}
.tl li{display:flex;gap:14px;padding:10px 0;border-bottom:1.5px solid var(--line)}
.tl li:last-child{border-bottom:0}
.tl .d{font:600 13px/22px var(--text);color:var(--ink-2);width:24px;flex:none}
.thumb{width:64px;height:48px;border-radius:12px;color:#fff;display:flex;align-items:center;justify-content:center;flex:none}
''',js='''
class Component extends DCLogic {
  renderVals() {
    return { lines: [
      { d: 'Пн', t: 'Ліна відчистила лінзу маяка — світло дістало до рифу.' },
      { d: 'Ср', t: 'На березі хтось залишив кошик яблук і записку без підпису.' },
      { d: 'Пт', t: 'Старий човен відповів трьома спалахами. Значить, там хтось є.' }
    ] };
  }
}''')

# E12 Episode
write('E12-Episode.dc.html','E-12 Перегляд серії',f'''
<div class="scr dark" style="background: #0B1222">
  <div class="stack" style="padding: 12px 16px 0; gap: 10px; position: relative; z-index: 2">
    <div class="bars" aria-hidden="true"><sc-for list="{{{{bars}}}}" as="b" hint-placeholder-count="4"><i class="{{{{b.c}}}}"></i></sc-for></div>
    <div class="row" style="justify-content: space-between">
      <span class="stack"><span style="font: 600 15px/20px Onest">Серія 3 · Три спалахи</span><span class="xs">Сцена {{{{n}}}} з 4</span></span>
      <a href="E11-Serial.dc.html" class="icon-btn" aria-label="Закрити серію"><span class="ic i-x"></span></a>
    </div>
  </div>
  <div class="scene" role="img" aria-label="{{{{alt}}}}">
    <sc-if value="{{{{f1}}}}" hint-placeholder-val="{{{{true}}}}"><div class="sc sky1"><span class="stars"></span>{lighthouse(style='position: absolute; left: 50%; margin-left: -56px; bottom: 60px; transform: scale(1.4); transform-origin: 50% 100%')}<span class="far"></span></div></sc-if>
    <sc-if value="{{{{f2}}}}" hint-placeholder-val="{{{{false}}}}"><div class="sc" style="background: #1B2A4A"><span class="lens"></span></div></sc-if>
    <sc-if value="{{{{f3}}}}" hint-placeholder-val="{{{{false}}}}"><div class="sc sky1"><span class="stars"></span><span class="flash" style="left: 230px; top: 250px"></span><span class="flash" style="left: 252px; top: 236px; animation-delay: .3s"></span><span class="flash" style="left: 274px; top: 250px; animation-delay: .6s"></span><span class="boat"></span><span class="water"></span></div></sc-if>
    <sc-if value="{{{{f4}}}}" hint-placeholder-val="{{{{false}}}}"><div class="sc" style="background: linear-gradient(180deg,#F6C89A 0%,#F2A77A 38%,#7C8FC4 100%)"><span class="sunr"></span><span class="shore"></span><span class="basket"></span></div></sc-if>
    <button class="zone" style="left: 0" onClick="{{{{prev}}}}" aria-label="Попередня сцена"></button>
    <button class="zone" style="right: 0" onClick="{{{{next}}}}" aria-label="Наступна сцена"></button>
  </div>
  <div class="pad" style="padding-top: 18px; padding-bottom: 34px; min-height: 150px">
    <p style="margin: 0; font: 500 20px/30px Onest; text-wrap: pretty">{{{{caption}}}}</p>
  </div>
</div>''',css=SKY+LH_CSS+'''
.bars{display:flex;gap:4px}
.bars i{flex:1;height:4px;border-radius:2px;background:rgba(255,255,255,.25)}
.bars i.on{background:#FFFFFF}
.scene{position:relative;flex:1;margin:12px 12px 0;border-radius:28px;overflow:hidden}
.sc{position:absolute;inset:0;animation:rise .35s ease-out}
.sky1{background:linear-gradient(180deg,#0B1222 0%,#1B2A4A 75%,#243760 100%)}
.far{position:absolute;right:60px;bottom:96px;width:6px;height:6px;border-radius:3px;background:#FFC93C;box-shadow:0 0 10px 4px rgba(255,201,60,.6)}
.lens{position:absolute;left:50%;top:50%;width:260px;height:260px;margin:-130px 0 0 -130px;border-radius:50%;background:repeating-radial-gradient(circle,#FFE38A 0 10px,#FFC93C 10px 20px,#F5A800 20px 24px);box-shadow:0 0 80px 30px rgba(255,201,60,.35)}
.flash{position:absolute;width:10px;height:10px;border-radius:5px;background:#FFC93C;box-shadow:0 0 14px 6px rgba(255,201,60,.6);animation:beam 1.2s ease-in-out infinite alternate}
.boat{position:absolute;left:196px;top:262px;width:110px;height:34px;background:#0B1222;clip-path:polygon(0 0,100% 0,82% 100%,18% 100%)}
.water{position:absolute;left:0;right:0;bottom:0;height:46%;background:radial-gradient(40px 8px at 30px 6px,#2E4372 98%,transparent) 0 0/70px 18px repeat,#1B2A4A}
.sunr{position:absolute;left:50%;bottom:38%;width:160px;height:160px;margin-left:-80px;border-radius:50%;background:#FFE38A;box-shadow:0 0 60px 20px rgba(255,227,138,.6)}
.shore{position:absolute;left:-20px;right:-20px;bottom:0;height:40%;background:#E9C79C;border-radius:50% 50% 0 0/30px 30px 0 0}
.basket{position:absolute;left:140px;bottom:16%;width:86px;height:56px;background:#8A5A2B;border-radius:6px 6px 26px 26px;box-shadow:inset 0 10px 0 #A36D38}
.basket::before{content:'';position:absolute;left:12px;top:-30px;width:56px;height:40px;border:6px solid #8A5A2B;border-bottom:0;border-radius:40px 40px 0 0}
.zone{position:absolute;top:0;bottom:0;width:45%;background:transparent;border:0;cursor:pointer}
.zone:focus-visible{outline:3px solid #FFC93C;outline-offset:-6px;border-radius:20px}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { i: 0 }; }
  renderVals() {
    const C = ['Уночі маяк світив яскравіше, ніж будь-коли. Хтось на рифі це помітив.', 'Ліна до блиску відтерла лінзу. «Так ніхто не загубиться», — сказала вона.', 'З темряви — три спалахи. Старий човен відповідав.', 'На світанку на березі чекав кошик яблук. Записка: «Дякую за світло».'];
    const A = ['Маяк уночі, промінь світить на море', 'Велика сяйна лінза маяка', 'Човен у темряві й три спалахи ліхтаря', 'Світанковий берег і кошик з яблуками'];
    const i = this.state.i;
    return { n: i + 1, caption: C[i], alt: A[i], f1: i === 0, f2: i === 1, f3: i === 2, f4: i === 3,
      bars: C.map((_, k) => ({ c: k <= i ? 'on' : '' })),
      prev: () => this.setState({ i: Math.max(i - 1, 0) }), next: () => this.setState({ i: Math.min(i + 1, 3) }) };
  }
}''')

# E13 Finale
write('E13-Finale.dc.html','E-13 Фінал сезону','''
<div class="scr">
  <div class="body">
    <header style="background: linear-gradient(180deg,#1B2A4A 0%,#3A5288 55%,#F2A77A 100%); color: #FFFFFF; padding: 20px 20px 34px; border-radius: 0 0 32px 32px; flex: none; position: relative; overflow: hidden">
      <span style="position: absolute; right: -40px; bottom: -70px; width: 200px; height: 200px; border-radius: 100px; background: #FFE38A; box-shadow: 0 0 60px 20px rgba(255,227,138,.5)"></span>
      <p class="xs" style="color: #E4E9F2; position: relative">Фінал сезону 1</p>
      <h1 class="d1" style="position: relative; margin-top: 70px; max-width: 280px">Подивись, як ти змінився</h1>
    </header>
    <div class="stack pad" style="gap: 0; padding-top: 18px">
      <p class="lead" style="color: #131B2E">Чотири тижні тому маяк ледь блимав. Тепер його видно з рифу — і це зробили твої вечори з посудом і ранки з душем.</p>
      <div class="stat"><span class="num" style="font-size: 44px; line-height: 48px">2 → 6</span><span class="s">справ за тиждень: на початку й зараз</span></div>
      <div class="stat"><span class="num" style="font-size: 44px; line-height: 48px">12</span><span class="s">днів поспіль — твій найдовший відрізок</span></div>
      <div class="stat" style="border-bottom: 0"><span class="row" style="gap: 10px"><span class="ic lg i-seal-check" style="color: #7A5300"></span><span style="font: 600 22px/28px Onest">Душ став звичкою</span></span><span class="s">Нагадувань про нього тепер менше: воно вже твоє</span></div>
    </div>
  </div>
  <div class="stack pad" style="gap: 6px; padding-top: 10px; padding-bottom: 24px">
    <a href="E12-Episode.dc.html" class="key beam"><span class="ic i-play"></span>Дивитись фінальну серію</a>
    <a href="E14-Worlds.dc.html" class="ghost">Почати сезон 2</a>
  </div>
</div>''',css='.stat{display:flex;flex-direction:column;gap:4px;padding:18px 0;border-bottom:1.5px solid var(--line)}')

# E14 Worlds
write('E14-Worlds.dc.html','E-14 Вибір світу','''
<div class="scr">
  <div class="top">
    <a href="E11-Serial.dc.html" class="icon-btn" aria-label="Назад"><span class="ic i-arrow-left"></span></a>
    <span class="title">Світ серіалу</span>
    <span style="width: 48px"></span>
  </div>
  <div class="body">
    <div class="stack pad" role="radiogroup" aria-label="Світ" style="gap: 12px; padding-top: 4px">
      <sc-for list="{{worlds}}" as="w" hint-placeholder-count="3">
        <button class="world" role="radio" aria-checked="{{w.on}}" onClick="{{w.pick}}">
          <span class="art" style="background: {{w.bg}}"><span class="ic xl {{w.icon}}" style="color: {{w.ic}}"></span><span class="tick"><span class="ic sm i-check"></span></span></span>
          <span class="stack" style="gap: 2px; padding: 12px 16px 14px"><span style="font: 600 17px/22px Onest">{{w.title}}</span><span class="xs">{{w.text}}</span></span>
        </button>
      </sc-for>
    </div>
    <section class="pad" style="padding-top: 22px; padding-bottom: 16px">
      <h2 class="d3">Твій герой</h2>
      <div class="row" role="radiogroup" aria-label="Герой" style="gap: 10px; margin-top: 12px; justify-content: space-between">
        <sc-for list="{{heroes}}" as="h" hint-placeholder-count="6"><button class="hero" role="radio" aria-checked="{{h.on}}" aria-label="{{h.label}}" onClick="{{h.pick}}" style="background: {{h.bg}}"><span class="ic lg i-smiley" style="color: {{h.fg}}"></span></button></sc-for>
      </div>
      <p class="xs" style="margin-top: 12px; display: flex; gap: 8px"><span class="ic sm i-shield-check"></span>Герой вигаданий. Твоє фото в серіал не потрапляє ніколи.</p>
    </section>
  </div>
  <div class="pad" style="padding-top: 10px; padding-bottom: 24px">
    <a href="E11-Serial.dc.html" class="key" style="width: 100%">Почати сезон</a>
  </div>
</div>''',css='''
.world{display:flex;flex-direction:column;padding:0;border-radius:24px;border:2px solid var(--line);background:#fff;overflow:hidden;cursor:pointer;text-align:left;font:inherit;color:inherit}
.world .art{position:relative;height:96px;display:flex;align-items:center;justify-content:center}
.world[aria-checked="true"]{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.world .tick{position:absolute;top:10px;right:10px;width:30px;height:30px;border-radius:10px;background:var(--beam);color:var(--ink);display:none;align-items:center;justify-content:center}
.world[aria-checked="true"] .tick{display:flex}
.world:focus-visible,.hero:focus-visible{outline:3px solid var(--link);outline-offset:3px}
.hero{width:50px;height:50px;border-radius:25px;border:0;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
.hero[aria-checked="true"]{box-shadow:0 0 0 3px #fff,0 0 0 6px var(--ink)}
''',js='''
class Component extends DCLogic {
  constructor(p) { super(p); this.state = { w: 'sea', h: 2 }; }
  renderVals() {
    const W = [
      { id: 'sea', title: 'Маяк на краю моря', text: 'Тихий берег, вартова Ліна і світло, яке розгорається від твоїх справ.', bg: 'linear-gradient(160deg,#243760,#0F1A33)', icon: 'i-lighthouse', ic: '#FFC93C' },
      { id: 'space', title: 'Станція «Ромашка»', text: 'Маленька космічна станція, де відсіки оживають по черзі.', bg: 'linear-gradient(160deg,#4F3F9A,#1E1640)', icon: 'i-planet', ic: '#E6E1F7' },
      { id: 'forest', title: 'Лісова чайна', text: 'Чайна в лісі, куди щотижня приходять нові гості зі своїми історіями.', bg: 'linear-gradient(160deg,#2F6B4F,#123526)', icon: 'i-tree', ic: '#BFE7CF' }
    ];
    const H = [['#FFE1C2', '#8A4B12'], ['#F3D0B5', '#6B3A1A'], ['#D9A77E', '#3E2410'], ['#9C6A45', '#FFF1C7'], ['#6B4428', '#FFE1C2'], ['#E6E1F7', '#4F3F9A']];
    return {
      worlds: W.map((w) => ({ ...w, on: this.state.w === w.id, pick: () => this.setState({ w: w.id }) })),
      heroes: H.map(([bg, fg], i) => ({ bg, fg, label: 'Герой, варіант ' + (i + 1), on: this.state.h === i, pick: () => this.setState({ h: i }) }))
    };
  }
}''')
