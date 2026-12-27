import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
"""Ілюстрації серіалу «Маяк на краю моря»: друкована пласка графіка, обмежена палітра, зерно."""
import random, math, os
OUT = ROOT+'/project/art/'
os.makedirs(OUT, exist_ok=True)

C = dict(deep='#0B1426', night='#142240', night2='#1B2A4A', night3='#243760', haze='#33497A', mist='#4A5F8E',
         sea='#112039', sea2='#18304F', sea3='#22416A', foam='#9FB0CC', stone='#E8ECF3', stone2='#C3CCDB', stone3='#8C99B3',
         beam='#FFC93C', beam2='#FFE38A', beam3='#F5A800', coral='#E2735A', coral2='#B4513E', skin='#EDB994', skin2='#C98E6A',
         hair='#2B1E1A', lav='#C9C0EA', cream='#F3E6D0', cream2='#D9C3A0', brown='#6B4428', wood='#7A5236', wood2='#4E3423',
         leaf='#9CC56B', leaf2='#6E9A47', paper='#FBF7EE', peach='#F6C89A', apricot='#F2A77A', dusk='#7C8FC4', rock='#2A3858', rock2='#1E2B47')


def cr(pts, closed=True, t=0.5):
    """Catmull-Rom → кубічні Безьє: мʼякі, трохи нерівні контури."""
    n = len(pts)
    if n < 3:
        return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if closed else pts[max(i - 1, 0)]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed else pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d + (' Z' if closed else '')


def jit(pts, a, r):
    return [(x + r.uniform(-a, a), y + r.uniform(-a, a)) for x, y in pts]


def poly(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'


def ridge(x0, x1, base, top, n, r, bottom):
    """Нерівний обрій / берег від x0 до x1."""
    pts = [(x0, bottom)]
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, base - r.uniform(0, top)))
    pts.append((x1, bottom))
    return pts


def stars(r, n, w, h, col='#FFFFFF', big=4):
    s = ''
    for i in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h)
        rad = r.choice([0.7, 0.9, 1.1, 1.4])
        op = r.uniform(.35, .9)
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad}" fill="{col}" opacity="{op:.2f}"/>'
    for i in range(big):
        x, y = r.uniform(10, w - 10), r.uniform(6, h * .8)
        k = r.uniform(3, 5)
        s += f'<path d="M{x},{y-k} Q{x},{y} {x+k},{y} Q{x},{y} {x},{y+k} Q{x},{y} {x-k},{y} Q{x},{y} {x},{y-k}Z" fill="{col}" opacity=".85"/>'
    return s


def waves(r, x0, x1, y0, y1, col, n=14, op=.5, w=1.6):
    s = ''
    for i in range(n):
        y = y0 + (y1 - y0) * (i / n) ** 1.3
        x = r.uniform(x0 - 20, x1)
        L = r.uniform(18, 60) * (0.5 + (y - y0) / (y1 - y0 + 1))
        s += f'<path d="M{x:.1f},{y:.1f} q{L/4:.1f},-3 {L/2:.1f},0 t{L/2:.1f},0" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" opacity="{op}"/>'
    return s


def grain(w, h, op=.10):
    return (f'<filter id="gr" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" stitchTiles="stitch"/>'
            f'<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 {op} 0"/></filter>'), f'<rect width="{w}" height="{h}" filter="url(#gr)" style="mix-blend-mode:overlay"/>'


