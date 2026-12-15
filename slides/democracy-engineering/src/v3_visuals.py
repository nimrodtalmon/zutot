
# ---------- visuals (v3) ----------
def sortition_vis():
    """A community; a die picks a few at random."""
    import random
    rnd = random.Random(5)
    W, H = 1640, 400
    o = ''
    pts = []
    while len(pts) < 42:
        x, y = rnd.uniform(1060, 1560), rnd.uniform(40, 330)
        if all((x - a) ** 2 + (y - b) ** 2 > 60 ** 2 for a, b in pts):
            pts.append((x, y))
    chosen = {3, 11, 19, 27, 35, 40}
    for k, (x, y) in enumerate(pts):
        o += juror(x, y, 26, None, GR)
    o += text(1310, 390, 'הקהילה', 34, DK, weight=800)
    o += arrow(1020, 190, 900, 190, GR, 7)
    o += dice(820, 190, 110)
    o += arrow(740, 190, 620, 190, GR, 7)
    for k in range(6):
        o += juror(170 + 80 * k, 200, 46, None, OR)
    o += text(370, 390, 'ועדה קטנה, באקראי', 34, DK, weight=800)
    return svg(W, H, o)


def leviathan(answer):
    """Everyone votes, or everyone delegates to the smartest one."""
    W, H = 1640, 560
    o = ''
    for i in range(5):
        for j in range(7):
            o += juror(1180 + 52 * j, 70 + 56 * i, 22, None, DK)
    o += text(1336, 380, 'כולם מצביעים', 40, DK, weight=800)
    for k in range(14):
        a = 2 * math.pi * k / 14
        x, y = 420 + 260 * math.cos(a), 190 + 150 * math.sin(a)
        o += arrow(x, y, 420 + 120 * math.cos(a), 190 + 80 * math.sin(a), GL, 3)
        o += juror(x, y + 6, 26, '60%' if answer else None, GR, '#fff')
    o += juror(420, 200, 80, '80%' if answer else None, OR, DK)
    o += text(420, 380, 'כולם מאצילים לחכם ביותר', 40, DK, weight=800)
    if answer:
        o += text(1336, 430, '101 אנשים, כל אחד צודק ב-60%', 30, GR)
        o += text(1336, 510, f'הרוב צודק ב-{round(100 * maj(101, .6))}%', 46, GREEN, weight=800)
        o += text(420, 430, 'הוא צודק יותר מכל אחד אחר', 30, GR)
        o += text(420, 510, 'ההחלטה נכונה רק ב-80%', 46, RED, weight=800)
    else:
        o += text(420, 430, 'הוא הכי חכם בקבוצה', 30, GR)
        o += text(860, 220, '?', 120, OR, weight=800)
    return svg(W, H, o)


def bias_vis():
    """Why delegation can miss: a far, sparse group hands its votes to people closer in."""
    W, H = 1640, 330
    x0, x1, y = 160, 1480, 150
    X = lambda p: x0 + p * (x1 - x0)
    o = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GL}" stroke-width="6" stroke-linecap="round"/>'
    dense = [0.12, 0.15, 0.18, 0.21, 0.24, 0.27]
    far = [0.92, 0.97]
    for p in dense:
        o += f'<circle cx="{X(p):.0f}" cy="{y}" r="16" fill="{DK}"/>'
    o += f'<circle cx="{X(.7):.0f}" cy="{y}" r="20" fill="{OR}"/>'
    for p in far:
        o += f'<circle cx="{X(p):.0f}" cy="{y}" r="16" fill="{GR}"/>'
        o += (f'<path d="M{X(p):.0f} {y - 22} Q {(X(p) + X(.7)) / 2:.0f} {y - 110} {X(.7) + 26:.0f} {y - 20}" fill="none" '
              f'stroke="{OR}" stroke-width="4"/>')
        o += f'<polygon points="{X(.7) + 24},{y - 16} {X(.7) + 44},{y - 34} {X(.7) + 18},{y - 40}" fill="{OR}"/>'
    xs = dense + [.7] + far
    dd = sum(xs) / len(xs)
    ld = (sum(dense) + 3 * .7) / (len(dense) + 3)
    for p, lab, col, dy in ((dd, 'כולם', DK, 70), (ld, 'האצלה', OR, 120)):
        o += f'<polygon points="{X(p) - 14:.0f},{y + dy - 26} {X(p) + 14:.0f},{y + dy - 26} {X(p):.0f},{y + dy - 48}" fill="{col}"/>'
        o += text(X(p), y + dy + 6, lab, 30, col, weight=800)
    o += text(X(.945), y + 60, 'רחוקים ומעטים', 28, GR, weight=700)
    return svg(W, H, o)


