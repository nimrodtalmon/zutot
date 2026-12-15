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


# ---------- visuals (kept from v1) ----------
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


def nature_vis():
    W, H = 1640, 380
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




# ---------- visuals (v2) ----------
RED = '#D64545'


def juror(cx, cy, s, pct=None, fill=DK, fg='#fff'):
    """A person: head and body; the chance to be right is written on the belly."""
    o = (f'<circle cx="{cx}" cy="{cy - 0.62 * s:.1f}" r="{0.3 * s:.1f}" fill="{fill}"/>'
         f'<path d="M{cx - 0.62 * s:.1f} {cy + 0.95 * s:.1f} v{-0.6 * s:.1f} q0 {-0.62 * s:.1f} {0.62 * s:.1f} {-0.62 * s:.1f} '
         f'q{0.62 * s:.1f} 0 {0.62 * s:.1f} {0.62 * s:.1f} v{0.6 * s:.1f} z" fill="{fill}"/>')
    if pct:
        o += text(cx, cy + 0.5 * s, pct, 0.36 * s, fg, weight=800)
    return o


def jury_side(cx, kind, pct, n_label=None):
    """kind: 'one' (one big juror), 'three', 'crowd' (many small jurors)."""
    o = ''
    if kind == 'one':
        o += juror(cx, 230, 190, pct, OR, DK)
    elif kind == 'three':
        for k, dx in enumerate((-190, 0, 190)):
            o += juror(cx + dx, 250, 140, pct, DK)
    else:
        for i in range(5):
            for j in range(11):
                o += juror(cx - 300 + 60 * j, 110 + 66 * i, 30, None, DK if (i + j) % 7 else GR)
        o += text(cx, 470, pct, 58, DK, weight=800)
    if n_label:
        o += text(cx, 540 if kind == 'crowd' else 480, n_label, 40, GR, weight=700)
    return o


def jury_q(right, left, answer=None):
    """Two options side by side (right first, RTL); answer = (right text, left text, winner side)."""
    W, H = 1640, 680
    o = jury_side(1230, *right) + jury_side(410, *left)
    o += text(820, 300, 'או', 60, GR, weight=800)
    if answer:
        for cx, lab, win in ((1230, answer[0], answer[2] == 'right'), (410, answer[1], answer[2] == 'left')):
            o += chip(cx, 620 if 'crowd' in (right[0], left[0]) else 560, lab, GREEN if win else GL, '#fff' if win else DK, w=520, size=38)
    return svg(W, H, o)


def galton_vis():
    W, H = 900, 560
    o = ''
    rows = [('787', 'ניחושים'), ('1,207', 'החציון (ליברות)'), ('1,197', 'הממוצע'), ('1,198', 'המשקל האמיתי')]
    for k, (num, lab) in enumerate(rows):
        y = 70 + 130 * k
        col = OR if k == 3 else DK
        o += text(880, y + 30, num, 76, col, 'end', weight=800)
        o += text(560, y + 26, lab, 38, GR, 'end', weight=700)
    return svg(W, H, o)


def pirate_flag(cx, cy, s):
    o = (f'<line x1="{cx - s}" y1="{cy - s * .9}" x2="{cx - s}" y2="{cy + s * 1.3}" stroke="{DK}" stroke-width="{s * .08:.1f}" stroke-linecap="round"/>'
         f'<path d="M{cx - s} {cy - s * .9} h{s * 1.9} q-{s * .25} {s * .55} 0 {s * 1.1} h-{s * 1.9} z" fill="{DK}"/>')
    hx, hy = cx - s * .05, cy - s * .38
    o += f'<circle cx="{hx}" cy="{hy}" r="{s * .26:.1f}" fill="#fff"/>'
    o += f'<circle cx="{hx - s * .1:.1f}" cy="{hy - s * .02:.1f}" r="{s * .06:.1f}" fill="{DK}"/><circle cx="{hx + s * .1:.1f}" cy="{hy - s * .02:.1f}" r="{s * .06:.1f}" fill="{DK}"/>'
    for d in (1, -1):
        o += (f'<line x1="{hx - s * .42:.1f}" y1="{hy + s * .22 + d * s * .14:.1f}" x2="{hx + s * .42:.1f}" y2="{hy + s * .22 - d * s * .14:.1f}" '
              f'stroke="#fff" stroke-width="{s * .09:.1f}" stroke-linecap="round"/>')
    return o


