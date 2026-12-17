"""Week of 2027-01-04 illustrations (same flat style as icons.py / icons15.py)."""
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import font, NAVY, WHITE, ACCENT, GOLD, MUTED
from PIL import Image, ImageDraw
import math

PAPER = (255, 253, 247)
GREEN = (86, 170, 110)
DARK = (34, 52, 88)
TEAL = (70, 170, 190)


def resume_investment(w=760, h=600):
    """A tall pile of resumes, one pulled forward with a gold star, beside stacked gold coins."""
    im, d = _canvas(w, h)
    for k in range(9):
        x, y = 60 + (k % 3) * 8, 470 - k * 36
        d.rounded_rectangle(S(x, y, x + 260, y + 60), radius=8 * SS, fill=PAPER if k % 2 else (228, 232, 242))
        d.line(S(x + 20, y + 22, x + 180, y + 22), fill=SOFT, width=6 * SS)
    # the one resume pulled forward
    d.rounded_rectangle(S(250, 150, 470, 440), radius=14 * SS, fill=PAPER, outline=GOLD, width=6 * SS)
    d.ellipse(S(280, 180, 340, 240), fill=ACCENT)
    for k in range(5):
        d.line(S(280, 270 + k * 32, 440 - (k % 2) * 50, 270 + k * 32), fill=SOFT, width=8 * SS)
    cx, cy = 440, 165
    pts = [(cx + (40 if k % 2 == 0 else 17) * math.cos(math.radians(-90 + k * 36)),
            cy + (40 if k % 2 == 0 else 17) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
    d.polygon(S(*[v for p in pts for v in p]), fill=GOLD)
    # coin stacks
    for sx, n in ((520, 7), (630, 10)):
        for k in range(n):
            y = 540 - k * 30
            d.ellipse(S(sx, y, sx + 100, y + 36), fill=(200, 150, 50))
            d.ellipse(S(sx, y - 8, sx + 100, y + 28), fill=GOLD)
    d.text(S(655, 222), '$', font=font('Black', 46 * SS), fill=NAVY)
    return _done(im, w, h)


def student_pov(w=760, h=600):
    """Three student heads looking at a stoplight, with a speech bubble from the students' side."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(520, 60, 640, 400), radius=26 * SS, fill=INK)
    for k, c in enumerate((RED, GOLD, GREEN)):
        y = 85 + k * 105
        d.ellipse(S(540, y, 620, y + 80), fill=c if k == 2 else tuple(int(v * 0.5) for v in c))
    d.rectangle(S(568, 400, 592, 560), fill=INK)
    skins = ((240, 200, 160), (190, 135, 95), (120, 80, 55))
    for k, sk in enumerate(skins):
        x = 70 + k * 140
        d.rounded_rectangle(S(x - 10, 430, x + 110, 570), radius=40 * SS, fill=(ACCENT, TEAL, GOLD)[k])
        d.ellipse(S(x + 5, 320, x + 95, 410), fill=sk)
    # speech bubble
    d.rounded_rectangle(S(60, 60, 470, 230), radius=30 * SS, fill=PAPER)
    d.polygon(S(200, 225, 250, 225, 215, 290), fill=PAPER)
    d.text(S(95, 95), 'We can see', font=font('ExtraBold', 44 * SS), fill=NAVY)
    d.text(S(95, 150), 'where we are!', font=font('ExtraBold', 44 * SS), fill=ACCENT)
    return _done(im, w, h)


def mastery_laps(w=760, h=600):
    """A practice target with several arrows walking in toward the bullseye, and a crossed-out letter grade."""
    im, d = _canvas(w, h)
    cx, cy = 400, 320
    for r, c in ((230, PAPER), (175, RED), (120, PAPER), (65, RED)):
        d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=c)
    for (x, y) in ((250, 160), (520, 200), (330, 430), (420, 300)):
        d.line(S(x, y, x - 120, y - 110), fill=INK, width=8 * SS)
        d.ellipse(S(x - 12, y - 12, x + 12, y + 12), fill=GOLD)
        d.polygon(S(x - 120, y - 110, x - 150, y - 120, x - 130, y - 140), fill=ACCENT)
    # crossed-out grade
    d.rounded_rectangle(S(560, 40, 730, 180), radius=16 * SS, fill=WHITE)
    d.text(S(600, 50), 'C', font=font('Black', 100 * SS), fill=SOFT)
    d.line(S(570, 170, 720, 50), fill=RED, width=14 * SS)
    return _done(im, w, h)


def listening_phone(w=760, h=600):
    """A phone with sound waves on one side and a big ear on the other: listen before you judge."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(80, 90, 300, 520), radius=36 * SS, fill=INK)
    d.rounded_rectangle(S(100, 130, 280, 470), radius=16 * SS, fill=ACCENT)
    d.text(S(128, 230), '!!', font=font('Black', 110 * SS), fill=WHITE)
    for k in range(3):
        r = 60 + k * 50
        d.arc(S(300 - r, 305 - r, 300 + r, 305 + r), start=-40, end=40, fill=GOLD, width=14 * SS)
    # ear
    d.ellipse(S(500, 120, 700, 460), fill=(240, 200, 160))
    d.ellipse(S(545, 175, 660, 400), fill=(214, 166, 126))
    d.ellipse(S(575, 240, 640, 360), fill=(240, 200, 160))
    d.rectangle(S(500, 380, 560, 520), fill=(240, 200, 160))
    return _done(im, w, h)


def new_books_door(w=760, h=600):
    """An open door spilling light onto a shelf of new books and a library card."""
    im, d = _canvas(w, h)
    d.polygon(S(330, 60, 560, 60, 700, 560, 190, 560), fill=(70, 100, 160))
    d.rectangle(S(330, 60, 560, 420), fill=GOLD)
    d.rectangle(S(300, 40, 330, 440), fill=INK)
    d.rectangle(S(560, 40, 590, 440), fill=INK)
    d.rectangle(S(300, 30, 590, 60), fill=INK)
    colors = (ACCENT, RED, GREEN, TEAL, (180, 120, 220), PAPER, ACCENT)
    x = 60
    for k, c in enumerate(colors):
        bw = 46 + (k % 3) * 8
        bh = 170 + (k * 23) % 60
        d.rectangle(S(x, 520 - bh, x + bw, 520), fill=c)
        d.line(S(x + 8, 520 - bh + 30, x + bw - 8, 520 - bh + 30), fill=WHITE, width=4 * SS)
        x += bw + 10
    d.rectangle(S(40, 520, 560, 545), fill=(160, 112, 68))
    # library card
    d.rounded_rectangle(S(560, 440, 740, 560), radius=12 * SS, fill=WHITE)
    d.rectangle(S(560, 460, 740, 490), fill=ACCENT)
    d.line(S(580, 515, 700, 515), fill=SOFT, width=6 * SS)
    # sparkles
    for (sx, sy) in ((420, 140), (480, 220), (380, 300)):
        d.polygon(S(sx, sy - 22, sx + 7, sy - 7, sx + 22, sy, sx + 7, sy + 7, sx, sy + 22, sx - 7, sy + 7, sx - 22, sy, sx - 7, sy - 7), fill=WHITE)
    return _done(im, w, h)


def creative_spark(w=760, h=600):
    """A lightbulb made of building blocks."""
    im, d = _canvas(w, h)
    d.ellipse(S(220, 40, 540, 360), fill=GOLD)
    cols = (ACCENT, RED, GREEN, TEAL, PAPER)
    for r in range(4):
        for c in range(4):
            x, y = 270 + c * 58, 100 + r * 58
            if (x - 380) ** 2 + (y - 200) ** 2 < 150 ** 2:
                d.rounded_rectangle(S(x, y, x + 50, y + 50), radius=8 * SS, fill=cols[(r + c) % 5])
    d.rectangle(S(320, 360, 440, 440), fill=INK)
    for k in range(3):
        d.line(S(320, 380 + k * 22, 440, 380 + k * 22), fill=SOFT, width=6 * SS)
    for a in range(0, 360, 45):
        if 60 < a < 120:
            continue
        x1 = 380 + 200 * math.cos(math.radians(a)); y1 = 200 + 200 * math.sin(math.radians(a))
        x2 = 380 + 250 * math.cos(math.radians(a)); y2 = 200 + 250 * math.sin(math.radians(a))
        d.line(S(x1, y1, x2, y2), fill=GOLD, width=10 * SS)
    return _done(im, w, h)