def lighthouse(x, base, h=200, lit=True, r=None, bands=C['coral'], glow=True):
    """Маяк з нерівними стінами, двома кораловими смугами, галереєю й ліхтарем."""
    r = r or random.Random(3)
    wb, wt = h * .30, h * .19
    top = base - h
    L = [(x - wb / 2, base), (x - wt / 2, top)]
    body = poly([(x - wb / 2, base), (x - wt / 2 - 1, top), (x + wt / 2 + 1, top), (x + wb / 2, base)])
    s = f'<path d="{body}" fill="{C["stone"]}"/>'
    s += f'<path d="{poly([(x + wb*.08, base), (x + wt*.05, top), (x + wt / 2 + 1, top), (x + wb / 2, base)])}" fill="{C["stone2"]}" opacity=".55"/>'
    for f0, f1 in [(.22, .34), (.58, .70)]:
        y0, y1 = base - h * f1, base - h * f0
        w0 = wb - (wb - wt) * f1; w1 = wb - (wb - wt) * f0
        s += f'<path d="M{x-w0/2:.1f},{y0:.1f} Q{x:.1f},{y0+3:.1f} {x+w0/2:.1f},{y0:.1f} L{x+w1/2:.1f},{y1:.1f} Q{x:.1f},{y1+3:.1f} {x-w1/2:.1f},{y1:.1f}Z" fill="{bands}"/>'
    win = C['beam'] if lit else C['night3']
    for f in [.46, .82]:
        wy = base - h * f
        s += f'<rect x="{x-3.5:.1f}" y="{wy-7:.1f}" width="7" height="11" rx="3.5" fill="{win}"/>'
    s += f'<path d="M{x-wb*.13:.1f},{base} v-{h*.1:.1f} a{wb*.13:.1f},{wb*.13:.1f} 0 0 1 {wb*.26:.1f},0 v{h*.1:.1f}Z" fill="{C["night2"]}"/>'
    gw = wt * 1.5
    s += f'<rect x="{x-gw/2:.1f}" y="{top-5:.1f}" width="{gw:.1f}" height="6" rx="2" fill="{C["night2"]}"/>'
    for i in range(7):
        rx = x - gw / 2 + 2 + i * (gw - 4) / 6
        s += f'<line x1="{rx:.1f}" y1="{top-5:.1f}" x2="{rx:.1f}" y2="{top-14:.1f}" stroke="{C["night2"]}" stroke-width="1.4"/>'
    s += f'<line x1="{x-gw/2:.1f}" y1="{top-14:.1f}" x2="{x+gw/2:.1f}" y2="{top-14:.1f}" stroke="{C["night2"]}" stroke-width="2"/>'
    lw, lh = wt * .82, h * .13
    ly = top - 6 - lh
    if lit and glow:
        s += f'<circle cx="{x}" cy="{ly+lh/2:.1f}" r="{lh*2.4:.1f}" fill="url(#halo)"/>'
    s += f'<rect x="{x-lw/2:.1f}" y="{ly:.1f}" width="{lw:.1f}" height="{lh:.1f}" fill="{C["beam2"] if lit else C["mist"]}"/>'
    if lit:
        s += f'<ellipse cx="{x}" cy="{ly+lh/2:.1f}" rx="{lw*.28:.1f}" ry="{lh*.34:.1f}" fill="#FFFFFF" opacity=".9"/>'
    for i in range(1, 3):
        s += f'<line x1="{x-lw/2+i*lw/3:.1f}" y1="{ly:.1f}" x2="{x-lw/2+i*lw/3:.1f}" y2="{ly+lh:.1f}" stroke="{C["night2"]}" stroke-width="1.6"/>'
    s += f'<path d="M{x-lw/2-4:.1f},{ly+1:.1f} Q{x:.1f},{ly-lh*1.25:.1f} {x+lw/2+4:.1f},{ly+1:.1f}Z" fill="{C["night2"]}"/>'
    s += f'<line x1="{x}" y1="{ly-lh*.55:.1f}" x2="{x}" y2="{ly-lh*.95:.1f}" stroke="{C["night2"]}" stroke-width="2" stroke-linecap="round"/>'
    return s, (x, ly + lh / 2)


def beam(cx, cy, length, ang, spread, op=.55, gid='bm'):
    a0, a1 = math.radians(ang - spread), math.radians(ang + spread)
    p = [(cx, cy - 4), (cx + length * math.cos(a0), cy + length * math.sin(a0)), (cx + length * math.cos(a1), cy + length * math.sin(a1)), (cx, cy + 4)]
    return f'<path d="{poly(p)}" fill="url(#{gid})" opacity="{op}"/>'


def defs_common(extra=''):
    return f'''<radialGradient id="halo"><stop offset="0" stop-color="{C['beam']}" stop-opacity=".55"/><stop offset="1" stop-color="{C['beam']}" stop-opacity="0"/></radialGradient>
<linearGradient id="bm" x1="0" x2="1"><stop offset="0" stop-color="{C['beam2']}" stop-opacity=".95"/><stop offset="1" stop-color="{C['beam2']}" stop-opacity="0"/></linearGradient>
<linearGradient id="bml" x1="1" x2="0"><stop offset="0" stop-color="{C['beam2']}" stop-opacity=".95"/><stop offset="1" stop-color="{C['beam2']}" stop-opacity="0"/></linearGradient>{extra}'''


