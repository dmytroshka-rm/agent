import random, math
from art import *

def sky(id_, a, b, c=None):
    stops = f'<stop offset="0" stop-color="{a}"/>' + (f'<stop offset=".6" stop-color="{c}"/>' if c else '') + f'<stop offset="1" stop-color="{b}"/>'
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>'

def suitcase(x, y):
    return (f'<rect x="{x}" y="{y-26}" width="30" height="24" rx="4" fill="{C["wood"]}"/><rect x="{x+10}" y="{y-31}" width="10" height="6" rx="2" fill="none" stroke="{C["wood2"]}" stroke-width="2.4"/>'
            f'<line x1="{x}" y1="{y-16}" x2="{x+30}" y2="{y-16}" stroke="{C["wood2"]}" stroke-width="2"/>')

W, H = 366, 600

def ep1_1():
    r = random.Random(101)
    b = f'<rect width="{W}" height="{H}" fill="url(#s1)"/>' + stars(r, 25, W, 200, big=2)
    b += f'<circle cx="80" cy="330" r="60" fill="{C["peach"]}" opacity=".9"/>'
    b += f'<path d="{poly(ridge(0, W, 350, 12, 9, r, 380))}" fill="{C["dusk"]}" opacity=".8"/>'
    b += f'<rect y="350" width="{W}" height="{H-350}" fill="{C["sea2"]}"/>' + waves(r, 0, W, 356, 600, C['mist'], 22, .7, 2)
    b += f'<path d="{cr(jit([(120,620),(150,420),(220,360),(300,348),(380,356),(380,620)],3,r))}" fill="{C["rock"]}"/>'
    lh, _ = lighthouse(300, 360, 220, False, r, glow=False)
    b += lh + cottage(206, 372, 54, False)
    b += f'<path d="M110,600 Q170,520 216,420" stroke="{C["stone3"]}" stroke-width="4" fill="none" stroke-dasharray="3 9" opacity=".7"/>'
    b += lina(236, 470, 1.1, 'stand', 1) + suitcase(252, 470) + dog(200, 474, .95, 1)
    for gx, gy in [(70, 160), (96, 146)]:
        b += f'<path d="M{gx-9},{gy} q5,-6 9,0 q5,-6 9,0" stroke="{C["night2"]}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    save('ep1-1.svg', svg(W, H, b, sky('s1', C['night2'], C['apricot'], C['dusk'])))

def ep1_2():
    r = random.Random(102)
    b = f'<rect width="{W}" height="{H}" fill="{C["night2"]}"/>'
    b += f'<rect x="0" y="0" width="{W}" height="420" fill="url(#w2)" opacity=".6"/>'
    for i in range(7):
        b += f'<rect x="{i*61-4}" y="0" width="7" height="430" fill="{C["deep"]}"/>'
    b += f'<rect y="420" width="{W}" height="{H-420}" fill="{C["wood2"]}"/>'
    for i in range(9):
        b += f'<line x1="0" y1="{430+i*20}" x2="{W}" y2="{432+i*20+r.uniform(-2,2):.1f}" stroke="{C["wood"]}" stroke-width="2" opacity=".6"/>'
    cx, cy = 200, 250
    b += f'<path d="M{cx-92},{cy+150} L{cx-80},{cy-140} Q{cx},{cy-182} {cx+80},{cy-140} L{cx+92},{cy+150} Q{cx},{cy+176} {cx-92},{cy+150}Z" fill="{C["stone3"]}"/>'
    for k in range(1, 8):
        y = cy - 140 + k * 36
        b += f'<path d="M{cx-84-k*1.2:.1f},{y} Q{cx},{y+18} {cx+84+k*1.2:.1f},{y}" stroke="{C["mist"]}" stroke-width="3" fill="none" opacity=".7"/>'
    for i in range(60):
        b += f'<circle cx="{r.uniform(cx-80,cx+80):.1f}" cy="{r.uniform(cy-130,cy+140):.1f}" r="{r.uniform(1,2.6):.1f}" fill="{C["stone2"]}" opacity=".5"/>'
    b += f'<rect x="{cx-110}" y="{cy+150}" width="220" height="24" rx="6" fill="{C["night3"]}"/><rect x="{cx-30}" y="{cy+174}" width="60" height="{420-cy-174}" fill="{C["night3"]}"/>'
    b += f'<path d="M86,560 L64,420" stroke="{C["wood"]}" stroke-width="5" stroke-linecap="round"/><path d="M52,422 q12,-18 26,-4 l-8,10z" fill="{C["cream2"]}"/>'
    b += lina(98, 560, 1.45, 'stand', -1)
    b += dog(270, 560, 1.3, -1)
    for i in range(14):
        b += f'<circle cx="{r.uniform(220,330):.1f}" cy="{r.uniform(470,540):.1f}" r="{r.uniform(1.4,3):.1f}" fill="{C["stone2"]}" opacity=".55"/>'
    b += f'<path d="M296,520 q8,-10 16,-4" stroke="{C["stone"]}" stroke-width="2" fill="none" opacity=".8"/><path d="M300,508 q8,-10 16,-4" stroke="{C["stone"]}" stroke-width="2" fill="none" opacity=".6"/>'
    save('ep1-2.svg', svg(W, H, b, sky('w2', C['deep'], C['haze'])))