def crossover_vis():
    """Five people: dot size = chance to be the one representative under delegation."""
    W, H = 1640, 420
    x0, x1 = 520, 1120
    X = lambda p: x0 + p * (x1 - x0)

    def row(y, a, sizes, label, win):
        o = text(W - 20, y + 12, label, 38, DK, 'end', weight=700)
        o += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GL}" stroke-width="6" stroke-linecap="round"/>'
        for p, r in zip((0, a, .5, 1 - a, 1), sizes):
            o += f'<circle cx="{X(p):.0f}" cy="{y}" r="{r}" fill="{OR}" fill-opacity=".9" stroke="{DK}" stroke-width="2"/>'
        o += chip(230, y, win, GR if 'הגרלה' in win else OR, '#fff' if 'הגרלה' in win else DK, w=380, size=32)
        return o
    o = text(X(.5), 40, 'מרכז', 28, GR, weight=700)
    o += f'<line x1="{X(.5)}" y1="54" x2="{X(.5)}" y2="320" stroke="{GL}" stroke-width="3" stroke-dasharray="8 8"/>'
    o += row(140, .05, (30, 30, 14, 30, 30), 'זוגות בקצוות', 'הגרלה יציבה יותר')
    o += row(270, .4, (16, 30, 36, 30, 16), 'שלשה במרכז', 'האצלה יציבה יותר')
    o += text(X(.5), 380, 'גודל העיגול = הסיכוי להיבחר בהאצלה', 28, GR)
    return svg(W, H, o)


def sim1_vis():
    """Experiment 1 (1D, n=100, one representative): normalized MSE gap by population shape."""
    data = [(0.3, 0.076), (0.5, -0.012), (0.7, -0.025), (1.0, -0.078), (1.5, -0.229), (2.0, -0.363), (3.0, -0.337)]
    W, H = 1400, 470
    x0, x1, y0 = 120, 1300, 220
    sc = 420
    o = f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{DK}" stroke-width="3"/>'
    bw = (x1 - x0) / len(data)
    for i, (g, v) in enumerate(data):
        cx = x0 + bw * (i + .5)
        h = abs(v) * sc
        col = GR if v > 0 else OR
        o += f'<rect x="{cx - bw * .3:.0f}" y="{y0 - h if v > 0 else y0:.0f}" width="{bw * .6:.0f}" height="{h:.0f}" rx="6" fill="{col}"/>'
    o += text(x0 - 10, y0 - 120, 'הגרלה', 32, GR, 'end', weight=800) + text(x0 - 10, y0 - 85, 'עדיפה', 32, GR, 'end', weight=800)
    o += text(x0 - 10, y0 + 110, 'האצלה', 32, OR, 'end', weight=800) + text(x0 - 10, y0 + 145, 'עדיפה', 32, OR, 'end', weight=800)
    o += arrow(x0 + 40, H - 40, x1 - 40, H - 40, GR, 4)
    o += text(x0 + 40, H - 60, 'צפוף בקצוות', 30, DK, 'start', weight=700)
    o += text(x1 - 40, H - 60, 'צפוף במרכז', 30, DK, 'end', weight=700)
    return svg(W, H, o)


