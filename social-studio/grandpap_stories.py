# Extra 2026-12-14: Grandpap's garden stories told live by Rob (strawberry stand; the pig and the data). Replace Sun 12-27 and Sun 1-3 quote videos.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD, font
from PIL import ImageDraw
import math
OUT = '/home/claude/social/out/2026-12-28'
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
BERRY, LEAF, WOOD, WICK = (220, 50, 60), (86, 170, 110), (160, 112, 68), (205, 160, 95)

def berry(d, x, y, r):
    d.polygon(S(x - r, y - r * 0.4, x + r, y - r * 0.4, x, y + r * 1.2), fill=BERRY)
    d.ellipse(S(x - r, y - r, x + r, y + r * 0.3), fill=BERRY)
    d.polygon(S(x - r * 0.6, y - r * 0.9, x, y - r * 0.5, x + r * 0.6, y - r * 0.9, x, y - r * 1.4), fill=LEAF)
    for (a, b) in ((-0.4, -0.2), (0.3, -0.1), (0, 0.4), (-0.2, 0.2), (0.4, 0.3)):
        d.ellipse(S(x + a * r - 2, y + b * r - 2, x + a * r + 2, y + b * r + 2), fill=GOLD)

def basket(d, x, y, w, berries=4, r=24):
    d.polygon(S(x, y, x + w, y, x + w - 18, y + 90, x + 18, y + 90), fill=WICK)
    for k in range(3):
        d.line(S(x + 8, y + 25 + k * 25, x + w - 8, y + 25 + k * 25), fill=WOOD, width=4 * SS)
    for i in range(berries):
        berry(d, x + 30 + i * (w - 60) / max(1, berries - 1), y - 8 - (i % 2) * 14, r)

def strawberry_stand(w=760, h=600):
    im, d = _canvas(w, h)
    d.rectangle(S(40, 330, 560, 360), fill=WOOD)
    d.rectangle(S(70, 360, 90, 560), fill=WOOD); d.rectangle(S(510, 360, 530, 560), fill=WOOD)
    basket(d, 90, 240, 180); basket(d, 320, 240, 180)
    basket(d, 220, 450, 170, 4, 26)  # the best basket under the table
    # sign
    d.rectangle(S(600, 200, 615, 560), fill=WOOD)
    d.rounded_rectangle(S(560, 120, 740, 230), radius=10 * SS, fill=WHITE)
    berry(d, 600, 175, 26)
    d.text(S(635, 150), '$', font=font('Black', 54 * SS), fill=NAVY)
    # extra berries dropping onto a basket
    for (x, y) in ((400, 120), (450, 160), (360, 170)):
        berry(d, x, y, 22)
    return _done(im, w, h)

def pig_data(w=760, h=600):
    im, d = _canvas(w, h)
    P = (240, 170, 180); P2 = (225, 140, 155)
    # clipboard with chart
    d.rounded_rectangle(S(470, 60, 730, 400), radius=16 * SS, fill=WOOD)
    d.rounded_rectangle(S(490, 100, 710, 385), radius=8 * SS, fill=WHITE)
    d.rounded_rectangle(S(560, 45, 640, 90), radius=10 * SS, fill=SOFT)
    for k, hh in enumerate((60, 110, 90, 150, 190)):
        d.rectangle(S(510 + k * 38, 360 - hh, 540 + k * 38, 360), fill=ACCENT)
    d.line(S(510, 280, 560, 230, 600, 250, 650, 180, 700, 140), fill=RED, width=6 * SS)
    # skinny-ish pig looking at empty bowl
    d.ellipse(S(60, 300, 360, 470), fill=P)
    d.ellipse(S(300, 290, 440, 410), fill=P)
    d.ellipse(S(395, 335, 455, 385), fill=P2)
    d.ellipse(S(410, 350, 420, 362), fill=INK); d.ellipse(S(430, 350, 440, 362), fill=INK)
    d.ellipse(S(345, 320, 360, 335), fill=INK)
    d.polygon(S(320, 300, 345, 245, 365, 300), fill=P2)
    for x in (100, 160, 260, 320):
        d.rectangle(S(x, 450, x + 28, 520), fill=P2)
    d.arc(S(30, 330, 80, 380), 90, 330, fill=P2, width=8 * SS)
    # empty bowl
    d.chord(S(380, 470, 560, 560), 0, 180, fill=SOFT)
    d.text(S(430, 470), '?', font=font('Black', 60 * SS), fill=GOLD)
    return _done(im, w, h)

sb = strawberry_stand()
carousel(f'{OUT}/sun-strawberries', ('Lessons from Grandpap’s garden', 'My grandpap let me sell strawberries by the side of the road. He had one rule.',
                                     (640, 505), (220, 170), 74), [
    ('The stand', 'A table at the side of the road, right by Grandpap’s garden.', 'Baskets of strawberries for sale.'),
    ('Under the table', 'Keep a basket of the very best ones under the table.', 'The best-looking, juiciest, most red strawberries.'),
    ('Every sale', 'When I sold a basket, I brought up the best basket…', '…and added a few more of the best to the top of theirs.'),
    ('The lesson', 'Always give them a little more than they expected.', ''),
    ('In school, too', 'A lesson. A parent phone call. A note home.', 'Add a few of the best strawberries to the top.'),
], ('A little more than they expected.',
    'I share lessons like these in my keynotes and school workshops.',
    'Speaking: link in bio'), sb, (W - 480, 900), (400, 316))

pg = pig_data()
carousel(f'{OUT}/sun-pig', ('Lessons from Grandpap’s farm', 'My dad got crushed at the county fair. My grandpap knew exactly why.',
                            (640, 505), (220, 170), 74), [
    ('The pig', 'My dad used to show his pigs at the county fair.', 'One year, he got all into the data.'),
    ('The data', 'Numbers. Charts. All sorts of data on that pig.', ''),
    ('The fair', 'He got crushed. I mean smoked.', 'All that great data on that pig, and he still lost.'),
    ('Grandpap', '“You were so worried about keeping all this data, you forgot to feed the pig.”', ''),
    ('For teachers', 'Don’t get so caught up in the data that you forget to teach the kids.', ''),
], ('Feed the pig.',
    'I share lessons like these in my keynotes and school workshops.',
    'Speaking: link in bio'), pg, (W - 480, 900), (400, 316))
print('ok')
