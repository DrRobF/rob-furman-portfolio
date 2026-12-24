"""Week of 2027-01-11 illustrations (same flat style as icons.py / icons16.py)."""
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import font, NAVY, WHITE, ACCENT, GOLD, MUTED
from PIL import Image, ImageDraw
import math

PAPER = (255, 253, 247)
GREEN = (86, 170, 110)
DARK = (34, 52, 88)
TEAL = (70, 170, 190)
BROWN = (150, 105, 65)


def clock_page(w=760, h=600):
    """A clock with a red 'out of time' wedge, and a written extension page with a gold star being handed over."""
    im, d = _canvas(w, h)
    cx, cy, r = 230, 250, 170
    d.ellipse(S(cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14), fill=SOFT)
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=PAPER)
    d.pieslice(S(cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10), -90, -30, fill=(250, 200, 190))
    for k in range(12):
        a = math.radians(k * 30)
        d.line(S(cx + (r - 30) * math.sin(a), cy - (r - 30) * math.cos(a), cx + (r - 10) * math.sin(a), cy - (r - 10) * math.cos(a)),
               fill=NAVY, width=7 * SS)
    d.line(S(cx, cy, cx, cy - 120), fill=NAVY, width=12 * SS)
    d.line(S(cx, cy, cx + 85, cy - 50), fill=RED, width=9 * SS)
    d.ellipse(S(cx - 14, cy - 14, cx + 14, cy + 14), fill=NAVY)
    # extension page
    px, py = 430, 120
    d.rounded_rectangle(S(px, py, px + 260, py + 340), radius=16 * SS, fill=PAPER, outline=ACCENT, width=6 * SS)
    d.text(S(px + 26, py + 22), 'NEXT', font=font('Black', 34 * SS), fill=NAVY)
    for k in range(6):
        d.line(S(px + 26, py + 90 + k * 38, px + 230 - (k % 3) * 40, py + 90 + k * 38), fill=SOFT, width=8 * SS)
    sx, sy = px + 220, py + 30
    pts = [(sx + (38 if k % 2 == 0 else 16) * math.cos(math.radians(-90 + k * 36)),
            sy + (38 if k % 2 == 0 else 16) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
    d.polygon(S(*[v for p in pts for v in p]), fill=GOLD)
    return _done(im, w, h)


def book_map(w=760, h=600):
    """A closed textbook on the left (one resource), a curriculum map with a path and flag on the right, other resources around it."""
    im, d = _canvas(w, h)
    # map
    d.polygon(S(300, 90, 420, 60, 540, 90, 700, 60, 700, 470, 540, 500, 420, 470, 300, 500), fill=PAPER)
    d.line(S(420, 60, 420, 470), fill=(220, 225, 235), width=4 * SS)
    d.line(S(540, 90, 540, 500), fill=(220, 225, 235), width=4 * SS)
    pts = [(340, 440), (400, 380), (380, 300), (470, 260), (560, 300), (600, 200), (650, 140)]
    for a, b in zip(pts, pts[1:]):
        d.line(S(*a, *b), fill=ACCENT, width=10 * SS)
    for p in pts[:-1]:
        d.ellipse(S(p[0] - 14, p[1] - 14, p[0] + 14, p[1] + 14), fill=NAVY)
    d.line(S(650, 140, 650, 60), fill=NAVY, width=6 * SS)
    d.polygon(S(650, 60, 700, 78, 650, 96), fill=GOLD)
    # textbook
    d.rounded_rectangle(S(40, 230, 270, 540), radius=12 * SS, fill=(90, 120, 190))
    d.rectangle(S(40, 230, 70, 540), fill=(60, 88, 150))
    d.rounded_rectangle(S(95, 290, 245, 340), radius=8 * SS, fill=PAPER)
    d.text(S(108, 296), 'BOOK', font=font('Black', 34 * SS), fill=NAVY)
    # other resources: tablet + lightbulb
    d.rounded_rectangle(S(60, 70, 230, 190), radius=14 * SS, fill=DARK)
    d.rounded_rectangle(S(74, 82, 216, 178), radius=8 * SS, fill=TEAL)
    d.polygon(S(130, 110, 130, 150, 165, 130), fill=WHITE)
    d.ellipse(S(560, 470, 640, 550), fill=GOLD)
    d.rectangle(S(585, 548, 615, 580), fill=SOFT)
    return _done(im, w, h)


def routes_to_you(w=760, h=600):
    """One overloaded leader in the center with arrows from every direction; a small team waiting around the edges."""
    im, d = _canvas(w, h)
    cx, cy = 380, 300
    people = [(110, 120), (650, 120), (90, 450), (670, 450), (380, 60), (380, 545)]
    for (x, y) in people:
        ang = math.atan2(cy - y, cx - x)
        x1, y1 = x + 70 * math.cos(ang), y + 70 * math.sin(ang)
        x2, y2 = cx - 120 * math.cos(ang), cy - 120 * math.sin(ang)
        d.line(S(x1, y1, x2, y2), fill=GOLD, width=9 * SS)
        hx, hy = x2, y2
        left = (hx - 26 * math.cos(ang - 0.5), hy - 26 * math.sin(ang - 0.5))
        right = (hx - 26 * math.cos(ang + 0.5), hy - 26 * math.sin(ang + 0.5))
        d.polygon(S(hx, hy, *left, *right), fill=GOLD)
        d.ellipse(S(x - 28, y - 50, x + 28, y + 6), fill=INK)
        d.rounded_rectangle(S(x - 44, y + 10, x + 44, y + 60), radius=20 * SS, fill=SOFT)
    # leader
    d.ellipse(S(cx - 100, cy - 100, cx + 100, cy + 100), fill=(40, 62, 104))
    d.ellipse(S(cx - 40, cy - 70, cx + 40, cy + 10), fill=PAPER)
    d.rounded_rectangle(S(cx - 60, cy + 18, cx + 60, cy + 80), radius=26 * SS, fill=ACCENT)
    # sweat drops
    d.ellipse(S(cx + 48, cy - 70, cx + 64, cy - 46), fill=TEAL)
    d.ellipse(S(cx - 66, cy - 60, cx - 52, cy - 40), fill=TEAL)
    return _done(im, w, h)


def toolbox(w=760, h=600):
    """An open toolbox with tech tools: a tablet, a laptop, a camera and a pencil; a question mark over which tool fits."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(80, 320, 680, 560), radius=22 * SS, fill=RED)
    d.rectangle(S(80, 380, 680, 400), fill=(190, 66, 54))
    d.rounded_rectangle(S(300, 280, 460, 330), radius=14 * SS, outline=SOFT, width=12 * SS)
    # laptop
    d.rounded_rectangle(S(110, 170, 320, 310), radius=10 * SS, fill=DARK)
    d.rectangle(S(124, 182, 306, 298), fill=ACCENT)
    d.polygon(S(90, 310, 340, 310, 360, 340, 70, 340), fill=SOFT)
    # tablet
    d.rounded_rectangle(S(370, 130, 500, 330), radius=14 * SS, fill=DARK)
    d.rectangle(S(382, 146, 488, 312), fill=TEAL)
    # camera
    d.rounded_rectangle(S(520, 220, 670, 320), radius=14 * SS, fill=INK)
    d.ellipse(S(565, 240, 625, 300), fill=NAVY)
    d.ellipse(S(580, 255, 610, 285), fill=ACCENT)
    # pencil
    d.polygon(S(520, 170, 650, 60, 670, 82, 540, 192), fill=GOLD)
    d.polygon(S(520, 170, 540, 192, 505, 205), fill=PAPER)
    # question mark
    d.text(S(230, 20), '?', font=font('Black', 140 * SS), fill=WHITE)
    return _done(im, w, h)


def blocks_project(w=760, h=600):
    """Students' project: a bridge of building blocks with a pennant, a magnifier and sparks of creativity."""
    im, d = _canvas(w, h)
    cols = [ACCENT, GOLD, GREEN, RED, TEAL]
    for k in range(5):
        d.rounded_rectangle(S(60 + k * 30, 520 - k * 70, 230 + k * 30, 580 - k * 70), radius=8 * SS, fill=cols[k % 5])
    for k in range(5):
        d.rounded_rectangle(S(530 - k * 30, 520 - k * 70, 700 - k * 30, 580 - k * 70), radius=8 * SS, fill=cols[(k + 2) % 5])
    d.rounded_rectangle(S(170, 180, 590, 230), radius=10 * SS, fill=PAPER)
    d.line(S(380, 180, 380, 70), fill=WHITE, width=6 * SS)
    d.polygon(S(380, 70, 450, 92, 380, 114), fill=GOLD)
    for (x, y) in ((250, 110), (520, 120), (300, 300), (460, 320)):
        for a in range(0, 360, 45):
            r = math.radians(a)
            d.line(S(x + 10 * math.cos(r), y + 10 * math.sin(r), x + 28 * math.cos(r), y + 28 * math.sin(r)), fill=GOLD, width=5 * SS)
    d.ellipse(S(320, 380, 440, 500), outline=INK, width=14 * SS)
    d.line(S(425, 485, 480, 545), fill=INK, width=18 * SS)
    return _done(im, w, h)


def reader_writer(w=760, h=600):
    """An open book turning into a notebook with a pencil, and pages flying out to an audience (hearts)."""
    im, d = _canvas(w, h)
    d.polygon(S(60, 300, 330, 260, 330, 540, 60, 560), fill=PAPER)
    d.polygon(S(330, 260, 600, 300, 600, 560, 330, 540), fill=(236, 240, 248))
    for k in range(6):
        d.line(S(90, 330 + k * 34, 300, 300 + k * 34), fill=SOFT, width=6 * SS)
        d.line(S(360, 300 + k * 34, 570, 330 + k * 34), fill=ACCENT, width=6 * SS)
    d.polygon(S(470, 250, 690, 40, 720, 70, 500, 280), fill=GOLD)
    d.polygon(S(470, 250, 500, 280, 450, 295), fill=PAPER)
    for (x, y, s) in ((140, 120, 1.0), (260, 70, 0.8), (380, 130, 0.9)):
        d.rounded_rectangle(S(x, y, x + 90 * s, y + 110 * s), radius=6 * SS, fill=PAPER)
        hx, hy = x + 45 * s, y + 60 * s
        d.ellipse(S(hx - 22 * s, hy - 20 * s, hx, hy + 2 * s), fill=RED)
        d.ellipse(S(hx, hy - 20 * s, hx + 22 * s, hy + 2 * s), fill=RED)
        d.polygon(S(hx - 22 * s, hy - 6 * s, hx + 22 * s, hy - 6 * s, hx, hy + 22 * s), fill=RED)
    return _done(im, w, h)


def conversation_map(w=760, h=600):
    """Two chairs facing each other at a small table, a clipboard with a checklist, and a five-step path between them."""
    im, d = _canvas(w, h)
    # table
    d.ellipse(S(270, 380, 490, 440), fill=BROWN)
    d.rectangle(S(370, 410, 390, 560), fill=(120, 84, 54))
    # chairs
    for x, flip in ((100, 1), (560, -1)):
        d.rounded_rectangle(S(x, 400, x + 120, 450), radius=10 * SS, fill=SOFT)
        bx = x if flip == 1 else x + 90
        d.rounded_rectangle(S(bx, 260, bx + 30, 450), radius=10 * SS, fill=SOFT)
        d.rectangle(S(x + 10, 450, x + 24, 560), fill=SOFT)
        d.rectangle(S(x + 96, 450, x + 110, 560), fill=SOFT)
    # clipboard
    d.rounded_rectangle(S(300, 60, 460, 300), radius=12 * SS, fill=(170, 120, 70))
    d.rounded_rectangle(S(316, 90, 444, 286), radius=6 * SS, fill=PAPER)
    d.rounded_rectangle(S(350, 50, 410, 80), radius=8 * SS, fill=INK)
    for k in range(5):
        y = 112 + k * 34
        d.rectangle(S(330, y, 352, y + 22), outline=NAVY, width=4 * SS)
        if k < 3:
            d.line(S(333, y + 12, 340, y + 19, 352, y + 2), fill=GREEN, width=5 * SS)
        d.line(S(364, y + 11, 430, y + 11), fill=SOFT, width=6 * SS)
    # speech bubbles
    d.rounded_rectangle(S(60, 120, 250, 220), radius=40 * SS, fill=ACCENT)
    d.polygon(S(120, 215, 160, 215, 120, 260), fill=ACCENT)
    d.rounded_rectangle(S(510, 120, 700, 220), radius=40 * SS, fill=GOLD)
    d.polygon(S(640, 215, 600, 215, 640, 260), fill=GOLD)
    for k in range(3):
        d.ellipse(S(110 + k * 40, 160, 130 + k * 40, 180), fill=WHITE)
        d.ellipse(S(560 + k * 40, 160, 580 + k * 40, 180), fill=NAVY)
    return _done(im, w, h)


def reins(w=760, h=600):
    """A horse head with a loose rein (relaxed) - for the end slide of the horse story."""
    im, d = _canvas(w, h)
    HC = (232, 222, 206)
    d.polygon(S(330, 560, 300, 330, 360, 170, 450, 110, 520, 120, 640, 300, 650, 360, 600, 380, 520, 300, 470, 560), fill=HC)
    d.polygon(S(430, 120, 450, 40, 480, 115), fill=HC)
    d.polygon(S(360, 170, 300, 330, 290, 480, 250, 420, 270, 260), fill=(200, 190, 175))
    d.ellipse(S(500, 190, 530, 220), fill=NAVY)
    d.ellipse(S(610, 320, 630, 340), fill=(120, 100, 90))
    d.line(S(520, 130, 640, 320), fill=(150, 70, 50), width=10 * SS)
    d.line(S(470, 250, 620, 280), fill=(150, 70, 50), width=10 * SS)
    # loose rein: a gentle droop
    pts = [(600, 330), (520, 430), (420, 470), (320, 450), (220, 400), (150, 330)]
    for a, b in zip(pts, pts[1:]):
        d.line(S(*a, *b), fill=(150, 70, 50), width=9 * SS)
    d.ellipse(S(130, 310, 170, 350), fill=(236, 196, 160))
    return _done(im, w, h)


if __name__ == '__main__':
    import os
    os.makedirs('/tmp/claude-0/-home-claude/5a4d3fb8-9b0d-534f-9f1b-cb1df2e1df17/scratchpad/ic', exist_ok=True)
    fns = [clock_page, book_map, routes_to_you, toolbox, blocks_project, reader_writer, conversation_map, reins]
    sheet = Image.new('RGBA', (760 * 4, 600 * 2), NAVY + (255,))
    for i, f in enumerate(fns):
        sheet.alpha_composite(f(), ((i % 4) * 760, (i // 4) * 600))
    sheet.convert('RGB').resize((1520, 600)).save('/tmp/claude-0/-home-claude/5a4d3fb8-9b0d-534f-9f1b-cb1df2e1df17/scratchpad/ic/sheet.jpg')
    print('ok')
