# Week of 2026-12-21 videos
import sys
which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']
_src = open('week1_videos.py').read().split('# ---------- MON')[0].replace("which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']", '')
exec(_src)
from PIL import ImageOps
import icons14
OUT = '/home/claude/social/out/2026-12-21'


def pace(text):
    """Rob's reading-pace rule: (words / 2.5) + 1.5 s, never under 3 s."""
    return round(max(3.0, len(text.split()) / 2.5 + 1.5), 1)


def P(t, size=84, y=420, **k):
    return dict(text=t, size=size, y=y, **k)


# ---------- MON: Pennsylvania state fish -> VIC lesson planner ----------
if 'mon' in which:
    _tt = icons14.trout_tank().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _tt, 160, 1130, d)
    q1 = 'Students used Google Scholar to ensure a healthy habitat for Pennsylvania state fish.'
    l2 = 'That’s not a worksheet. That’s a real problem.'
    l3 = 'Teachers: what real problem could your students solve this year?'
    l4 = 'Give VIC your standard and the problem.'
    l5 = 'It drafts a lesson built around it.'
    render(f'{OUT}/mon-trout.mp4', [
        (pace(q1) + 1.0, [P(q1, 80, 420, hl={'healthy', 'habitat'}),
                          P('From my book The Future Ready Challenge', 42, 1010, weight='Medium', color=MUTED, at=1.6)], art(0.6)),
        (pace(l2), [P('That’s not a worksheet.', 88, 420), P('That’s a real problem.', 88, 620, at=1.0, color=ACCENT)], art()),
        (pace(l3), [P(l3, 82, 420, hl={'real', 'problem'})], art()),
        (pace(l4), [P(l4, 86, 420, hl={'standard'})], art()),
        (pace(l5), [P(l5, 88, 420)], art()),
        (pace('You review it. You change it. It’s still your lesson.'),
         [P('You review it.', 90, 420), P('You change it.', 90, 560, at=0.8),
          P('It’s still your lesson.', 90, 760, at=1.6, color=ACCENT)], art()),
        (5.0, end_card_beats('Teach with a real problem.', 'VIC is free for teachers. Built by a principal.', 'askvic.ai')),
    ], navy_bg_fast)

# ---------- WED: urban student sim, "Don't you want to hear why?" (City Streets ch. 8) ----------
if 'wed' in which:
    _nh = icons14.not_heard().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _nh, 160, 1120, d)
    s1 = '“Yo! Don’t you want to hear why I shoved him?”'
    s2 = '“It isn’t my job to figure out what happened.”'
    s3 = 'No one even takes a minute to listen to me!'
    s4 = 'Once again Adam’s needs fall on deaf ears.'
    r1 = 'We cannot afford to become numb or immune to what our students are trying to tell us.'
    render(f'{OUT}/wed-why.mp4', [
        (3.4, [P('Adam, 7th grade.', 92, 420), P('Gym class. A shove in the kickball line.', 64, 580, at=0.8, color=MUTED, weight='Bold')], art(0.4)),
        (pace(s1) + 0.6, [P(s1, 84, 420, color=ACCENT)], art()),
        (pace(s2) + 0.4, [P('The security guard:', 50, 330, color=MUTED, weight='Bold'), P(s2, 82, 420, at=0.3)], art()),
        (pace(s3) + 0.4, [P(s3, 86, 420)], art()),
        (pace(s4) + 0.6, [P(s4, 86, 420, hl={'deaf', 'ears.'})], art()),
        (pace(r1) + 1.2, [P(r1, 76, 420, color=ACCENT), P('From my book From City Streets to The Classroom', 40, 900, weight='Medium', color=MUTED, at=1.4)], art()),
        (5.0, end_card_beats('A Day in the Life of an Urban Student', 'A free simulation in my H.E.L.P. suite.', 'drrobfurman.com')),
    ], navy_bg_fast)

# ---------- FRI: hope (YouTube Short version of the Christmas Day carousel) ----------
if 'fri' in which:
    _hs = icons14.hope_star().resize((700, 553))
    art = lambda d=0.0: pop_in(lambda lt: _hs, 190, 1120, d)
    h0 = 'The best way to fight hopelessness is to instill hope in a child.'
    hopes = ['Hope for a bright future.', 'Hope that someone cares.', 'Hope that they can become someone someday.',
             'Hope that they can break out of the cycle of hopelessness.']
    beats = [(pace(h0) + 1.0, [P(h0, 84, 420, hl={'hope'}),
                               P('From my book From City Streets to The Classroom', 40, 860, weight='Medium', color=MUTED, at=1.6)], art(0.5))]
    for h in hopes:
        beats.append((pace(h) + 0.4, [P(h, 88, 460)], art()))
    beats.append((pace('They are depending on us.') + 1.0, [P('We must do this for our children.', 84, 420),
                                                            P('They are depending on us.', 84, 640, at=1.2, color=ACCENT)], art()))
    beats.append((4.8, end_card_beats('Merry Christmas.', 'From City Streets to The Classroom', 'drrobfurman.com/publications')))
    render(f'{OUT}/fri-hope.mp4', beats, navy_bg_fast)

# ---------- SUN: futurists, start making changes now (headshot-gray photo) ----------
if 'sun' in which:
    _p = ImageOps.exif_transpose(Image.open('/home/claude/rob-furman-portfolio/public/images/headshot-gray.jpg')).convert('RGB')
    _fade = Image.new('L', (W, 1000), 0)
    fd = ImageDraw.Draw(_fade)
    for i in range(1000):
        fd.line([(0, i), (W, i)], fill=int(255 * min(1, i / 220)) if i < 640 else int(255 * (1 - (i - 640) / 360)))
    _base = gradient_bg(W, H).convert('RGBA')
    _phc = {}
    PAN = (0.5, 0.05)

    def por(t, si, lt, dur):
        k = int(t * 10)
        if k not in _phc:
            _phc.clear()
            ph = cover_crop(_p, W, 1000, 1.0 + 0.05 * (t / 30), PAN)
            im = _base.copy(); im.paste(ph, (0, 330), _fade)
            brand_bar(im)
            _phc[k] = im
        return _phc[k]
    a = 'Futurists realize if we don’t start making changes now'
    b = 'we are going to start losing the next generation.'
    render(f'{OUT}/sun-futurists.mp4', [
        (pace(a) + 0.6, [P(a, 72, 1300, hl={'now'})]),
        (pace(b) + 1.0, [P(b, 74, 1300, color=ACCENT)]),
        (3.8, [P('From my book', 52, 1300, weight='Medium', color=MUTED),
               P('The Future Ready Challenge', 70, 1380, at=0.5)]),
        (6.2, [P('A new year starts this week. What change can’t wait?', 62, 1280),
               P('Tell me below.', 66, 1640, color=ACCENT, at=1.4)]),
    ], por)
print('ok')
