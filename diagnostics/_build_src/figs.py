"""SVG pictures for the KCE diagnostics (navy #0A1F3D, blue #0047BA, gold #C9A84C, red #DB2F30)."""
import math
N, B, G, R, W = '#0A1F3D', '#0047BA', '#C9A84C', '#DB2F30', '#ffffff'
F = 'font-family="Arial,Helvetica,sans-serif"'

def svg(w, h, body, label):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="max-width:100%;height:auto">{body}</svg>'

def emoji_groups(groups, each, emo, label):
    """Equal groups drawn as rounded boxes, each holding the same number of emoji."""
    bw = max(70, 34 * min(each, 3) + 16); rows = math.ceil(each / 3); bh = 34 * rows + 18
    w = groups * (bw + 14) + 10; body = ''
    for g in range(groups):
        x = 10 + g * (bw + 14)
        body += f'<rect x="{x}" y="8" width="{bw}" height="{bh}" rx="14" fill="#fdf8ec" stroke="{G}" stroke-width="3"/>'
        for k in range(each):
            cx = x + 12 + (k % 3) * 34 + 17; cy = 8 + 12 + (k // 3) * 34 + 18
            body += f'<text x="{cx}" y="{cy}" text-anchor="middle" font-size="28">{emo}</text>'
    return svg(w, bh + 16, body, label)

def dot_array(rows, cols, label, color=B):
    w, h = cols * 34 + 20, rows * 34 + 20
    body = ''.join(f'<circle cx="{27 + c * 34}" cy="{27 + r * 34}" r="12" fill="{color}"/>' for r in range(rows) for c in range(cols))
    return svg(w, h, body, label)

def fraction_circle(parts, shaded, label, r=70):
    cx = cy = r + 8; body = ''
    for i in range(parts):
        a0 = -math.pi / 2 + 2 * math.pi * i / parts; a1 = -math.pi / 2 + 2 * math.pi * (i + 1) / parts
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0); x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        fill = B if i < shaded else W
        body += f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 0,1 {x1:.1f},{y1:.1f} Z" fill="{fill}" stroke="{N}" stroke-width="3"/>'
    return svg(2 * r + 16, 2 * r + 16, body, label)

def clock(h, m, label):
    cx = cy = 80; body = f'<circle cx="{cx}" cy="{cy}" r="74" fill="#fff" stroke="{N}" stroke-width="4"/>'
    for n in range(1, 13):
        a = math.radians(n * 30 - 90)
        body += f'<text x="{cx + 58 * math.cos(a):.1f}" y="{cy + 58 * math.sin(a) + 6:.1f}" text-anchor="middle" {F} font-size="16" font-weight="bold" fill="{N}">{n}</text>'
    for t in range(60):
        a = math.radians(t * 6 - 90); r1 = 70 if t % 5 else 66
        body += f'<line x1="{cx + r1 * math.cos(a):.1f}" y1="{cy + r1 * math.sin(a):.1f}" x2="{cx + 74 * math.cos(a):.1f}" y2="{cy + 74 * math.sin(a):.1f}" stroke="{N}" stroke-width="{2 if t % 5 == 0 else 1}"/>'
    ha = math.radians((h % 12) * 30 + m * 0.5 - 90); ma = math.radians(m * 6 - 90)
    body += f'<line x1="{cx}" y1="{cy}" x2="{cx + 36 * math.cos(ha):.1f}" y2="{cy + 36 * math.sin(ha):.1f}" stroke="{N}" stroke-width="7" stroke-linecap="round"/>'
    body += f'<line x1="{cx}" y1="{cy}" x2="{cx + 56 * math.cos(ma):.1f}" y2="{cy + 56 * math.sin(ma):.1f}" stroke="{B}" stroke-width="4" stroke-linecap="round"/>'
    body += f'<circle cx="{cx}" cy="{cy}" r="5" fill="{G}"/>'
    return svg(160, 160, body, label)

def coins(spec, label):
    """spec: list of (cents, name). Drawn as labeled circles, sized like real coins."""
    size = {25: 34, 10: 25, 5: 30, 1: 27}
    col = {25: '#cfd3d8', 10: '#cfd3d8', 5: '#cfd3d8', 1: '#d7a06b'}
    x = 10; body = ''
    for c, nm in spec:
        r = size[c]; body += f'<circle cx="{x + r}" cy="48" r="{r}" fill="{col[c]}" stroke="{N}" stroke-width="2"/>'
        body += f'<text x="{x + r}" y="53" text-anchor="middle" {F} font-size="15" font-weight="bold" fill="{N}">{c}¢</text>'
        body += f'<text x="{x + r}" y="{56 + r + 16}" text-anchor="middle" {F} font-size="12" fill="{N}">{nm}</text>'
        x += 2 * r + 14
    return svg(x, 120, body, label)

