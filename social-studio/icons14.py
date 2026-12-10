"""Week of 2026-12-21 illustrations (same flat style as icons.py / icons13.py)."""
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import font, NAVY, WHITE, ACCENT, GOLD, MUTED
from PIL import Image, ImageDraw
import math

PAPER = (255, 253, 247)
GREEN = (86, 170, 110)
DARK = (34, 52, 88)
TEAL = (70, 170, 190)
PINK = (236, 120, 140)


def did_homework(w=760, h=600):
    """A laptop with a search bar and a profile card, a magnifying glass, and a soccer ball beside it."""
    im, d = _canvas(w, h)
    # laptop
    d.rounded_rectangle(S(90, 90, 560, 400), radius=18 * SS, fill=INK)
    d.rounded_rectangle(S(110, 110, 540, 380), radius=10 * SS, fill=PAPER)
    d.polygon(S(40, 430, 610, 430, 580, 400, 70, 400), fill=SOFT)
    # search bar
    d.rounded_rectangle(S(135, 130, 515, 172), radius=21 * SS, fill=WHITE, outline=ACCENT, width=4 * SS)
    d.ellipse(S(150, 140, 172, 162), outline=ACCENT, width=4 * SS)
    d.line(S(168, 158, 178, 168), fill=ACCENT, width=4 * SS)
    d.rounded_rectangle(S(190, 146, 400, 158), radius=6 * SS, fill=SOFT)
    # profile card
    d.ellipse(S(140, 200, 230, 290), fill=ACCENT)
    d.ellipse(S(165, 215, 205, 255), fill=PAPER)
    d.pieslice(S(152, 250, 218, 316), 180, 360, fill=PAPER)
    for k, ww in enumerate((260, 220, 240, 170)):
        d.rounded_rectangle(S(250, 206 + k * 26, 250 + ww, 220 + k * 26), radius=7 * SS, fill=SOFT if k else NAVY)
    d.rounded_rectangle(S(140, 320, 300, 352), radius=10 * SS, fill=GOLD)
    d.rounded_rectangle(S(316, 320, 500, 352), radius=10 * SS, fill=GREEN)
    # magnifier
    d.ellipse(S(500, 230, 680, 410), outline=GOLD, width=18 * SS)
    d.ellipse(S(518, 248, 662, 392), fill=(255, 255, 255, 70))
    d.line(S(655, 385, 735, 470), fill=GOLD, width=26 * SS)
    # soccer ball
    cx, cy, r = 170, 515, 68
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=5 * SS)
    pts = [(cx + 26 * math.cos(math.radians(a - 90)), cy + 26 * math.sin(math.radians(a - 90))) for a in range(0, 360, 72)]
    d.polygon(S(*[v for p in pts for v in p]), fill=INK)
    for p in pts:
        q = (cx + (p[0] - cx) * 2.5, cy + (p[1] - cy) * 2.5)
        d.line(S(p[0], p[1], q[0], q[1]), fill=INK, width=4 * SS)
    return _done(im, w, h)


