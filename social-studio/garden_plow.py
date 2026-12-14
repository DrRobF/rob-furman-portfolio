# Extra 2026-12-14: "From My Dad's Garden" #1, the plow line (Rob's own words, told live 2026-12-14). Replaces Thu 12-31 quote card.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD
from PIL import ImageDraw
import os
OUT = '/home/claude/social/out/2026-12-28'
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
SOIL, SOIL2, GREEN = (120, 84, 54), (150, 108, 70), (86, 170, 110)

def plow_rows(w=760, h=600):
    """Garden rows running to the horizon, one straight row leading to a flag at the far end; a hoe in front."""
    im, d = _canvas(w, h)
    hx, hy = 380, 150
    d.polygon(S(0, h, w, h, w, hy, 0, hy), fill=(70, 110, 70))
    for k in range(-4, 5):
        x0 = 380 + k * 170
        d.polygon(S(x0 - 55, h, x0 + 55, h, hx + k * 14 + 4, hy, hx + k * 14 - 4, hy), fill=SOIL if k % 2 else SOIL2)
        for t in (0.25, 0.45, 0.65, 0.85):
            px = hx + k * 14 + (x0 - hx - k * 14) * t
            py = hy + (h - hy) * t
            r = 8 + 22 * t
            if k % 2 == 0:
                d.ellipse(S(px - r, py - r * 1.6, px + r, py), fill=GREEN)
    # flag at end of center row
    d.line(S(hx, hy, hx, hy - 110), fill=WHITE, width=6 * SS)
    d.polygon(S(hx, hy - 110, hx + 70, hy - 88, hx, hy - 66), fill=GOLD)
    # sun
    d.ellipse(S(600, 20, 700, 120), fill=(242, 184, 75))
    # hoe
    d.line(S(620, 590, 470, 300), fill=(170, 120, 70), width=12 * SS)
    d.polygon(S(455, 300, 505, 280, 500, 320, 450, 330), fill=SOFT)
    return _done(im, w, h)

art = plow_rows()
carousel(f'{OUT}/thu-plow', ('From my dad’s garden', 'My dad’s rule for plowing a straight row. Every farmer knows it.',
                             (640, 505), (220, 170), 76), [
    ('Watch your feet', 'Look down at your feet while you plow…', '…and your line will be everywhere.'),
    ('Look out', 'Look out at the end of the row you’re making.', 'That’s how you stay straight.'),
    ('The lesson', 'Look out at your goal. Not at the immediate moment.', ''),
    ('In school, too', 'The rough day in front of you is the ground at your feet.', 'Your goal is the end of the row.'),
    ('My dad', 'He had a saying for everything. He even wrote a book of them.', 'More from my dad’s garden every week.'),
], ('Every farmer knows that.',
    'I share lessons like these in my keynotes and school workshops.',
    'Speaking: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