def bar_graph(title, cats, vals, label, top=8):
    w, h = 90 + 90 * len(cats), 250; base = 200; unit = 170 / top
    body = f'<text x="{w / 2}" y="18" text-anchor="middle" {F} font-size="15" font-weight="bold" fill="{N}">{title}</text>'
    for v in range(0, top + 1):
        y = base - v * unit
        body += f'<line x1="50" y1="{y:.1f}" x2="{w - 10}" y2="{y:.1f}" stroke="#e3dccb" stroke-width="1"/>'
        body += f'<text x="40" y="{y + 5:.1f}" text-anchor="end" {F} font-size="12" fill="{N}">{v}</text>'
    for i, (c, v) in enumerate(zip(cats, vals)):
        x = 70 + i * 90
        body += f'<rect x="{x}" y="{base - v * unit:.1f}" width="50" height="{v * unit:.1f}" fill="{[B, G, R, N][i % 4]}"/>'
        body += f'<text x="{x + 25}" y="{base + 20}" text-anchor="middle" {F} font-size="14" fill="{N}">{c}</text>'
    body += f'<line x1="50" y1="{base}" x2="{w - 10}" y2="{base}" stroke="{N}" stroke-width="2"/><line x1="50" y1="30" x2="50" y2="{base}" stroke="{N}" stroke-width="2"/>'
    body += f'<text x="14" y="{base / 2 + 20}" {F} font-size="12" fill="{N}" transform="rotate(-90 14 {base / 2 + 20})">Number of kids</text>'
    return svg(w, h, body, label)

def ruler_pencil(length, label):
    u = 52; w = 7 * u + 40; body = ''
    # pencil
    px = 20; body += f'<rect x="{px}" y="20" width="{length * u - 24}" height="22" fill="#f2c94c" stroke="{N}" stroke-width="2"/>'
    body += f'<rect x="{px}" y="20" width="16" height="22" fill="#f3a0a0" stroke="{N}" stroke-width="2"/>'
    tip = px + length * u; body += f'<polygon points="{tip - 24},20 {tip},31 {tip - 24},42" fill="#f5deb3" stroke="{N}" stroke-width="2"/>'
    body += f'<polygon points="{tip - 8},27 {tip},31 {tip - 8},35" fill="{N}"/>'
    # ruler
    body += f'<rect x="{px}" y="54" width="{7 * u}" height="46" fill="#fdf3d6" stroke="{N}" stroke-width="2"/>'
    for i in range(0, 8):
        x = px + i * u; body += f'<line x1="{x}" y1="54" x2="{x}" y2="76" stroke="{N}" stroke-width="2"/>'
        body += f'<text x="{x}" y="94" text-anchor="middle" {F} font-size="14" font-weight="bold" fill="{N}">{i}</text>'
        if i < 7: body += f'<line x1="{x + u / 2}" y1="54" x2="{x + u / 2}" y2="68" stroke="{N}" stroke-width="1.5"/>'
    body += f'<text x="{px + 7 * u - 4}" y="118" text-anchor="end" {F} font-size="12" fill="{N}">inches</text>'
    return svg(w, 124, body, label)

def shapes_row(label):
    body = (f'<polygon points="50,15 90,85 10,85" fill="#dde6f7" stroke="{N}" stroke-width="3"/>'
            f'<rect x="120" y="20" width="65" height="65" fill="#fdf3d6" stroke="{N}" stroke-width="3"/>'
            f'<circle cx="255" cy="52" r="34" fill="#fbe0e0" stroke="{N}" stroke-width="3"/>'
            f'<rect x="315" y="30" width="105" height="48" fill="#e6f2ea" stroke="{N}" stroke-width="3"/>')
    for x, t in ((50, 'A'), (152, 'B'), (255, 'C'), (367, 'D')):
        body += f'<text x="{x}" y="112" text-anchor="middle" {F} font-size="16" font-weight="bold" fill="{N}">{t}</text>'
    return svg(440, 120, body, label)

