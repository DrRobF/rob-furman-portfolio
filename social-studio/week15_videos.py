# Week of 2027-01-11 videos
import sys
which = sys.argv[1:] or ['mon', 'wed', 'sun']
_src = open('week1_videos.py').read().split('# ---------- MON')[0].replace("which = sys.argv[1:] or ['mon', 'wed', 'fri', 'sun']", '')
exec(_src)
from PIL import ImageOps
import icons17
OUT = '/home/claude/social/out/2027-01-11'


def pace(text):
    """Rob's reading-pace rule: (words / 2.5) + 1.5 s, never under 3 s."""
    return round(max(3.0, len(text.split()) / 2.5 + 1.5), 1)


def P(t, size=84, y=420, **k):
    return dict(text=t, size=size, y=y, **k)


# ---------- MON: project-based learning sparks creativity -> VIC lesson planner ----------
if 'mon' in which:
    _bp = icons17.blocks_project().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _bp, 160, 1100, d)
    q1 = 'Project-based learning engages your students and sparks their creativity.'
    l3 = 'Teachers: what’s one unit you could turn into a project this semester?'
    l4 = 'Give VIC your standard and ask it to rebuild the lesson as a project.'
    render(f'{OUT}/mon-pbl.mp4', [
        (pace(q1) + 1.0, [P(q1, 80, 420, hl={'creativity.'}),
                          P('From my book The Future Ready Challenge', 42, 980, weight='Medium', color=MUTED, at=1.6)], art(0.6)),
        (pace('Less worksheet. More building.'), [P('Less worksheet.', 90, 420), P('More building.', 90, 560, at=1.0, color=ACCENT)], art()),
        (pace(l3), [P(l3, 82, 420, hl={'project'})], art()),
        (pace(l4), [P(l4, 80, 420, hl={'standard', 'project.'})], art()),
        (pace('You review it. You change it. It’s still your lesson.'),
         [P('You review it.', 90, 420), P('You change it.', 90, 560, at=0.8),
          P('It’s still your lesson.', 90, 760, at=1.6, color=ACCENT)], art()),
        (5.0, end_card_beats('Turn it into a project.', 'VIC is free for teachers. Built by a principal.', 'askvic.ai')),
    ], navy_bg_fast)

# ---------- WED: H.E.L.P. course, Team & Systems Leadership ("Everything routes to you") ----------
if 'wed' in which:
    _rt = icons17.routes_to_you().resize((760, 600))
    art = lambda d=0.0: pop_in(lambda lt: _rt, 160, 1120, d)
    opts = ['A. Decision rights and routines are unclear', 'B. Staff lack initiative', 'C. You are too available']
    render(f'{OUT}/wed-systems.mp4', [
        (3.6, [P('School leaders:', 92, 420), P('A, B or C?', 86, 540, at=0.8, color=ACCENT)], art(0.4)),
        (pace('Every urgent issue comes straight to you. Staff wait for your answer before acting.') + 0.8,
         [P('Every urgent issue comes straight to you.', 78, 420),
          P('Staff wait for your answer before acting.', 70, 680, at=1.4, color=GOLD)], art()),
        (pace('What system weakness is showing? ' + ' '.join(opts)) + 1.0,
         [P('What system weakness is showing?', 66, 380, color=MUTED)] +
         [P(o, 60, 600 + i * 170, at=0.6 + 0.5 * i, weight='Bold') for i, o in enumerate(opts)], art()),
        (pace('If everything depends on you, the system is fragile.') + 0.8,
         [P('If everything depends on you, the system is fragile.', 84, 420, hl={'fragile.'})], art()),
        (pace('Give people a map for acting before they ask.') + 0.8,
         [P('Give people a map for acting before they ask.', 82, 420, hl={'map'})], art()),
        (3.4, [P('Comment your letter.', 92, 460)], art()),
        (5.0, end_card_beats('Team & Systems Leadership', 'A free module in my H.E.L.P. course for school leaders.', 'drrobfurman.com')),
    ], navy_bg_fast)

# ---------- SUN: technology and our jobs (Technology, Reading & Digital Literacy; 2015 virtual VSTE session image) ----------
if 'sun' in which:
    _p = Image.open('/home/claude/social/photos/2015-03-09_VSTE_Rob_Furman_012_-_Copy_(2).jpg').convert('RGB')
    _p = _p.resize((920, int(920 * _p.height / _p.width)), Image.LANCZOS)
    _frame = Image.new('RGBA', (_p.width + 16, _p.height + 16), WHITE + (255,))
    _frame.paste(_p, (8, 8))
    _base = gradient_bg(W, H).convert('RGBA')
    _fc = {}

    def vbg(t, si, lt, dur):
        k = int(t * 6)
        if k not in _fc:
            _fc.clear()
            im = navy_bg(t, si, lt, dur)
            im.alpha_composite(_frame, ((W - _frame.width) // 2, 380))
            _fc[k] = im
        return _fc[k]
    a = 'If we don’t use technology to facilitate learning experiences,'
    b = 'we aren’t doing our jobs.'
    render(f'{OUT}/sun-tech.mp4', [
        (3.6, [P('2015: a VSTE session', 60, 1000, color=MUTED, weight='Bold'),
               P('inside a virtual world.', 70, 1090, at=0.8)]),
        (pace(a + ' ' + b) + 1.6, [P(a, 66, 1000, hl={'technology'}), P(b, 74, 1330, at=1.4, color=ACCENT)]),
        (4.0, [P('From my book', 52, 1000, weight='Medium', color=MUTED),
               P('Technology, Reading & Digital Literacy', 64, 1080, at=0.5)]),
        (6.0, [P('What’s one learning experience tech made possible in your room?', 58, 1000),
               P('Tell me below.', 66, 1400, color=ACCENT, at=1.4)]),
        (5.0, [P('I bring this message to schools and conferences.', 62, 1000),
               P('Keynotes & workshops', 60, 1280, color=ACCENT, at=1.2)]),
    ], vbg)
print('ok')
