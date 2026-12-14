# Extra 2026-12-14: Grandpap's "pull the weeds" lesson (told live). Replaces Thu 12-17 17:52 quote card. Framed as negativity, not people (Rob asked for a sensitivity check). CTA speaking.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD, font
from PIL import ImageDraw
import math
OUT = '/home/claude/social/out/2026-12-14'
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
SOIL, LEAF, WEED, SKIN = (120, 84, 54), (86, 170, 110), (120, 130, 60), (232, 190, 160)

def weeds(w=760, h=600):
    im, d = _canvas(w, h)
    d.rectangle(S(0, 360, w, h), fill=SOIL)
    for x in (90, 230, 600, 700):  # healthy plants
        d.line(S(x, 360, x, 250), fill=LEAF, width=8 * SS)
        for k, (dx, dy) in enumerate(((-40, 300), (40, 280), (-30, 250))):
            d.ellipse(S(x + dx - 26, dy - 14, x + dx + 26, dy + 14), fill=LEAF)
        d.ellipse(S(x - 16, 228, x + 16, 260), fill=RED)
    # weed being pulled, with long spreading roots
    wx = 420
    for k in range(-3, 4):
        d.line(S(wx, 330, wx + k * 70, 560 - abs(k) * 20), fill=(200, 180, 120), width=5 * SS, joint='curve')
    d.line(S(wx, 330, wx, 200), fill=WEED, width=10 * SS)
    for k in range(6):
        a = math.radians(-160 + k * 28)
        d.polygon(S(wx, 250 - k * 8, wx + 90 * math.cos(a), 250 - k * 8 + 50 * math.sin(a), wx + 20 * math.cos(a), 270 - k * 8), fill=WEED)
    # hand pulling
    d.rounded_rectangle(S(390, 120, 470, 200), radius=26 * SS, fill=SKIN)
    d.rectangle(S(405, 40, 455, 125), fill=ACCENT)
    for k in range(3):
        d.arc(S(380 - k * 14, 90 - k * 12, 480 + k * 14, 140 + k * 12), 200, 250, fill=GOLD, width=5 * SS)
    return _done(im, w, h)

def long_carousel(prefix, cover, slides, end, art, end_art_xy, end_art_size=(400, 316)):
    total = len(slides) + 2
    art_cover(f'{prefix}-1.jpg', cover[0], cover[1], art.resize(cover[2]), cover[3], total=total, size=cover[4])
    for i, (k, t, b) in enumerate(slides, start=2):
        art_slide(f'{prefix}-{i}.jpg', i, total, k, t, b, art)
    end_slide(f'{prefix}-{total}.jpg', total, total, *end)
    add_art(f'{prefix}-{total}.jpg', art.resize(end_art_size), end_art_xy)

art = weeds()
long_carousel(f'{OUT}/thu-weeds', ('Lessons from Grandpap’s garden', 'My grandpap taught my dad, and then me, to pull the weeds. Here’s why.',
                              (640, 505), (220, 170), 76), [
    ('Not just ugly', 'Weeds aren’t just ugly.', 'Let them get out of hand, and they will absolutely kill an entire garden.'),
    ('Don’t be fooled', 'Some weeds are actually pretty. Some even smell good.', 'They still choke out the garden.'),
    ('Under the ground', 'They ruin the soil and pull the nutrients away from the good plants.', 'Then the good plants starve.'),
    ('In a school', 'A school works the same way.', 'One weed of negativity can choke out a whole staff.'),
    ('The nutrients', 'It can suck the important nutrients right out of a school.', ''),
    ('The rule', 'Always do what’s best for kids.', 'Sometimes that means you have to pull the weeds.'),
], ('Tend the garden.',
    'I share lessons like these in my keynotes and school workshops.',
    'Speaking: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
