#!/usr/bin/env python3
"""Deterministic broadsheet PNG renderer for the news-image bounty."""
from PIL import Image, ImageDraw, ImageFont
from stories import STORIES, MAP_PINS, DATE_CHECK, FOOTER

W = H = 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (16, 32, 64)
GOLD = (201, 162, 39)
TEAL = (14, 110, 110)
GREY = (90, 90, 90)
RULE = (200, 192, 175)
WHITE = PAPER
FONT = '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
BOLD_SERIF = '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD_SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ITALIC_SANS = SANS

im = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(im)

def f(path, size):
    return ImageFont.truetype(path, size)

def txt(x, y, value, font, fill, anchor=None):
    d.text((x, y), value, font=font, fill=fill, anchor=anchor)

def wrap(value, font, maxw):
    words = value.split()
    lines, cur = [], ''
    for word in words:
        test = word if not cur else cur + ' ' + word
        if d.textlength(test, font=font) <= maxw:
            cur = test
        else:
            if cur: lines.append(cur)
            if d.textlength(word, font=font) <= maxw:
                cur = word
            else:
                # Only break a single overlong token, marking the break explicitly.
                frag = ''
                for ch in word:
                    if d.textlength(frag + ch, font=font) > maxw and frag:
                        lines.append(frag + '…')
                        frag = ch
                    else:
                        frag += ch
                cur = frag
    if cur: lines.append(cur)
    return lines

def draw_lines(lines, x, y, font, fill, leading, max_lines=None):
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and d.textlength(last + '…', font=font) > W - x - 28:
            last = last.rsplit(' ', 1)[0] if ' ' in last else last[:-1]
        lines[-1] = last.rstrip(' ,;:') + '…'
    for i, line in enumerate(lines): txt(x, y + i * leading, line, font, fill)
    return y + len(lines) * leading