def tree(x, y, followers, weight, color=OR):
    """A delegate at (x, y) with rows of followers below; followers = list of counts per level."""
    o, prev = '', [x]
    for lv, cnt in enumerate(followers):
        yy = y + 190 + lv * 160
        xs = [x + (j - (cnt - 1) / 2) * 130 for j in range(cnt)]
        for j, cx in enumerate(xs):
            px = prev[min(j * len(prev) // cnt, len(prev) - 1)]
            py = y if lv == 0 else y + 190 + (lv - 1) * 160
            o += arrow(cx, yy - 40, px + (cx - px) * .2, py + (70 if lv == 0 else 40), GL, 5)
        for cx in xs:
            o += juror(cx, yy, 48, None, GR)
        prev = xs
    o += juror(x, y, 80, str(weight), color, DK)
    return o


def ld_vis():
    W, H = 1640, 520
    o = tree(1220, 110, [3, 2], 6) + tree(650, 110, [2, 1], 4)
    o += juror(170, 110, 80, '1', DK)
    o += text(170, 230, 'מצביע בעצמו', 34, GR, weight=700)
    return svg(W, H, o)


def leviathan(answer):
    W, H = 1640, 560
    o = ''
    for k in range(35):
        o += f'<circle cx="{1180 + 46 * (k % 7)}" cy="{70 + 46 * (k // 7)}" r="15" fill="{DK}"/>'
    o += text(1320, 360, 'כולם מצביעים', 40, DK, weight=800)
    for k in range(16):
        a = 2 * math.pi * k / 16
        x, y = 420 + 170 * math.cos(a), 170 + 120 * math.sin(a)
        o += arrow(x, y, 420 + 120 * math.cos(a), 170 + 85 * math.sin(a), GL, 3)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{GR}"/>'
    o += f'<circle cx="420" cy="170" r="56" fill="{OR}"/>'
    o += text(420, 360, 'כולם מאצילים לאחד', 40, DK, weight=800)
    if answer:
        o += text(420, 184, '80%', 34, DK, weight=800)
        o += text(1320, 410, '101 אנשים, כל אחד צודק ב-60%', 30, GR)
        o += text(420, 410, 'הטוב ביותר: צודק ב-80%', 30, GR)
        o += text(1320, 490, f'הרוב צודק ב-{round(100 * maj(101, .6))}%', 46, GREEN, weight=800)
        o += text(420, 490, 'ההחלטה נכונה ב-80%', 46, RED, weight=800)
    else:
        o += text(820, 200, '?', 120, OR, weight=800)
    return svg(W, H, o)


def reps_vis():
    """120 seats in a half circle, fed by one ballot."""
    W, H = 900, 520
    o = ''
    rows = [(150, 15), (210, 21), (270, 27), (330, 27), (390, 30)]
    for R, n in rows:
        for k in range(n):
            a = math.pi * (k + .5) / n
            o += f'<circle cx="{450 - R * math.cos(a):.1f}" cy="{430 - R * math.sin(a):.1f}" r="11" fill="{OR if (k + R) % 5 else DK}"/>'
    o += text(450, 420, '120 נציגים', 44, DK, weight=800)
    o += text(450, 490, 'מחליטים על הכול', 34, GR, weight=700)
    return svg(W, H, o)


def racks_vis():
    W, H = 640, 420
    o = ''
    for k in range(4):
        x = 40 + 150 * k
        o += f'<rect x="{x}" y="40" width="120" height="340" rx="10" fill="{DK}"/>'
        for j in range(12):
            o += f'<rect x="{x + 14}" y="{56 + 26 * j}" width="92" height="16" rx="3" fill="#3B3E44"/>'
            o += f'<circle cx="{x + 96}" cy="{64 + 26 * j}" r="4" fill="{GREEN if (j + k) % 3 else OR}"/>'
    return svg(W, H, o)


def size_vis():
    """Committee size axis with the threshold (close pairs: about the square root of 2n)."""
    W, H = 1640, 300
    x0, x1, xt, y = 120, 1520, 820, 140
    o = (f'<rect x="{x0}" y="{y - 40}" width="{xt - x0}" height="80" rx="40" fill="{GL}" fill-opacity=".45"/>'
         f'<rect x="{xt}" y="{y - 40}" width="{x1 - xt}" height="80" rx="40" fill="{PALE}"/>')
    o += text((x0 + xt) / 2, y + 13, 'הגרלה עדיפה', 40, DK, weight=800)
    o += text((xt + x1) / 2, y + 13, 'האצלה עדיפה', 40, DK, weight=800)
    o += f'<line x1="{xt}" y1="{y - 80}" x2="{xt}" y2="{y + 80}" stroke="{OR}" stroke-width="8"/>'
    o += text(xt, y - 98, 'בערך √(2n)', 40, OR, weight=800)
    o += arrow(x0, y + 100, x1, y + 100, GR, 5)
    o += text((x0 + x1) / 2, y + 145, 'גודל הוועדה', 34, GR, weight=700)
    return svg(W, H, o)


def clusters_vis():
    W, H = 1640, 330
    x0, x1 = 540, 1040
    X = lambda p: x0 + p * (x1 - x0)

    def row(y, label, a, clusters, deleg):
        o = text(W - 20, y + 12, label, 40, DK, 'end', weight=700)
        for lo, hi in clusters:
            o += (f'<rect x="{X(lo) - 38:.1f}" y="{y - 38}" width="{X(hi) - X(lo) + 76:.1f}" height="76" rx="38" '
                  f'fill="{PALE}" stroke="{OR}" stroke-width="4"/>')
        o += f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{GL}" stroke-width="6" stroke-linecap="round"/>'
        for p in (0, a, .5, 1 - a, 1):
            o += f'<circle cx="{X(p):.1f}" cy="{y}" r="20" fill="{DK}"/>'
        o += chip(230, y, 'האצלה מדויקת יותר' if deleg else 'הגרלה מדויקת יותר',
                  OR if deleg else GR, DK if deleg else '#fff', w=400, size=32)
        return o
    o = text(X(.5), 40, 'מרכז', 28, GR, weight=700)
    o += f'<line x1="{X(.5)}" y1="52" x2="{X(.5)}" y2="290" stroke="{GL}" stroke-width="3" stroke-dasharray="8 8"/>'
    o += row(130, 'קבוצות קרובות למרכז', .4, [(.4, .6)], True)
    o += row(250, 'קבוצות רחוקות ממנו', .05, [(0, .05), (.95, 1)], False)
    return svg(W, H, o)


def committee_rows():
    W, H = 1640, 260
    o = ''
    for y, label, n, deleg in ((70, 'ועדה קטנה', 3, False), (190, 'ועדה גדולה', 11, True)):
        o += text(W - 20, y + 12, label, 40, DK, 'end', weight=700)
        o += ''.join(f'<circle cx="{1020 - 50 * k}" cy="{y}" r="17" fill="{OR}"/>' for k in range(n))
        o += chip(230, y, 'האצלה מדויקת יותר' if deleg else 'הגרלה מדויקת יותר',
                  OR if deleg else GR, DK if deleg else '#fff', w=400, size=32)
    return svg(W, H, o)


def keep_vis():
    W, H = 640, 220
    return svg(W, H, text(330, 128, 'אדם אחד, קול אחד', 56, DK, weight=800) + check(40, 110, 36))


def best_vis():
    """Accuracy along the knob for three populations: best at 0, in between, at 1."""
    W, H = 520, 220
    x0, x1, yb = 30, 490, 200
    o = f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{DK}" stroke-width="3"/>'
    for col, pk, y0 in (('#FBC07A', 0, 40), ('#F7941D', .5, 70), ('#B35F00', 1, 100)):
        pts = ' '.join(f'{x0 + j / 40 * (x1 - x0):.1f},{y0 + 90 * (j / 40 - pk) ** 2:.1f}' for j in range(41))
        o += f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'
        o += text(x0 + pk * (x1 - x0), y0 - 8, '★', 40, col, weight=700)
    return svg(W, H, o)


def tradeoff_vis():
    W, H = 1500, 600
    A, B, C = (750, 150), (330, 460), (1170, 460)
    o = (f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{PALE}" stroke="{OR}" '
         f'stroke-width="6" stroke-linejoin="round"/>')
    for (x, y), lab, icon in ((A, 'דיוק', 'target'), (B, 'שליטה', 'hand'), (C, 'גיוון', 'users')):
        o += f'<circle cx="{x}" cy="{y}" r="62" fill="{OR}"/>'
        o += (f'<g transform="translate({x - 30} {y - 30}) scale(2.5)" fill="none" stroke="#fff" stroke-width="1.8" '
              f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        o += text(x, y + 118 if y > 300 else y - 84, lab, 44, DK, weight=800)
    o += juror(750, 370, 60, None, DK) + text(840, 330, '?', 70, OR, weight=800)
    return svg(W, H, o)


def paper_structure():
    steps = [('סיפור', 'למה זה חשוב'), ('מודל', 'מתמטיקה פשוטה'), ('משפטים', 'מקרים פשוטים, בהוכחה'),
             ('סימולציות', 'מקרים מורכבים'), ('דיון', 'מה למדנו, מה פתוח')]
    out = '<div class="flow">'
    for k, (b, s) in enumerate(steps):
        if k:
            out += '<span class="arrow">←</span>'
        out += f'<div class="step"><b>{b}</b><span>{s}</span></div>'
    return out + '</div>'


def img(name, h, extra=''):
    return f'<img src="img/{name}" style="height:{h}px" {extra}>'


# ---------- slides ----------
TITLE = f'''<section class="slide dark middle">
  <h1 class="huge">הנדסת דמוקרטיה</h1>
  <p class="big orange">הגרלות, האצלות ובינה מלאכותית</p>
  <p class="big" style="margin-top:40px">פרופ' נמרוד טלמון</p>
  <p class="muted" style="font-size:34px">הנדסת תעשייה וניהול · אוניברסיטת בן-גוריון בנגב</p>
</section>'''

slides = [TITLE]
S = slides.append

S(f'''<section class="slide light">
  {hd('מי אני', 'user')}
  <div class="pills"><span>דמוקרטיה דיגיטלית</span><span>בינה מלאכותית שיתופית</span><span>ממשל בבלוקצ'יין</span></div>
  <div style="margin-block:auto">{career()}</div>
  <p class="muted">המעבדה לשיתוף פעולה דיגיטלי</p>
</section>''')

# ----- part A -----
S(f'''<section class="slide accent middle">
  <h1 class="q" style="font-size:120px">למה בכלל דמוקרטיה?</h1>
  <div class="pics">{img('us-declaration.jpg', 520)}{img('fr-declaration.jpg', 520)}</div>
</section>''')

S(f'''<section class="slide light">
  {hd('שלוש תשובות', 'help')}
  <div class="three">
    <div class="spec">{ic('scale', 120)}<div><b>שוויון</b><span>לכל אחד קול אחד</span></div></div>
    <div class="spec">{ic('hand', 120)}<div><b>לגיטימיות</b><span>קל לקבל החלטה שהשתתפתי בה</span></div></div>
    <div class="spec">{ic('brain', 120)}<div><b>חוכמת ההמון</b><span>יחד אנחנו צודקים יותר</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>חוכמת ההמון: השור של גלטון</h2>
  {paper_line(ltr('Galton, “Vox Populi”, Nature 1907') + ' · יריד בפלימות\', כמה ישקול השור אחרי שחיטה?')}
  <div class="row2">
    <figure>{img('cow.jpg', 520)}<figcaption>בתמונה: פרה אחרת</figcaption></figure>
    <div>{galton_vis()}</div>
  </div>
</section>''')

S(f'''<section class="slide light crowd" id="crowd">
  <h2>ועכשיו אתם: כמה סוכריות בצנצנת?</h2>
  <div class="row2">
    {img('jar.svg', 700)}
    <div class="crowdbox">
      <div id="qr"></div>
      <p class="crowdurl">{ltr('talmonlab.bgu.ac.il/crowd')}</p>
      <p class="crowdn">ניחושים: <b id="cn">0</b></p>
      <div id="reveal" class="reveal">
        <p>החציון: <b id="cmed">–</b></p>
        <p>הממוצע: <b id="cmean">–</b></p>
        <p class="truth">התשובה: <b>287</b></p>
      </div>
    </div>
  </div>
  <p class="keyhint"><i>1</i> חשיפה · <i>2</i> סבב חדש</p>
</section>''')

S(f'''<section class="slide light">
  <h2>מה עדיף?</h2>
  <p class="paper">על כל אחד כתוב הסיכוי שהוא צודק. הקבוצה מחליטה ברוב</p>
  <div style="margin-block:auto">{jury_q(('one', '90%', 'מושבע אחד'), ('three', '51%', '3 מושבעים'))}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>מה עדיף?</h2>
  <p class="paper">על כל אחד כתוב הסיכוי שהוא צודק. הקבוצה מחליטה ברוב</p>
  <div style="margin-block:auto">{jury_q(('one', '90%', 'מושבע אחד'), ('three', '51%', '3 מושבעים'),
                                     ('צודק ב-90%', f'הרוב צודק ב-{100 * maj(3, .51):.1f}%', 'right'))}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>ועכשיו?</h2>
  <p class="paper">על כל אחד כתוב הסיכוי שהוא צודק. הקבוצה מחליטה ברוב</p>
  <div style="margin-block:auto">{jury_q(('one', '90%', 'מושבע אחד'), ('crowd', 'כל אחד 51%', 'מיליון ואחד מושבעים'))}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>ועכשיו?</h2>
  <p class="paper">על כל אחד כתוב הסיכוי שהוא צודק. הקבוצה מחליטה ברוב</p>
  <div style="margin-block:auto">{jury_q(('one', '90%', 'מושבע אחד'), ('crowd', 'כל אחד 51%', 'מיליון ואחד מושבעים'),
                                     ('צודק ב-90%', 'הרוב צודק כמעט תמיד', 'left'))}</div>
</section>''')

S(f'''<section class="slide dark middle">
  <p class="eyebrow">{ltr('Condorcet, 1785')}</p>
  <h2 style="font-size:84px">משפט המושבעים של קונדורסה</h2>
  <p class="big" style="max-width:1400px">אם כל מושבע צודק קצת יותר מחצי מהזמן, ומחליט לבד,<br>אז ככל שיש יותר מושבעים, הרוב צודק כמעט תמיד</p>
</section>''')

S(f'''<section class="slide light">
  <div class="hd"><img src="img/greek-flag.svg" style="height:84px;border-radius:8px"><h2 style="margin:0">אתונה: כולם מצביעים</h2></div>
  <p class="paper">באספה הצביעו האזרחים ישירות, ותפקידים רבים חולקו בהגרלה</p>
  <div class="pics">
    <figure>{img('parthenon.jpg', 500)}<figcaption>הפרתנון</figcaption></figure>
    <figure>{img('pericles.jpg', 500)}<figcaption>פריקלס נואם לאספה (ציור, 1852)</figcaption></figure>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>אבל אנחנו מיליונים</h2>
  <div style="margin-block:auto">{scale_vis()}</div>
  <p class="box" style="text-align:center">הבעיה: קנה המידה</p>
</section>''')

S(f'''<section class="slide light">
  <h2>הפתרון של היום: נציגים</h2>
  <p class="paper">פתק אחד, פעם בכמה שנים, ואז הנציגים מחליטים על הכול</p>
  <div class="row2">
    <figure>{img('knesset.jpg', 380)}<figcaption>הכנסת</figcaption></figure>
    <div>{reps_vis()}</div>
  </div>
</section>''')

S(f'''<section class="slide accent middle">
  <h1 class="q" style="font-size:110px">מה טכנולוגיה יכולה לתת?</h1>
  <div class="pics">{img('laptops.jpg', 420)}{img('wilson.jpg', 420)}</div>
</section>''')

S(f'''<section class="slide light">
  {hd('כמה רעיונות', 'link')}
  <p class="paper">כולם דרכים להתמודד עם בעיית קנה המידה</p>
  <div class="three">
    <div class="spec">{ic('phone', 120)}<div><b>דמוקרטיה דיגיטלית</b><span>מצביעים מכל מקום, על הרבה החלטות</span></div></div>
    <div class="spec">{ic('dice', 120)}<div><b>הגרלה</b><span>ועדה קטנה ומייצגת, גם ממיליונים</span></div></div>
    <div class="spec">{ic('share', 120)}<div><b>דמוקרטיה נזילה</b><span>מעבירים את הקול למי שסומכים עליו</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>הגרלה: אז והיום</h2>
  <div class="pics">
    <figure>{img('kleroterion.jpg', 440)}<figcaption>קלרוטריון: מכונת הגרלה מאבן, אתונה</figcaption></figure>
    <figure>{racks_vis()}<figcaption>היום: אלגוריתם שמגריל ממיליונים</figcaption></figure>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>דמוקרטיה נזילה</h2>
  <p class="paper">כל אחד מצביע בעצמו, או מעביר את הקול למי שהוא סומך עליו. ומי שקיבל, יכול להעביר הלאה</p>
  <div style="margin-block:auto">{ld_vis()}</div>
  <div class="note">{svg(120, 120, pirate_flag(66, 56, 44))}<p>מפלגת הפיראטים בגרמניה החליטה כך ב-{ltr('LiquidFeedback')}, מ-2010</p></div>
</section>''')

S(f'''<section class="slide light">
  <h2>מה עדיף?</h2>
  <p class="paper">כולם מצביעים, או כולם מאצילים לאדם אחד?</p>
  <div style="margin-block:auto">{leviathan(False)}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>לא תמיד עדיף להאציל: לוויתנים</h2>
  {paper_line(ltr('“Liquid Democracy: An Algorithmic Perspective” · Kahng, Mackenzie, Procaccia · AAAI 2018'))}
  <div style="margin-block:auto">{leviathan(True)}</div>
  <p class="muted" style="font-size:32px">המשפט במאמר: כשכל אחד מחליט לבד למי להאציל, אי אפשר להבטיח שיפור</p>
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
    <div class="spec"><b>ועדה מייצגת, וגם סיכוי שווה לכל אחד להיבחר</b></div>
    <div class="spec"><b>שימש לבחירת יותר מ-40 אסיפות אזרחים</b></div>
    <div class="spec"><b>כך נבחרים גם מושבעים בבתי משפט</b></div>
  </div>
</section>''')

S(f'''<section class="slide dark middle">
  {ic('atom', 200, OR, DK)}
  <h1>מחקר במעבדה</h1>
  <p class="big muted">אחרי הפסקה קצרה</p>
</section>''')

# ----- part B -----
S(question('הגרלה או האצלה?', 'מה מייצג טוב יותר את כולם?'))

S(f'''<section class="slide light">
  {hd('איך בנוי מאמר', 'file')}
  <div style="margin-block:auto">{paper_structure()}</div>
  <p class="muted">שני המאמרים הבאים בנויים בדיוק ככה</p>
</section>''')

S(divider('השוואה', 'הגרלה או האצלה?',
          '“Lot or Proxy? Representation in Sortition and Liquid Democracy”',
          'עם אייל ברימן ודוידה גרוסי · הוגש ל-' + ltr('AAMAS 2027')))

S(f'''<section class="slide light">
  <p class="eyebrow">המטרה</p>
  <h2>להשוות בין הגרלה להאצלה</h2>
  <div class="qs">
    <div class="spec">{ic('scale', 100)}<div><b>מתי הגרלה עדיפה, ומתי האצלה?</b></div></div>
    <div class="spec">{ic('help', 100)}<div><b>ולמה?</b></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">המתודולוגיה</p>
  <h2>איך עונים על זה?</h2>
  <div class="three">
    <div class="spec">{ic('cube', 110)}<div><b>מודל</b><span>אנשים והחלטות כנקודות במרחב</span></div></div>
    <div class="spec">{ic('file', 110)}<div><b>משפטים</b><span>על מקרים פשוטים, עם הוכחה</span></div></div>
    <div class="spec">{ic('target', 110)}<div><b>סימולציות</b><span>על מקרים שקשה להוכיח</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">המודל, באינטואיציה</p>
  <h2>ועדה בהגרלה, או ועדה בהאצלה?</h2>
  <p class="paper">ובודקים כמה ההחלטה שלה קרובה למה שכולם היו מחליטים</p>
  <div style="margin-block:auto">{setting_vis()}</div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">המודל, פורמלית (בקטנה)</p>
  <h2>ככה זה נראה במאמר</h2>
  <div class="formal">
    <p><b>אוכלוסייה:</b> {ltr('n')} אנשים, לכל אחד מיקום {ltr('x<sub>i</sub> ∈ [0,1]')}</p>
    <p><b>דמוקרטיה ישירה:</b> {ltr('Out<sub>DD</sub> = (1/n) Σ<sub>i</sub> x<sub>i</sub>')}</p>
    <p><b>הגרלה:</b> ועדה אקראית {ltr('C')} בגודל {ltr('k')}, לכל חבר משקל 1</p>
    <p><b>האצלה:</b> {ltr('i')} מאציל ל-{ltr('j')} בהסתברות {ltr('∝ 1 / |x<sub>i</sub> − x<sub>j</sub>|')}</p>
    <p><b>השתתפות:</b> מי שקיבל יותר קולות מצטרף לוועדה בסבירות גבוהה יותר</p>
    <p><b>תוצאה:</b> {ltr('Out = Σ<sub>i∈C</sub> w(i)·x<sub>i</sub> / Σ<sub>i∈C</sub> w(i)')}</p>
    <p><b>איכות:</b> {ltr('MSE = E[(Out − Out<sub>DD</sub>)<sup>2</sup>]')}</p>
  </div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">תיאוריה</p>
  <h2>בממוצע, שתיהן מדויקות</h2>
  <div class="three">
    <div class="spec">{ic('dice', 110)}<div><b>הגרלה</b><span>תמיד מדויקת בממוצע</span></div></div>
    <div class="spec">{ic('share', 110)}<div><b>האצלה</b><span>מדויקת בממוצע כשהאוכלוסייה סימטרית</span></div></div>
  </div>
  <p class="muted">אז ההבדל הוא בכמה התוצאה קופצת מסביב לממוצע</p>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">תיאוריה</p>
  <h2>גודל הוועדה הופך את התמונה</h2>
  <p class="paper">כשכל אחד מאציל לשותף קרוב: הסף הוא בערך {ltr('√(2n)')}. למשל, ב-10,000 אנשים: בערך 141</p>
  <div style="margin-block:auto">{size_vis()}</div>
  <div>{committee_rows()}</div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">סימולציות</p>
  <h2>100 אנשים על קו, 1,000 הגרלות לכל נקודה</h2>
  <p class="paper">משמאל לימין: השגיאה של כל שיטה · הפער ביניהן · כמה קולות הלכו לאיבוד</p>
  <div style="margin-block:auto;align-self:center;direction:ltr">{img('lp-sim.png', 520, 'style="height:520px;background:#fff;border-radius:12px"')}</div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">סימולציות</p>
  <h2>גם הגאומטריה משנה</h2>
  <p class="paper">האצלה בוחרת נציגים מתוך הקבוצות שבאוכלוסייה</p>
  <div style="margin-block:auto">{clusters_vis()}</div>
</section>''')

S(divider('הכללה', 'להגריל מתוך הנציגים',
          '“Sampled Panels of Delegates in Liquid Democracy”',
          'עם יואל ואן דר בום ואייל ברימן · בהכנה'))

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

S(f'''<section class="slide light middle">
  <p class="eyebrow">מה רוצים לשמור</p>
  <div>{keep_vis()}</div>
  <p class="big">בממוצע: לכל אחד אותו משקל, גם אחרי ההגרלה</p>
</section>''')

S('''<section class="slide light">
  <p class="eyebrow">שני כפתורים</p>
  <h2>גודל הוועדה, ומה התמיכה קונה</h2>
  <p class="paper">דוגמה: נציג אחד של 5 אנשים (צודק ב-80%), ועשרה נציגים של אדם אחד (צודקים ב-60%)</p>
  <div class="interactive knobs" dir="ltr">
    <div class="kcol">
      <p class="kacc" dir="rtl">דיוק: <b id="kacc"></b></p>
      <svg id="kmap" viewBox="0 0 820 560" width="640" height="437"></svg>
    </div>
    <div class="kcol" dir="rtl">
      <div class="klab">גודל הוועדה <b id="kbv"></b> <span class="keys"><i>1</i>◀ ▶<i>2</i></span></div>
      <input type="range" id="kb" min="1" max="11" step="1" value="5" dir="ltr">
      <div class="klab">התמיכה קונה סיכוי (0) או משקל (1) <b id="ksv"></b> <span class="keys"><i>3</i>◀ ▶<i>4</i></span></div>
      <input type="range" id="ks" min="0" max="1" step="0.05" value="0.5" dir="ltr">
      <div class="khint" dir="ltr"><span dir="rtl">0: נציגים גדולים מוגרלים יותר</span><span dir="rtl">1: הקולות שלהם שווים יותר</span></div>
      <svg id="kbars" viewBox="0 0 700 270" width="700" height="270"></svg>
    </div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <p class="eyebrow">מה מראים</p>
  <h2>הוגן בממוצע; אין הגדרה שתמיד מנצחת</h2>
  <div class="cards">
    <div class="card top">{keep_vis()}<p class="ctitle">נשמר, בממוצע</p></div>
    <div class="card top">{best_vis()}<p class="ctitle">ההגדרה הטובה תלויה באוכלוסייה</p></div>
  </div>
</section>''')

# ----- AI -----
S(question('<span style="font-size:96px">ומה אם הנציג הוא בינה מלאכותית?</span>'))

S(f'''<section class="slide light">
  <h2>להאציל לסוכן בינה מלאכותית</h2>
  {paper_line(ltr('“AI and Computational Social Choice” · Talmon, Briman') + ' · פרק בספר, החומר לקריאה')}
  <div class="three">
    <div class="spec">{ic('bot', 110)}<div><b>האצלה עדינה</b><span>לא "הכול לאחד", אלא לפי נושא, תנאים ומצב</span></div></div>
    <div class="spec">{ic('user', 110)}<div><b>סוכן שמכיר אותי</b><span>מצביע בשמי</span></div></div>
  </div>
</section>''')

S(f'''<section class="slide light">
  <h2>מה עדיף?</h2>
  <p class="paper">101 מושבעים. מימין כל אחד חושב לבד, משמאל כולם שואלים את אותו בוט (שצודק ב-70%)</p>
  <div style="margin-block:auto">{jury_q(('crowd', 'כל אחד 60%', 'חושבים לבד'), ('crowd', 'בוט: 70%', 'כולם מעתיקים מהבוט'))}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>מה עדיף?</h2>
  <p class="paper">המשפט של קונדורסה מניח שכל אחד מחליט לבד · עבודה בהכנה: {ltr('“LLM Voting: Accuracy and Correlation”')}</p>
  <div style="margin-block:auto">{jury_q(('crowd', 'כל אחד 60%', 'חושבים לבד'), ('crowd', 'בוט: 70%', 'כולם מעתיקים מהבוט'),
                                     (f'הרוב צודק ב-{round(100 * maj(101, .6))}%', 'צודקים ב-70%', 'right'))}</div>
</section>''')

S(f'''<section class="slide light">
  <h2>מה מאזנים?</h2>
  <div style="align-self:center">{tradeoff_vis()}</div>
  <div class="teasers"><span>הייתם נותנים לבוט להצביע בשבילכם?</span><span>ועד בית אלגוריתמי?</span><span>שופט אוטומטי?</span></div>
</section>''')

S(f'''<section class="slide light">
  {hd('ועוד אצלנו', 'users')}
  <div class="labs">
    <div class="spec">{ic('link', 80)}<div><b>מחויבות של מאצילים</b><span>כמה זמן כדאי להישאר עם אותו נציג?</span></div></div>
    <div class="spec">{ic('share', 80)}<div><b>האצלה לפי נושאים</b><span>לכמה תחומים כדאי לחלק?</span></div></div>
    <div class="spec">{ic('bot', 80)}<div><b>השפעה של בינה מלאכותית על בחירות</b><span>כמה פתקים סינתטיים משנים תוצאה?</span></div></div>
    <div class="spec">{ic('cube', 80)}<div><b>מאמץ בהצבעה ב-{ltr('DAO')}</b><span>כמה מאמץ שווה להשקיע?</span></div></div>
    <div class="spec">{ic('users', 80)}<div><b>שליטה משותפת בבינה מלאכותית</b><span>איך קבוצה מנהלת סוכן משותף?</span></div></div>
    <div class="spec">{ic('chat', 80)}<div><b>קודם דיון, אחר כך האצלה</b><span>לומדים מהדיון מי מבין</span></div></div>
  </div>
</section>''')

S('''<section class="slide light">
  <h2>קרדיטים לתמונות</h2>
  <div class="credits" dir="ltr">
    <p>Declaration of Independence; Declaration of the Rights of Man (Le Barbier); Pericles' Funeral Oration (Philipp Foltz, 1852); flag of Greece: public domain, Wikimedia Commons</p>
    <p>Parthenon: Steve Swayne, CC BY-SA 2.0 · Kleroterion, Ancient Agora Museum: Marsyas, CC BY-SA · Knesset: Beny Shlevich, CC BY-SA 3.0 · Cow: Keith Weller/USDA, public domain</p>
  </div>
</section>''')

slides.append(TITLE)

EXTRA_CSS += '''
.pics { display: flex; gap: 48px; justify-content: center; align-items: flex-end; margin-block: auto; }
.pics img { border-radius: 10px; box-shadow: 0 8px 28px rgba(0,0,0,.18); }
figure { margin: 0; display: flex; flex-direction: column; align-items: center; gap: 14px; }
figcaption { font-size: 28px; color: var(--gray); }
.accent figcaption { color: var(--dark); }
.row2 { display: flex; gap: 64px; align-items: center; justify-content: center; margin-block: auto; }
.row2 img { border-radius: 10px; }
.note { display: flex; align-items: center; gap: 24px; font-size: 32px; color: var(--gray); }
.note p { margin: 0; }
.formal { margin-block: auto; display: flex; flex-direction: column; gap: 22px; font-size: 38px; line-height: 1.4; }
.formal p { margin: 0; }
.formal b { color: var(--orange); }
.formal bdi { font-family: "Cambria Math", "STIX Two Math", Georgia, serif; font-style: italic; }
.teasers { display: flex; gap: 28px; justify-content: center; }
.teasers span { font-size: 34px; font-weight: 700; background: var(--card); border: 1px solid var(--gray-light);
  border-radius: 40px; padding: 16px 34px; }
.credits { font-size: 28px; color: var(--gray); line-height: 1.5; margin-block: auto; text-align: left; }
.crowdbox { display: flex; flex-direction: column; align-items: center; gap: 12px; min-width: 560px; }
#qr { background: #fff; padding: 18px; border-radius: 16px; }
#qr svg { width: 380px; height: 380px; display: block; }
.crowdurl { font-size: 34px; font-weight: 700; margin: 0; }
.crowdn { font-size: 40px; margin: 0; }
.crowdn b { color: var(--orange); }
.reveal { visibility: hidden; font-size: 44px; text-align: center; }
.reveal.on { visibility: visible; }
.reveal p { margin: 6px 0; }
.reveal .truth b { color: var(--orange); }
.keyhint { position: absolute; bottom: 40px; left: 128px; font-size: 26px; color: var(--gray); display: flex; gap: 8px; align-items: center; }
.keyhint i, .keys i { font-style: normal; width: 40px; height: 40px; border-radius: 50%; border: 3px solid var(--gray-light);
  display: inline-flex; align-items: center; justify-content: center; font-size: 24px; color: var(--dark); }
.knobs { display: flex; gap: 56px; align-items: flex-start; margin-block: auto; }
.kcol { display: flex; flex-direction: column; gap: 8px; }
.klab { font-size: 34px; font-weight: 700; display: flex; align-items: center; gap: 14px; }
.klab b { color: var(--orange); }
.keys { margin-right: auto; font-size: 26px; font-weight: 700; color: var(--gray); display: flex; align-items: center; gap: 6px; direction: ltr; }
.knobs input[type=range] { width: 700px; height: 36px; accent-color: var(--orange); cursor: pointer; }
.khint { display: flex; justify-content: space-between; width: 700px; font-size: 24px; color: var(--gray); margin-top: -4px; }
.kacc { font-size: 48px; font-weight: 700; margin: 0; }
.kacc b { color: var(--orange); }
#kmap { cursor: crosshair; }
.cards { display: flex; gap: 48px; margin-block: auto; }
.card { flex: 1; background: var(--card); border: 1px solid var(--gray-light); border-radius: 16px; padding: 36px; display: flex; flex-direction: column; align-items: center; gap: 20px; }
.card svg { width: 100%; height: auto; }
.ctitle { font-size: 40px !important; font-weight: 800; text-align: center; margin: 0; }
'''


SCRIPT = '''<script src="qrcode.js"></script>
<script>
// ---- live wisdom-of-crowds guess: phones post to talmonlab /crowd/, the slide shows count, median and mean ----
(function () {
  const API = 'https://talmonlab.bgu.ac.il/crowd/';
  const slide = document.getElementById('crowd');
  const d = new Date(), day = '' + d.getFullYear() + String(d.getMonth() + 1).padStart(2, '0') + String(d.getDate()).padStart(2, '0');
  let suffix = '';
  try { suffix = localStorage.getItem('crowd-suffix-' + day) || ''; } catch (e) {}
  let round = 'de' + day + suffix;
  const fmt = (x) => (Math.round(x * 10) / 10).toLocaleString('en-US');
  function drawQR() {
    const q = qrcode(0, 'M'); q.addData(API + '?r=' + round); q.make();
    document.getElementById('qr').innerHTML = q.createSvgTag({ cellSize: 8, margin: 0, scalable: true });
  }
  async function poll() {
    if (!slide.classList.contains('active')) return;
    try {
      const r = await fetch(API + 'api/stats?r=' + round, { cache: 'no-store' });
      const s = await r.json();
      document.getElementById('cn').textContent = s.n || 0;
      document.getElementById('cmed').textContent = s.n ? fmt(s.median) : '–';
      document.getElementById('cmean').textContent = s.n ? fmt(s.mean) : '–';
    } catch (e) { document.getElementById('cn').textContent = '–'; }
  }
  document.addEventListener('keydown', (e) => {
    if (!slide.classList.contains('active') || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === '1') { document.getElementById('reveal').classList.toggle('on'); poll(); }
    else if (e.key === '2') {
      suffix = '-' + Date.now().toString(36);
      try { localStorage.setItem('crowd-suffix-' + day, suffix); } catch (err) {}
      round = 'de' + day + suffix; drawQR();
      document.getElementById('reveal').classList.remove('on'); poll();
    }
  });
  drawQR(); poll(); setInterval(poll, 2000);
})();

// ---- two knobs (Sampled Panels): ported from the Rome deck ----
(function () {
  const W = 5, m = 10, g = 11, p = 0.8, q = 0.6;
  const OR = '#F7941D', GR = '#5F6368', DK = '#26282C';
  const psi = (x) => (x > 1e-9 ? 1 : x < -1e-9 ? 0 : 0.5);
  const binom = (a, c) => { let r = 1; for (let i = 1; i <= c; i++) r = r * (a - c + i) / i; return r; };
  function incl(b, k) {
    if (k >= g) return [1, 1];
    const u = Math.pow(W, 1 - b);
    return (k - 1) * u <= m ? [k * u / (u + m), k / (u + m)] : [1, (k - 1) / m];
  }
  function C(l, r) {
    let t = 0;
    for (let j = 0; j <= l; j++)
      t += binom(l, j) * Math.pow(q, j) * Math.pow(1 - q, l - j) * (p * psi(r + 2 * j - l) + (1 - p) * psi(-r + 2 * j - l));
    return t;
  }
  function M(k) {
    let t = 0;
    for (let j = 0; j <= k; j++) t += binom(k, j) * Math.pow(q, j) * Math.pow(1 - q, k - j) * psi(2 * j - k);
    return t;
  }
  function acc(b, k) {
    if (k >= g) return C(m, W);
    const [pH, pL] = incl(b, k), r = W * pL / pH;
    return pH * C(k - 1, r) + (1 - pH) * M(k);
  }
  const kb = document.getElementById('kb'), ks = document.getElementById('ks');
  const bars = document.getElementById('kbars'), map = document.getElementById('kmap');
  const X0 = 130, X1 = 800, Y0 = 470, Y1 = 30, LO = 0.6, HI = 0.85, NX = 201;
  const X = (t) => X0 + t * (X1 - X0), Y = (v) => Y0 - (v - LO) / (HI - LO) * (Y0 - Y1);
  const heb = (s) => /[\\u0590-\\u05ff]/.test(s);
  const T = (x, y, s, size, fill, anchor, weight) => {
    let a = anchor || 'middle', ex = '';
    if (heb(String(s))) { ex = ' direction="rtl"'; a = a === 'start' ? 'end' : a === 'end' ? 'start' : a; }
    return `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${a}" font-weight="${weight || 400}" font-family="Heebo, Arial, sans-serif"${ex}>${s}</text>`;
  };
  let h = `<line x1="${X0}" y1="${Y0}" x2="${X1}" y2="${Y0}" stroke="${DK}" stroke-width="3"/>`;
  h += `<line x1="${X0}" y1="${Y0}" x2="${X0}" y2="${Y1}" stroke="${DK}" stroke-width="3"/>`;
  for (const v of [0.6, 0.7, 0.8]) h += T(X0 - 14, Y(v) + 10, Math.round(100 * v) + '%', 28, GR, 'end');
  const ld = acc(0, g);
  h += `<line x1="${X0}" y1="${Y(ld)}" x2="${X1}" y2="${Y(ld)}" stroke="${GR}" stroke-width="3" stroke-dasharray="10 8"/>`;
  h += T(X1, Y(ld) - 12, 'כולם מצביעים', 26, GR, 'end');
  h += T(X0, Y0 + 40, '0', 30, GR) + T(X1, Y0 + 40, '1', 30, GR) + T((X0 + X1) / 2, Y0 + 80, 'התמיכה קונה סיכוי (0) או משקל (1)', 32, GR, 'middle', 700);
  h += '<polyline id="kline" fill="none" stroke="' + OR + '" stroke-width="6" stroke-linejoin="round"/>';
  h += '<g id="kstar"></g><circle id="kdot" r="16" fill="' + DK + '"/>';
  map.innerHTML = h;
  const dot = map.querySelector('#kdot'), line = map.querySelector('#kline'), star = map.querySelector('#kstar');
  let lastK = -1;
  function drawLine(k) {
    const vs = [...Array(NX).keys()].map(i => acc(i / (NX - 1), k));
    line.setAttribute('points', vs.map((v, i) => `${X(i / (NX - 1)).toFixed(1)},${Y(v).toFixed(1)}`).join(' '));
    const hi = Math.max(...vs), lo = Math.min(...vs), bi = vs.indexOf(hi);
    star.innerHTML = hi - lo < 1e-9 ? '' : T(X(bi / (NX - 1)), Y(hi) - 14, '★', 44, OR, 'middle', 700);
  }
  function update() {
    const k = parseFloat(kb.value), s = parseFloat(ks.value);
    document.getElementById('kbv').textContent = k >= g ? g + ' (כולם)' : String(k);
    document.getElementById('ksv').textContent = s.toFixed(2);
    const pi = incl(s, k), e = [W / pi[0] * pi[1], 1];
    let out = '';
    const unit = 30, base = 190;
    [['הנציג הגדול', OR], ['כל נציג קטן', GR]].forEach(([name, col], i) => {
      const x = 400 - i * 260, hh = e[i] * unit;
      out += `<rect x="${x}" y="${base - hh}" width="140" height="${hh}" rx="8" fill="${col}"/>`;
      out += T(x + 70, base - hh - 12, e[i].toFixed(1), 28, DK, 'middle', 700);
      out += T(x + 70, base + 34, Math.round(100 * pi[i]) + '%', 26, GR);
      out += T(x + 70, base + 66, name, 26, GR);
    });
    out += T(700, 24, 'עמודה: המשקל כשמוגרל', 26, GR, 'end') + T(700, 58, '%: הסיכוי להיות מוגרל', 26, GR, 'end');
    bars.innerHTML = out;
    document.getElementById('kacc').textContent = (100 * acc(s, k)).toFixed(1) + '%';
    if (k !== lastK) { drawLine(k); lastK = k; }
    dot.setAttribute('cx', X(s));
    dot.setAttribute('cy', Y(acc(s, k)));
  }
  kb.addEventListener('input', update); ks.addEventListener('input', update);
  [kb, ks].forEach(el => el.addEventListener('change', () => el.blur()));
  map.addEventListener('click', (ev) => {
    const r = map.getBoundingClientRect(), sx = (ev.clientX - r.left) / r.width * 820, sy = (ev.clientY - r.top) / r.height * 560;
    if (sx < X0 || sx > X1 || sy < Y1 || sy > Y0) return;
    ks.value = ((sx - X0) / (X1 - X0)).toFixed(2);
    update();
  });
  const slide = kb.closest('.slide');
  document.addEventListener('keydown', (e) => {
    if (!slide.classList.contains('active') || e.metaKey || e.ctrlKey || e.altKey) return;
    const step = (el, d) => { el.value = (parseFloat(el.value) + d * parseFloat(el.step)).toString(); update(); };
    if (e.key === '1') step(kb, -1); else if (e.key === '2') step(kb, 1);
    else if (e.key === '3') step(ks, -1); else if (e.key === '4') step(ks, 1);
  });
  update();
})();
</script>'''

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
''' + SCRIPT + '''
</body>
</html>
'''
open(OUT, 'w').write(html)
print(len(slides), 'slides')
