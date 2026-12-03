"""Week of 2026-12-14 illustrations (same flat style as icons.py / icons11.py)."""
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import font, NAVY, WHITE, ACCENT, GOLD, MUTED
from PIL import Image, ImageDraw
import math

PAPER = (255, 253, 247)
GREEN = (86, 170, 110)
LINE = (170, 182, 206)
DARK = (34, 52, 88)
PURPLE = (150, 110, 220)


def tech_tangle(w=760, h=600):
    """A table buried in laptops, a projector and tangled cables, with a clock showing 15 of 20 minutes gone."""
    im, d = _canvas(w, h)
    # clock (top right): 15 of 20 minutes used
    cx, cy, r = 600, 130, 110
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=PAPER)
    d.pieslice(S(cx - r + 12, cy - r + 12, cx + r - 12, cy + r - 12), -90, -90 + 270, fill=RED)
    d.ellipse(S(cx - 14, cy - 14, cx + 14, cy + 14), fill=NAVY)
    d.text(S(cx - 70, cy + r + 10), '15 of 20', font=font('Black', 40 * SS), fill=GOLD)
    # table
    d.rounded_rectangle(S(20, 470, 740, 505), radius=10 * SS, fill=SOFT)
    d.rectangle(S(60, 505, 80, 590), fill=SOFT)
    d.rectangle(S(680, 505, 700, 590), fill=SOFT)
    # laptop
    d.polygon(S(80, 470, 300, 470, 280, 455, 100, 455), fill=INK)
    d.rounded_rectangle(S(105, 320, 275, 455), radius=10 * SS, fill=DARK, outline=INK, width=6 * SS)
    d.text(S(140, 360), '...', font=font('Black', 50 * SS), fill=ACCENT)
    # projector
    d.rounded_rectangle(S(320, 400, 470, 470), radius=14 * SS, fill=INK)
    d.ellipse(S(430, 412, 470, 452), fill=ACCENT)
    # mini smartboard leaning
    d.rounded_rectangle(S(20, 200, 200, 310), radius=10 * SS, fill=INK)
    d.rounded_rectangle(S(32, 212, 188, 298), radius=6 * SS, fill=(46, 84, 66))
    # tangled cables
    pts = []
    for k in range(60):
        t = k / 59
        pts.append((300 + 360 * t + 40 * math.sin(t * 18), 520 + 30 * math.sin(t * 11) + 25 * math.cos(t * 7)))
    d.line(S(*[v for p in pts for v in p]), fill=GOLD, width=7 * SS, joint='curve')
    pts2 = [(260 + 300 * (k / 59) + 30 * math.cos(k / 4), 470 + 60 * (k / 59) + 30 * math.sin(k / 3)) for k in range(60)]
    d.line(S(*[v for p in pts2 for v in p]), fill=ACCENT, width=7 * SS, joint='curve')
    d.text(S(500, 380), '?', font=font('Black', 90 * SS), fill=RED)
    return _done(im, w, h)


def smart_tiles(w=760, h=600):
    """Five letter tiles spelling SMART, the last one lifted, with a small graduation-free star burst."""
    im, d = _canvas(w, h)
    cols = [ACCENT, GOLD, GREEN, PURPLE, RED]
    for k, (ch, c) in enumerate(zip('SMART', cols)):
        x = 30 + k * 145
        y = 250 - (60 if k == 4 else 0) + (20 if k % 2 else 0)
        d.rounded_rectangle(S(x + 8, y + 14, x + 136, y + 158), radius=22 * SS, fill=DARK)
        d.rounded_rectangle(S(x, y, x + 128, y + 144), radius=22 * SS, fill=c)
        f = font('Black', 100 * SS)
        tw = d.textlength(ch, font=f)
        d.text((x * SS + (128 * SS - tw) / 2, (y + 8) * SS), ch, font=f, fill=NAVY)
    # sparkles
    for (x, y, s) in ((690, 120, 34), (80, 150, 24), (380, 110, 20)):
        d.polygon(S(x, y - s, x + s * 0.3, y - s * 0.3, x + s, y, x + s * 0.3, y + s * 0.3, x, y + s,
                    x - s * 0.3, y + s * 0.3, x - s, y, x - s * 0.3, y - s * 0.3), fill=GOLD)
    d.rounded_rectangle(S(120, 480, 640, 500), radius=10 * SS, fill=SOFT)
    return _done(im, w, h)


