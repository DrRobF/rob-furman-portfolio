# Extra 2026-12-14: Rob's Berlin concert story (told live). Replaces Thu 12-24 10:00 quote card. CTA Write, Record, Release (music post rule).
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED, note
from brand import NAVY, WHITE, ACCENT, GOLD, font
from PIL import ImageDraw
OUT = '/home/claude/social/out/2026-12-21'
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
BRICK, LIT = (150, 110, 90), (255, 214, 120)

def windows_listening(w=760, h=600):
    im, d = _canvas(w, h)
    d.ellipse(S(40, 30, 130, 120), fill=(240, 236, 210))  # moon
    d.rectangle(S(300, 60, 740, 600), fill=BRICK)
    for r in range(4):
        for c in range(3):
            x, y = 330 + c * 135, 90 + r * 125
            d.rectangle(S(x, y, x + 100, y + 90), fill=LIT if (r + c) % 2 == 0 or r < 2 else (90, 70, 60))
            if (r + c) % 2 == 0 or r < 2:
                d.ellipse(S(x + 35, y + 25, x + 65, y + 55), fill=INK)
                d.pieslice(S(x + 22, y + 52, x + 78, y + 108), 180, 360, fill=INK)
            d.rectangle(S(x - 6, y + 88, x + 106, y + 98), fill=SOFT)
    # bandstand + notes floating up
    d.rectangle(S(20, 520, 280, 560), fill=SOFT)
    for x in (50, 110, 170, 230):
        d.ellipse(S(x, 470, x + 34, 504), fill=GOLD)
        d.rectangle(S(x + 4, 500, x + 30, 522), fill=GOLD)
    note(d, 120, 380, 22, GOLD); note(d, 200, 300, 22, WHITE); note(d, 260, 220, 20, GOLD)
    return _done(im, w, h)

def long_carousel(prefix, cover, slides, end, art, end_art_xy, end_art_size=(400, 316)):
    total = len(slides) + 2
    art_cover(f'{prefix}-1.jpg', cover[0], cover[1], art.resize(cover[2]), cover[3], total=total, size=cover[4])
    for i, (k, t, b) in enumerate(slides, start=2):
        art_slide(f'{prefix}-{i}.jpg', i, total, k, t, b, art)
    end_slide(f'{prefix}-{total}.jpg', total, total, *end)
    add_art(f'{prefix}-{total}.jpg', art.resize(end_art_size), end_art_xy)

art = windows_listening()
long_carousel(f'{OUT}/thu-berlin', ('Before I was a principal, I was a band director', 'Not long after the Berlin Wall came down, my band played a concert in a Berlin square.',
                               (640, 505), (220, 170), 72), [
    ('The invitation', 'Their community outreach group asked us to play in their square.', ''),
    ('The timing', 'They set the time on purpose.',
     'They wanted people to come out, or stay out, past their old curfew hour. Our show split the difference.'),
    ('The curfew hour', 'When that old curfew hour hit, the older members of the crowd just vanished.', ''),
    ('The windows', 'Then we saw them sitting in their windows. Still listening.', 'They had left the square. Not the music.'),
    ('The tension', 'A few of the younger crowd stayed. But you could feel the tension.',
     'They just were not used to being out past that hour.'),
    ('The ride home', 'It was a great lesson for our students.', 'We talked about that night on the way home.'),
], ('Join band!',
    'I still teach music. My songwriting course for middle schoolers, Write, Record, Release, is linked in my bio.',
    'Write, Record, Release: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
