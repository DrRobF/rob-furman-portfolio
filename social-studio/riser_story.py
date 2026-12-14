# Extra 2026-12-14: Rob's holiday-concert riser story (told live). Fri 2027-01-08 17:52 "Music teachers: what would you do?". CTA Write, Record, Release.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD, font
from PIL import ImageDraw
import math
OUT = '/home/claude/social/out/2027-01-04'
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))

def risers(w=760, h=600):
    im, d = _canvas(w, h)
    cols = [ACCENT, (150, 110, 220), (86, 170, 110), RED]
    for r in range(3):
        y = 470 - r * 110
        x0, x1 = 60 + r * 40, 700 - r * 40
        d.rectangle(S(x0, y, x1, y + 30), fill=SOFT)
        n = 6 - r
        for i in range(n):
            x = x0 + 40 + i * (x1 - x0 - 80) / (n - 1)
            c = cols[(i + r) % 4]
            if r == 2 and i == n - 1:  # the swaying singer on the top riser
                cx, cy = x + 30, y - 40
                d.ellipse(S(cx - 22, cy - 72, cx + 22, cy - 28), fill=(190, 190, 190))
                d.polygon(S(cx - 30, cy - 20, cx + 20, cy - 34, cx + 40, cy + 30, cx - 12, cy + 40), fill=c)
                for k in range(3):
                    d.arc(S(cx - 60 - k * 14, cy - 100 - k * 10, cx + 60 + k * 14, cy - 10 + k * 10), 200, 260, fill=GOLD, width=5 * SS)
                continue
            d.ellipse(S(x - 20, y - 105, x + 20, y - 65), fill=(232, 190, 160))
            d.rounded_rectangle(S(x - 26, y - 62, x + 26, y), radius=14 * SS, fill=c)
    # conductor's baton bottom-left
    d.line(S(20, 590, 140, 520), fill=WHITE, width=6 * SS)
    d.ellipse(S(10, 575, 40, 600), fill=GOLD)
    return _done(im, w, h)

def long_carousel(prefix, cover, slides, end, art, end_art_xy, end_art_size=(400, 316)):
    total = len(slides) + 2
    art_cover(f'{prefix}-1.jpg', cover[0], cover[1], art.resize(cover[2]), cover[3], total=total, size=cover[4])
    for i, (k, t, b) in enumerate(slides, start=2):
        art_slide(f'{prefix}-{i}.jpg', i, total, k, t, b, art)
    end_slide(f'{prefix}-{total}.jpg', total, total, *end)
    add_art(f'{prefix}-{total}.jpg', art.resize(end_art_size), end_art_xy)

art = risers()
long_carousel(f'{OUT}/fri-risers', ('Music teachers: what would you do?', 'The holiday concert moment every music director dreads.',
                                    (660, 521), (210, 180), 80), [
    ('The show', 'Narrators. Dancers. The full choir on stage. The works.',
     'An hour plus into it, I’m conducting our big choir and band finale.'),
    ('Then I see it', 'The boy on the top riser starts to sway. Then spin.', 'He turns gray.'),
    ('He falls', 'Right off the risers.', ''),
    ('Your call', 'Do you stop the song?', 'Or finish it and hope for the best? (Not a great option.)'),
    ('He was fine', 'A little embarrassed. A few little bumps. But okay.', 'Because the plan was already in place.'),
    ('The plan', 'Two adults backstage watching the back risers. The school nurse or an approved nurse parent backstage.',
     'It happened too fast for them to catch him. But help was already there.'),
], ('Pre-plan for it. Chances are it will happen to you.',
    'My mentors told me many times to be prepared for these moments. I still teach music: my songwriting course, Write, Record, Release, is linked in my bio.',
    'Write, Record, Release: link in bio'), art, (W - 480, 960), (380, 300))
print('ok')
