# 2026-12-26 swap: Rob's hot take "how a jail is the same as school" (his words, told live 2026-12-26).
# Replaces the Mon 2027-01-04 17:52 mastery quote video (IG/TT/FB; YouTube dropped since this is a carousel). Same post uuid.
# Sensitivity edits: aimed at how "the school system" was designed, not at public schools (Rob leads a private school),
# teachers or kids; no child drawn in front of the height chart; tied to his own book line (factory, prison, church).
from cards import *
from icons import _canvas, _done, S, SS, INK, SOFT, RED
from brand import NAVY, WHITE, ACCENT, GOLD
from PIL import ImageDraw
import os, math
OUT = '/home/claude/social/out/2027-01-04'
os.makedirs(OUT, exist_ok=True)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))
PAPER = (255, 253, 247)


def picture_day(w=760, h=600):
    """A height-chart backdrop with a 'PICTURE DAY' placard, a camera on a tripod, and a wall clock."""
    im, d = _canvas(w, h)
    d.rounded_rectangle(S(40, 40, 430, 560), radius=14 * SS, fill=(232, 236, 244))
    for k in range(9):
        y = 90 + k * 52
        d.line(S(40, y, 430 if k % 2 == 0 else 200, y), fill=SOFT, width=(6 if k % 2 == 0 else 3) * SS)
        if k % 2 == 0:
            d.text(S(60, y - 40), f"{6 - k // 2}'", font=font('Bold', 26 * SS), fill=SOFT)
    d.rounded_rectangle(S(110, 420, 360, 520), radius=8 * SS, fill=NAVY)
    d.text(S(132, 438), 'PICTURE', font=font('Black', 30 * SS), fill=WHITE)
    d.text(S(132, 476), 'DAY', font=font('Black', 30 * SS), fill=GOLD)
    # camera on tripod
    for x2 in (520, 600, 680):
        d.line(S(600, 330, x2, 560), fill=INK, width=8 * SS)
    d.rounded_rectangle(S(500, 220, 700, 340), radius=18 * SS, fill=DARK if 'DARK' in globals() else (34, 52, 88))
    d.ellipse(S(560, 240, 640, 320), fill=INK)
    d.ellipse(S(578, 258, 622, 302), fill=ACCENT)
    d.rounded_rectangle(S(520, 200, 570, 224), radius=6 * SS, fill=INK)
    # clock
    cx, cy, r = 610, 100, 70
    d.ellipse(S(cx - r, cy - r, cx + r, cy + r), fill=PAPER, outline=SOFT, width=8 * SS)
    d.line(S(cx, cy, cx, cy - 48), fill=NAVY, width=8 * SS)
    d.line(S(cx, cy, cx + 36, cy + 10), fill=RED, width=6 * SS)
    return _done(im, w, h)


art = picture_day()
carousel(f'{OUT}/mon-jail', ('A principal’s uncomfortable observation', 'School and jail have more in common than we’d like to admit.',
                             (640, 505), (220, 170), 74), [
    ('The photo', 'Jail has the mug shot.', 'School has the yearbook photo.'),
    ('The break', 'Jail has yard time.', 'School has recess.'),
    ('The sentence', 'A jail sentence is measured in years.', 'So is school. You move on by age and time served, not by mastery of the content or the standards.'),
    ('Not an accident', '“Our school system was deeply influenced by three models: the factory, the prison, and the church.”',
     'I wrote that in my book The Future Ready Challenge.'),
    ('The fix', 'Move kids forward when they’ve mastered it.', 'Not when the calendar says so.'),
], ('Teach for mastery, not time served.',
    'Give VIC your standard and ask for practice rounds that build to mastery. Free for teachers, built by a principal.',
    'askvic.ai: link in bio'), art, (W - 480, 900), (400, 316))
print('ok')
