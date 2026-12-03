# Week of 2026-12-14 videos
import sys
which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']
_src = open('week1_videos.py').read().split('# ---------- MON')[0].replace("which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']", '')
exec(_src)
from PIL import ImageOps
import icons13
OUT = '/home/claude/social/out/2026-12-14'


def pace(text):
    """Rob's reading-pace rule: (words / 2.5) + 1.5 s, never under 3 s."""
    return round(max(3.0, len(text.split()) / 2.5 + 1.5), 1)


def P(t, size=84, y=420, **k):
    return dict(text=t, size=size, y=y, **k)


# ---------- MON: you will find you have wings -> VIC lesson planner ----------
if 'mon' in which:
    _wb = icons13.winged_book().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _wb, 160, 1080, d)
    q1 = 'Instead of the textbook, find current resources on the internet.'
    q2 = 'You will find you have wings.'
    l3 = 'Teachers: what’s one unit that needs wings this year?'
    l4 = 'Give VIC your standard and tell it about your students.'
    l5 = 'It drafts a lesson built for them.'
    render(f'{OUT}/mon-wings.mp4', [
        (pace(q1) + 0.4, [P(q1, 84, 420, hl={'current', 'resources'})], art(0.6)),
        (pace(q2) + 1.0, [P(q2, 96, 420, color=ACCENT), P('From my book The Future Ready Challenge', 42, 860, weight='Medium', color=MUTED, at=1.4)], art()),
        (pace(l3), [P(l3, 84, 420, hl={'wings'})], art()),
        (pace(l4), [P(l4, 84, 420, hl={'standard', 'students.'})], art()),
        (pace(l5), [P(l5, 88, 420)], art()),
        (pace('You review it. You change it. It’s still your lesson.'),
         [P('You review it.', 90, 420), P('You change it.', 90, 560, at=0.8),
          P('It’s still your lesson.', 90, 760, at=1.6, color=ACCENT)], art()),
        (5.0, end_card_beats('Give your lessons wings.', 'VIC is free for teachers. Built by a principal.', 'askvic.ai')),
    ], navy_bg_fast)

# ---------- WED: urban student sim, 5th period science (we only get to watch) ----------
if 'wed' in which:
    _lw = icons13.lab_watch().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _lw, 160, 1120, d)
    s1 = '5th period is science. It can be a good class when the teacher does a cool experiment.'
    s2 = 'My stepbrother goes to a suburban school outside the city. He gets to actually do the experiments.'
    s3 = 'We only get to watch.'
    s4 = 'The teacher changed the color of water. Then he told us to write what we saw.'
    s5 = 'I saw water change colors.'
    r1 = 'Watching instead of doing tells students they’re seen as dangerous, not capable.'
    r2 = 'If we don’t give them the chance to think and to talk to others and defend their opinions, who will?'
    render(f'{OUT}/wed-watch.mp4', [
        (3.2, [P('Adam, 7th grade.', 92, 420), P('One school day.', 72, 580, at=0.8, color=MUTED, weight='Bold')], art(0.4)),
        (pace(s1), [P(s1, 78, 420)], art()),
        (pace(s2), [P(s2, 76, 420)], art()),
        (pace(s3) + 0.8, [P(s3, 104, 460, color=ACCENT)], art()),
        (pace(s4), [P(s4, 78, 420)], art()),
        (pace(s5) + 0.6, [P(s5, 92, 420), P('That’s where he lost me.', 64, 700, at=1.2, color=MUTED, weight='Bold')], art()),
        (pace(r2) + 0.6, [P(r2, 72, 420, color=ACCENT), P('From my book From City Streets to The Classroom', 40, 900, weight='Medium', color=MUTED, at=1.4)], art()),
        (5.0, end_card_beats('A Day in the Life of an Urban Student', 'A free simulation in my H.E.L.P. suite.', 'drrobfurman.com')),
    ], navy_bg_fast)

# ---------- FRI: 8 calls, 5 lessons (YouTube Short version of the WWYD recap) ----------
if 'fri' in which:
    _ss = icons13.scenario_stack().resize((700, 553))
    art = lambda: pop_in(lambda lt: _ss, 190, 1120, 0.3)
    L = [('The Birthday Cookies', 'An adult’s job is to notice before a child has to ask.'),
         ('The “Stupid” Form', 'You do not have to win every argument to lead well.'),
         ('The Noise During Reading', 'A rule should guide a classroom, not erase a child’s humanity.'),
         ('The Vendor Table', 'Trust is built when people know the rules apply even to those with influence.')]
    beats = [(3.4, [P('Real calls I made as a principal.', 92, 480, hl={'Real', 'calls'})], pop_in(lambda lt: _ss, 190, 1060, 0.5))]
    for k, t in L:
        beats.append((pace(t) + 0.6, [P(k.upper(), 44, 330, color=ACCENT, weight='Bold'), P(t, 80, 420, at=0.3)], art()))
    beats.append((4.6, [P('Which one would you have called differently?', 84, 420, color=ACCENT),
                        P('Comment below.', 60, 760, weight='Bold', color=MUTED, at=1.0)]))
    beats.append((4.8, end_card_beats('12 real dilemmas. What I actually chose.', 'What Would You Do? 12 School Leadership Scenarios', 'drrobfurman.com/resources')))
    render(f'{OUT}/fri-eight.mp4', beats, navy_bg_fast)

# ---------- SUN: student scholars go beyond us (tedx-umd stage photo) ----------
if 'sun' in which:
    _p = ImageOps.exif_transpose(Image.open('/home/claude/rob-furman-portfolio/public/images/tedx-umd.jpg')).convert('RGB')
    _fade = Image.new('L', (W, 1000), 0)
    fd = ImageDraw.Draw(_fade)
    for i in range(1000):
        fd.line([(0, i), (W, i)], fill=int(255 * min(1, i / 140)) if i < 640 else int(255 * (1 - (i - 640) / 360)))
    _base = gradient_bg(W, H).convert('RGBA')
    _phc = {}
    PAN = (0.36, 0.3)

    def por(t, si, lt, dur):
        k = int(t * 10)
        if k not in _phc:
            _phc.clear()
            ph = cover_crop(_p, W, 1000, 1.0 + 0.05 * (t / 30), PAN)
            im = _base.copy(); im.paste(ph, (0, 300), _fade)
            brand_bar(im)
            _phc[k] = im
        return _phc[k]
    a = 'Student scholars go beyond us'
    b = 'to become experts in a topic that may not even exist yet!'
    render(f'{OUT}/sun-beyond.mp4', [
        (pace(a) + 0.6, [P(a, 76, 1300, hl={'beyond'})]),
        (pace(b) + 1.0, [P(b, 72, 1300, color=ACCENT)]),
        (3.8, [P('From my book', 52, 1300, weight='Medium', color=MUTED),
               P('The Future Ready Challenge', 70, 1380, at=0.5)]),
        (6.0, [P('When did a student become the expert in your room?', 62, 1280),
               P('Tell me below.', 66, 1640, color=ACCENT, at=1.4)]),
    ], por)
print('ok')