def ep1_3():
    r = random.Random(103)
    b = f'<rect width="{W}" height="{H}" fill="{C["night"]}"/>'
    b += f'<circle cx="250" cy="250" r="230" fill="url(#halo)" opacity=".75"/>'
    b += f'<rect x="-20" y="330" width="{W+40}" height="{H-330}" fill="{C["wood2"]}"/><rect x="-20" y="326" width="{W+40}" height="14" rx="4" fill="{C["wood"]}"/>'
    b += f'<g transform="translate(150,330) rotate(-4)"><rect x="-70" y="-14" width="200" height="20" rx="3" fill="{C["cream2"]}"/><rect x="-66" y="-12" width="96" height="16" fill="{C["paper"]}"/><rect x="34" y="-12" width="92" height="16" fill="{C["paper"]}"/>'
    for k in range(5):
        b += f'<line x1="{-58}" y1="{-120+k*0}" x2="0" y2="0" stroke="none"/>'
    b += '</g>'
    b += f'<path d="M84,316 L214,306 L218,198 L88,204Z" fill="{C["paper"]}"/><path d="M214,306 L338,316 L334,206 L218,198Z" fill="{C["cream"]}"/>'
    for k in range(7):
        y = 222 + k * 12
        b += f'<line x1="{100}" y1="{y}" x2="{200 - (k==6)*50}" y2="{y-2}" stroke="{C["stone3"]}" stroke-width="2"/>'
        if k < 4:
            b += f'<line x1="{232}" y1="{y}" x2="{318 - (k==3)*44}" y2="{y+2}" stroke="{C["stone3"]}" stroke-width="2"/>'
    b += f'<text x="232" y="296" font-family="Onest, sans-serif" font-size="13" fill="{C["wood2"]}" transform="rotate(2 232 296)">10 років тому</text>'
    b += f'<rect x="290" y="236" width="26" height="44" rx="4" fill="{C["beam2"]}" transform="translate(30,-80)"/>'
    b += f'<circle cx="333" cy="178" r="46" fill="url(#halo)"/><rect x="322" y="156" width="22" height="34" rx="5" fill="{C["beam2"]}"/><rect x="318" y="150" width="30" height="8" rx="3" fill="{C["wood2"]}"/><rect x="318" y="190" width="30" height="8" rx="3" fill="{C["wood2"]}"/>'
    b += f'<path d="M48,600 q0,-150 60,-170 q40,-10 70,20" fill="{C["coral"]}"/><path d="M178,450 q30,-60 60,-130" stroke="{C["coral"]}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="238" cy="318" r="12" fill="{C["skin"]}"/>'
    b += f'<circle cx="40" cy="420" r="44" fill="{C["skin"]}"/><path d="M-6,418 q0,-56 46,-56 q46,0 46,40 q-30,-16 -62,-6 q-16,6 -30,22z" fill="{C["hair"]}"/><circle cx="12" cy="360" r="22" fill="{C["hair"]}"/>'
    b += f'<path d="M10,462 q30,22 64,0 l4,16 q-36,22 -72,0z" fill="{C["lav"]}"/>'
    save('ep1-3.svg', svg(W, H, b))

def ep1_4():
    r = random.Random(104)
    b = f'<rect width="{W}" height="{H}" fill="url(#s4)"/>' + stars(r, 80, W, 380, big=5)
    b += f'<rect y="380" width="{W}" height="{H-380}" fill="{C["sea"]}"/>' + waves(r, 0, W, 386, 600, C['sea3'], 26, .85, 2.2)
    b += f'<path d="{cr(jit([(-10,620),(-10,400),(60,370),(170,376),(230,420),(250,620)],3,r))}" fill="{C["rock"]}"/>'
    lh, (lx, ly) = lighthouse(110, 384, 250, True, r)
    b += beam(lx, ly, 330, -3, 4, .5)
    b += lh + lina(196, 424, .9, 'wave', 1) + dog(222, 426, .8, 1)
    b += f'<circle cx="320" cy="430" r="10" fill="url(#halo)"/><path d="M300,436 q20,6 40,0" stroke="{C["foam"]}" stroke-width="2" fill="none" opacity=".6"/>'
    save('ep1-4.svg', svg(W, H, b, sky('s4', C['deep'], C['night3'])))