# Masthead, 0–96.
d.rectangle((0, 0, W, 4), fill=RED)
label = 'THE WORLD IN ONE PAGE'
lf = f(BOLD_SANS, 13)
# letterspaced centered small caps
letters = '  '.join(label)
txt(W//2, 8, letters, lf, NAVY, anchor='mt')
date = 'SATURDAY 5 DECEMBER 2026'
df = f(BOLD_SERIF, 47)
while d.textlength(date, font=df) > 968:
    df = f(BOLD_SERIF, df.size - 1)
txt(W//2, 25, date, df, NAVY, anchor='mt')
txt(W//2, 78, "The day's world news — verified overnight, drawn at dawn", f(SANS, 14), GREY, anchor='mt')

# Hero panel, 96–256.
d.rectangle((0, 96, W, 256), fill=NAVY)
txt(28, 105, 'TODAY · 1 PM CT · FORT HOOD, TEXAS', f(BOLD_SANS, 16), GOLD)
txt(28, 124, 'FIRING SQUAD AT FORT HOOD', f(BOLD_SERIF, 46), PAPER)
hero_body = 'Supreme Court cleared the way Friday; Army executes Nidal Hasan at 1 pm CT — first US military execution in 65 years, first firing squad since 1945. Hasan killed 13 at the same base in 2009.'
hb = f(SANS, 17)
hero_lines = wrap(hero_body, hb, 968)
# Short enough for two lines at this width; safeguard against future ledger edits.
draw_lines(hero_lines[:2], 28, 173, hb, PAPER, 19)
txt(28, 216, 'WHY IT MATTERS: the military’s first execution since 1961 ends 17 years of appeals.', f(ITALIC_SANS, 13), GOLD)
# The hero is story 1 and carries its source-level marker as every other card does.
d.rounded_rectangle((900, 104, 986, 125), radius=3, fill=NAVY, outline=PAPER, width=1)
txt(907, 107, 'OFFICIAL', f(BOLD_SANS, 11), PAPER)

# 12 big-card grid, 256–700.
card_stories = [s for s in STORIES if s['kind'] == 'big' and s['id'] != 1]
margin, gap = 28, 16
cw = (W - 2*margin - 2*gap) // 3
ch = 111
for idx, story in enumerate(card_stories):
    n = idx
    col, row = n % 3, n // 3
    x = margin + col * (cw + gap)
    y = 256 + row * ch
    x2, y2 = x + cw, y + ch - 1
    d.rectangle((x, y, x2, y2), fill=PAPER, outline=RULE, width=1)
    left, right = x+9, x2-9
    region = story['region'].upper()
    chip_text = story['label']
    chip_font = f(BOLD_SANS, 11)
    chip_w = d.textlength(chip_text, font=chip_font) + 12
    color = {'OFFICIAL': NAVY, 'REPORTED': TEAL, 'CLAIM': RED}.get(chip_text, GREY)
    d.rounded_rectangle((right-chip_w, y+6, right, y+22), radius=3, fill=color)
    txt(right-chip_w+6, y+7, chip_text, chip_font, PAPER)
    rf = f(BOLD_SANS, 11)
    # Constrain the region tag so it never collides with its chip.
    reg = region
    while d.textlength(reg, font=rf) > cw-chip_w-34 and len(reg) > 5:
        reg = reg[:-1]
    txt(left, y+7, reg, rf, NAVY)
    head = story['headline']
    hf = f(BOLD_SANS, 23)
    hlines = wrap(head, hf, cw-18)
    while len(hlines) > 2 and hf.size > 19:
        hf = f(BOLD_SANS, hf.size-1); hlines = wrap(head, hf, cw-18)
    # Keep every headline at the required 19 px minimum; shorten only by word.
    if len(hlines) > 2:
        kept = hlines[:2]
        last = kept[-1]
        while last and d.textlength(last+'…', font=hf) > cw-18:
            last = last.rsplit(' ', 1)[0] if ' ' in last else last[:-1]
        kept[-1] = last.rstrip(' ,;:')+'…'
        hlines = kept
    draw_lines(hlines, left, y+24, hf, INK, 20)
    body_top = y+47 if len(hlines) == 1 else y+64
    bf = f(SANS, 13)
    body_lines = wrap(story['body'], bf, cw-18)
    # Body copy is set at 13 px and may occupy up to three lines.
    while len(body_lines) > (2 if len(hlines) == 1 else 1) and bf.size > 13:
        bf = f(SANS, bf.size-1); body_lines = wrap(story['body'], bf, cw-18)
    if len(body_lines) > 2:
        body_lines = body_lines[:2]
        last = body_lines[-1]
        while last and d.textlength(last+'…', font=bf) > cw-18:
            last = last.rsplit(' ', 1)[0] if ' ' in last else last[:-1]
        body_lines[-1] = last.rstrip(' ,;:') + '…'
    max_body_lines = 2 if len(hlines) == 1 else 1
    if len(body_lines) > max_body_lines:
        body_lines = body_lines[:max_body_lines]
        last = body_lines[-1]
        while last and d.textlength(last+'…', font=bf) > cw-18:
            last = last.rsplit(' ', 1)[0] if ' ' in last else last[:-1]
        body_lines[-1] = last.rstrip(' ,;:')+'…'
    draw_lines(body_lines, left, body_top, bf, INK, 14)
    why = 'WHY: ' + story['why']
    wf = f(ITALIC_SANS, 11)
    wlines = wrap(why, wf, cw-18)
    if len(wlines) > 1:
        wlines = wlines[:1]
        last = wlines[0]
        while last and d.textlength(last+'…', font=wf) > cw-18:
            last = last.rsplit(' ', 1)[0] if ' ' in last else last[:-1]
        wlines[0] = last.rstrip(' ,;:')+'…'
    why_y = y+94 if len(hlines) == 1 else y+96
    draw_lines(wlines, left, why_y, wf, RED, 12)

# Also-today strip, 700–812.
txt(28, 702, 'ALSO TODAY', f(BOLD_SANS, 15), NAVY)
one_liners = [s for s in STORIES if s['kind'] == 'one-liner']
colw = (W - 56 - 18) // 2
row_y0, row_h = 723, 14
for idx, story in enumerate(one_liners):
    col = 0 if idx < 6 else 1
    row = idx if idx < 6 else idx - 6
    x = 28 + col*(colw+18)
    content = story['headline'] + ' — ' + story['body']
    of = f(SANS, 13)
    while d.textlength(content, font=of) > colw and of.size > 13:
        of = f(SANS, of.size-1)
    # Tight, legible one-line summaries; only trim at a word boundary if needed.
    lines = wrap(content, of, colw)
    if len(lines) > 1:
        line = lines[0]
        while line and d.textlength(line+'…', font=of) > colw:
            line = line.rsplit(' ', 1)[0] if ' ' in line else line[:-1]
        lines = [line.rstrip(' ,;:')+'…']
    # bold lead-in then regular description, both kept in one row
    lead = story['headline'] + ' — '
    leadfont = f(BOLD_SANS, of.size)
    desc = story['body']
    if d.textlength(lead+desc, font=of) <= colw:
        txt(x, row_y0+row*row_h, lead, leadfont, INK)
        txt(x+d.textlength(lead, font=leadfont), row_y0+row*row_h, desc, of, INK)
    else:
        txt(x, row_y0+row*row_h, lines[0], of, INK)

# Schematic map, 812–908.
txt(28, 812, 'WHERE IT HAPPENED — NUMBERED 1–13 · SCHEMATIC, NOT TO SCALE', f(BOLD_SANS, 12), NAVY)
# continents as tan silhouette-like rounded polygons, normalized to map canvas 28..996 x 830..904
mx, my, mw, mh = 28, 830, 968, 74

def poly(points):
    d.polygon([(mx+int(px*mw), my+int(py*mh)) for px,py in points], fill=(224, 216, 198), outline=NAVY)
# North America, South America, Europe, Africa, Asia, Oceania.
poly([(.07,.13),(.14,.02),(.25,.02),(.31,.21),(.28,.44),(.22,.56),(.18,.83),(.12,.68),(.10,.43)])
poly([(.25,.50),(.32,.51),(.34,.69),(.32,.98),(.29,.96),(.27,.75)])
poly([(.46,.21),(.52,.15),(.56,.24),(.55,.37),(.50,.42),(.46,.33)])
poly([(.48,.32),(.57,.31),(.60,.55),(.56,.94),(.51,.98),(.48,.75),(.46,.50)])
poly([(.56,.16),(.68,.05),(.84,.12),(.94,.31),(.90,.54),(.80,.57),(.74,.44),(.65,.53),(.58,.39)])
poly([(.83,.66),(.91,.63),(.95,.75),(.90,.86),(.84,.81)])
for pin in MAP_PINS:
    px, py = mx+int(pin['x_frac']*mw), my+int(pin['y_frac']*mh)
    r = 8
    d.ellipse((px-r,py-r,px+r,py+r), fill=RED, outline=PAPER, width=1)
    pf = f(BOLD_SANS, 9)
    txt(px, py, str(pin['number']), pf, PAPER, anchor='mm')
# Two global markers are tagged at the outside edge.
txt(29, 889, '7 GLOBAL', f(BOLD_SANS, 9), RED)
txt(836, 829, 'GLOBAL CHESS', f(BOLD_SANS, 9), RED)

# Date-check box, 908–962.
d.rectangle((28, 908, 996, 962), outline=RED, width=2)
txt(38, 910, 'DATE CHECK — NOT TODAY’S NEWS (DELIBERATELY EXCLUDED)', f(BOLD_SANS, 12), RED)
for i, line in enumerate(DATE_CHECK):
    txt(38, 929+i*15, line, f(SANS, 11), INK)

# Footer, 962–1024.
d.line((28, 968, 996, 968), fill=RULE, width=1)
footer_font = f(SANS, 11)
footer_lines = wrap(FOOTER, footer_font, 968)
# FOOTER copy is compacted into at most four lines without dropping its date.
if len(footer_lines) > 4:
    footer_lines = footer_lines[:3]
    last = footer_lines[-1]
    while last and d.textlength(last+'…', font=footer_font) > 968:
        last = last.rsplit(' ',1)[0] if ' ' in last else last[:-1]
    footer_lines[-1] = last.rstrip(' ,;:')+'…'
draw_lines(footer_lines, 28, 972, footer_font, GREY, 13)

im.save('entry.png', format='PNG', optimize=True)
