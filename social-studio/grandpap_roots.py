# 2026-12-26 (Rob live): Grandpap's saying "you have to water from the roots, but the plant dies from the top down. Same goes for an organization."
# Replaces the Sun 2027-01-10 17:52 "human creativity" quote video (now a carousel IG/TT/FB, YouTube dropped) + Threads/Bluesky 18:30. Same uuids.
# Sensitivity: the "top down" part is framed as leaders looking at themselves first, never as blaming a boss or administrators.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD
from PIL import ImageDraw
import os, math
OUT = '/home/claude/social/out/2027-01-04'
os.makedirs(OUT, exist_ok=True)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
SOIL, SOIL2, GREEN, BROWN = (120, 84, 54), (98, 68, 44), (86, 170, 110), (176, 140, 80)


def roots_plant(w=760, h=600):
    """A plant above the soil line with roots spreading below; a watering can pouring at the base; the top leaves browning."""
    im, d = _canvas(w, h)
    d.rectangle(S(0, 330, w, h), fill=SOIL)
    d.rectangle(S(0, 330, w, 350), fill=SOIL2)
    cx = 330
    # roots
    for ang, ln in ((-60, 150), (-30, 200), (0, 230), (30, 190), (60, 140), (-80, 100), (80, 110)):
        a = math.radians(90 + ang)
        x2, y2 = cx + ln * math.cos(a), 345 + ln * math.sin(a)
        d.line(S(cx, 345, x2, y2), fill=(230, 210, 170), width=7 * SS)
        d.line(S((cx + x2) / 2, (345 + y2) / 2, (cx + x2) / 2 + 30 * math.cos(a + 0.7), (345 + y2) / 2 + 30 * math.sin(a + 0.7)), fill=(230, 210, 170), width=4 * SS)
    # stem
    d.line(S(cx, 345, cx, 60), fill=GREEN, width=14 * SS)
    # leaves: green low, browning at the top
    leaves = [(250, (86, 170, 110)), (200, (86, 170, 110)), (150, (120, 170, 90)), (100, BROWN), (60, (160, 110, 60))]
    for i, (y, col) in enumerate(leaves):
        side = -1 if i % 2 == 0 else 1
        x0 = cx + side * 10
        d.ellipse(S(min(x0, x0 + side * 120), y - 26, max(x0, x0 + side * 120), y + 26), fill=col)
    # watering can at the base
    d.rounded_rectangle(S(520, 200, 650, 300), radius=16 * SS, fill=ACCENT)
    d.polygon(S(520, 230, 430, 290, 440, 305, 525, 260), fill=ACCENT)
    d.arc(S(560, 160, 640, 240), 180, 360, fill=ACCENT, width=12 * SS)
    for k in range(5):
        d.line(S(430 - k * 12, 300 + k * 6, 400 - k * 14, 330 + k * 4), fill=(140, 200, 255), width=5 * SS)
    return _done(im, w, h)


art = roots_plant()
carousel(f'{OUT}/sun-roots', ('Lessons from Grandpap’s garden', 'My grandpap used to remind me of this. It works for schools, too.',
                              (660, 521), (210, 170), 78), [
    ('Grandpap’s rule', 'You have to water from the roots.', 'That’s where a plant gets what it needs.'),
    ('And', 'But the plant dies from the top down.', ''),
    ('Same goes for a school', 'The roots are your people.', 'Teachers, staff, kids. That’s where the water has to go.'),
    ('And from the top down', 'Leaders, that’s us.', 'If something’s wilting, look at the top first.'),
    ('So', 'Water the roots. Watch the top.', 'Same goes for an organization.'),
], ('Water from the roots.',
    'I share lessons like these in my keynotes and school workshops.',
    'Speaking: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