def lead_the_relay(w=760, h=600):
    """A clipboard with a checked plan, a lone water cup, and a gold star: organizer beats helper."""
    im, d = _canvas(w, h)
    # water cup (small, left)
    d.polygon(S(40, 400, 150, 400, 135, 560, 55, 560), fill=TEAL)
    d.polygon(S(50, 430, 140, 430, 135, 560, 55, 560), fill=(120, 200, 220))
    d.ellipse(S(40, 390, 150, 412), fill=(170, 225, 235))
    # clipboard
    d.rounded_rectangle(S(230, 60, 560, 560), radius=22 * SS, fill=(150, 104, 60))
    d.rounded_rectangle(S(255, 110, 535, 535), radius=10 * SS, fill=PAPER)
    d.rounded_rectangle(S(330, 40, 460, 100), radius=16 * SS, fill=SOFT, outline=INK, width=5 * SS)
    d.text(S(285, 130), 'RELAY PLAN', font=font('Black', 38 * SS), fill=NAVY)
    for k in range(5):
        y = 205 + k * 62
        d.rounded_rectangle(S(285, y, 321, y + 36), radius=8 * SS, fill=GREEN)
        d.line(S(292, y + 18, 302, y + 28, 316, y + 8), fill=WHITE, width=6 * SS, joint='curve')
        d.rounded_rectangle(S(340, y + 10, 340 + (170 if k % 2 else 150), y + 26), radius=8 * SS, fill=SOFT)
    # star
    cx, cy = 640, 150
    pts = []
    for k in range(10):
        r = 105 if k % 2 == 0 else 44
        a = math.radians(-90 + k * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(S(*[v for p in pts for v in p]), fill=GOLD)
    return _done(im, w, h)


def trout_tank(w=760, h=600):
    """A classroom fish tank with a trout, bubbles, and a laptop showing a rising line chart."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(30, 120, 470, 470), radius=16 * SS, fill=(90, 170, 200), outline=INK, width=8 * SS)
    d.rectangle(S(38, 128, 462, 160), fill=(150, 205, 225))
    d.rectangle(S(30, 470, 470, 500), fill=INK)
    for x in (80, 140, 400):
        d.polygon(S(x, 470, x + 14, 380, x + 28, 470), fill=GREEN)
    # trout
    d.ellipse(S(140, 250, 360, 340), fill=(196, 150, 110))
    d.polygon(S(350, 295, 430, 245, 430, 345), fill=(196, 150, 110))
    d.ellipse(S(160, 270, 340, 320), fill=(226, 180, 140))
    for (x, y) in ((200, 285), (240, 300), (280, 282), (310, 305), (220, 312)):
        d.ellipse(S(x, y, x + 10, y + 10), fill=RED)
    d.ellipse(S(168, 280, 186, 298), fill=INK)
    for (x, y, r) in ((120, 220, 10), (110, 190, 7), (128, 168, 5)):
        d.ellipse(S(x - r, y - r, x + r, y + r), outline=WHITE, width=3 * SS)
    # laptop with chart
    d.rounded_rectangle(S(500, 230, 740, 400), radius=12 * SS, fill=INK)
    d.rounded_rectangle(S(512, 242, 728, 388), radius=6 * SS, fill=PAPER)
    d.polygon(S(480, 420, 760, 420, 740, 400, 500, 400), fill=SOFT)
    d.line(S(530, 370, 580, 340, 620, 350, 665, 300, 710, 268), fill=GREEN, width=7 * SS, joint='curve')
    d.text(S(520, 120), 'DATA', font=font('Black', 64 * SS), fill=GOLD)
    return _done(im, w, h)


def not_heard(w=760, h=600):
    """A small student speech bubble with a question mark, aimed at a big turned-away ear with a red slash."""
    im, d = _canvas(w, h)
    # student bubble
    d.rounded_rectangle(S(30, 80, 400, 300), radius=40 * SS, fill=WHITE)
    d.polygon(S(90, 290, 70, 380, 170, 295), fill=WHITE)
    d.text(S(70, 125), 'WHY?', font=font('Black', 104 * SS), fill=NAVY)
    # ear
    cx, cy = 580, 340
    d.ellipse(S(cx - 120, cy - 170, cx + 120, cy + 170), fill=(232, 190, 160))
    d.ellipse(S(cx - 60, cy - 100, cx + 70, cy + 110), fill=(205, 158, 128))
    d.ellipse(S(cx - 20, cy - 40, cx + 40, cy + 50), fill=(232, 190, 160))
    # slash
    d.ellipse(S(cx - 165, cy - 200, cx + 165, cy + 200), outline=RED, width=20 * SS)
    d.line(S(cx - 110, cy + 160, cx + 110, cy - 160), fill=RED, width=20 * SS)
    # small sound waves from bubble
    for k in range(3):
        d.arc(S(380 + k * 30, 120 - k * 20, 460 + k * 30, 260 + k * 20), -40, 40, fill=GOLD, width=6 * SS)
    return _done(im, w, h)


def gift_tablet(w=760, h=600, book=False):
    """A wrapped gift box with a bow and a tablet coming out of it. With book=True the tablet shows an open book."""
    im, d = _canvas(w, h)
    # tablet rising
    d.rounded_rectangle(S(230, 30, 530, 330), radius=26 * SS, fill=INK)
    d.rounded_rectangle(S(250, 50, 510, 310), radius=12 * SS, fill=PAPER if book else DARK)
    if book:
        d.polygon(S(280, 110, 378, 95, 380, 270, 282, 285), fill=WHITE, outline=SOFT)
        d.polygon(S(480, 110, 382, 95, 380, 270, 478, 285), fill=WHITE, outline=SOFT)
        for k in range(5):
            y = 130 + k * 28
            d.line(S(298, y, 362, y - 4), fill=SOFT, width=5 * SS)
            d.line(S(398, y - 4, 462, y), fill=SOFT, width=5 * SS)
        d.line(S(380, 95, 380, 270), fill=ACCENT, width=6 * SS)
    else:
        for k, c in enumerate((ACCENT, GOLD, GREEN, PINK)):
            x, y = 275 + (k % 2) * 120, 80 + (k // 2) * 110
            d.rounded_rectangle(S(x, y, x + 90, y + 90), radius=18 * SS, fill=c)
    # box
    d.rectangle(S(130, 320, 630, 570), fill=RED)
    d.rectangle(S(110, 290, 650, 350), fill=(210, 70, 80))
    d.rectangle(S(355, 290, 405, 570), fill=GOLD)
    # bow
    d.ellipse(S(270, 230, 380, 300), outline=GOLD, width=18 * SS)
    d.ellipse(S(380, 230, 490, 300), outline=GOLD, width=18 * SS)
    d.ellipse(S(362, 255, 398, 291), fill=GOLD)
    return _done(im, w, h)


def hope_star(w=760, h=600):
    """A glowing star over a small open door with warm light spilling out: hope."""
    im, d = _canvas(w, h)
    # glow rings
    cx, cy = 380, 170
    for r, a in ((170, 30), (130, 50), (95, 80)):
        d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=(242, 184, 75, a))
    pts = []
    for k in range(10):
        r = 95 if k % 2 == 0 else 40
        ang = math.radians(-90 + k * 36)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(S(*[v for p in pts for v in p]), fill=GOLD)
    # school door with light
    d.rectangle(S(250, 360, 510, 590), fill=INK)
    d.polygon(S(270, 380, 490, 380, 490, 590, 270, 590), fill=(255, 226, 150))
    d.polygon(S(270, 380, 360, 400, 360, 600, 270, 590), fill=(150, 104, 60))
    d.ellipse(S(340, 480, 352, 492), fill=GOLD)
    d.polygon(S(200, 600, 560, 600, 490, 590, 270, 590), fill=(255, 226, 150, 120))
    return _done(im, w, h)


def tech_climb(w=760, h=600):
    """A staircase of devices (older to newer) with an arrow climbing it; the gap at the bottom grows."""
    im, d = _canvas(w, h)
    steps = [(40, 470, (150, 120, 90)), (210, 370, SOFT), (380, 270, ACCENT), (550, 170, GOLD)]
    for k, (x, y, c) in enumerate(steps):
        d.rectangle(S(x, y, x + 170, 590), fill=DARK)
        d.rounded_rectangle(S(x + 25, y - 90, x + 145, y - 10), radius=10 * SS, fill=INK)
        d.rounded_rectangle(S(x + 35, y - 80, x + 135, y - 20), radius=6 * SS, fill=c)
    d.line(S(80, 380, 250, 280, 420, 180, 620, 60), fill=GREEN, width=12 * SS, joint='curve')
    d.polygon(S(640, 40, 590, 50, 625, 90), fill=GREEN)
    return _done(im, w, h)


if __name__ == '__main__':
    fs = [did_homework(), lead_the_relay(), trout_tank(), not_heard(), gift_tablet(), gift_tablet(book=True), hope_star(), tech_climb()]
    from brand import gradient_bg
    sheet = gradient_bg(760 * 4, 600 * 2).convert('RGBA')
    for i, f in enumerate(fs):
        sheet.alpha_composite(f.convert('RGBA'), ((i % 4) * 760, (i // 4) * 600))
    sheet.convert('RGB').resize((1520, 600)).save('/tmp/claude-0/-home-claude/a80daa95-97fe-5e31-bd02-02bd66fad2a3/scratchpad/icons14.jpg')
