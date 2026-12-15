#!/usr/bin/env python3
"""Builds slides/democracy-engineering/index.html (Hebrew, RTL; shares ../assets/deck.css and deck.js).
Guest lecture in Omer Lev's 2nd-year undergraduate course, BGU."""
import math
import os
from math import comb

OUT = os.path.join(os.path.dirname(__file__), '..', 'index.html')
OR, DK, GR, GL, CARD, PALE, LT = '#F7941D', '#26282C', '#5F6368', '#B9BCC1', '#FDFDFB', '#FCE8D2', '#F3F3F1'
GREEN, GOLD, BLUE = '#3E9B4F', '#E2B42B', '#3A7BC8'
FONT = 'font-family="Heebo, Arial, sans-serif"'

# ---------- icons (24x24, stroked) ----------
ICONS = {
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    'users': '<circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14a5 5 0 0 1 5 5"/>',
    'scale': '<path d="M12 3v18M7 21h10M4 7h16"/><path d="M4 7l-3 6a3 3 0 0 0 6 0zM20 7l-3 6a3 3 0 0 0 6 0z"/>',
    'hand': '<path d="M8 13V5a1.5 1.5 0 0 1 3 0v6M11 11V3.5a1.5 1.5 0 0 1 3 0V11M14 11V5a1.5 1.5 0 0 1 3 0v8c0 4-3 8-7 8s-6-3-7-6l-1-3a1.5 1.5 0 0 1 2.6-1.4L8 13"/>',
    'brain': '<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 6 1V5a3 3 0 0 0-3-1zM15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-6 1"/>',
    'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
    'share': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="5" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 11l7.6-4.6M8.2 13l7.6 4.6"/>',
    'dice': '<rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="8" cy="8" r="1.2"/><circle cx="16" cy="16" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="16" cy="8" r="1.2"/><circle cx="8" cy="16" r="1.2"/>',
    'bot': '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4"/><circle cx="12" cy="3" r="1"/><circle cx="9" cy="14" r="1.3"/><circle cx="15" cy="14" r="1.3"/>',
    'home': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    'gavel': '<path d="M14 4l6 6M11 7l6 6M12.5 5.5l-4 4M18.5 11.5l-4 4"/><path d="M10 12l-7 7"/>',
    'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    'link': '<path d="M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1"/><path d="M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1"/>',
    'beach': '<path d="M12 4a8 8 0 0 0-8 8h16a8 8 0 0 0-8-8z"/><path d="M12 12v7M4 21h16"/>',
    'g': '<path d="M19 12a7 7 0 1 1-2-5"/><path d="M12.5 12H19"/>',
    'atom': '<circle cx="12" cy="12" r="1.2"/><ellipse cx="12" cy="12" rx="9" ry="3.6"/><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="9" ry="3.6" transform="rotate(120 12 12)"/>',
    'mug': '<path d="M5 6h10v13a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z"/><path d="M15 9h2a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2h-2M8.5 10v7M11.5 10v7"/>',
    'desert': '<circle cx="16" cy="8" r="3"/><path d="M2 19c4-4 6-4 10 0s6 4 10 0"/>',
    'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .8-1 1.5v.4"/><path d="M12 17h.01"/>',
    'file': '<path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/>',
    'cube': '<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 12l9-5M12 12v10M12 12L3 7"/>',
    'coffee': '<path d="M4 9h13v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 11h1.5a2.5 2.5 0 0 1 0 5H17M8 3v3M12 3v3"/>',
}


def ic(name, size=88, bg=OR, fg='#fff'):
    return (f'<svg class="ic" viewBox="-6 -6 36 36" width="{size}" height="{size}" aria-hidden="true">'
            f'<circle cx="12" cy="12" r="18" fill="{bg}"/>'
            f'<g fill="none" stroke="{fg}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[name]}</g></svg>')


def ltr(s):
    return f'<bdi dir="ltr">{s}</bdi>'


def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT} direction="ltr">{body}</svg>'


def text(x, y, s, size=30, fill=DK, anchor='middle', weight=400, extra=''):
    if any('\u0590' <= ch <= '\u05ff' for ch in str(s)):  # Hebrew: right-to-left, anchors keep their visual meaning
        anchor = {'start': 'end', 'end': 'start'}.get(anchor, anchor)
        extra += ' direction="rtl"'
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" {extra}>{s}</text>')


def head(cx, cy, r, fill, opacity=1):
    return (f'<g opacity="{opacity}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'
            f'<path d="M{cx-1.6*r} {cy+2.6*r} a{1.6*r} {1.6*r} 0 0 1 {3.2*r} 0 Z" fill="{fill}"/></g>')


def arrow(x1, y1, x2, y2, color=OR, w=6, dash=''):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - 20 * math.cos(a), y2 - 20 * math.sin(a)
    p1 = (bx + 12 * math.sin(a), by - 12 * math.cos(a))
    p2 = (bx - 12 * math.sin(a), by + 12 * math.cos(a))
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{d}/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')


