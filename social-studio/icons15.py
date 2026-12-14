"""Week of 2026-12-28 illustrations (same flat style as icons.py / icons14.py)."""
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import font, NAVY, WHITE, ACCENT, GOLD, MUTED
from PIL import Image, ImageDraw
import math

PAPER = (255, 253, 247)
GREEN = (86, 170, 110)
DARK = (34, 52, 88)
TEAL = (70, 170, 190)


def second_thought_email(w=760, h=600):
    """An envelope with a letter sliding out showing a crossed-out line and a new line, plus a thought bubble."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(120, 90, 560, 400), radius=14 * SS, fill=PAPER)
    d.line(S(160, 150, 480, 150), fill=SOFT, width=10 * SS)
    d.line(S(160, 200, 440, 200), fill=SOFT, width=10 * SS)
    d.line(S(150, 200, 450, 200), fill=RED, width=6 * SS)
    d.line(S(160, 250, 500, 250), fill=GREEN, width=10 * SS)
    d.line(S(160, 295, 420, 295), fill=GREEN, width=10 * SS)
    # envelope front
    d.rectangle(S(80, 300, 600, 560), fill=ACCENT)
    d.polygon(S(80, 300, 340, 450, 600, 300, 600, 560, 80, 560), fill=(90, 140, 235))
    d.line(S(80, 560, 300, 420), fill=(70, 120, 215), width=6 * SS)
    d.line(S(600, 560, 380, 420), fill=(70, 120, 215), width=6 * SS)
    # thought bubble
    for (x, y, r) in ((610, 260, 18), (645, 205, 28)):
        d.ellipse(S(x - r, y - r, x + r, y + r), fill=GOLD)
    d.ellipse(S(560, 40, 750, 170), fill=GOLD)
    d.text(S(632, 62), '?!', font=font('Black', 70 * SS), fill=NAVY)
    return _done(im, w, h)


def deal_breaker(w=760, h=600):
    """A worn stoplight and a stack of identical cards with a red X, next to a glowing original star card."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(40, 60, 190, 470), radius=30 * SS, fill=INK)
    for k, c in enumerate((RED, GOLD, GREEN)):
        y = 90 + k * 125
        d.ellipse(S(65, y, 165, y + 100), fill=tuple(int(v * 0.55) for v in c))
    d.rectangle(S(100, 470, 130, 580), fill=INK)
    # stack of identical cards
    for k in range(4):
        x, y = 240 + k * 14, 140 + k * 14
        d.rounded_rectangle(S(x, y, x + 220, y + 290), radius=14 * SS, fill=SOFT if k < 3 else PAPER, outline=INK, width=3 * SS)
    for k in range(4):
        d.line(S(300, 220 + k * 45, 470, 220 + k * 45), fill=SOFT, width=10 * SS)
    d.line(S(250, 170, 520, 470), fill=RED, width=22 * SS)
    d.line(S(520, 170, 250, 470), fill=RED, width=22 * SS)
    # original star card
    d.rounded_rectangle(S(560, 210, 740, 450), radius=16 * SS, fill=GOLD)
    cx, cy = 650, 330
    pts = [(cx + (70 if k % 2 == 0 else 30) * math.cos(math.radians(-90 + k * 36)),
            cy + (70 if k % 2 == 0 else 30) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
    d.polygon(S(*[v for p in pts for v in p]), fill=WHITE)
    return _done(im, w, h)


def scale_consequence(w=760, h=600):
    """A balance scale: a growing sprout on one pan outweighs a padlock on the other."""
    im, d = _canvas(w, h)
    d.polygon(S(330, 560, 430, 560, 395, 130, 365, 130), fill=INK)
    d.rounded_rectangle(S(260, 545, 500, 580), radius=10 * SS, fill=INK)
    d.line(S(90, 210, 670, 130), fill=GOLD, width=14 * SS)
    d.ellipse(S(360, 145, 400, 185), fill=GOLD)
    # left pan (lower): sprout
    d.line(S(110, 210, 70, 380), fill=SOFT, width=4 * SS)
    d.line(S(110, 210, 150, 380), fill=SOFT, width=4 * SS)
    d.chord(S(40, 330, 180, 420), 0, 180, fill=SOFT)
    d.rectangle(S(85, 300, 135, 360), fill=(150, 104, 60))
    d.line(S(110, 300, 110, 230), fill=GREEN, width=8 * SS)
    d.ellipse(S(70, 225, 112, 260), fill=GREEN)
    d.ellipse(S(108, 205, 155, 245), fill=GREEN)
    # right pan (higher): padlock
    d.line(S(650, 130, 610, 300), fill=SOFT, width=4 * SS)
    d.line(S(650, 130, 690, 300), fill=SOFT, width=4 * SS)
    d.chord(S(580, 250, 720, 340), 0, 180, fill=SOFT)
    d.arc(S(620, 170, 680, 250), 180, 360, fill=MUTED, width=12 * SS)
    d.rounded_rectangle(S(608, 205, 692, 290), radius=10 * SS, fill=MUTED)
    d.ellipse(S(641, 232, 659, 250), fill=INK)
    return _done(im, w, h)


def ai_debate(w=760, h=600):
    """A student speech bubble and a robot speech bubble facing off, the student's bubble bigger, with a pencil."""
    im, d = _canvas(w, h)
    # robot
    d.rounded_rectangle(S(500, 300, 680, 470), radius=26 * SS, fill=SOFT)
    d.rectangle(S(585, 260, 595, 300), fill=SOFT)
    d.ellipse(S(575, 240, 605, 270), fill=GOLD)
    d.ellipse(S(535, 350, 575, 390), fill=NAVY)
    d.ellipse(S(605, 350, 645, 390), fill=NAVY)
    d.rounded_rectangle(S(555, 420, 625, 438), radius=8 * SS, fill=NAVY)
    d.rounded_rectangle(S(480, 80, 720, 200), radius=26 * SS, fill=SOFT)
    d.polygon(S(560, 195, 600, 195, 590, 240), fill=SOFT)
    d.text(S(525, 100), '?', font=font('Black', 80 * SS), fill=NAVY)
    d.text(S(590, 100), '?', font=font('Black', 80 * SS), fill=NAVY)
    # student bubble
    d.rounded_rectangle(S(30, 60, 440, 320), radius=40 * SS, fill=WHITE)
    d.polygon(S(120, 310, 100, 400, 200, 315), fill=WHITE)
    for k, ww in enumerate((330, 290, 320, 220)):
        d.rounded_rectangle(S(75, 105 + k * 48, 75 + ww, 127 + k * 48), radius=11 * SS, fill=ACCENT if k == 0 else (200, 210, 230))
    # pencil
    d.polygon(S(60, 520, 330, 430, 350, 470, 80, 560), fill=GOLD)
    d.polygon(S(330, 430, 400, 425, 350, 470), fill=(240, 210, 170))
    d.polygon(S(60, 520, 80, 560, 40, 560), fill=PINK if False else RED)
    return _done(im, w, h)


def knowledge_vs_money(w=760, h=600):
    """A big glowing lightbulb on a balance outweighing a small stack of coins."""
    im, d = _canvas(w, h)
    cx, cy = 230, 250
    for r, a in ((190, 35), (150, 60)):
        d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=(242, 184, 75, a))
    d.ellipse(S(cx - 120, cy - 130, cx + 120, cy + 110), fill=GOLD)
    d.rounded_rectangle(S(cx - 55, cy + 100, cx + 55, cy + 190), radius=12 * SS, fill=SOFT)
    for k in range(3):
        d.line(S(cx - 55, cy + 125 + k * 22, cx + 55, cy + 125 + k * 22), fill=MUTED, width=5 * SS)
    d.line(S(cx - 40, cy - 20, cx, cy + 40, cx + 40, cy - 20), fill=WHITE, width=8 * SS, joint='curve')
    # coins
    for k in range(4):
        y = 520 - k * 34
        d.ellipse(S(500, y, 680, y + 50), fill=(200, 160, 60), outline=(150, 115, 40), width=4 * SS)
    d.text(S(560, 365), '$', font=font('Black', 70 * SS), fill=(150, 115, 40))
    return _done(im, w, h)


def reading_year(w=760, h=600):
    """An open book with a calendar page reading 2027 and a checkmark streak."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(420, 40, 720, 330), radius=18 * SS, fill=PAPER)
    d.rounded_rectangle(S(420, 40, 720, 120), radius=18 * SS, fill=RED)
    d.rectangle(S(420, 100, 720, 120), fill=RED)
    d.text(S(490, 48), '2027', font=font('Black', 62 * SS), fill=WHITE)
    for r in range(3):
        for c in range(5):
            x, y = 445 + c * 54, 140 + r * 60
            d.rounded_rectangle(S(x, y, x + 44, y + 48), radius=8 * SS, fill=SOFT if (r * 5 + c) > 8 else GREEN)
            if (r * 5 + c) <= 8:
                d.line(S(x + 10, y + 26, x + 20, y + 36, x + 36, y + 14), fill=WHITE, width=5 * SS, joint='curve')
    # book
    d.polygon(S(40, 380, 330, 340, 340, 580, 50, 590), fill=WHITE)
    d.polygon(S(640, 380, 350, 340, 340, 580, 630, 590), fill=WHITE)
    d.line(S(340, 340, 340, 580), fill=ACCENT, width=8 * SS)
    for k in range(5):
        y = 395 + k * 36
        d.line(S(80, y + 4, 300, y - 26), fill=SOFT, width=7 * SS)
        d.line(S(380, y - 26, 600, y + 4), fill=SOFT, width=7 * SS)
    return _done(im, w, h)


def shared_lead(w=760, h=600):
    """Five people in a ring, connected, with a gold star passing between them: everyone leads at some point."""
    im, d = _canvas(w, h)
    cx, cy, R = 380, 310, 210
    pts = [(cx + R * math.cos(math.radians(-90 + k * 72)), cy + R * math.sin(math.radians(-90 + k * 72))) for k in range(5)]
    for i in range(5):
        a, b = pts[i], pts[(i + 1) % 5]
        d.line(S(a[0], a[1], b[0], b[1]), fill=SOFT, width=8 * SS)
    cols = [ACCENT, GREEN, TEAL, (150, 110, 220), RED]
    for (x, y), c in zip(pts, cols):
        d.ellipse(S(x - 34, y - 70, x + 34, y - 2), fill=c)
        d.pieslice(S(x - 60, y - 10, x + 60, y + 110), 180, 360, fill=c)
    # star over the first person
    x, y = pts[1]
    sx, sy = x + 10, y - 120
    st = [(sx + (46 if k % 2 == 0 else 20) * math.cos(math.radians(-90 + k * 36)),
           sy + (46 if k % 2 == 0 else 20) * math.sin(math.radians(-90 + k * 36))) for k in range(10)]
    d.polygon(S(*[v for p in st for v in p]), fill=GOLD)
    d.arc(S(cx - 120, cy - 120, cx + 120, cy + 120), -60, 200, fill=GOLD, width=8 * SS)
    return _done(im, w, h)


if __name__ == '__main__':
    fs = [second_thought_email(), deal_breaker(), scale_consequence(), ai_debate(), knowledge_vs_money(), reading_year(), shared_lead()]
    from brand import gradient_bg
    sheet = gradient_bg(760 * 4, 600 * 2).convert('RGBA')
    for i, f in enumerate(fs):
        sheet.alpha_composite(f.convert('RGBA'), ((i % 4) * 760, (i // 4) * 600))
    sheet.convert('RGB').resize((1520, 600)).save('/tmp/claude-0/-home-claude/a80daa95-97fe-5e31-bd02-02bd66fad2a3/scratchpad/icons15.jpg')
