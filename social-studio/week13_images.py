# Week of 2026-12-28 (13th autopilot week, New Year's week). Built 2026-12-14 on Rob's ask to fill the schedule.
from cards import *
import icons15
import os
OUT = '/home/claude/social/out/2026-12-28'
os.makedirs(OUT, exist_ok=True)

exec('\n'.join(l for l in open('/home/claude/social/week8_images.py').read().split('# ---- Mon 10:00')[0].splitlines()
               if not l.startswith(('from cards', 'import icons9', 'OUT ='))))

# ---- Mon 10:00: Interview Files #6, the follow-up email with a better answer (Professional Interview Secrets) ----
em = icons15.second_thought_email()
carousel(f'{OUT}/mon-email', ('Interview Files', 'A candidate emailed me after the interview. He wanted to change one of his answers.',
                              (660, 521), (210, 170), 74), [
    ('After the interview', 'You’ll likely come out thinking “I nailed it” or “I blew it.”',
     'Either way, now is the time to debrief what worked and what didn’t.'),
    ('The email', '“I was thinking about that answer I gave you, and I didn’t really like it at all.”',
     '“I wanted to provide you with a different answer.”'),
    ('What I thought', 'I appreciated this email.', 'It showed me he took a moment to reflect on the interview.'),
    ('A caution', 'Don’t send interviewers pleas to edit your answers.',
     'But if you wish you’d said something different, reaching out can show you took time to reflect.'),
    ('Why it matters', 'Every good educator should have learned about the benefits of reflecting.', ''),
], ('Reflect. Then store it away for the next interview.',
    'More stories and tips from my years of hiring teachers are in my book Professional Interview Secrets.',
    'The book: link in bio'), em, (W - 480, 900), (400, 316))

# ---- Tue 17:52: my deal breaker as an interviewer (Professional Interview Secrets) -> speaking ----
db = icons15.deal_breaker()
carousel(f'{OUT}/tue-dealbreaker', ('My honest take as an interviewer', 'The demo lesson that’s a deal breaker for me.',
                                    (680, 537), (200, 170), 84), [
    ('Ask yourself first', '“Am I giving them an answer they’ve probably already heard 60 or 70 times?”', ''),
    ('Heard it', 'The stoplight method has been around for the last 30 years.',
     'So I guarantee you we won’t be impressed with that answer.'),
    ('The deal breaker', 'A BrainPOP video, then a task card from Teachers Pay Teachers.',
     'You’ve just shown the interviewer absolutely nothing about you as an innovative educator.'),
    ('To be fair', 'None of these tried-and-true strategies are wrong or bad.', 'The point is they are not unique.'),
    ('Instead', 'Knock the interviewer’s socks off. Talk about something you created!', ''),
], ('This is your opportunity to shine.',
    'I share stories like this in my keynotes and school workshops.',
    'Speaking: link in bio'), db, (W - 480, 900), (400, 316))

# ---- Thu 10:00 (New Year's Eve): quote card (Technology, Reading & Digital Literacy) -> books ----
quote_card2(f'{OUT}/thu-knowledge-quote.jpg',
            'We now live in a knowledge economic state, where knowledge is more important than money.',
            'From Technology, Reading & Digital Literacy (ISTE)', highlight={'knowledge'},
            art=icons15.knowledge_vs_money().resize((470, 371)), size=70)

# ---- Fri 10:00 (New Year's Day): AI is here, how should teaching change? -> Teacher Directed AI Prompts ----
ad = icons15.ai_debate()
carousel(f'{OUT}/fri-ai', ('New year. Familiar conversation.', 'I remember when the internet was going to replace teachers.',
                           (680, 537), (200, 170), 80), [
    ('Then', 'Then Google search was going to ruin research.',
     'Copy and paste gave students another way to turn someone else’s words into a paper.'),
    ('Now', 'Now AI can produce the whole paper.', 'And we are having familiar conversations again.'),
    ('My take', 'We have to ride the horse in the direction it is heading.',
     'AI is available, students can use it, and I do not see it disappearing.'),
    ('Try this', 'Students write their own argument first. Then AI challenges it.',
     'What would someone who disagrees say? Which claim needs more evidence?'),
    ('Success looks like', 'A student who examined AI’s suggestions, disagreed with most of them, and could explain why.',
     'That is a debate.'),
], ('The teacher decides what students need to learn.',
    'My Teacher Directed AI Prompts Across Subjects: six complete prompts and 36 subject adaptations.',
    'Get the prompts: link in bio'), ad, (W - 480, 900), (400, 316))

# ---- Sat 10:22: parents, one reading goal for the new year (Technology, Reading & Digital Literacy) ----
ry = icons15.reading_year()
carousel(f'{OUT}/sat-goal', ('For parents', 'One New Year’s goal for your family: a reading streak.', (680, 537), (W - 740, 170)), [
    ('Why it matters', '“The reluctant reader jobs of the past may very well be obsolete by the time our students enter the workforce.”',
     'From my book Technology, Reading & Digital Literacy.'),
    ('Step 1', 'Pick a time, not a page count.', 'Fifteen minutes after dinner beats “read more this year.”'),
    ('Step 2', 'Let them see you read, too.', 'Same couch, same fifteen minutes.'),
    ('Step 3', 'Mark the calendar together.', 'A check for every day you read. Kids love a streak.'),
    ('Step 4', 'Talk about it.', 'Ask what happened in their book. Then tell them what happened in yours.'),
], ('Small, every day, together.',
    'My books for parents and teachers are linked in my bio.',
    'Save this • Share with a parent'), ry, (W - 440, 920), (360, 285))
print('done')