def lina(x, y, s=1.0, pose='stand', face=1, coat=None):
    """Ліна: кораловий дощовик, темний пучок, лавандовий шарф. (x, y) — точка між ногами на землі."""
    coat = coat or C['coral']
    g = f'<g transform="translate({x},{y}) scale({s*face},{s})">'
    if pose == 'crouch':
        g += f'<path d="M-9,0 l2,-12 h7 l1,12z" fill="{C["night2"]}"/><path d="M2,0 l1,-10 h8 l2,10z" fill="{C["night2"]}"/>'
        g += f'<path d="{cr([(-14,-6),(-12,-30),(0,-40),(12,-32),(16,-8),(2,-2)])}" fill="{coat}"/>'
        g += f'<path d="M10,-30 q14,6 18,20" stroke="{coat}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="28" cy="-9" r="3.2" fill="{C["skin"]}"/>'
        hy = -50
    elif pose == 'ladder':
        g += f'<rect x="-7" y="-16" width="5" height="16" rx="2" fill="{C["night2"]}"/><rect x="2" y="-14" width="5" height="14" rx="2" fill="{C["night2"]}"/>'
        g += f'<path d="{cr([(-11,-12),(-9,-40),(0,-48),(9,-40),(12,-12),(0,-9)])}" fill="{coat}"/>'
        g += f'<path d="M6,-40 q12,-8 16,-26" stroke="{coat}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M19,-70 l9,-4 l2,7 l-9,3z" fill="{C["paper"]}"/>'
        hy = -58
    else:
        g += f'<rect x="-7" y="-15" width="5.5" height="15" rx="2" fill="{C["night2"]}"/><rect x="1.5" y="-15" width="5.5" height="15" rx="2" fill="{C["night2"]}"/>'
        g += f'<path d="{cr([(-13,-12),(-10,-40),(0,-47),(10,-40),(13,-12),(0,-9)])}" fill="{coat}"/>'
        g += f'<path d="M-4,-14 l2,-28" stroke="{C["coral2"]}" stroke-width="1.4" opacity=".6"/>'
        if pose == 'wave':
            g += f'<path d="M8,-40 q10,-8 12,-24" stroke="{coat}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="20" cy="-66" r="3.4" fill="{C["skin"]}"/>'
        elif pose == 'lamp':
            g += f'<path d="M8,-38 q12,-2 14,-14" stroke="{coat}" stroke-width="6" fill="none" stroke-linecap="round"/><rect x="18" y="-60" width="9" height="10" rx="2" fill="{C["beam2"]}"/><circle cx="22.5" cy="-55" r="10" fill="url(#halo)"/>'
        else:
            g += f'<path d="M9,-38 q4,12 2,22" stroke="{coat}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        g += f'<path d="M-9,-38 q-4,12 -2,22" stroke="{coat}" stroke-width="6" fill="none" stroke-linecap="round"/>'
        hy = -55
    g += f'<path d="M-8,{hy+8} q8,6 16,0 l1,4 q-9,6 -18,0z" fill="{C["lav"]}"/>'
    g += f'<circle cx="0" cy="{hy}" r="8.5" fill="{C["skin"]}"/>'
    g += f'<path d="M-9,{hy+1} q0,-11 9,-11 q9,0 9,8 q-6,-3 -12,-1 q-3,1 -6,4z" fill="{C["hair"]}"/>'
    g += f'<circle cx="-6" cy="{hy-9}" r="4.6" fill="{C["hair"]}"/>'
    g += f'<circle cx="4" cy="{hy+1}" r="1.1" fill="{C["hair"]}"/><path d="M2,{hy+4.5} q2,1.4 4,0" stroke="{C["skin2"]}" stroke-width="1.1" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def dog(x, y, s=1.0, face=1, sniff=False):
    """Пес Бриз: кремовий, з темним вухом."""
    g = f'<g transform="translate({x},{y}) scale({s*face},{s})">'
    g += f'<path d="M-16,-12 q-10,-8 -6,-18" stroke="{C["cream"]}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    for lx in (-12, -6, 6, 11):
        g += f'<rect x="{lx-2}" y="-9" width="4.4" height="9" rx="2" fill="{C["cream2"]}"/>'
    g += f'<path d="{cr([(-17,-10),(-14,-20),(4,-22),(14,-16),(12,-8),(-6,-6)])}" fill="{C["cream"]}"/>'
    hy = -14 if sniff else -24
    hx = 18 if sniff else 14
    g += f'<circle cx="{hx}" cy="{hy}" r="7.5" fill="{C["cream"]}"/><path d="M{hx+5},{hy+1} q6,1 7,4 q-4,3 -8,1z" fill="{C["cream"]}"/><circle cx="{hx+11.5}" cy="{hy+3.5}" r="1.8" fill="{C["hair"]}"/>'
    g += f'<path d="M{hx-4},{hy-5} q-5,4 -3,12 q4,-3 6,-9z" fill="{C["brown"]}"/><circle cx="{hx+3}" cy="{hy-1}" r="1.2" fill="{C["hair"]}"/>'
    g += f'<path d="M{hx-6},{hy+6} q6,3 12,0" stroke="{C["lav"]}" stroke-width="2.4" fill="none"/>'
    return g + '</g>'


def cottage(x, base, w=64, lit=True):
    h = w * .55
    s = f'<rect x="{x}" y="{base-h:.1f}" width="{w}" height="{h:.1f}" fill="{C["stone2"]}"/>'
    s += f'<path d="M{x-6},{base-h+1:.1f} L{x+w/2:.1f},{base-h-w*.42:.1f} L{x+w+6},{base-h+1:.1f}Z" fill="{C["night3"]}"/>'
    s += f'<rect x="{x+w*.68:.1f}" y="{base-h-w*.42:.1f}" width="8" height="{w*.28:.1f}" fill="{C["night3"]}"/>'
    wc = C['beam'] if lit else C['night3']
    s += f'<rect x="{x+w*.16:.1f}" y="{base-h*.68:.1f}" width="{w*.22:.1f}" height="{h*.36:.1f}" rx="2" fill="{wc}"/>'
    s += f'<rect x="{x+w*.56:.1f}" y="{base-h*.62:.1f}" width="{w*.2:.1f}" height="{h*.62:.1f}" rx="2" fill="{C["night2"]}"/>'
    if lit:
        s += f'<rect x="{x+w*.16:.1f}" y="{base-h*.68:.1f}" width="{w*.22:.1f}" height="{h*.36:.1f}" rx="2" fill="none" stroke="{C["beam2"]}" stroke-width="5" opacity=".25"/>'
    return s


