# Week of 2027-01-11 (15th autopilot week). Built 2026-12-24.
from cards import *
import icons17
import os
OUT = '/home/claude/social/out/2027-01-11'
os.makedirs(OUT, exist_ok=True)

exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))

# ---- Mon 10:00: Interview Files #8, never say "If I had more time..." (Professional Interview Secrets) ----
cp = icons17.clock_page()
carousel(f'{OUT}/mon-moretime', ('Interview Files', 'Five words that hurt you after a demo lesson: “If I had more time…”',
                                 (640, 505), (220, 170), 74), [
    ('After the demo lesson', 'The interviewer will likely ask you to reflect on the lesson.',
     'Now is your time to give honest answers about what worked and what didn’t.'),
    ('Never say', '“If I had more time, I would have added…”', ''),
    ('Instead', 'Hand the interviewer something written.',
     'Extension activities, or a project you would use to go with the lesson.'),
    ('Why it works', 'You go from saying what you could have done…',
     '…to demonstrating what should be done. That shows you’re willing to go the extra mile.'),
    ('One more', 'Real students in the room? Introduce yourself and ask their names before you start.',
     'Show real interest in the students.'),
], ('Don’t tell them. Show them.',
    'More tips from my years of hiring teachers are in my book Professional Interview Secrets.',
    'The book: link in bio'), cp, (W - 480, 900), (400, 316))

# ---- Tue 17:52: the textbook is not the curriculum (Rob's own view) -> speaking ----
bm = icons17.book_map()
carousel(f'{OUT}/tue-textbook', ('A principal’s honest take', 'The textbook is not the curriculum.',
                                 (700, 553), (190, 160), 88), [
    ('The textbook', 'It’s a resource.', 'One of many.'),
    ('The curriculum', 'It’s the standards.', 'Sequenced through your school’s own curriculum maps.'),
    ('Your job', 'Pick the resource that fits the benchmark you’re teaching.', 'Sometimes that’s the book. Sometimes it isn’t.'),
    ('The trap', 'Treat the book as the curriculum and you end up following it…', '…instead of actually teaching.'),
    ('The test', 'If the book disappeared tomorrow, could you still teach the standard?', ''),
], ('Teach the standard. Choose the resource.',
    'I bring this conversation to schools in my keynotes and staff workshops.',
    'Speaking: link in bio'), bm, (W - 480, 900), (400, 316))

# ---- Thu 17:52: quote card (The Future Ready Challenge, row 11) -> books ----
quote_card2(f'{OUT}/thu-literacy-quote.jpg',
            'Digital literacy is the ability to use current and future technologies and to understand what technologies we will use to accomplish which tasks.',
            'From The Future Ready Challenge (ISTE)', highlight={'which', 'tasks.'},
            art=icons17.toolbox().resize((470, 371)), size=62)

# ---- Fri 17:52: Difficult Conversations Prep Kit (paid product) ----
cm = icons17.conversation_map()
carousel(f'{OUT}/fri-convo', ('School leaders', 'A tense parent meeting is on your calendar. Do these 4 things first.',
                              (660, 521), (210, 160), 76), [
    ('1', 'Take a five-minute reset.', 'Walk in steady, not reactive.'),
    ('2', 'Separate facts from assumptions.', 'What do you actually know? What are you guessing?'),
    ('3', 'Decide what must be said.', 'Before the meeting, not in the middle of it.'),
    ('4', 'Plan a responsible next step.', 'Every hard conversation should end with one.'),
    ('Prepare. Don’t script.', 'A script is something you read at someone.', 'Preparation keeps the human connection.'),
], ('Difficult Conversations Prep Kit',
    'An 11-page printable PDF and editable Word version: the Five-Minute Reset, a Facts Before Friction worksheet, a five-step Conversation Map, three school scenarios and an after-meeting debrief.',
    'Get the kit: link in bio'), cm, (W - 480, 960), (400, 316))

# ---- Sat 10:22: parents, turn your reader into a writer (Technology, Reading & Digital Literacy) ----
rw = icons17.reader_writer()
carousel(f'{OUT}/sat-writer', ('For parents', 'Reluctant reader? Try making them a writer.', (700, 553), (W - 760, 160)), [
    ('From my book', '“Technology has taken the writing process to the extreme through blogs, forums, and digital publishing.”',
     'From Technology, Reading & Digital Literacy.'),
    ('Idea 1', 'Ask them to write a review of the last book or show they loved.', 'Then send it to a grandparent.'),
    ('Idea 2', 'Have them write the next chapter of their favorite series.', 'Writers read to find out what happens.'),
    ('Idea 3', 'Make a family “book report” slideshow together.', 'Their pick, their slides, your applause.'),
    ('Idea 4', 'Read their writing out loud at dinner.', 'A real audience changes everything.'),
], ('Readers become writers. Writers become readers.',
    'My books for parents and teachers are linked in my bio.',
    'Save this • Share with a parent'), rw, (W - 440, 920), (360, 285))
print('done')
