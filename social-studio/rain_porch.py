# Extra 2026-12-14: Rob's dad's rainy-day porch story (told live). Replaces Sun 12-20 17:52 quote video. CTA speaking.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD, font
from PIL import ImageDraw
OUT = '/home/claude/social/out/2026-12-14'
os.makedirs(OUT, exist_ok=True)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
WOOD, TIN, SKIN = (160, 112, 68), (170, 180, 195), (232, 190, 160)

def porch(w=760, h=600):
    im, d = _canvas(w, h)
    for k in range(40):  # rain
        x = 20 + (k * 53) % 740; y = 10 + (k * 97) % 180
        d.line(S(x, y, x - 10, y + 34), fill=(140, 170, 220), width=4 * SS)
    d.polygon(S(20, 200, 740, 200, 700, 150, 60, 150), fill=TIN)  # tin roof
    for x in range(80, 700, 40):
        d.line(S(x, 152, x - 6, 198), fill=(140, 150, 165), width=3 * SS)
    d.rectangle(S(60, 200, 76, 560), fill=WOOD); d.rectangle(S(684, 200, 700, 560), fill=WOOD)
    d.rectangle(S(40, 555, 720, 580), fill=WOOD)
    # swing with mom and boy
    d.line(S(170, 200, 170, 400), fill=SOFT, width=4 * SS); d.line(S(400, 200, 400, 400), fill=SOFT, width=4 * SS)
    d.rounded_rectangle(S(150, 395, 420, 420), radius=8 * SS, fill=WOOD)
    d.ellipse(S(195, 280, 245, 330), fill=SKIN); d.rounded_rectangle(S(185, 328, 255, 398), radius=16 * SS, fill=(236, 120, 140))
    d.ellipse(S(285, 300, 325, 340), fill=SKIN); d.rounded_rectangle(S(278, 338, 332, 398), radius=14 * SS, fill=ACCENT)
    d.line(S(250, 350, 285, 362), fill=SKIN, width=8 * SS)  # mom's hand on his back
    # grandpap in a chair reading
    d.rounded_rectangle(S(500, 400, 640, 430), radius=8 * SS, fill=WOOD)
    d.rectangle(S(510, 430, 524, 555), fill=WOOD); d.rectangle(S(616, 430, 630, 555), fill=WOOD)
    d.rectangle(S(610, 300, 630, 430), fill=WOOD)
    d.ellipse(S(535, 270, 590, 325), fill=SKIN); d.rounded_rectangle(S(525, 322, 600, 402), radius=16 * SS, fill=(86, 140, 100))
    d.polygon(S(520, 350, 565, 340, 565, 380, 520, 390), fill=WHITE); d.polygon(S(610, 350, 565, 340, 565, 380, 610, 390), fill=WHITE)
    return _done(im, w, h)

art = porch()
carousel(f'{OUT}/sun-rain', ('Lessons from Grandpap’s farm', 'My dad grew up a farmer’s boy. Rainy days were glorious.',
                             (640, 505), (220, 170), 80), [
    ('The chores', 'Chores before school. More chores after. Weekends? Chores.', 'You get the idea.'),
    ('But when it rained', 'He’d sit out on the tin-roof porch, on the swing with his mom.', 'She’d gently rub his back.'),
    ('Grandpap', 'My grandpap would sit out there too, with his pipe and a book.', ''),
    ('The pause', 'The rain paused the chores, even if just for a bit.', ''),
    ('My favorite quote', 'Instead of waiting for the storm to pass, learn to dance in the rain.', ''),
], ('Farm families make the most of a good storm. Family time.',
    'I share lessons like these in my keynotes and school workshops.',
    'Speaking: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