def lab_watch(w=760, h=600):
    """A lab bench with colorful beakers behind a rope line; empty student desks watch from the front."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(40, 300, 720, 330), radius=8 * SS, fill=SOFT)
    d.rectangle(S(70, 330, 90, 430), fill=SOFT)
    d.rectangle(S(670, 330, 690, 430), fill=SOFT)
    colors = [ACCENT, GOLD, GREEN, PURPLE, RED]
    for k, c in enumerate(colors):
        x = 90 + k * 120
        # flask
        d.rectangle(S(x + 30, 150, x + 60, 210), fill=INK)
        d.polygon(S(x + 30, 210, x + 60, 210, x + 95, 298, x - 5, 298), fill=INK)
        d.polygon(S(x + 18, 240, x + 72, 240, x + 92, 294, x - 2, 294), fill=c)
        for b in range(2):
            d.ellipse(S(x + 30 + b * 18, 120 - b * 30, x + 44 + b * 18, 134 - b * 30), fill=c)
    # rope line
    d.rectangle(S(30, 360, 44, 470), fill=GOLD)
    d.rectangle(S(716, 360, 730, 470), fill=GOLD)
    d.arc(S(37, 300, 723, 430), 15, 165, fill=RED, width=12 * SS)
    # student desks
    for k in range(3):
        x = 110 + k * 210
        d.rounded_rectangle(S(x, 500, x + 150, 525), radius=6 * SS, fill=INK)
        d.rectangle(S(x + 20, 525, x + 32, 590), fill=INK)
        d.rectangle(S(x + 118, 525, x + 130, 590), fill=INK)
        d.ellipse(S(x + 50, 430, x + 100, 480), fill=LINE)
    return _done(im, w, h)


def test_vs_real(w=760, h=600):
    """A bubble-sheet test on the left, a hands-on build (gears + blocks) on the right."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(40, 60, 330, 520), radius=16 * SS, fill=PAPER)
    for r in range(7):
        for c in range(4):
            fill = NAVY if (r * 3 + c) % 5 == 0 else None
            d.ellipse(S(80 + c * 60, 110 + r * 56, 112 + c * 60, 142 + r * 56), outline=LINE, width=4 * SS, fill=fill)
    d.text(S(360, 240), 'vs', font=font('Black', 70 * SS), fill=GOLD)
    # gears
    def gear(cx, cy, r, c):
        for k in range(8):
            a = k * math.pi / 4
            d.rounded_rectangle(S(cx + (r + 4) * math.cos(a) - 18, cy + (r + 4) * math.sin(a) - 18,
                                  cx + (r + 4) * math.cos(a) + 18, cy + (r + 4) * math.sin(a) + 18), radius=4 * SS, fill=c)
        d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=c)
        d.ellipse(S(cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4), fill=NAVY)
    gear(560, 170, 80, ACCENT)
    gear(670, 290, 50, GOLD)
    # blocks
    for k, c in enumerate((GREEN, RED, PURPLE)):
        d.rounded_rectangle(S(470 + k * 80, 420 - (k % 2) * 0, 540 + k * 80, 490), radius=10 * SS, fill=c)
    d.rounded_rectangle(S(510, 350, 660, 418), radius=10 * SS, fill=INK)
    return _done(im, w, h)


def winged_book(w=760, h=600):
    """An open book with wings lifting off a closed textbook."""
    im, d = _canvas(w, h)
    # textbook (closed, heavy)
    d.rounded_rectangle(S(170, 470, 590, 560), radius=12 * SS, fill=SOFT)
    d.rectangle(S(190, 480, 570, 495), fill=LINE)
    d.text(S(280, 500), "TEXTBOOK", font=font('Black', 36 * SS), fill=NAVY)
    # wings
    for side in (-1, 1):
        cx = 380
        for k in range(5):
            # feathers fan out and up from the book's spine
            L = 220 - k * 28
            ang = math.radians(20 + k * 14)
            bx, by = cx + side * 150, 250 + k * 12
            tx, ty = bx + side * L * math.cos(ang), by - L * math.sin(ang) * 0.55
            d.polygon(S(bx, by - 18, tx, ty, bx + side * 40, by + 22), fill=PAPER if k % 2 == 0 else INK)
    # open book
    d.polygon(S(380, 200, 220, 170, 220, 360, 380, 390), fill=PAPER)
    d.polygon(S(380, 200, 540, 170, 540, 360, 380, 390), fill=PAPER)
    d.line(S(380, 200, 380, 390), fill=LINE, width=4 * SS)
    for k in range(5):
        d.line(S(245, 210 + k * 30, 355, 222 + k * 30), fill=LINE, width=5 * SS)
        d.line(S(405, 222 + k * 30, 515, 210 + k * 30), fill=ACCENT if k == 2 else LINE, width=5 * SS)
    # motion lines
    for k in range(3):
        d.line(S(330 + k * 50, 410, 330 + k * 50, 450), fill=GOLD, width=6 * SS)
    return _done(im, w, h)


