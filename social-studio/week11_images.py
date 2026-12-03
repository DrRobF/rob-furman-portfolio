# Week of 2026-12-14 (11th autopilot week)
from cards import *
import icons13
import os
OUT = '/home/claude/social/out/2026-12-14'
os.makedirs(OUT, exist_ok=True)

# reuse the week 8 carousel helpers (art_cover, art_slide, quote_card2, carousel, add_art)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))


def long_carousel(prefix, cover, slides, end, art, end_art_xy, end_art_size=(400, 316)):
    """Same look as carousel(), any number of slides."""
    total = len(slides) + 2
    art_cover(f'{prefix}-1.jpg', cover[0], cover[1], art.resize(cover[2]), cover[3], total=total, size=cover[4] if len(cover) > 4 else 84)
    for i, (k, t, b) in enumerate(slides, start=2):
        art_slide(f'{prefix}-{i}.jpg', i, total, k, t, b, art)
    end_slide(f'{prefix}-{total}.jpg', total, total, *end)
    add_art(f'{prefix}-{total}.jpg', art.resize(end_art_size), end_art_xy)


# ---- Mon 10:00: Interview Files #4, the over-prepared tech setup (Professional Interview Secrets) ----
tt = icons13.tech_tangle()
carousel(f'{OUT}/mon-setup', ('Interview Files', 'A candidate spent 15 of his 20 minutes setting up his technology.',
                              (640, 505), (220, 170), 76), [
    ('The setup', 'We usually give candidates 20 minutes to teach a lesson.',
     'Along with a few minutes to set up.'),
    ('The candidate', 'He came (over)prepared.',
     'Loads of technology, including a smartboard, a laptop, cables, and more.'),
    ('What happened', 'By the time he set up his equipment, 15 minutes were gone.',
     'He had just five minutes to try to teach his lesson. Needless to say, it didn’t end well.'),
    ('The tip', 'Respect the time frame.',
     'It’s usually about 20 minutes. Don’t try to shove multiple lessons into it.'),
    ('Practice', 'Rehearse in front of a friend or colleague.',
     'Until you can give a seamless, unrushed lesson in the time you’re given.'),
], ('Plan the lesson. Then plan the setup.',
    'More stories and tips from my years of hiring teachers are in my book Professional Interview Secrets.',
    'The book: link in bio'), tt, (W - 470, 900), (390, 308))

# ---- Tue 17:52: from my interviewing days, the SMART answer (Professional Interview Secrets) ----
st = icons13.smart_tiles()
carousel(f'{OUT}/tue-smart', ('From my own interviewing days', '“Why should we hire you?” My answer was an acronym.',
                              (700, 553), (190, 170), 80), [
    ('The question', '“Why should we hire you?”',
     'You can be sure you’ll get it. So I took the time to think of a creative answer.'),
    ('My answer', '“Cause it’s the SMART thing to do!”',
     'I said it laughing. Then I spelled it out.'),
    ('S and M', 'S: I’m student-centered. M: I’m a motivator.', ''),
    ('A and R', 'A: I am an administrator. R: I’m resourceful.', ''),
    ('And T', 'T: I will forever be a teacher.',
     'I practiced this answer and used it often during my interviewing days.'),
], ('You know the question is coming. Don’t stumble over it.',
    'I share stories like this in my keynotes and school workshops.',
    'Speaking: link in bio'), st, (W - 480, 930), (400, 316))

# ---- Thu 17:52: quote card (The Future Ready Challenge) ----
quote_card2(f'{OUT}/thu-mastery-quote.jpg',
            'Assess mastery through real-world usage of that skill, as opposed to a flat, test-type assessment.',
            'From The Future Ready Challenge (ISTE)', highlight={'real-world'},
            art=icons13.test_vs_real().resize((470, 371)), size=70)

# ---- Fri 17:52: What would you do? 8 calls, 8 lessons (WWYD deck recap) ----
ss = icons13.scenario_stack()
long_carousel(f'{OUT}/fri-eight', ('Principals and teachers', '8 real calls from my years as a principal. 8 lessons.',
                                   (700, 553), (190, 160), 84), [
    ('The Birthday Cookies', 'An adult’s job is to notice before a child has to ask.',
     'One child got no cookie. The teacher had eaten two.'),
    ('The “Stupid” Form', 'You do not have to win every argument to lead well.',
     'A rude note on a trip form. I approved it and moved on.'),
    ('The Noise During Reading', 'A rule should guide a classroom, not erase a child’s humanity.',
     'A second grader who couldn’t control the sounds he made.'),
    ('The Edited Field-Trip Form', 'Know the law. Lower the temperature. Keep the child at the center.',
     'I called our school attorney. The child went on the trip.'),
    ('Just This Once', 'A fair decision is not always an identical decision.',
     'I made the exception when it served the child and the real purpose of the rule.'),
    ('The Garage Door', 'Hold the adult accountable without making the child carry the blame.',
     'The fifth unexcused absence. The magistrate’s message matched ours: make an effort.'),
    ('Permission to Say “Shut Up”', 'Teach children to be strong enough to speak and wise enough to seek help.',
     'A parent’s note opened a full bullying investigation.'),
    ('The Vendor Table', 'Trust is built when people know the rules apply even to those with influence.',
     'The PTA president went around a no.'),
], ('Which one would you have called differently?',
    'All 12 scenarios, each with what I actually chose, are in my What Would You Do? 12 School Leadership Scenarios deck, built for leadership teams and PD.',
    'Get the deck: link in bio'), ss, (W - 500, 840), (420, 332))

# ---- Sat 10:22: parents, the family group chat book club (Technology, Reading & Digital Literacy) ----
fc = icons13.family_chat()
carousel(f'{OUT}/sat-chat', ('For parents', 'Winter break idea: turn the family group chat into a book club.', (700, 553), (W - 760, 160)), [
    ('The idea', '“Technology can help students form meaningful connections to make communication stronger, clearer, and wider.”',
     'From my book Technology, Reading & Digital Literacy.'),
    ('Tip 1', 'One-line reviews.', 'Ask your child to text a grandparent or cousin one line about the book they’re reading.'),
    ('Tip 2', 'Let the family ask back.', 'A question from Grandma is a conversation, not a quiz.'),
    ('Tip 3', 'Read a page out loud on a video call.', 'Relatives far away get to hear them read. Your child gets an audience.'),
    ('Why it matters', '“Technology now demands that our students not only be proficient learners, but proficient readers.”',
     'Screens can pull them toward books, too.'),
], ('Reading is better when someone’s listening.',
    'My books for parents and teachers are linked in my bio.',
    'Save this • Share with a parent'), fc, (W - 440, 920), (360, 285))
print('done')