def box3d(l, w_, h, unit, label):
    sx, sy, s = 40, 150, 34; dx, dy = 0.55 * s, -0.45 * s
    L, Wd, H = l * s * 0.9, w_ * 1, h * s * 0.7
    p = lambda x, y, z: (sx + x * 0.9 * s + z * dx, sy - y * 0.7 * s + z * dy)
    def poly(pts, fill): return '<polygon points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts) + f'" fill="{fill}" stroke="{N}" stroke-width="2"/>'
    front = [p(0, 0, 0), p(l, 0, 0), p(l, h, 0), p(0, h, 0)]
    top = [p(0, h, 0), p(l, h, 0), p(l, h, w_), p(0, h, w_)]
    side = [p(l, 0, 0), p(l, 0, w_), p(l, h, w_), p(l, h, 0)]
    body = poly(front, '#dde6f7') + poly(top, '#eef2fb') + poly(side, '#c7d4ef')
    fx = (p(0, 0, 0)[0] + p(l, 0, 0)[0]) / 2
    body += f'<text x="{fx:.1f}" y="{sy + 22}" text-anchor="middle" {F} font-size="15" fill="{N}">{l} {unit}</text>'
    sxm = (p(l, 0, 0)[0] + p(l, 0, w_)[0]) / 2 + 16; sym = (p(l, 0, 0)[1] + p(l, 0, w_)[1]) / 2 + 12
    body += f'<text x="{sxm:.1f}" y="{sym:.1f}" {F} font-size="15" fill="{N}">{w_} {unit}</text>'
    hy = (p(0, 0, 0)[1] + p(0, h, 0)[1]) / 2
    body += f'<text x="{sx - 8}" y="{hy + 5:.1f}" text-anchor="end" {F} font-size="15" fill="{N}">{h} {unit}</text>'
    W2 = p(l, h, w_)[0] + 60
    return svg(int(W2), sy + 34, body, label)

def coord_plane(pt, name, label, n=6):
    s = 34; o = 36; w = o + n * s + 24; h = o + n * s + 24; body = ''
    y0 = h - o
    for i in range(n + 1):
        body += f'<line x1="{o + i * s}" y1="{y0}" x2="{o + i * s}" y2="{y0 - n * s}" stroke="#e3dccb"/>'
        body += f'<line x1="{o}" y1="{y0 - i * s}" x2="{o + n * s}" y2="{y0 - i * s}" stroke="#e3dccb"/>'
        body += f'<text x="{o + i * s}" y="{y0 + 18}" text-anchor="middle" {F} font-size="13" fill="{N}">{i}</text>'
        if i: body += f'<text x="{o - 10}" y="{y0 - i * s + 5}" text-anchor="end" {F} font-size="13" fill="{N}">{i}</text>'
    body += f'<line x1="{o}" y1="{y0}" x2="{o + n * s + 8}" y2="{y0}" stroke="{N}" stroke-width="2"/><line x1="{o}" y1="{y0}" x2="{o}" y2="{y0 - n * s - 8}" stroke="{N}" stroke-width="2"/>'
    body += f'<text x="{o + n * s + 14}" y="{y0 + 5}" {F} font-size="13" font-style="italic" fill="{N}">x</text><text x="{o - 4}" y="{y0 - n * s - 12}" {F} font-size="13" font-style="italic" fill="{N}">y</text>'
    x, y = pt; body += f'<circle cx="{o + x * s}" cy="{y0 - y * s}" r="7" fill="{R}"/><text x="{o + x * s + 10}" y="{y0 - y * s - 10}" {F} font-size="16" font-weight="bold" fill="{R}">{name}</text>'
    return svg(w, h, body, label)

def rect_dims(a, b, label):
    body = (f'<rect x="40" y="16" width="240" height="96" fill="#fdf8ec" stroke="{N}" stroke-width="3"/>'
            f'<text x="160" y="136" text-anchor="middle" {F} font-size="16" fill="{N}">{a}</text>'
            f'<text x="30" y="70" text-anchor="end" {F} font-size="16" fill="{N}">{b}</text>')
    return svg(300, 146, body, label)

def number_line_thirds(label):
    """6 wholes, each split in thirds, for 6 ÷ 1/3."""
    s = 66; o = 20; body = f'<line x1="{o}" y1="40" x2="{o + 6 * s}" y2="40" stroke="{N}" stroke-width="3"/>'
    for i in range(7):
        body += f'<line x1="{o + i * s}" y1="26" x2="{o + i * s}" y2="54" stroke="{N}" stroke-width="3"/><text x="{o + i * s}" y="74" text-anchor="middle" {F} font-size="15" font-weight="bold" fill="{N}">{i}</text>'
        if i < 6:
            for k in (1, 2): body += f'<line x1="{o + i * s + k * s / 3:.1f}" y1="32" x2="{o + i * s + k * s / 3:.1f}" y2="48" stroke="{B}" stroke-width="2"/>'
    return svg(o * 2 + 6 * s, 84, body, label)

