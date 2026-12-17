# Week of 2027-01-04 (14th autopilot week). Built 2026-12-17. Friday (risers) was already scheduled 2026-12-14.
from cards import *
import icons16
import os, shutil
OUT = '/home/claude/social/out/2027-01-04'
os.makedirs(OUT, exist_ok=True)

exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))

# ---- Mon 10:00: Interview Files #7, a teacher is a million-dollar investment (Professional Interview Secrets) ----
ri = icons16.resume_investment()
carousel(f'{OUT}/mon-million', ('Interview Files', 'In one year, I read over 1,000 resumes. Here’s how I see your interview.',
                                (660, 521), (210, 170), 74), [
    ('The numbers', 'Over 1,000 resumes. 100 first-round interviews.',
     'All to find the right people for five positions in our school district.'),
    ('From my side of the table', 'A teacher is a million-dollar investment.', ''),
    ('The math', 'Salary plus benefits, multiplied by 30 to 35 years of service.',
     'The school district is taking a million-dollar gamble.'),
    ('When we get it right', 'We hire the best person for the job.', 'Then that gamble becomes a sound investment.'),
    ('So', 'Convince a school district to take a million-dollar gamble on you.',
     'Show up prepared, excited, and ready to show them your best.'),
], ('One resume out of 1,000? Show your uniqueness.',
    'More stories and tips from my years of hiring teachers are in my book Professional Interview Secrets.',
    'The book: link in bio'), ri, (W - 480, 900), (400, 316))

# ---- Tue 17:52: answer from the students' point of view (Professional Interview Secrets) -> speaking ----
sp = icons16.student_pov()
carousel(f'{OUT}/tue-pov', ('My favorite interview tip', 'How to share your strengths without sounding arrogant.',
                            (660, 521), (210, 170), 80), [
    ('The worry', 'How do I talk about my good qualities without coming off as arrogant?',
     'Answer every question based on the students’ experiences.'),
    ('The example from my book', '“I’ve got this stoplight method that really seems to work for me.”',
     'This answer is all about you.'),
    ('Instead', '“We use this process called the stoplight method, which allows the kids to see where they are.”',
     '“It really allows them to manage their behavior.”'),
    ('Same point', 'Same answer. Now it’s student-centered.', 'And more appealing to the interviewer. It works with any strategy you bring.'),
    ('Your demo lesson too', 'Talk about it from the students’ point of view.', '“The kids really enjoyed this lesson because…”'),
], ('An interview is a long conversation. Enjoy it!',
    'I share stories like this in my keynotes and school workshops.',
    'Speaking: link in bio'), sp, (W - 480, 900), (400, 316))

# ---- Thu 17:52: quote card (Technology, Reading & Digital Literacy, row 183), already rendered 12-14 and hosted ----
shutil.copy('/home/claude/rob-furman-portfolio/public/social/2026-12-28/thu-knowledge-quote.jpg', f'{OUT}/thu-knowledge-quote.jpg')

# ---- Sat 10:22: parents, show them what exists (Technology, Reading & Digital Literacy rows 184, 182) ----
nb = icons16.new_books_door()
carousel(f'{OUT}/sat-exists', ('For parents', 'You can’t be interested in something you don’t even know exists.', (680, 537), (W - 740, 170), 78), [
    ('From my book', '“We can’t expect our children to develop a love of reading if we don’t provide them with inspiration for doing so.”',
     'From Technology, Reading & Digital Literacy.'),
    ('Idea 1', 'Get them a library card this January.', 'Let them pick the shelf. You just follow.'),
    ('Idea 2', 'Find a new series by an author they already like.', 'One they don’t know exists yet.'),
    ('Idea 3', 'Read the first chapter out loud together.', 'Then stop. Let them want the rest.'),
    ('Idea 4', 'Show them the new book you’re excited about, too.', 'Excitement is contagious.'),
], ('Show them what’s out there.',
    'My books for parents and teachers are linked in my bio.',
    'Save this • Share with a parent'), nb, (W - 440, 920), (360, 285))
print('done')