def boat(x, y, s=1.0, lamp=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-46,-8 Q-40,10 -20,12 L28,12 Q44,8 50,-10 Q2,-2 -46,-8Z" fill="{C["wood2"]}"/>'
    g += f'<path d="M-44,-6 Q2,0 48,-8" stroke="{C["wood"]}" stroke-width="3" fill="none"/>'
    g += f'<rect x="-14" y="-24" width="26" height="16" rx="2" fill="{C["wood"]}"/><rect x="-9" y="-20" width="7" height="6" rx="1" fill="{C["beam"] if lamp else C["night3"]}"/>'
    g += f'<line x1="22" y1="-8" x2="22" y2="-64" stroke="{C["wood2"]}" stroke-width="2.6"/><path d="M22,-60 L46,-18 L24,-16Z" fill="{C["foam"]}" opacity=".8"/>'
    return g + '</g>'


def refl(cx, y, w, n):
    s = ''
    for i in range(n):
        ww = w * (1 - i / n) * (0.75 + 0.25 * ((i * 37) % 5) / 4)
        s += f'<rect x="{cx-ww/2:.1f}" y="{y+4+i*9}" width="{ww:.1f}" height="3.2" rx="1.6" fill="{C["beam2"]}" opacity="{.8-i*.08:.2f}"/>'
    return s


def svg(w, h, body, defs='', css=''):
    gdef, grect = grain(w, h)
    st = f'<style>{css}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>' if css else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice">{st}<defs>{defs_common(defs)}{gdef}</defs>{body}{grect}</svg>'


def save(name, s):
    open(OUT + name, 'w').write(s)
    print(name, len(s))


# ---------- E12, серія 2: сцена 1 — ніч, маяк світить, хтось на рифі ----------
def ep2_1():
    W, H, r = 366, 600, random.Random(11)
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>' + stars(r, 70, W, 330, big=5)
    b += f'<path d="M300,64 a26,26 0 1 0 22,40 a20,20 0 1 1 -22,-40z" fill="{C["beam2"]}" opacity=".9"/>'
    b += f'<path d="{poly(ridge(0, W, 380, 14, 9, r, 420))}" fill="{C["night3"]}" opacity=".7"/>'
    b += f'<rect y="378" width="{W}" height="{H-378}" fill="{C["sea"]}"/>'
    lh, (lx, ly) = lighthouse(96, 392, 230, True, r)
    b += beam(lx, ly, 380, -4, 7, .6)
    b += f'<path d="M150,390 L366,330 L366,372 Z" fill="{C["beam2"]}" opacity=".08"/>'
    b += waves(r, 0, W, 392, 600, C['sea3'], 26, .9, 2.2) + waves(r, 140, W, 395, 470, C['beam2'], 7, .35, 1.6)
    b += f'<path d="{cr(jit([(-10,600),(-10,420),(30,392),(70,384),(140,392),(176,420),(196,470),(214,600)],3,r))}" fill="{C["rock"]}"/>'
    b += f'<path d="{cr(jit([(-10,600),(-6,470),(40,440),(110,446),(160,480),(178,600)],3,r))}" fill="{C["rock2"]}"/>'
    b += lh + cottage(118, 394, 50, True)
    b += lina(160, 396, .62, 'stand', -1)
    for rx, ry, rw in [(268, 430, 46), (304, 440, 30), (330, 436, 22)]:
        b += f'<path d="{cr(jit([(rx-rw/2,ry+6),(rx-rw/3,ry-8),(rx,ry-12),(rx+rw/3,ry-6),(rx+rw/2,ry+6)],2,r))}" fill="{C["rock"]}"/>'
    b += f'<circle cx="276" cy="414" r="9" fill="url(#halo)"/><circle cx="276" cy="414" r="2.2" fill="{C["beam2"]}"/>'
    d = f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset=".7" stop-color="{C["night2"]}"/><stop offset="1" stop-color="{C["haze"]}"/></linearGradient>'
    save('ep2-1.svg', svg(W, H, b, d))


# ---------- сцена 2 — Ліна відтирає лінзу ----------
def ep2_2():
    W, H, r = 366, 600, random.Random(5)
    b = f'<rect width="{W}" height="{H}" fill="{C["night2"]}"/>'
    for i in range(6):
        x = i * 66 - 10
        b += f'<rect x="{x}" y="0" width="60" height="420" fill="{C["night"]}" opacity=".55"/>'
    b += f'<rect x="0" y="0" width="{W}" height="420" fill="url(#win)" opacity=".7"/>' + stars(r, 30, W, 240, big=2)
    for i in range(7):
        b += f'<rect x="{i*61-4}" y="0" width="7" height="430" fill="{C["deep"]}"/>'
    b += f'<rect y="420" width="{W}" height="{H-420}" fill="{C["wood2"]}"/>'
    for i in range(9):
        b += f'<line x1="0" y1="{430+i*20}" x2="{W}" y2="{432+i*20+r.uniform(-2,2):.1f}" stroke="{C["wood"]}" stroke-width="2" opacity=".6"/>'
    cx, cy = 200, 250
    b += f'<circle cx="{cx}" cy="{cy}" r="190" fill="url(#halo)" class="pulse"/>'
    b += f'<path d="M{cx-92},{cy+150} L{cx-80},{cy-140} Q{cx},{cy-182} {cx+80},{cy-140} L{cx+92},{cy+150} Q{cx},{cy+176} {cx-92},{cy+150}Z" fill="{C["beam2"]}"/>'
    for k in range(1, 8):
        y = cy - 140 + k * 36
        b += f'<path d="M{cx-84-k*1.2:.1f},{y} Q{cx},{y+18} {cx+84+k*1.2:.1f},{y}" stroke="{C["beam3"]}" stroke-width="3" fill="none" opacity=".55"/>'
    b += f'<ellipse cx="{cx}" cy="{cy+6}" rx="34" ry="44" fill="#FFFFFF" opacity=".92"/>'
    b += f'<path d="M{cx-60},{cy-90} q-10,40 4,90" stroke="#FFFFFF" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/>'
    b += f'<rect x="{cx-110}" y="{cy+150}" width="220" height="24" rx="6" fill="{C["night3"]}"/><rect x="{cx-30}" y="{cy+174}" width="60" height="{420-cy-174}" fill="{C["night3"]}"/>'
    lx = 64
    b += f'<line x1="{lx}" y1="560" x2="{lx+26}" y2="300" stroke="{C["wood"]}" stroke-width="6" stroke-linecap="round"/><line x1="{lx+40}" y1="560" x2="{lx+56}" y2="300" stroke="{C["wood"]}" stroke-width="6" stroke-linecap="round"/>'
    for k in range(6):
        y = 530 - k * 44
        b += f'<line x1="{lx+3+k*4.3:.1f}" y1="{y}" x2="{lx+43+k*2.5:.1f}" y2="{y}" stroke="{C["wood"]}" stroke-width="5" stroke-linecap="round"/>'
    b += lina(96, 354, 1.25, 'ladder', 1)
    b += dog(250, 522, 1.25, -1)
    b += f'<path d="M300,520 q8,-12 4,-24 q10,8 6,24z" fill="{C["paper"]}" opacity=".0"/>'
    for sx, sy in [(260, 120), (300, 190), (132, 96)]:
        b += f'<path d="M{sx},{sy-7} Q{sx},{sy} {sx+7},{sy} Q{sx},{sy} {sx},{sy+7} Q{sx},{sy} {sx-7},{sy} Q{sx},{sy} {sx},{sy-7}Z" fill="#FFFFFF" class="tw" style="animation-delay:{r.uniform(0,1.5):.1f}s"/>'
    d = f'<linearGradient id="win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset="1" stop-color="{C["haze"]}"/></linearGradient>'
    css = '.tw{animation:tw 2.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}@keyframes tw{0%,100%{opacity:.2;transform:scale(.6)}50%{opacity:1;transform:scale(1)}}.pulse{animation:pl 3s ease-in-out infinite}@keyframes pl{50%{opacity:.75}}'
    save('ep2-2.svg', svg(W, H, b, d, css))


# ---------- сцена 3 — три спалахи з човна ----------
def ep2_3():
    W, H, r = 366, 600, random.Random(23)
    b = f'<rect width="{W}" height="{H}" fill="url(#sky3)"/>' + stars(r, 60, W, 300, big=3)
    b += f'<rect y="300" width="{W}" height="{H-300}" fill="{C["sea"]}"/>' + waves(r, 0, W, 306, 600, C['sea3'], 30, .8, 2)
    b += boat(250, 330, .9, True)
    for i, (fx, fy) in enumerate([(232, 262), (250, 248), (268, 262)]):
        b += f'<g class="fl" style="animation-delay:{i*0.35:.2f}s"><circle cx="{fx}" cy="{fy}" r="16" fill="url(#halo)"/><path d="M{fx},{fy-9} Q{fx},{fy} {fx+9},{fy} Q{fx},{fy} {fx},{fy+9} Q{fx},{fy} {fx-9},{fy} Q{fx},{fy} {fx},{fy-9}Z" fill="{C["beam2"]}"/></g>'
    b += f'<path d="M226,342 q24,6 50,0" stroke="{C["beam2"]}" stroke-width="2" opacity=".35" fill="none"/>'
    b += f'<rect x="0" y="440" width="{W}" height="{H-440}" fill="{C["wood2"]}"/>'
    for i in range(8):
        y = 446 + i * (20 + i * 2.4)
        b += f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="{C["wood"]}" stroke-width="{1.5+i*.4:.1f}" opacity=".7"/>'
    for i in range(10):
        b += f'<rect x="{6+i*40}" y="382" width="5" height="58" rx="2" fill="{C["wood"]}"/>'
    b += f'<rect x="0" y="376" width="{W}" height="8" rx="3" fill="{C["wood"]}"/>'
    b += f'<rect x="0" y="434" width="{W}" height="8" fill="{C["wood"]}"/>'
    b += f'<path d="M250,520 q30,-10 60,4 q-20,14 -60,-4z" fill="{C["sea3"]}" opacity=".0"/>'
    b += f'<g transform="translate(270,470)"><path d="M0,0 h44 v30 h-44z" fill="{C["wood"]}"/><path d="M0,0 h44 v30 h-44z M0,10 h44 M0,20 h44" stroke="{C["wood2"]}" stroke-width="1.6" fill="none"/><circle cx="22" cy="-10" r="9" fill="none" stroke="{C["foam"]}" stroke-width="3"/></g>'
    b += dog(214, 520, 1.15, -1)
    b += lina(96, 440, 1.6, 'lamp', 1)
    b += f'<path d="M134,358 L230,268" stroke="{C["beam2"]}" stroke-width="1.6" stroke-dasharray="3 9" opacity=".55"/>'
    d = f'<linearGradient id="sky3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset="1" stop-color="{C["night3"]}"/></linearGradient>'
    css = '.fl{animation:fl 2.1s ease-in-out infinite;opacity:.25}@keyframes fl{0%,100%{opacity:.25}12%,30%{opacity:1}}'
    save('ep2-3.svg', svg(W, H, b, d, css))


# ---------- сцена 4 — світанок, кошик яблук і записка ----------
def ep2_4():
    W, H, r = 366, 600, random.Random(31)
    b = f'<rect width="{W}" height="{H}" fill="url(#dawn)"/>'
    b += f'<circle cx="250" cy="300" r="74" fill="{C["beam2"]}" opacity=".95"/><circle cx="250" cy="300" r="120" fill="{C["beam2"]}" opacity=".18"/>'
    for i, (gx, gy) in enumerate([(70, 120), (98, 106), (300, 150)]):
        b += f'<path d="M{gx-9},{gy} q5,-6 9,0 q5,-6 9,0" stroke="{C["night2"]}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    b += f'<rect y="300" width="{W}" height="120" fill="{C["dusk"]}"/>' + waves(r, 0, W, 306, 400, '#FFFFFF', 14, .35, 1.8)
    b += refl(250, 306, 120, 7)
    lh, _ = lighthouse(48, 300, 120, False, r, glow=False)
    b += f'<path d="{cr(jit([(-10,320),(10,292),(60,286),(96,300),(110,320)],2,r))}" fill="{C["haze"]}"/>' + lh
    b += f'<path d="{cr(jit([(-10,600),(-10,420),(80,396),(200,404),(300,392),(380,410),(380,600)],4,r))}" fill="{C["peach"]}"/>'
    b += f'<path d="{cr(jit([(-10,600),(-10,470),(120,452),(250,466),(380,450),(380,600)],4,r))}" fill="{C["apricot"]}" opacity=".55"/>'
    for i in range(18):
        b += f'<circle cx="{r.uniform(0,W):.1f}" cy="{r.uniform(420,590):.1f}" r="{r.uniform(.8,1.8):.1f}" fill="{C["wood"]}" opacity=".35"/>'
    bx, by = 206, 492
    b += f'<ellipse cx="{bx}" cy="{by+36}" rx="56" ry="9" fill="{C["wood2"]}" opacity=".25"/>'
    b += f'<path d="M{bx-44},{by-6} Q{bx},{by-78} {bx+44},{by-6}" stroke="{C["wood"]}" stroke-width="6" fill="none"/>'
    for ax, ay, col in [(-26, -12, 'leaf'), (-8, -18, 'coral'), (10, -14, 'leaf'), (28, -10, 'leaf2'), (0, -6, 'leaf'), (-18, -2, 'coral')]:
        b += f'<circle cx="{bx+ax}" cy="{by+ay}" r="11" fill="{C[col]}"/><path d="M{bx+ax},{by+ay-11} q2,-5 6,-6" stroke="{C["wood2"]}" stroke-width="1.6" fill="none"/>'
    b += f'<path d="M{bx-48},{by-4} L{bx+48},{by-4} L{bx+38},{by+34} L{bx-38},{by+34}Z" fill="{C["wood"]}"/>'
    for k in range(4):
        y = by + 4 + k * 8
        b += f'<path d="M{bx-46+k*2.4:.1f},{y} Q{bx},{y+4} {bx+46-k*2.4:.1f},{y}" stroke="{C["wood2"]}" stroke-width="1.6" fill="none"/>'
    for k in range(7):
        x = bx - 36 + k * 12
        b += f'<line x1="{x}" y1="{by-2}" x2="{x*0.98+bx*0.02:.1f}" y2="{by+32}" stroke="{C["wood2"]}" stroke-width="1.2" opacity=".6"/>'
    b += f'<g transform="translate({bx+30},{by-34}) rotate(14)"><rect width="34" height="24" rx="2" fill="{C["paper"]}"/><path d="M6,8 h20 M6,14 h16" stroke="{C["stone3"]}" stroke-width="1.6"/></g>'
    b += lina(108, 520, 1.45, 'crouch', 1)
    b += dog(300, 520, 1.3, -1, True)
    d = f'<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["dusk"]}"/><stop offset=".45" stop-color="{C["peach"]}"/><stop offset=".52" stop-color="{C["apricot"]}"/></linearGradient>'
    save('ep2-4.svg', svg(W, H, b, d))


# ---------- E11: панорама світу (шапка 390×300) ----------
def world_sea(W=390, H=300, name='world-sea.svg', lit=2):
    r = random.Random(41)
    b = f'<rect width="{W}" height="{H}" fill="url(#skyw)"/>' + stars(r, 45, W, 170, big=3)
    b += f'<path d="{poly(ridge(0, W, 222, 10, 10, r, 240))}" fill="{C["night3"]}" opacity=".8"/>'
    b += f'<rect y="220" width="{W}" height="{H-220}" fill="{C["sea"]}"/>' + waves(r, 0, W, 226, 300, C['sea3'], 16, .9, 2)
    b += f'<path d="{cr(jit([(170,320),(190,250),(250,226),(320,214),(400,220),(400,320)],3,r))}" fill="{C["rock"]}"/>'
    lh, (lx, ly) = lighthouse(326, 232, 124, True, r)
    b += beam(lx, ly, 300, 192, 6, .45, 'bml')
    b += lh + cottage(246, 232, 44, True)
    b += f'<path d="M200,300 Q240,262 300,248" stroke="{C["stone3"]}" stroke-width="3" fill="none" stroke-dasharray="2 6" opacity=".7"/>'
    b += lina(226, 276, .6, 'stand', 1) + dog(250, 278, .55, 1)
    d = f'<linearGradient id="skyw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset="1" stop-color="{C["haze"]}"/></linearGradient>'
    save(name, svg(W, H, b, d))


# ---------- E01: привітання — Ліна на галереї махає ----------
def welcome():
    W, H, r = 390, 520, random.Random(51)
    b = f'<rect width="{W}" height="{H}" fill="url(#skyx)"/>' + stars(r, 60, W, 360, big=5)
    b += f'<rect y="420" width="{W}" height="{H-420}" fill="{C["sea"]}"/>' + waves(r, 0, W, 426, 520, C['sea3'], 16, .8, 2)
    tx, top = 200, 190
    b += f'<circle cx="{tx}" cy="{top-50}" r="150" fill="url(#halo)"/>'
    b += beam(tx, top - 50, 360, 196, 9, .5, 'bml') + beam(tx, top - 50, 300, -14, 7, .35)
    b += f'<path d="M{tx-58},{H} L{tx-40},{top} L{tx+40},{top} L{tx+58},{H}Z" fill="{C["stone"]}"/>'
    b += f'<path d="M{tx+8},{H} L{tx+6},{top} L{tx+40},{top} L{tx+58},{H}Z" fill="{C["stone2"]}" opacity=".5"/>'
    b += f'<path d="M{tx-50},{top+120} Q{tx},{top+128} {tx+50},{top+120} L{tx+53},{top+168} Q{tx},{top+176} {tx-53},{top+168}Z" fill="{C["coral"]}"/>'
    b += f'<rect x="{tx-8}" y="{top+56}" width="16" height="24" rx="8" fill="{C["beam"]}"/>'
    b += f'<rect x="{tx-64}" y="{top-12}" width="128" height="12" rx="3" fill="{C["night2"]}"/>'
    for i in range(11):
        x = tx - 60 + i * 12
        b += f'<line x1="{x}" y1="{top-12}" x2="{x}" y2="{top-40}" stroke="{C["night2"]}" stroke-width="2.4"/>'
    b += f'<line x1="{tx-64}" y1="{top-40}" x2="{tx+64}" y2="{top-40}" stroke="{C["night2"]}" stroke-width="3.4"/>'
    b += f'<rect x="{tx-34}" y="{top-92}" width="68" height="80" fill="{C["beam2"]}"/><ellipse cx="{tx}" cy="{top-52}" rx="18" ry="24" fill="#FFFFFF" opacity=".9"/>'
    for i in (1, 2):
        b += f'<line x1="{tx-34+i*22.7:.1f}" y1="{top-92}" x2="{tx-34+i*22.7:.1f}" y2="{top-12}" stroke="{C["night2"]}" stroke-width="2.6"/>'
    b += f'<path d="M{tx-42},{top-90} Q{tx},{top-150} {tx+42},{top-90}Z" fill="{C["night2"]}"/><line x1="{tx}" y1="{top-128}" x2="{tx}" y2="{top-146}" stroke="{C["night2"]}" stroke-width="3" stroke-linecap="round"/>'
    b += lina(tx + 46, top - 12, 1.05, 'wave', 1)
    b += f'<g opacity=".9"><path d="M60,120 q6,-7 12,0 q6,-7 12,0" stroke="{C["foam"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M300,80 q5,-6 10,0 q5,-6 10,0" stroke="{C["foam"]}" stroke-width="2" fill="none" stroke-linecap="round"/></g>'
    d = f'<linearGradient id="skyx" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset="1" stop-color="{C["night3"]}"/></linearGradient>'
    save('welcome.svg', svg(W, H, b, d))


# ---------- E13: фінал — світанок, човен підходить до берега ----------
def finale():
    W, H, r = 390, 330, random.Random(61)
    b = f'<rect width="{W}" height="{H}" fill="url(#fin)"/>' + stars(r, 18, W, 90, big=1)
    b += f'<circle cx="120" cy="250" r="70" fill="{C["beam2"]}"/><circle cx="120" cy="250" r="118" fill="{C["beam2"]}" opacity=".2"/>'
    b += f'<rect y="250" width="{W}" height="{H-250}" fill="{C["dusk"]}"/>' + waves(r, 0, W, 256, 330, '#FFFFFF', 12, .35, 1.8)
    b += refl(120, 256, 130, 6)
    b += boat(196, 284, .6, False)
    lh, (lx, ly) = lighthouse(336, 266, 118, True, r)
    b += f'<path d="{cr(jit([(230,340),(240,276),(280,256),(350,250),(400,262),(400,340)],3,r))}" fill="{C["haze"]}"/>' + lh
    b += lina(276, 276, .55, 'wave', -1) + dog(256, 278, .5, -1)
    for gx, gy in [(180, 120), (204, 108), (240, 140)]:
        b += f'<path d="M{gx-8},{gy} q4,-5 8,0 q4,-5 8,0" stroke="{C["night2"]}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    d = f'<linearGradient id="fin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["night2"]}"/><stop offset=".45" stop-color="#4E5D99"/><stop offset=".78" stop-color="{C["apricot"]}"/><stop offset="1" stop-color="{C["peach"]}"/></linearGradient>'
    save('finale.svg', svg(W, H, b, d))


# ---------- E14: мініатюри світів 366×110 ----------
def worlds():
    W, H = 366, 110
    r = random.Random(71)
    b = f'<rect width="{W}" height="{H}" fill="url(#ws)"/>' + stars(r, 26, W, 60, big=2)
    b += f'<rect y="78" width="{W}" height="32" fill="{C["sea"]}"/>' + waves(r, 0, W, 82, 110, C['sea3'], 8, .9, 1.6)
    lh, (lx, ly) = lighthouse(290, 86, 52, True, r)
    b += f'<path d="{cr(jit([(220,120),(240,86),(300,78),(380,84),(380,120)],2,r))}" fill="{C["rock"]}"/>' + beam(lx, ly, 220, 188, 6, .45, 'bml') + lh
    b += lina(250, 88, .32, 'stand', 1)
    d = f'<linearGradient id="ws" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset="1" stop-color="{C["haze"]}"/></linearGradient>'
    save('world-sea-sm.svg', svg(W, H, b, d))

    r = random.Random(72)
    b = f'<rect width="{W}" height="{H}" fill="url(#sp)"/>' + stars(r, 50, W, H, big=4)
    b += f'<circle cx="70" cy="120" r="70" fill="#6F5BC4"/><path d="M0,104 Q70,84 140,110" stroke="#9C8BE0" stroke-width="5" fill="none" opacity=".7"/>'
    sx, sy = 236, 56
    b += f'<rect x="{sx-70}" y="{sy-6}" width="140" height="12" rx="6" fill="{C["stone2"]}"/>'
    for k, (mx, mw, lit) in enumerate([(-54, 30, True), (-16, 34, False), (24, 30, True)]):
        b += f'<rect x="{sx+mx}" y="{sy-17}" width="{mw}" height="34" rx="12" fill="{C["stone"]}"/><rect x="{sx+mx+8}" y="{sy-6}" width="{mw-16}" height="10" rx="5" fill="{C["beam"] if lit else C["night3"]}"/>'
    b += f'<rect x="{sx-120}" y="{sy-4}" width="40" height="8" fill="#5B6FA8"/><rect x="{sx+80}" y="{sy-4}" width="40" height="8" fill="#5B6FA8"/>'
    b += f'<path d="M{sx-118},{sy-14} h36 v28 h-36z M{sx+82},{sy-14} h36 v28 h-36z" fill="#3B4F8E" opacity=".9"/>'
    d = f'<linearGradient id="sp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2A1F5C"/><stop offset="1" stop-color="#120D2E"/></linearGradient>'
    save('world-space-sm.svg', svg(W, H, b, d))

    r = random.Random(73)
    b = f'<rect width="{W}" height="{H}" fill="url(#fo)"/>'
    for i in range(16):
        x = r.uniform(-10, W + 10); h = r.uniform(50, 96); w = r.uniform(26, 44)
        col = r.choice(['#1F4F3A', '#2F6B4F', '#174030'])
        b += f'<path d="M{x:.1f},{H-h:.1f} L{x+w/2:.1f},{H} L{x-w/2:.1f},{H}Z" fill="{col}"/>'
    hx = 196
    b += f'<rect x="{hx-34}" y="58" width="68" height="40" fill="{C["wood"]}"/><path d="M{hx-42},60 L{hx},30 L{hx+42},60Z" fill="{C["wood2"]}"/>'
    b += f'<rect x="{hx-24}" y="68" width="18" height="14" rx="2" fill="{C["beam"]}"/><rect x="{hx+6}" y="70" width="14" height="28" rx="2" fill="{C["wood2"]}"/>'
    b += f'<path d="M{hx+20},34 q-6,-8 0,-14 q6,-6 0,-12" stroke="#DCE8DF" stroke-width="3" fill="none" opacity=".6" stroke-linecap="round"/>'
    b += f'<rect y="98" width="{W}" height="12" fill="#123526"/>'
    d = f'<linearGradient id="fo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3D7A5C"/><stop offset="1" stop-color="#1A4632"/></linearGradient>'
    save('world-forest-sm.svg', svg(W, H, b, d))


def paywall():
    W, H, r = 390, 190, random.Random(81)
    b = f'<rect width="{W}" height="{H}" fill="url(#pw)"/>' + stars(r, 40, W, 150, big=3)
    b += f'<rect y="160" width="{W}" height="30" fill="{C["sea"]}"/>' + waves(r, 0, W, 164, 190, C['sea3'], 8, .9, 1.8)
    lh, (lx, ly) = lighthouse(195, 172, 112, True, r)
    b += beam(lx, ly, 260, 186, 6, .45, 'bml') + beam(lx, ly, 260, -6, 6, .45)
    b += f'<path d="{cr(jit([(120,200),(140,170),(195,160),(250,168),(270,200)],2,r))}" fill="{C["rock"]}"/>' + lh
    b += lina(232, 170, .42, 'wave', 1)
    d = f'<linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["deep"]}"/><stop offset="1" stop-color="{C["night3"]}"/></linearGradient>'
    save('paywall.svg', svg(W, H, b, d))


if __name__ == '__main__':
    ep2_1(); ep2_2(); paywall(); ep2_3(); ep2_4(); world_sea(); welcome(); finale(); worlds()
