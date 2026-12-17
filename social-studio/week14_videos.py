# Week of 2027-01-04 videos
import sys
which = sys.argv[1:] or ['mon', 'wed', 'sun']
_src = open('week1_videos.py').read().split('# ---------- MON')[0].replace("which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']", '')
exec(_src)
from PIL import ImageOps
import icons16
OUT = '/home/claude/social/out/2027-01-04'


def pace(text):
    """Rob's reading-pace rule: (words / 2.5) + 1.5 s, never under 3 s."""
    return round(max(3.0, len(text.split()) / 2.5 + 1.5), 1)


def P(t, size=84, y=420, **k):
    return dict(text=t, size=size, y=y, **k)


# ---------- MON: practice until mastery -> VIC lesson planner ----------
if 'mon' in which:
    _sl = icons16.mastery_laps().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _sl, 160, 1100, d)
    q1 = 'If we don’t place a letter or number grade on learning, we can practice until mastery is achieved.'
    l2 = 'Practice until they get it. Not until the grade.'
    l3 = 'Teachers: what would your class practice if nothing was graded yet?'
    l4 = 'Give VIC your standard and ask for practice rounds that build to mastery.'
    render(f'{OUT}/mon-mastery.mp4', [
        (pace(q1) + 1.0, [P(q1, 76, 420, hl={'mastery'}),
                          P('From my book The Future Ready Challenge', 42, 960, weight='Medium', color=MUTED, at=1.6)], art(0.6)),
        (pace(l2), [P('Practice until they get it.', 86, 420), P('Not until the grade.', 86, 640, at=1.0, color=ACCENT)], art()),
        (pace(l3), [P(l3, 82, 420, hl={'practice'})], art()),
        (pace(l4), [P(l4, 80, 420, hl={'standard', 'mastery.'})], art()),
        (pace('You review it. You change it. It’s still your lesson.'),
         [P('You review it.', 90, 420), P('You change it.', 90, 560, at=0.8),
          P('It’s still your lesson.', 90, 760, at=1.6, color=ACCENT)], art()),
        (5.0, end_card_beats('Practice to mastery.', 'VIC is free for teachers. Built by a principal.', 'askvic.ai')),
    ], navy_bg_fast)

# ---------- WED: H.E.L.P. course, Human Awareness ("Nobody listens here.") ----------
if 'wed' in which:
    _sc = icons16.listening_phone().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _sc, 160, 1120, d)
    opts = ['A. The complaint details', 'B. The trust-rupture words', 'C. The public optics risk', 'D. Your staff’s defense']
    render(f'{OUT}/wed-aware.mp4', [
        (3.6, [P('School leaders:', 92, 420), P('what leads your read?', 86, 540, at=0.8, color=ACCENT)], art(0.4)),
        (pace('A parent keeps repeating: Nobody listens here.') + 0.8,
         [P('A parent keeps repeating:', 80, 420), P('“Nobody listens here.”', 92, 560, at=1.0, color=GOLD)], art()),
        (pace(' '.join(opts)) + 1.0, [P(o, 62, 400 + i * 160, at=0.5 * i, weight='Bold') for i, o in enumerate(opts)], art()),
        (pace('Pressure changes what humans notice first.') + 0.8,
         [P('Pressure changes what humans notice first.', 84, 420, hl={'notice'})], art()),
        (pace('From What is wrong with them? to What might be happening for them?') + 1.0,
         [P('From “What is wrong with them?”', 74, 420, color=MUTED),
          P('to “What might be happening for them?”', 80, 640, at=1.4, color=ACCENT)], art()),
        (3.4, [P('Comment your letter.', 92, 460)], art()),
        (5.0, end_card_beats('Human Awareness', 'A free module in my H.E.L.P. course for school leaders.', 'drrobfurman.com')),
    ], navy_bg_fast)

# ---------- SUN: human creativity is the ultimate economic resource (headshot-blue photo) ----------
if 'sun' in which:
    _p = ImageOps.exif_transpose(Image.open('/home/claude/rob-furman-portfolio/public/images/headshot-blue.jpg')).convert('RGB')
    _fade = Image.new('L', (W, 1000), 0)
    fd = ImageDraw.Draw(_fade)
    for i in range(1000):
        fd.line([(0, i), (W, i)], fill=int(255 * min(1, i / 220)) if i < 640 else int(255 * (1 - (i - 640) / 360)))
    _base = gradient_bg(W, H).convert('RGBA')
    _phc = {}
    PAN = (0.5, 0.25)

    def por(t, si, lt, dur):
        k = int(t * 10)
        if k not in _phc:
            _phc.clear()
            ph = cover_crop(_p, W, 1000, 1.0 + 0.05 * (t / 30), PAN)
            im = _base.copy(); im.paste(ph, (0, 330), _fade)
            brand_bar(im)
            _phc[k] = im
        return _phc[k]
    a = 'Human creativity is the ultimate'
    b = 'economic resource.'
    render(f'{OUT}/sun-creativity.mp4', [
        (pace(a + ' ' + b) + 1.6, [P(a, 72, 1300, hl={'creativity'}), P(b, 74, 1480, at=1.2, color=ACCENT)]),
        (3.8, [P('From my book', 52, 1300, weight='Medium', color=MUTED),
               P('The Future Ready Challenge', 70, 1380, at=0.5)]),
        (6.2, [P('Where does creativity live in your school day?', 62, 1280),
               P('Tell me below.', 66, 1640, color=ACCENT, at=1.4)]),
        (5.0, [P('I bring this message to schools and conferences.', 62, 1280),
               P('Keynotes & workshops', 60, 1560, color=ACCENT, at=1.2)]),
    ], por)
print('ok')