def sim2_vis():
    """Experiment 3 (2D, two communities, n=100): MSE by committee size, our quick rerun of the paper's code."""
    data = [(1, .199, .206), (5, .065, .042), (10, .027, .017), (20, .009, .0075)]
    W, H = 1400, 470
    x0, x1, yb = 120, 1300, 380
    sc = 1500
    o = f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{DK}" stroke-width="3"/>'
    bw = (x1 - x0) / len(data)
    for i, (k, ld, s) in enumerate(data):
        cx = x0 + bw * (i + .5)
        for dx, v, col in ((-bw * .16, s, GR), (bw * .16, ld, OR)):
            h = min(v * sc, 330)
            o += f'<rect x="{cx + dx - bw * .14:.0f}" y="{yb - h:.0f}" width="{bw * .28:.0f}" height="{h:.0f}" rx="6" fill="{col}"/>'
        o += text(cx, yb + 44, str(k), 34, DK, weight=800)
    o += text((x0 + x1) / 2, yb + 86, 'גודל הוועדה', 30, GR, weight=700)
    o += f'<rect x="{x1 - 330}" y="10" width="26" height="26" rx="5" fill="{GR}"/>' + text(x1 - 290, 33, 'הגרלה', 30, DK, 'start', weight=700)
    o += f'<rect x="{x1 - 170}" y="10" width="26" height="26" rx="5" fill="{OR}"/>' + text(x1 - 130, 33, 'האצלה', 30, DK, 'start', weight=700)
    o += text(x0 - 10, 60, 'שגיאה', 30, GR, 'end', weight=700)
    return svg(W, H, o)


