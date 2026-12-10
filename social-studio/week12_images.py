# Week of 2026-12-21 (12th autopilot week, Christmas week)
from cards import *
import icons14
import os
OUT = '/home/claude/social/out/2026-12-21'
os.makedirs(OUT, exist_ok=True)

# reuse the week 8 carousel helpers (art_cover, art_slide, quote_card2, carousel, add_art)
exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))

# ---- Mon 10:00: Interview Files #5, the candidates who did their homework (Professional Interview Secrets) ----
hw = icons14.did_homework()
carousel(f'{OUT}/mon-homework', ('Interview Files', 'One teacher candidate had clearly looked me up before the interview.',
                                 (660, 521), (210, 180), 76), [
    ('The homework', 'He had learned that I was into literacy and technology.',
     'So when I asked a question about technology, he led his answer with it.'),
    ('What he said', '“I know you’re into technology, so I know you’ll appreciate this new app I found…”',
     'It showed me he did his homework. And it was a good way to connect.'),
    ('Another candidate', '“I heard the soccer team did really well this year.”',
     'She said it in casual conversation.'),
    ('Why it worked', 'She was interested in the school, not only the job.',
     'In the school and the school district where she was hoping to work.'),
    ('The tip', 'Research the district, the community, and even your interviewer.',
     'Not to rattle off statistics. To help you strategize your answers.'),
], ('Do your homework. On the school, too.',
    'More stories and tips from my years of hiring teachers are in my book Professional Interview Secrets.',
    'The book: link in bio'), hw, (W - 480, 900), (400, 316))

# ---- Tue 17:52: the recruiter's answer (Professional Interview Secrets) -> speaking ----
lr = icons14.lead_the_relay()
carousel(f'{OUT}/tue-standout', ('From my years of hiring teachers', 'I asked a Disney recruiter how he picks from thousands of applications.',
                                 (660, 521), (210, 180), 76), [
    ('My question', '“I’m sure you receive thousands of applications. How do you find a way to separate them?”', ''),
    ('His answer', '“Without a doubt, it all comes down to finding those applicants who display leadership qualities…”',
     '“…which is often achieved through volunteer efforts.”'),
    ('Teaching is no different', 'If I’m looking at 500 resumes, how will yours stand out?',
     'Nowadays, it seems everyone has a dual certification and a 3.5 GPA or better.'),
    ('Good', 'Handing out water at a charity relay race.', 'Volunteering is good.'),
    ('Even better', 'Serving on the committee that planned and organized the relay.',
     'It shows you took the initiative to enter into a project and see it through to completion.'),
], ('Take the lead. See it through.',
    'I share stories like this in my keynotes and school workshops.',
    'Speaking: link in bio'), lr, (W - 480, 900), (400, 316))

# ---- Thu 10:00 (Christmas Eve): quote card (The Future Ready Challenge) -> Principal AI Starter Kit ----
quote_card2(f'{OUT}/thu-catchup-quote.jpg',
            'Once they fall behind on the latest technologies, the learning curve will make it difficult to catch up.',
            'From The Future Ready Challenge (ISTE)', highlight={'catch', 'up.'},
            art=icons14.tech_climb().resize((470, 371)), size=68)

# ---- Fri 10:00 (Christmas Day): hope (From City Streets to The Classroom) ----
hs = icons14.hope_star()
carousel(f'{OUT}/fri-hope', ('From my book From City Streets to The Classroom', 'The best way to fight hopelessness is to instill hope in a child.',
                             (640, 505), (220, 190), 80), [
    ('Imagine', 'A school day filled with engaging learning activities, and supported by caring adults.', ''),
    ('Hope', 'Hope for a bright future.', ''),
    ('Hope', 'Hope that someone cares.', ''),
    ('Hope', 'Hope that they can become someone someday.', ''),
    ('Hope', 'Hope that they can break out of the cycle of hopelessness.', ''),
], ('We must do this for our urban children. They are depending on us.',
    'The whole story is in my book From City Streets to The Classroom.',
    'The book: link in bio'), hs, (W - 470, 880), (390, 308))

# ---- Sat 10:22: parents, new tablet under the tree (Technology, Reading & Digital Literacy) ----
gt = icons14.gift_tablet(book=True)
carousel(f'{OUT}/sat-tablet', ('For parents', 'New tablet under the tree? Put a book on it.', (680, 537), (W - 740, 170)), [
    ('The idea', '“Soon, all books may be available online or on handheld devices.”',
     'I wrote that in my book Technology, Reading & Digital Literacy.'),
    ('Tip 1', 'Load a book before the games.', 'Make a story one of the first things on the new screen.'),
    ('Tip 2', 'Borrow from your library.', 'Many public libraries lend e-books free with a library card.'),
    ('Tip 3', 'Read the same book on your device.', 'Then talk about it at dinner.'),
    ('Why it matters', '“One of the most important responsibilities of an educator is helping students catch the desire to read.”',
     'At home, that job is ours, too.'),
], ('Same screen. New story.',
    'My books for parents and teachers are linked in my bio.',
    'Save this • Share with a parent'), gt, (W - 440, 920), (360, 285))
print('done')