def chip(cx, cy, label, fill, fg='#fff', w=220, size=30):
    return (f'<rect x="{cx-w/2}" y="{cy-28}" width="{w}" height="56" rx="28" fill="{fill}"/>'
            + text(cx, cy + 11, label, size, fg, weight=700))


def box(cx, cy, label, w=300, h=96, fill=CARD, stroke=DK, size=36):
    return (f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="4"/>'
            + text(cx, cy + size * .36, label, size, DK, weight=800))


def dice(cx, cy, s, color=DK):
    pips = [(-.25, -.25), (.25, .25), (0, 0), (-.25, .25), (.25, -.25)]
    return (f'<rect x="{cx-s/2}" y="{cy-s/2}" width="{s}" height="{s}" rx="{s/6}" fill="{CARD}" stroke="{color}" stroke-width="5"/>'
            + ''.join(f'<circle cx="{cx+x*s:.1f}" cy="{cy+y*s:.1f}" r="{s/11:.1f}" fill="{color}"/>' for x, y in pips))


def check(cx, cy, r, color=GREEN):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>'
            f'<path d="M{cx-r*.45} {cy} l{r*.32} {r*.36} l{r*.62} {-r*.7}" fill="none" stroke="#fff" '
            f'stroke-width="{r/4:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def maj(n, p):
    """Probability that a majority of n independent voters, each right with probability p, is right."""
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1))


# ---------- visuals ----------
def career():
    stops = [('תל אביב', 'beach'), ('גוגל', 'g'), ('מכון ויצמן', 'atom'),
             ('ברלין', 'mug'), ('מכון ויצמן', 'atom'), ('בן-גוריון', 'desert')]
    W, H, r = 1660, 330, 54
    xs = [W - 110 - k * (W - 220) / 5 for k in range(6)]
    ys = [110 if k % 2 == 0 else 190 for k in range(6)]
    b = ''
    for k in range(5):
        b += (f'<line x1="{xs[k]}" y1="{ys[k]}" x2="{xs[k+1]}" y2="{ys[k+1]}" stroke="{GL}" '
              f'stroke-width="5" stroke-dasharray="14 12"/>')
    for k, (lab, icon) in enumerate(stops):
        last = k == 5
        b += f'<circle cx="{xs[k]}" cy="{ys[k]}" r="{r}" fill="{OR if last else DK}"/>'
        b += (f'<g transform="translate({xs[k]-27} {ys[k]-27}) scale(2.25)" fill="none" stroke="#fff" '
              f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        b += text(xs[k], ys[k] + r + 48, lab, 34, DK, weight=800 if last else 400)
    return svg(W, H, b)


def curve_chart(series, W=1500, H=560, n_max=101, y_lo=.5, ylabel='הרוב צודק', note=None, label_dy=None):
    """Lines of P(majority right) against group size."""
    X0, X1, Y0, Y1 = 200, W - 60, H - 110, 30
    X = lambda n: X0 + (n - 1) / (n_max - 1) * (X1 - X0)
    Y = lambda v: Y0 - (v - y_lo) / (1 - y_lo) * (Y0 - Y1)
    o = f'<line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{DK}" stroke-width="3"/>'
    o += f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y1}" stroke="{DK}" stroke-width="3"/>'
    for v in (y_lo, .75, 1):
        o += text(X0 - 16, Y(v) + 10, f'{round(100 * v)}%', 30, GR, 'end')
        if v > y_lo:
            o += f'<line x1="{X0}" y1="{Y(v)}" x2="{X1}" y2="{Y(v)}" stroke="{GL}" stroke-width="2" stroke-dasharray="6 8"/>'
    for n in (1, 51, 101):
        o += text(X(n), Y0 + 44, str(n), 30, GR)
    o += text((X0 + X1) / 2, Y0 + 92, 'גודל הקבוצה', 34, DK, weight=700)
    o += text(70, (Y0 + Y1) / 2, ylabel, 34, DK, weight=700, extra=f'transform="rotate(-90 70 {(Y0 + Y1) / 2})"')
    for i, (col, f, lab, lab_n) in enumerate(series):
        ns = list(range(1, n_max + 1, 2))
        pts = ' '.join(f'{X(n):.1f},{Y(f(n)):.1f}' for n in ns)
        o += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round"/>'
        o += text(X(lab_n), Y(f(lab_n)) - 34 + (label_dy or {}).get(i, 0), lab, 32, col, weight=800)
    if note:
        o += note(X, Y)
    return svg(W, H, o)


def cjt_vis():
    return curve_chart([(OR, lambda n: maj(n, .6), 'כל אחד צודק ב-60%', 75),
                        (GR, lambda n: maj(n, .55), 'כל אחד צודק ב-55%', 60)], label_dy={1: 66})