def two_knobs_vis():
    W, H = 1640, 420
    o = ''
    o += juror(1350, 170, 90, '5', OR, DK) + text(1350, 330, 'נציג של 5', 32, GR, weight=700)
    for k in range(4):
        o += juror(1080 - 90 * k, 200, 48, '1', DK)
    o += text(945, 330, 'נציגים של אדם אחד', 32, GR, weight=700)
    for cx, icon, lab, sub in ((520, 'dice', 'מי מוגרל?', 'הסיכוי של כל נציג'), (180, 'scale', 'כמה הוא שווה?', 'המשקל שלו בוועדה')):
        o += f'<circle cx="{cx}" cy="160" r="80" fill="{OR}"/>'
        o += (f'<g transform="translate({cx - 42} {118}) scale(3.5)" fill="none" stroke="#fff" stroke-width="1.8" '
              f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        o += text(cx, 300, lab, 40, DK, weight=800) + text(cx, 345, sub, 28, GR)
    return svg(W, H, o)


def bot(cx, cy, s, fill=BLUE):
    return (f'<line x1="{cx}" y1="{cy - s * .62}" x2="{cx}" y2="{cy - s * .85}" stroke="{fill}" stroke-width="{s * .07:.1f}"/>'
            f'<circle cx="{cx}" cy="{cy - s * .9}" r="{s * .09:.1f}" fill="{fill}"/>'
            f'<rect x="{cx - s * .55:.1f}" y="{cy - s * .62:.1f}" width="{s * 1.1:.1f}" height="{s * .9:.1f}" rx="{s * .2:.1f}" fill="{fill}"/>'
            f'<circle cx="{cx - s * .22:.1f}" cy="{cy - s * .2:.1f}" r="{s * .11:.1f}" fill="#fff"/>'
            f'<circle cx="{cx + s * .22:.1f}" cy="{cy - s * .2:.1f}" r="{s * .11:.1f}" fill="#fff"/>'
            f'<rect x="{cx - s * .5:.1f}" y="{cy + s * .32:.1f}" width="{s:.1f}" height="{s * .6:.1f}" rx="{s * .15:.1f}" fill="{fill}"/>')


def bot_q(answer=None):
    """101 jurors: alone, or all asking the same bot."""
    W, H = 1640, 640
    o = ''
    for side, cx in (('alone', 1230), ('bot', 410)):
        for i in range(5):
            for j in range(11):
                o += juror(cx - 300 + 60 * j, 230 + 60 * i, 26, None, DK)
        if side == 'bot':
            o += bot(cx, 90, 90)
            for j in range(0, 11, 2):
                o += f'<line x1="{cx}" y1="{150}" x2="{cx - 300 + 60 * j}" y2="{205}" stroke="{BLUE}" stroke-width="3" stroke-opacity=".6"/>'
            o += text(cx, 560, 'כולם שואלים את הבוט', 40, DK, weight=800)
        else:
            o += text(cx, 140, 'כל אחד צודק ב-60%', 40, GR, weight=700)
            o += text(cx, 560, 'כל אחד חושב לבד', 40, DK, weight=800)
    o += text(820, 380, 'או', 60, GR, weight=800)
    if answer:
        o += chip(1230, 615, f'הרוב צודק ב-{round(100 * maj(101, .6))}%', GREEN, '#fff', w=520, size=38)
        o += chip(410, 615, 'צודקים כמו הבוט: 70%', GL, DK, w=520, size=38)
    return svg(W, H, o)


def formal_side():
    """Side illustration for the formal model; layer k appears with line k."""
    W, H = 760, 640
    xs = [0.05, 0.12, 0.2, 0.33, 0.45, 0.58, 0.7, 0.85, 0.93]
    x0, x1 = 60, 720
    X = lambda p: x0 + p * (x1 - x0)
    rows = {'all': 90, 'lot': 300, 'ld': 500}
    L = lambda k, body: f'<g class="st" data-s="{k}">{body}</g>'

    def line(y, people=True, col=DK, chosen=()):
        o = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GL}" stroke-width="5" stroke-linecap="round"/>'
        for i, p in enumerate(xs):
            o += f'<circle cx="{X(p):.0f}" cy="{y}" r="{15 if i in chosen else 11}" fill="{OR if i in chosen else col}"/>'
        return o

    def marker(p, y, col, lab):
        return (f'<polygon points="{X(p) - 12:.0f},{y + 40} {X(p) + 12:.0f},{y + 40} {X(p):.0f},{y + 20}" fill="{col}"/>'
                + text(X(p), y + 72, lab, 26, col, weight=800))
    dd = sum(xs) / len(xs)
    lot = (xs[1] + xs[4] + xs[7]) / 3
    w = {2: 3, 5: 4, 8: 2}
    ld = sum(xs[i] * c for i, c in w.items()) / sum(w.values())
    o = L(1, line(rows['all']) + text(x1, rows['all'] - 30, 'כולם', 28, GR, 'end', weight=700))
    o += L(2, marker(dd, rows['all'], DK, 'ישירה'))
    o += L(3, line(rows['lot'], chosen=(1, 4, 7)) + text(x1, rows['lot'] - 30, 'הגרלה', 28, GR, 'end', weight=700))
    arcs = [(0, 2), (1, 2), (3, 5), (4, 5), (6, 5), (7, 8)]
    body = line(rows['ld'], col=GR) + text(x1, rows['ld'] - 60, 'האצלה', 28, GR, 'end', weight=700)
    for a, b in arcs:
        xa, xb = X(xs[a]), X(xs[b])
        body += (f'<path d="M{xa:.0f} {rows["ld"] - 14} Q {(xa + xb) / 2:.0f} {rows["ld"] - 60} {xb:.0f} {rows["ld"] - 16}" '
                 f'fill="none" stroke="{GR}" stroke-width="3"/>')
    o += L(4, body)
    o += L(5, ''.join(f'<circle cx="{X(xs[i]):.0f}" cy="{rows["ld"]}" r="{12 + 5 * c}" fill="{OR}"/>'
                      + text(X(xs[i]), rows['ld'] + 9, str(c), 24, DK, weight=800) for i, c in w.items()))
    o += L(6, marker(lot, rows['lot'], OR, 'תוצאה') + marker(ld, rows['ld'], OR, 'תוצאה'))
    err = ''
    for y, p in ((rows['lot'], lot), (rows['ld'], ld)):
        err += (f'<line x1="{X(dd):.0f}" y1="{y + 30}" x2="{X(p):.0f}" y2="{y + 30}" stroke="{RED}" stroke-width="5"/>'
                f'<line x1="{X(dd):.0f}" y1="{y + 18}" x2="{X(dd):.0f}" y2="{y + 42}" stroke="{RED}" stroke-width="3" stroke-dasharray="4 4"/>')
        err += f'<line x1="{X(dd):.0f}" y1="{rows["all"] + 40}" x2="{X(dd):.0f}" y2="{y + 42}" stroke="{DK}" stroke-width="2" stroke-dasharray="6 8" stroke-opacity=".5"/>'
    o += L(7, err)
    return svg(W, H, o)