def scenario_stack(w=760, h=600):
    """A fanned stack of eight scenario cards, each with a check mark, and a gavel-free 'decision' star."""
    im, d = _canvas(w, h)
    cols = [ACCENT, GOLD, GREEN, PURPLE, RED, ACCENT, GOLD, GREEN]
    for k, c in enumerate(cols):
        ang = -28 + k * 8
        card = Image.new('RGBA', (240 * SS, 320 * SS), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 240 * SS - 1, 320 * SS - 1), radius=22 * SS, fill=PAPER)
        cd.rounded_rectangle((0, 0, 240 * SS - 1, 70 * SS), radius=22 * SS, fill=c)
        cd.rectangle((0, 40 * SS, 240 * SS - 1, 70 * SS), fill=c)
        for r in range(4):
            cd.rounded_rectangle((26 * SS, (100 + r * 40) * SS, (214 - (r % 2) * 50) * SS, (114 + r * 40) * SS), radius=6 * SS, fill=LINE)
        cd.line((70 * SS, 270 * SS, 105 * SS, 300 * SS, 170 * SS, 236 * SS), fill=GREEN, width=14 * SS, joint='curve')
        card = card.rotate(-ang, expand=True, resample=Image.BICUBIC)
        x = int((380 + (k - 3.5) * 52) * SS - card.size[0] / 2)
        y = int(330 * SS - card.size[1] / 2 + abs(k - 3.5) * 10 * SS)
        im.alpha_composite(card, (x, y))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(S(240, 515, 520, 580), radius=30 * SS, fill=GOLD)
    d.text(S(285, 522), '8 calls', font=font('Black', 46 * SS), fill=NAVY)
    return _done(im, w, h)


def family_chat(w=760, h=600):
    """A phone with a family chat about a book, and the book beside it."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(300, 30, 600, 580), radius=40 * SS, fill=INK)
    d.rounded_rectangle(S(318, 70, 582, 545), radius=22 * SS, fill=PAPER)
    bubbles = [(330, 100, 520, ACCENT, 1), (380, 190, 570, LINE, 0), (330, 280, 500, ACCENT, 1), (400, 370, 570, GOLD, 0)]
    for x0, y, x1, c, left in bubbles:
        d.rounded_rectangle(S(x0, y, x1, y + 70), radius=24 * SS, fill=c)
        d.rounded_rectangle(S(x0 + 20, y + 22, x1 - 40, y + 34), radius=6 * SS, fill=PAPER if c != LINE else SOFT)
        d.rounded_rectangle(S(x0 + 20, y + 42, x1 - 80, y + 52), radius=5 * SS, fill=PAPER if c != LINE else SOFT)
    d.text(S(470, 460), '♥', font=font('Black', 60 * SS), fill=RED)
    # book
    d.rounded_rectangle(S(60, 300, 260, 560), radius=14 * SS, fill=ACCENT)
    d.rectangle(S(60, 300, 84, 560), fill=SOFT)
    d.rounded_rectangle(S(110, 350, 230, 380), radius=8 * SS, fill=PAPER)
    d.ellipse(S(130, 420, 210, 500), fill=GOLD)
    return _done(im, w, h)


if __name__ == '__main__':
    import os
    os.makedirs('/home/claude/social/out/icons13', exist_ok=True)
    for fn in (tech_tangle, smart_tiles, lab_watch, test_vs_real, winged_book, scenario_stack, family_chat):
        bg = Image.new('RGBA', (760, 600), NAVY + (255,))
        bg.alpha_composite(fn())
        bg.convert('RGB').save(f'/home/claude/social/out/icons13/{fn.__name__}.png')
    print('ok')