def fin_1():
    r = random.Random(111)
    b = f'<rect width="{W}" height="{H}" fill="url(#f1)"/>' + stars(r, 90, W, 360, big=6)
    b += f'<path d="M70,90 a30,30 0 1 0 26,46 a24,24 0 1 1 -26,-46z" fill="{C["beam2"]}"/>'
    b += f'<rect y="370" width="{W}" height="{H-370}" fill="{C["sea"]}"/>' + waves(r, 0, W, 376, 600, C['sea3'], 24, .85, 2)
    b += f'<path d="{cr(jit([(80,620),(110,400),(200,366),(300,360),(380,372),(380,620)],3,r))}" fill="{C["rock"]}"/>'
    lh, (lx, ly) = lighthouse(262, 372, 260, True, r)
    b += beam(lx, ly, 330, 188, 7, .55, 'bml') + beam(lx, ly, 200, -8, 6, .4)
    b += lh + cottage(150, 392, 60, True)
    for i in range(9):
        x = 120 + i * 26; y = 430 + math.sin(i) * 6
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="url(#halo)"/><circle cx="{x}" cy="{y}" r="2.6" fill="{C["beam2"]}"/>'
    b += f'<path d="M116,428 Q230,446 340,426" stroke="{C["night2"]}" stroke-width="1.4" fill="none"/>'
    save('fin-1.svg', svg(W, H, b, sky('f1', C['deep'], C['night3'])))

def fin_2():
    r = random.Random(112)
    b = f'<rect width="{W}" height="{H}" fill="url(#f2)"/>' + stars(r, 70, W, 330, big=4)
    b += f'<path d="{cr(jit([(200,400),(240,300),(300,276),(380,280),(380,400)],3,r))}" fill="{C["night3"]}"/>'
    lh2, (x2, y2) = lighthouse(318, 286, 90, True, r, bands=C['leaf2'])
    b += beam(x2, y2, 300, 196, 4, .45, 'bml') + lh2
    b += f'<rect y="360" width="{W}" height="{H-360}" fill="{C["sea"]}"/>' + waves(r, 0, W, 366, 600, C['sea3'], 24, .85, 2)
    b += f'<path d="{cr(jit([(-10,620),(-10,410),(50,380),(140,388),(190,440),(200,620)],3,r))}" fill="{C["rock"]}"/>'
    lh, (lx, ly) = lighthouse(90, 392, 240, True, r)
    b += beam(lx, ly, 320, -12, 4, .5) + lh
    b += lina(160, 410, .8, 'lamp', 1)
    for k in range(5):
        b += f'<path d="M{150+k*30},{230-k*8} q4,-5 8,0 q4,-5 8,0" stroke="{C["foam"]}" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".8"/>'
    save('fin-2.svg', svg(W, H, b, sky('f2', C['deep'], C['haze'])))

def fin_4():
    r = random.Random(114)
    b = f'<rect width="{W}" height="{H}" fill="url(#f4)"/>'
    b += f'<circle cx="290" cy="300" r="64" fill="{C["beam2"]}" opacity=".95"/>'
    b += f'<rect y="300" width="{W}" height="100" fill="{C["dusk"]}"/>' + refl(290, 300, 110, 6) + waves(r, 0, W, 306, 400, '#FFFFFF', 12, .3, 1.6)
    b += f'<path d="{cr(jit([(-10,620),(-10,390),(120,372),(260,380),(380,396),(380,620)],3,r))}" fill="{C["haze"]}"/>'
    b += f'<path d="M30,330 Q180,360 340,328" stroke="{C["night2"]}" stroke-width="1.4" fill="none"/>'
    for i in range(10):
        x = 30 + i * 34; y = 330 + math.sin(i / 9 * math.pi) * 22
        col = [C['beam2'], C['coral'], C['lav'], C['leaf']][i % 4]
        b += f'<path d="M{x-7},{y} l7,14 l7,-14z" fill="{col}"/>'
    b += f'<rect x="96" y="452" width="176" height="12" rx="4" fill="{C["wood"]}"/><rect x="110" y="464" width="8" height="50" fill="{C["wood2"]}"/><rect x="250" y="464" width="8" height="50" fill="{C["wood2"]}"/>'
    b += f'<path d="M140,452 q8,-14 22,-14 q14,0 22,14z" fill="{C["coral"]}"/><circle cx="214" cy="446" r="7" fill="{C["leaf"]}"/><circle cx="228" cy="447" r="6.5" fill="{C["coral"]}"/>'
    b += f'<rect x="240" y="434" width="12" height="18" rx="3" fill="{C["beam2"]}"/><circle cx="246" cy="440" r="16" fill="url(#halo)"/>'
    b += lina(82, 520, 1.25, 'stand', 1)
    b += lina(296, 520, 1.3, 'wave', -1, coat=C['leaf2'])
    b += lina(330, 520, .85, 'stand', -1, coat=C['beam3'])
    b += dog(186, 540, 1.05, 1)
    save('fin-4.svg', svg(W, H, b, f'<linearGradient id="f4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["night2"]}"/><stop offset=".3" stop-color="{C["dusk"]}"/><stop offset=".5" stop-color="{C["apricot"]}"/></linearGradient>'))

for fn in (ep1_1, ep1_2, ep1_3, ep1_4, fin_1, fin_2, fin_4):
    fn()