# ---- passage pictures
def scene_seeds():
    body = (f'<rect x="0" y="0" width="320" height="170" fill="#eaf3fb"/>'
            f'<rect x="20" y="20" width="120" height="100" fill="#fff8d6" stroke="{N}" stroke-width="3"/>'
            f'<line x1="80" y1="20" x2="80" y2="120" stroke="{N}" stroke-width="3"/><line x1="20" y1="70" x2="140" y2="70" stroke="{N}" stroke-width="3"/>'
            f'<circle cx="112" cy="44" r="16" fill="{G}"/>'
            f'<rect x="0" y="130" width="320" height="40" fill="#d9c7a3"/>'
            f'<polygon points="190,100 250,100 242,140 198,140" fill="#c46b3c" stroke="{N}" stroke-width="2"/>'
            f'<line x1="220" y1="100" x2="220" y2="60" stroke="#3a8a3a" stroke-width="4"/>'
            f'<ellipse cx="207" cy="78" rx="12" ry="6" fill="#4caf50"/><ellipse cx="233" cy="70" rx="12" ry="6" fill="#4caf50"/>'
            + ''.join(f'<ellipse cx="{220 + 12 * math.cos(math.radians(a))}" cy="{52 + 12 * math.sin(math.radians(a))}" rx="7" ry="5" fill="#f7d33a" transform="rotate({a} {220 + 12 * math.cos(math.radians(a))} {52 + 12 * math.sin(math.radians(a))})"/>' for a in range(0, 360, 45)) +
            f'<circle cx="220" cy="52" r="6" fill="#a0522d"/>'
            f'<text x="280" y="120" font-size="30">💧</text>')
    return svg(320, 170, body, 'A flowerpot by a sunny window with a yellow flower')

def scene_turtle():
    body = (f'<rect x="0" y="0" width="320" height="100" fill="#cde8f6"/><rect x="0" y="100" width="320" height="70" fill="#f1dca7"/>'
            f'<path d="M0,95 Q40,85 80,95 T160,95 T240,95 T320,95 L320,110 L0,110 Z" fill="#7fc6e8"/>'
            f'<text x="60" y="80" font-size="46">🐢</text><text x="190" y="150" font-size="26">🥚🥚🥚</text>'
            f'<text x="260" y="40" font-size="34">🌙</text>')
    return svg(320, 170, body, 'A sea turtle by the ocean and eggs in the sand at night')

def scene_science_fair():
    body = (f'<rect x="0" y="0" width="320" height="170" fill="#f4f1ea"/>'
            f'<rect x="30" y="110" width="260" height="14" fill="#a0784c"/>'
            f'<polygon points="110,110 160,40 210,110" fill="#8d6e4c" stroke="{N}" stroke-width="2"/>'
            f'<path d="M150,45 Q160,20 170,45" fill="{R}"/>'
            f'<rect x="230" y="50" width="70" height="56" fill="#fff" stroke="{N}" stroke-width="2"/>'
            f'<text x="265" y="74" text-anchor="middle" {F} font-size="11" fill="{N}">What I</text><text x="265" y="90" text-anchor="middle" {F} font-size="11" fill="{N}">learned</text>'
            f'<text x="40" y="100" font-size="34">🔬</text>')
    return svg(320, 170, body, 'A volcano model on a table at a science fair')

def scene_hurricane():
    cx, cy = 160, 85; body = f'<rect x="0" y="0" width="320" height="170" fill="#e7f1fa"/><rect x="0" y="130" width="320" height="40" fill="#5aa9d6"/>'
    for k in range(3):
        r = 30 + k * 20
        body += f'<path d="M{cx + r},{cy} A{r},{r * 0.6} 0 1,1 {cx},{cy - r * 0.6}" fill="none" stroke="#7b8ba3" stroke-width="10" opacity="{0.9 - k * 0.2}"/>'
    body += f'<circle cx="{cx}" cy="{cy}" r="10" fill="#e7f1fa" stroke="{N}" stroke-width="2"/>'
    body += f'<text x="{cx + 20}" y="{cy + 4}" {F} font-size="12" font-weight="bold" fill="{N}">eye</text>'
    body += ''.join(f'<text x="{x}" y="128" font-size="14" fill="{B}">↑</text>' for x in range(40, 300, 40))
    body += f'<text x="12" y="160" {F} font-size="12" font-weight="bold" fill="#fff">warm ocean water</text>'
    return svg(320, 170, body, 'Diagram of a hurricane spinning over warm ocean water, with an eye in the center')