def corr_vis():
    """With probability c everyone copies the same model (right 70%); otherwise each person is right 60% alone."""
    def f(c):
        def g(n):
            return .7 * maj(n, c + (1 - c) * .6) + .3 * maj(n, (1 - c) * .6)
        return g

    def note(X, Y):
        o = f'<line x1="{X(1)}" y1="{Y(.7)}" x2="{X(101)}" y2="{Y(.7)}" stroke="{GR}" stroke-width="4" stroke-dasharray="12 10"/>'
        return o + text(X(101), Y(.7) + 44, 'המודל לבד: 70%', 30, GR, 'end', weight=700)
    return curve_chart([(OR, f(0), 'כל אחד חושב לבד', 75),
                        (GR, f(.25), 'ברבע מהמקרים כולם מעתיקים מאותו מודל', 40)], note=note, label_dy={1: 60})


def scale_vis():
    W, H = 1640, 470
    b = ''
    # Athens: a small crowd, everyone votes
    for k in range(24):
        b += f'<circle cx="{120 + 56 * (k % 6)}" cy="{90 + 56 * (k // 6)}" r="18" fill="{DK}"/>'
    b += text(260, 380, 'אתונה: אלפים', 44, DK, weight=800)
    b += text(260, 434, 'כולם באים לאספה', 32, GR)
    # today: millions
    for k in range(504):
        x, y = 820 + 22 * (k % 36), 50 + 22 * (k // 36)
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="{GL}"/>'
    b += text(1210, 434, 'היום: מיליונים', 44, DK, weight=800)
    b += arrow(560, 200, 760, 200, OR, 8)
    return svg(W, H, b)


def bundle_vis():
    W, H = 1640, 420
    issues = ['חינוך', 'בריאות', 'תחבורה', 'ביטחון', 'דיור', 'סביבה', 'תקציב', 'משפט']
    b = ''
    for k, lab in enumerate(issues):
        x, y = 1080 + 260 * (k % 2), 60 + 92 * (k // 2)
        b += chip(x, y, lab, PALE, DK, w=230, size=32)
    b += f'<rect x="200" y="90" width="200" height="260" rx="14" fill="{CARD}" stroke="{DK}" stroke-width="5"/>'
    b += f'<rect x="250" y="70" width="100" height="40" rx="8" fill="{DK}"/>'
    b += text(300, 245, 'פתק אחד', 36, DK, weight=800)
    b += arrow(430, 220, 920, 220, OR, 8)
    b += text(675, 190, 'פעם בארבע שנים', 36, OR, weight=800)
    return svg(W, H, b)


def ld_vis():
    """A delegation chain: arrows go from people to whom they trust; the delegate votes with all weight."""
    W, H = 1640, 500
    b = ''
    pts = [(1450, 380), (1300, 250), (1450, 120), (1150, 380), (1000, 250)]
    b += head(700, 200, 44, OR)
    b += text(700, 380, 'מצביעה עם משקל 6', 36, DK, weight=800)
    for (x, y) in pts:
        b += head(x, y - 30, 26, GR)
    b += arrow(1410, 360, 1335, 265, GR)
    b += arrow(1410, 120, 1335, 225, GR)
    b += arrow(1260, 230, 760, 205, GR)
    b += arrow(1110, 370, 1035, 265, GR)
    b += arrow(960, 230, 770, 215, GR)
    b += text(1300, 470, 'כל אחד מעביר את הקול למי שהוא סומך עליו', 32, GR)
    b += head(300, 170, 30, DK)
    b += text(300, 380, 'או מצביע בעצמו', 36, DK, weight=800)
    return svg(W, H, b)


def leviathan_vis():
    W, H = 1640, 520
    b = ''
    # left (RTL first): direct democracy
    for k in range(35):
        b += f'<circle cx="{1180 + 46 * (k % 7)}" cy="{70 + 46 * (k // 7)}" r="15" fill="{DK}"/>'
    b += text(1320, 360, 'כולם מצביעים', 40, DK, weight=800)
    b += text(1320, 410, f'101 אנשים, כל אחד צודק ב-60%', 30, GR)
    b += text(1320, 480, f'הרוב צודק ב-{round(100 * maj(101, .6))}%', 44, GREEN, weight=800)
    # right: everyone delegates to the best one
    for k in range(16):
        a = 2 * math.pi * k / 16
        x, y = 420 + 170 * math.cos(a), 170 + 120 * math.sin(a)
        b += f'<line x1="{x:.0f}" y1="{y:.0f}" x2="420" y2="170" stroke="{GL}" stroke-width="3"/>'
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{GR}"/>'
    b += f'<circle cx="420" cy="170" r="56" fill="{OR}"/>' + text(420, 182, '80%', 34, DK, weight=800)
    b += text(420, 410, 'כולם מאצילים לטובה ביותר', 30, GR)
    b += text(420, 480, 'הרוב צודק ב-80%', 44, '#D64545', weight=800)
    b += text(420, 360, 'לוויתן אחד', 40, DK, weight=800)
    return svg(W, H, b)


def nature_vis():
    W, H = 1640, 420
    b = ''
    # volunteer pool: biased (more orange than gray)
    import random
    rnd = random.Random(3)
    for k in range(60):
        x, y = 1240 + rnd.uniform(-170, 170), 170 + rnd.uniform(-120, 120)
        b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{OR if k % 4 else BLUE}"/>'
    b += text(1240, 370, 'מתנדבים: לא מייצגים', 34, DK, weight=800)
    b += arrow(1010, 200, 880, 200, GR, 7)
    b += dice(800, 200, 110)
    b += arrow(720, 200, 590, 200, GR, 7)
    for k in range(10):
        b += f'<circle cx="{280 + 60 * (k % 5)}" cy="{160 + 70 * (k // 5)}" r="22" fill="{OR if k % 2 else BLUE}"/>'
    b += text(400, 370, 'ועדה מייצגת', 34, DK, weight=800)
    return svg(W, H, b)


def paper_structure():
    steps = [('סיפור', 'למה זה חשוב'), ('מודל', 'מתמטיקה פשוטה'), ('משפטים', 'מקרים פשוטים, בהוכחה'),
             ('סימולציות', 'מקרים מורכבים'), ('דיון', 'מה למדנו, מה פתוח')]
    out = '<div class="flow">'
    for k, (b, s) in enumerate(steps):
        if k:
            out += '<span class="arrow">←</span>'
        out += f'<div class="step{" on" if k in (1, 2) else ""}"><b>{b}</b><span>{s}</span></div>'
    return out + '</div>'


def tree_icon(cx, cy, color=DK):
    o = ''
    for dx in (-36, 0, 36):
        o += arrow(cx + dx, cy + 40, cx + dx * .25, cy - 4, GR, 4)
        o += f'<circle cx="{cx+dx}" cy="{cy+48}" r="11" fill="{GR}"/>'
    o += f'<circle cx="{cx}" cy="{cy-18}" r="18" fill="{color}"/>'
    return o


def setting_vis():
    """Mirror of the English deck: lottery and delegation, each compared with direct democracy (drawn right to left)."""
    W, H = 1640, 560
    b = ''
    for k in range(12):
        b += f'<circle cx="{W - 90 - 62 * (k % 3)}" cy="{180 + 62 * (k // 3)}" r="18" fill="{DK}"/>'
    b += text(W - 152, 140, 'כולם', 32, GR)
    rows = [(110, 'הגרלה', [22, 22, 22], 'משקלים שווים'), (450, 'האצלה', [14, 34, 22], 'משקלים שונים')]
    for y, name, rs, sub in rows:
        b += arrow(W - 260, 290 + (y - 280) * .25, W - 360, y, GR)
        b += dice(W - 430, y, 74) if name == 'הגרלה' else tree_icon(W - 430, y - 6)
        b += text(W - 430, y + 80, name, 34, DK, weight=800)
        for j, r in enumerate(rs):
            b += f'<circle cx="{W - 560 - 70 * j}" cy="{y}" r="{r}" fill="{OR}"/>'
        b += text(W - 630, y + 70, sub, 28, GR)
        b += arrow(W - 730, y, W - 820, y, GR)
        b += box(W - 950, y, 'החלטה', 230, 90)
        b += f'<line x1="{W-1065}" y1="{y}" x2="{W-1250}" y2="{262 if y < 280 else 298}" stroke="{OR}" stroke-width="5" stroke-dasharray="10 8"/>'
    b += box(W - 1420, 280, 'דמוקרטיה ישירה', 340, 96, PALE, OR, 34)
    b += text(W - 1262, 205, 'כמה קרוב?', 30, OR, 'end', weight=800) + text(W - 1262, 378, 'כמה קרוב?', 30, OR, 'end', weight=800)
    return svg(W, H, b)


def findings_vis():
    W, H = 1640, 620
    b = ''
    x0, x1 = 540, 1040
    X = lambda p: x0 + p * (x1 - x0)

    def row(y, label, dots, deleg):
        o = text(W - 20, y + 12, label, 40, DK, 'end', weight=700) + dots
        o += chip(230, y, 'האצלה מדויקת יותר' if deleg else 'הגרלה מדויקת יותר',
                  OR if deleg else GR, DK if deleg else '#fff', w=400, size=32)
        return o

    def line_dots(y, a, clusters):
        o = ''
        for lo, hi in clusters:
            o += (f'<rect x="{X(lo)-38:.1f}" y="{y-38}" width="{X(hi)-X(lo)+76:.1f}" height="76" rx="38" '
                  f'fill="{PALE}" stroke="{OR}" stroke-width="4"/>')
        o += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GL}" stroke-width="6" stroke-linecap="round"/>'
        for p in (0, a, .5, 1 - a, 1):
            o += f'<circle cx="{X(p):.1f}" cy="{y}" r="20" fill="{DK}"/>'
        return o

    def committee(y, n):
        return ''.join(f'<circle cx="{x1-20-50*k}" cy="{y}" r="17" fill="{OR}"/>' for k in range(n))

    b += text(X(.5), 40, 'מרכז', 28, GR, weight=700)
    b += f'<line x1="{X(.5)}" y1="52" x2="{X(.5)}" y2="250" stroke="{GL}" stroke-width="3" stroke-dasharray="8 8"/>'
    b += row(115, 'קבוצות קרובות למרכז', line_dots(115, .4, [(.4, .6)]), True)
    b += row(215, 'קבוצות רחוקות ממנו', line_dots(215, .05, [(0, .05), (.95, 1)]), False)
    b += text(W - 20, 350, 'וגודל הוועדה יכול להפוך את זה', 36, GR, 'end', weight=800)
    b += row(435, 'ועדה קטנה', committee(435, 3), False)
    b += row(535, 'ועדה גדולה', committee(535, 11), True)
    return svg(W, H, b)


FOREST = [(160, 6, [3, 2]), (520, 1, []), (800, 4, [2, 1]), (1110, 2, [1]), (1350, 1, [])]


def forest_vis(mode):
    W, H = 1640, 520
    drawn = {0, 2}
    b = ''
    for k, (x0, w, levels) in enumerate(FOREST):
        x = W - x0 - 20
        on = mode != 'panel' or k in drawn
        g = ''
        prev = [x]
        for lv, cnt in enumerate(levels):
            y = 270 + lv * 130
            xs = [x + (j - (cnt - 1) / 2) * 90 for j in range(cnt)]
            for j, cx in enumerate(xs):
                px = prev[min(j, len(prev) - 1)]
                py = 120 if lv == 0 else 270 + (lv - 1) * 130
                g += f'<line x1="{cx}" y1="{y}" x2="{px}" y2="{py}" stroke="{GL}" stroke-width="4"/>'
            for cx in xs:
                g += f'<circle cx="{cx}" cy="{y}" r="18" fill="{GR}"/>'
            prev = xs
        r = 26 + 10 * math.sqrt(w)
        fill = OR if on else DK
        g += f'<circle cx="{x}" cy="120" r="{r:.1f}" fill="{fill}"/>' + text(x, 132, str(w), 34, '#fff' if fill == DK else DK, weight=800)
        b += f'<g opacity="{1 if on else .3}">{g}</g>'
    if mode == 'problem':
        for k in range(4):
            b += f'<rect x="{10+k*10}" y="{60+k*12}" width="110" height="150" rx="12" fill="{CARD}" stroke="{DK}" stroke-width="4"/>'
        b += text(95, 160, 'הצעה', 28, DK, weight=700)
    else:
        b += dice(110, 140, 110)
    return svg(W, H, b)


def tradeoff_vis():
    W, H = 1300, 560
    pts = {'דיוק': (650, 70), 'שליטה אישית': (180, 480), 'גיוון (בלי קורלציה)': (1120, 480)}
    b = (f'<polygon points="650,110 220,450 1080,450" fill="{PALE}" stroke="{OR}" stroke-width="5"/>')
    for lab, (x, y) in pts.items():
        b += text(x, y if y < 300 else y + 50, lab, 44, DK, weight=800)
    b += head(650, 290, 30, DK) + text(720, 320, '?', 64, OR, weight=800)
    return svg(W, H, b)


# ---------- CSS ----------
EXTRA_CSS = '''
html[dir=rtl] .slide { text-align: right; }
html[dir=rtl] .slide.dark::before, html[dir=rtl] .slide.light::before { left: auto; right: 128px; }
html[dir=rtl] .deco { right: auto; left: 128px; }
html[dir=rtl] .ref { text-align: right; }
.slide.middle { text-align: center !important; }
.slide.middle::before { display: none; }
.hd { display: flex; align-items: center; gap: 28px; }
.hd .ic { flex: none; }
.orange { color: var(--orange); }
.paper { font-size: 34px; color: var(--gray); margin-top: -24px; }
.dark .paper { color: var(--gray-light); }
.pills { display: flex; gap: 24px; }
.pills span { flex: 1; text-align: center; font-size: 36px; font-weight: 800; background: var(--orange-pale);
  border-radius: 14px; padding: 20px 0; }
.box { background: var(--orange-pale); border-radius: 16px; padding: 28px 40px; font-size: 48px; font-weight: 800; }
.dark .box { background: var(--dark2); }
.spec { display: flex; align-items: center; gap: 28px; background: var(--card); border: 1px solid var(--gray-light);
  border-radius: 16px; padding: 32px 36px; flex: 1; }
.spec.hot { background: var(--orange-pale); border: none; }
.spec b { font-size: 44px; display: block; line-height: 1.2; }
.spec span { font-size: 30px; color: var(--gray); display: block; margin-top: 8px; line-height: 1.3; }
.three { display: flex; gap: 32px; margin-block: auto; align-items: stretch; }
.three .spec { flex-direction: column; align-items: flex-start; gap: 24px; padding: 44px; }
.labs { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; margin-block: auto; }
.labs .spec { padding: 22px 30px; }
.labs .spec b { font-size: 36px; }
.labs .spec span { font-size: 28px; margin-top: 4px; }
.flow .arrow { transform: none; }
.data { font-size: 30px; line-height: 1.35; color: var(--gray); border: 2px solid var(--gray-light);
  border-radius: 18px; padding: 18px 24px; }
.qs { display: flex; flex-direction: column; gap: 40px; margin-block: auto; }
.qs .spec b { font-size: 56px; }
.spec b, .spec span, .step b, .step span, .paper { text-wrap: balance; }
'''


def hd(title, icon):
    return f'<h2 class="hd">{ic(icon)}<span>{title}</span></h2>'


def paper_line(s):
    return f'<p class="paper">מאמר: {s}</p>'


def divider(eyebrow, title, paper, who):
    return f'''<section class="slide dark center">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{title}</h1>
  <p class="muted" style="font-size:44px">מאמר: {ltr(paper)}</p>
  <p class="big">{who}</p>
</section>'''


def question(q, sub=''):
    s = f'<p class="big muted">{sub}</p>' if sub else ''
    return f'''<section class="slide accent middle">
  <h1 class="q" style="font-size:120px">{q}</h1>
  {s}
</section>'''


# ---------- slides ----------
TITLE = f'''<section class="slide dark middle">
  <h1 class="huge">הנדסת דמוקרטיה</h1>
  <p class="big orange">הגרלות, האצלות ו-{ltr('AI')}</p>
  <p class="big" style="margin-top:40px">פרופ' נמרוד טלמון</p>
  <p class="muted" style="font-size:34px">הנדסת תעשייה וניהול · אוניברסיטת בן-גוריון בנגב</p>
</section>'''

slides = [TITLE]
S = slides.append

S(f'''<section class="slide light">
  {hd('מי אני', 'user')}
  <div class="pills"><span>דמוקרטיה דיגיטלית</span><span>{ltr('Cooperative AI')}</span><span>ממשל בבלוקצ'יין</span></div>
  <div style="margin-block:auto">{career()}</div>
  <p class="muted">המעבדה: {ltr('Digital Cooperation Lab')}</p>
</section>''')

# ----- part A: the problem -----
S(question('למה בכלל דמוקרטיה?'))

S(f'''<section class="slide light">
  {hd('שלוש תשובות', 'help')}
  <div class="three">
    <div class="spec">{ic('scale', 120)}<div><b>שוויון</b><span>לכל אחד קול אחד</span></div></div>
    <div class="spec">{ic('hand', 120)}<div><b>לגיטימיות</b><span>קל לקבל החלטה שהשתתפתי בה</span></div></div>
    <div class="spec hot">{ic('brain', 120)}<div><b>חוכמת ההמון</b><span>יחד אנחנו צודקים יותר</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>משפט המושבעים של קונדורסה</h2>
  <p class="paper">{ltr('Condorcet, 1785')} · אם כל אחד צודק קצת יותר מחצי מהפעמים, ומחליט לבד, הרוב צודק כמעט תמיד</p>
  <div style="margin-block:auto;align-self:center">{cjt_vis()}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>אתונה: כולם מצביעים</h2>
  <p class="paper">באספה הצביעו האזרחים ישירות, ותפקידים רבים חולקו בהגרלה</p>
  <div style="margin-block:auto">{scale_vis()}</div>
  <p class="box" style="text-align:center">הבעיה: קנה המידה</p>
</section>''')

S(f'''<section class="slide light">
  <h2>הפתרון של היום: נציגים</h2>
  <p class="paper">מצביעים על חבילה אחת שלמה, ואז מחכים</p>
  <div style="margin-block:auto">{bundle_vis()}</div>
</section>''')

S(question('מה טכנולוגיה יכולה לתת?'))

S(f'''<section class="slide light">
  {hd('כמה רעיונות', 'link')}
  <div class="three">
    <div class="spec">{ic('phone', 120)}<div><b>דמוקרטיה דיגיטלית</b><span>מצביעים מכל מקום, על הרבה החלטות</span></div></div>
    <div class="spec">{ic('chat', 120)}<div><b>דמוקרטיה דיונית</b><span>קבוצה קטנה דנה לעומק וממליצה</span></div></div>
    <div class="spec hot">{ic('share', 120)}<div><b>דמוקרטיה נזילה</b><span>מעבירים את הקול למי שסומכים עליו</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>דמוקרטיה נזילה</h2>
  <p class="paper">אפשר להצביע לבד, ואפשר להעביר את הקול הלאה. ומי שקיבל, יכול להעביר שוב</p>
  <div style="margin-block:auto">{ld_vis()}</div>
</section>''')

S(question('זה משפר את ההחלטות?'))

S(f'''<section class="slide light">
  <h2>לא תמיד: לוויתנים</h2>
  {paper_line(ltr('“Liquid Democracy: An Algorithmic Perspective” · Kahng, Mackenzie, Procaccia · AAAI 2018'))}
  <div style="margin-block:auto">{leviathan_vis()}</div>
  <p class="muted" style="font-size:32px">המחשה. המשפט במאמר: כשכל אחד מחליט לבד למי להאציל, אי אפשר להבטיח שיפור</p>
</section>''')

S(f'''<section class="slide light">
  <h2>אז דמוקרטיה נזילה טובה?</h2>
  <div class="three">
    <div class="spec">{ic('target', 110)}<div><b>לפעמים כן</b><span>כשהקולות מגיעים לאנשים טובים, ולא מתרכזים מדי</span></div></div>
    <div class="spec">{ic('help', 110)}<div><b>ולא ברור איך</b><span>איך כדאי להאציל? כמה? למי?</span></div></div>
  </div>
  <p class="muted" style="font-size:34px">ויש גם מאמר נגדי: {ltr('“In Defense of Liquid Democracy”')}<br>{ltr('Halpern, Halpern, Jadbabaie, Mossel, Procaccia')}</p>
</section>''')

S(f'''<section class="slide light">
  <h2>הגרלה, עם אלגוריתם</h2>
  <p class="paper">מאמר: {ltr('“Fair algorithms for selecting citizens’ assemblies”')}<br>{ltr('Flanigan, Gölz, Gupta, Hennig, Procaccia · Nature 2021')}</p>
  <div style="margin-block:auto">{nature_vis()}</div>
  <div class="three" style="margin-block:0">
    <div class="spec hot"><b>ועדה מייצגת, וגם סיכוי שווה לכל אחד להיבחר</b></div>
    <div class="spec"><b>שימש לבחירת יותר מ-40 אסיפות אזרחים</b></div>
  </div>
</section>''')

S(f'''<section class="slide accent middle">
  {ic('coffee', 200, DK)}
  <h1>הפסקה</h1>
</section>''')

# ----- part B: comparisons and generalizations -----
S(question('הגרלה או האצלה?', 'מה מייצג טוב יותר את כולם?'))

S(f'''<section class="slide light">
  {hd('איך בנוי מאמר', 'file')}
  <div style="margin-block:auto">{paper_structure()}</div>
  <p class="muted">שני המאמרים הבאים בנויים בדיוק ככה</p>
</section>''')

S(divider('השוואה', 'הגרלה או האצלה?',
          '“Lot or Proxy? Representation in Sortition and Liquid Democracy”',
          'עם אייל בריימן ודוידה גרוסי · הוגש ל-' + ltr('AAMAS 2027')))

S(f'''<section class="slide light">
  <p class="eyebrow">המודל</p>
  <h2>ועדה בהגרלה, או ועדה בהאצלה?</h2>
  <p class="paper">ובודקים כמה ההחלטה שלה קרובה למה שכולם היו מחליטים</p>
  <div style="margin-block:auto">{setting_vis()}</div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">התוצאה</p>
  <h2>מה מדויק יותר?</h2>
  <p class="paper">האצלה בוחרת נציגים מתוך הקבוצות שבאוכלוסייה</p>
  <div style="margin-block:auto">{findings_vis()}</div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">המתודולוגיה</p>
  <h2>איך יודעים את זה?</h2>
  <div class="three">
    <div class="spec">{ic('cube', 110)}<div><b>מודל</b><span>אנשים והחלטות כנקודות במרחב</span></div></div>
    <div class="spec hot">{ic('file', 110)}<div><b>משפטים</b><span>על מקרים פשוטים, עם הוכחה</span></div></div>
    <div class="spec">{ic('target', 110)}<div><b>סימולציות</b><span>על מקרים שקשה להוכיח</span></div></div>
  </div>
</section>''')

S(divider('הכללה', 'להגריל מתוך הנציגים',
          '“Sampled Panels of Delegates in Liquid Democracy”',
          'עם יואל ואן דר בום ואייל בריימן · בהכנה'))

S(f'''<section class="slide light">
  <p class="eyebrow">הבעיה</p>
  <h2>נציגים צריכים להצביע על הכול</h2>
  <p class="paper">חלקם עסוקים, נעדרים, או מצביעים בלי לשים לב</p>
  <div class="data">נתונים משישה {ltr('DAO')}-ים: גם מי שמחזיק ביותר מ-1% מכוח ההצבעה מצביע בממוצע רק על 45% מההצעות</div>
  <div style="margin-block:auto">{forest_vis('problem')}</div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">הרעיון</p>
  <h2>מגרילים ועדה קטנה מתוך הנציגים</h2>
  <p class="paper">כל קול שהוגרל מוכפל, כך שלכל אחד נשאר אותו משקל בממוצע</p>
  <div style="margin-block:auto">{forest_vis('panel')}</div>
</section>''')

S('''<section class="slide light middle">
  <p class="big">מגרילים מעט מאוד, ומקבלים אותה החלטה</p>
  <h1 class="huge" style="color:var(--orange)">≈ 150</h1>
  <p class="big">נציגים שהוגרלו מספיקים כדי לשחזר הצבעה של 60/40 ב-95% מהמקרים</p>
  <p class="big" style="font-weight:800">בכל גודל אוכלוסייה</p>
</section>''')

# ----- AI -----
S(question(f'ומה אם הנציג הוא {ltr("AI")}?'))

S(f'''<section class="slide light">
  <h2>להאציל לסוכן {ltr('AI')}</h2>
  {paper_line(ltr('“AI and Computational Social Choice” · Talmon, Briman') + ' · פרק בספר, החומר לקריאה')}
  <div class="three">
    <div class="spec">{ic('bot', 110)}<div><b>האצלה עדינה</b><span>לא "הכול לאחד", אלא לפי נושא, תנאים ומצב</span></div></div>
    <div class="spec hot">{ic('user', 110)}<div><b>סוכן שמכיר אותי</b><span>מצביע בשמי</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>אבל אם כולם שואלים את אותו מודל?</h2>
  <p class="paper">חוזרים לקונדורסה: המשפט מניח שכל אחד מחליט לבד · המחשה: המודל צודק ב-70%, אדם לבד ב-60%</p>
  <div style="margin-block:auto;align-self:center">{corr_vis()}</div>
  <p class="muted" style="font-size:32px">עבודה בהכנה: {ltr('“LLM Voting: Accuracy and Correlation”')}</p>
</section>''')

# ----- open questions -----
S(f'''<section class="slide light">
  {hd('שאלות פתוחות', 'help')}
  <div class="qs">
    <div class="spec">{ic('bot', 110)}<div><b>הייתם נותנים לבוט להצביע בשבילכם?</b><span>על מה כן, ועל מה לא?</span></div></div>
    <div class="spec">{ic('home', 110)}<div><b>ועד בית אלגוריתמי?</b></div></div>
    <div class="spec">{ic('gavel', 110)}<div><b>שופט אוטומטי?</b></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>מה מאזנים?</h2>
  <div style="margin-block:auto;align-self:center">{tradeoff_vis()}</div>
</section>''')

S(f'''<section class="slide light">
  {hd('ועוד אצלנו', 'users')}
  <div class="labs">
    <div class="spec">{ic('link', 80)}<div><b>מחויבות של מאצילים</b><span>כמה זמן כדאי להישאר עם אותו נציג?</span></div></div>
    <div class="spec">{ic('share', 80)}<div><b>האצלה לפי נושאים</b><span>לכמה תחומים כדאי לחלק?</span></div></div>
    <div class="spec">{ic('bot', 80)}<div><b>השפעה של {ltr('AI')} על בחירות</b><span>כמה פתקים סינתטיים משנים תוצאה?</span></div></div>
    <div class="spec">{ic('cube', 80)}<div><b>מאמץ בהצבעה ב-{ltr('DAO')}</b><span>כמה מאמץ שווה להשקיע?</span></div></div>
    <div class="spec">{ic('users', 80)}<div><b>שליטה משותפת ב-{ltr('AI')}</b><span>איך קבוצה מנהלת סוכן משותף?</span></div></div>
    <div class="spec">{ic('chat', 80)}<div><b>קודם דיון, אחר כך האצלה</b><span>לומדים מהדיון מי מבין</span></div></div>
  </div>
</section>''')

slides.append(TITLE)

html = '''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>הנדסת דמוקרטיה · נמרוד טלמון</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@300..900&display=swap">
<link rel="stylesheet" href="../assets/deck.css">
<style>''' + EXTRA_CSS + '''</style>
</head>
<body>
<div id="stage">
''' + '\n'.join(f'<!-- {k+1} -->{s}' for k, s in enumerate(slides)) + '''
</div>
<script src="../assets/deck.js"></script>
</body>
</html>
'''
open(OUT, 'w').write(html)
print(len(slides), 'slides')
