# Week of 2026-12-28 videos
import sys
which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']
_src = open('week1_videos.py').read().split('# ---------- MON')[0].replace("which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']", '')
exec(_src)
from PIL import ImageOps
import icons15
OUT = '/home/claude/social/out/2026-12-28'


def pace(text):
    """Rob's reading-pace rule: (words / 2.5) + 1.5 s, never under 3 s."""
    return round(max(3.0, len(text.split()) / 2.5 + 1.5), 1)


def P(t, size=84, y=420, **k):
    return dict(text=t, size=size, y=y, **k)


# ---------- MON: teamwork takes leadership to a new dimension -> VIC lesson planner ----------
if 'mon' in which:
    _sl = icons15.shared_lead().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _sl, 160, 1100, d)
    q1 = 'In the 21st century, teamwork takes the concept of leadership to a new dimension.'
    l2 = 'Not one leader. Everyone leads at some point.'
    l3 = 'Teachers: who hasn’t had a turn to lead in your room yet?'
    l4 = 'Give VIC your standard and ask for a lesson where every student takes a turn leading.'
    render(f'{OUT}/mon-lead.mp4', [
        (pace(q1) + 1.0, [P(q1, 80, 420, hl={'leadership'}),
                          P('From my book The Future Ready Challenge', 42, 960, weight='Medium', color=MUTED, at=1.6)], art(0.6)),
        (pace(l2), [P('Not one leader.', 90, 420), P('Everyone leads at some point.', 86, 580, at=1.0, color=ACCENT)], art()),
        (pace(l3), [P(l3, 82, 420, hl={'lead'})], art()),
        (pace(l4), [P(l4, 80, 420, hl={'standard', 'leading.'})], art()),
        (pace('You review it. You change it. It’s still your lesson.'),
         [P('You review it.', 90, 420), P('You change it.', 90, 560, at=0.8),
          P('It’s still your lesson.', 90, 760, at=1.6, color=ACCENT)], art()),
        (5.0, end_card_beats('Let every student lead.', 'VIC is free for teachers. Built by a principal.', 'askvic.ai')),
    ], navy_bg_fast)

# ---------- WED: urban student sim, consequence vs punishment (City Streets ch. 9) ----------
if 'wed' in which:
    _sc = icons15.scale_consequence().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _sc, 160, 1120, d)
    s1 = 'If Adam’s classes are a joke, the detention room is really a joke.'
    s2 = 'This is where all the kids go when the teachers just don’t want to deal with them anymore.'
    s3 = 'As long as the kids stay quiet, the on-duty teacher doesn’t really care what they do.'
    r1 = 'We need to understand the difference between consequence and punishment.'
    r2 = 'Consequences are designed to help change behavior.'
    r3 = 'Punishment, on the other hand, is about control.'
    render(f'{OUT}/wed-consequence.mp4', [
        (3.4, [P('Adam, 7th grade.', 92, 420), P('Last hour. Detention.', 64, 580, at=0.8, color=MUTED, weight='Bold')], art(0.4)),
        (pace(s1) + 0.4, [P(s1, 82, 420)], art()),
        (pace(s2) + 0.4, [P(s2, 78, 420)], art()),
        (pace(s3) + 0.4, [P(s3, 78, 420)], art()),
        (pace(r1) + 1.0, [P(r1, 80, 420, color=ACCENT), P('From my book From City Streets to The Classroom', 40, 940, weight='Medium', color=MUTED, at=1.4)], art()),
        (pace(r2 + ' ' + r3) + 0.6, [P(r2, 78, 420, hl={'change'}), P(r3, 78, 700, at=1.6, hl={'control.'})], art()),
        (pace('Consistency is the key!') + 0.6, [P('Consistency is the key!', 96, 460, color=ACCENT)], art()),
        (5.0, end_card_beats('A Day in the Life of an Urban Student', 'A free simulation in my H.E.L.P. suite.', 'drrobfurman.com')),
    ], navy_bg_fast)

# ---------- SUN: futurists, start making changes now (headshot-gray photo) ----------
if 'sun' in which:
    _p = ImageOps.exif_transpose(Image.open('/home/claude/rob-furman-portfolio/public/images/tedx-prime.jpg')).convert('RGB')
    _fade = Image.new('L', (W, 1000), 0)
    fd = ImageDraw.Draw(_fade)
    for i in range(1000):
        fd.line([(0, i), (W, i)], fill=int(255 * min(1, i / 220)) if i < 640 else int(255 * (1 - (i - 640) / 360)))
    _base = gradient_bg(W, H).convert('RGBA')
    _phc = {}
    PAN = (0.3, 0.3)

    def por(t, si, lt, dur):
        k = int(t * 10)
        if k not in _phc:
            _phc.clear()
            ph = cover_crop(_p, W, 1000, 1.0 + 0.05 * (t / 30), PAN)
            im = _base.copy(); im.paste(ph, (0, 330), _fade)
            brand_bar(im)
            _phc[k] = im
        return _phc[k]
    a = 'The ability to collaborate with multiple people in multiple locations'
    b = 'will be a must.'
    render(f'{OUT}/sun-collab.mp4', [
        (pace(a) + 0.6, [P(a, 72, 1300, hl={'collaborate'})]),
        (pace(b) + 1.0, [P(b, 74, 1300, color=ACCENT)]),
        (3.8, [P('From my book', 52, 1300, weight='Medium', color=MUTED),
               P('The Future Ready Challenge', 70, 1380, at=0.5)]),
        (6.2, [P('How do your students collaborate beyond your walls?', 62, 1280),
               P('Tell me below.', 66, 1640, color=ACCENT, at=1.4)]),
    ], por)
print('ok')
