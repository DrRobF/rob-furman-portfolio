# 2026-12-26 (Rob live): directing West Side Story for the high school, got sick mid-show, his first chair student musician
# sat down and directed the next two songs until he got back to finish. Replaces Thu 2027-01-14 17:52 digital-literacy quote card
# (+ Threads/Bluesky 18:30, pin 09:15). Same uuids. Student unnamed; illness kept non-graphic; no show logo or artwork drawn.
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD
from PIL import ImageDraw
import os, math
OUT = '/home/claude/social/out/2027-01-11'
os.makedirs(OUT, exist_ok=True)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
CURTAIN, CURTAIN2, WOOD, PAPER = (170, 40, 52), (130, 28, 40), (150, 105, 65), (255, 253, 247)


def podium(w=760, h=600):
    """Stage curtains framing an empty conductor's podium with a music stand, open score and a baton waiting on it; a spotlight."""
    im, d = _canvas(w, h)
    d.polygon(S(380, 0, 250, 600, 510, 600), fill=(60, 80, 120))
    for x0, flip in ((0, 1), (w, -1)):
        for k in range(5):
            x = x0 + flip * k * 34
            d.rounded_rectangle(S(min(x, x + flip * 40), 0, max(x, x + flip * 40), 600 - k * 30), radius=18 * SS,
                                fill=CURTAIN if k % 2 == 0 else CURTAIN2)
    d.rectangle(S(0, 0, w, 50), fill=CURTAIN2)
    # podium box
    d.rectangle(S(290, 500, 470, 580), fill=WOOD)
    d.rectangle(S(290, 500, 470, 515), fill=(176, 130, 80))
    # music stand
    d.line(S(380, 500, 380, 330), fill=INK, width=10 * SS)
    d.polygon(S(290, 330, 470, 330, 450, 230, 310, 230), fill=INK)
    d.polygon(S(310, 320, 378, 320, 372, 242, 318, 242), fill=PAPER)
    d.polygon(S(382, 320, 450, 320, 442, 242, 388, 242), fill=PAPER)
    for k in range(4):
        y = 256 + k * 16
        d.line(S(322, y, 370, y), fill=SOFT, width=3 * SS)
        d.line(S(390, y, 440, y), fill=SOFT, width=3 * SS)
    # baton resting on the stand
    d.line(S(300, 336, 470, 300), fill=WHITE, width=6 * SS)
    d.ellipse(S(290, 328, 312, 346), fill=GOLD)
    # notes floating
    for (x, y) in ((200, 150), (560, 120), (600, 230)):
        d.ellipse(S(x, y, x + 34, y + 26), fill=GOLD)
        d.line(S(x + 32, y + 12, x + 32, y - 50), fill=GOLD, width=5 * SS)
    return _done(im, w, h)


art = podium()
carousel(f'{OUT}/thu-westside', ('Before I was a principal', 'Mid-show, I had to leave the podium. My first chair student took over.',
                                 (660, 521), (210, 170), 76), [
    ('The show', 'I was directing West Side Story for the high school.', ''),
    ('Mid-show', 'Literally in the middle of the show, I got so sick I had to run.', ''),
    ('My first chair', 'She just sat right down and directed the next two songs.', 'She was that talented.'),
    ('Then', 'I got back and finished the show.', 'Thankfully.'),
    ('Music teachers', 'Could your ensemble keep going without you?', 'That night, mine did.'),
], ('The show went on.',
    'I still teach music. My songwriting course for middle schoolers, Write, Record, Release, is linked in my bio.',
    'The course: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
