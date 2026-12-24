# Week of 2027-01-11 posts (15th autopilot week). Built 2026-12-24. Plus the Thu Jan 7 horse-story swap.
import json
BASE = 'https://www.drrobfurman.com/social/2027-01-11/'
U = lambda path, src, camp: f'https://www.drrobfurman.com{path}?utm_source={src}&utm_campaign=wk2027-01-11-{camp}'
TT = '#teachersoftiktok #teachertok'

days = [
    dict(day='Mon Jan 11', date='2027-01-11', time='10:00', cta='Books (Professional Interview Secrets)',
         label='Interview Files #8: never say "If I had more time…" (carousel)', kind='carousel',
         title='Never Say "If I Had More Time"', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'mon-moretime-{i}.jpg' for i in range(1, 8)],
         text="Five words that hurt you after a demo lesson: \"If I had more time…\" ⏰\n\n"
              "After your demo lesson, the interviewer will likely ask you to reflect. Be honest about what worked and what didn't.\n\n"
              "But never say \"If I had more time, I would have added…\" Swipe for what to do instead. 👉\n\n"
              "Teachers on the job hunt: what's in your demo lesson folder? 👇\n\n"
              "More tips from my years of hiring teachers are in my book Professional Interview Secrets. Link in bio.\n\n"
              f"#teacherinterview #demolesson #newteacher #studentteacher {TT}",
         first_comment='Professional Interview Secrets and my other books: ' + U('/publications', 'social', 'mon')),
    dict(day='Mon Jan 11', date='2027-01-11', time='17:52', cta='VIC tool', song='Already Won',
         label='Video: project-based learning sparks creativity (VIC lesson planner)', kind='video',
         title='Turn One Unit Into a Project', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
         media=['mon-pbl-m.mp4'], cover='mon-pbl-cover.jpg',
         text="\"Project-based learning engages your students and sparks their creativity.\" 🧱\n\n"
              "That's from my book The Future Ready Challenge. Less worksheet. More building.\n\n"
              "Teachers: what's one unit you could turn into a project this semester? 👇\n\n"
              "Give VIC your standard and ask it to rebuild the lesson as a project. You review it, you change it, and it's still your lesson.\n\n"
              "Free for teachers: askvic.ai (link in bio)\n\n"
              f"{TT} #projectbasedlearning #lessonplanning #teachersofinstagram #edtech",
         first_comment="Try VIC's free lesson planner: https://askvic.ai/?utm_source=social&utm_campaign=wk2027-01-11-mon"),
    dict(day='Tue Jan 12', date='2027-01-12', time='17:52', cta='Speaking',
         label="Carousel: the textbook is not the curriculum (Rob's own view)", kind='carousel',
         title='The Textbook Is Not the Curriculum', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'tue-textbook-{i}.jpg' for i in range(1, 8)],
         text="A principal's honest take: the textbook is not the curriculum. 📘\n\n"
              "The textbook is a resource. The curriculum is the standards, sequenced through your school's curriculum maps. Your job is to pick the resource that fits the benchmark you're teaching.\n\n"
              "Swipe for the one-question test. 👉\n\n"
              "Teachers: if the book disappeared tomorrow, could you still teach the standard? Be honest. 👇\n\n"
              "I bring this conversation to schools in my keynotes and staff workshops. Link in bio.\n\n"
              f"#curriculum #curriculummapping #instructionalcoach #principallife {TT}",
         first_comment='Keynotes and school workshops: ' + U('/speaking', 'social', 'tue')),
    dict(day='Wed Jan 13', date='2027-01-13', time='17:52', cta='H.E.L.P. tool', song='Better In The Quiet',
         label='Video: H.E.L.P. course, Team & Systems Leadership ("Everything routes to you")', kind='video',
         title='Everything Routes to You. What Is the Real Problem?', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
         media=['wed-systems-m.mp4'], cover='wed-systems-cover.jpg',
         text="School leaders: A, B or C? 🧭\n\n"
              "Every urgent issue comes straight to you. Staff wait for your answer before acting. What system weakness is showing?\n\n"
              "A. Decision rights and routines are unclear\nB. Staff lack initiative\nC. You are too available\n\n"
              "Comment your letter. 👇\n\n"
              "This is from Team & Systems Leadership, a free module in my H.E.L.P. course for school leaders. If everything depends on you, the system is fragile. Link in bio.\n\n"
              "#principallife #schoolleadership #assistantprincipal #delegation #teachersofinstagram #teachertok",
         first_comment='Team & Systems Leadership, free in the H.E.L.P. course: ' + U('/human-equation-suite/course/team-systems-leadership', 'social', 'wed')),
    dict(day='Thu Jan 14', date='2027-01-14', time='17:52', cta='Books', label='Quote card: digital literacy is knowing which tech for which task (debate)',
         kind='image', title='Digital Literacy: Which Tool for Which Task?', networks=['instagram', 'tiktok', 'facebook'],
         media=['thu-literacy-quote.jpg'],
         text="\"Digital literacy is the ability to use current and future technologies and to understand what technologies we will use to accomplish which tasks.\" 🧰\n\n"
              "I wrote that in my book The Future Ready Challenge.\n\n"
              "Debate: should students pick the tool for the task, or should the teacher pick it for them? Tell me below 👇\n\n"
              "The Future Ready Challenge and my other books: link in bio.\n\n"
              f"#digitalliteracy #futureready #edtech #teachersofinstagram {TT}",
         first_comment='The Future Ready Challenge and my other books: ' + U('/publications', 'social', 'thu')),
    dict(day='Fri Jan 15', date='2027-01-15', time='17:52', cta='Paid product (Difficult Conversations Prep Kit)',
         label='Carousel: 4 things before a tense parent meeting (Difficult Conversations Prep Kit)', kind='carousel',
         title='Before a Tense Parent Meeting', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'fri-convo-{i}.jpg' for i in range(1, 8)],
         text="A tense parent meeting is on your calendar. Do these 4 things first. 🗂️\n\n"
              "Reset. Separate facts from assumptions. Decide what must be said. Plan a responsible next step.\n\n"
              "Prepare. Don't script. A script is something you read at someone. Swipe for all four. 👉\n\n"
              "School leaders: what do you do in the five minutes before a hard conversation? 👇\n\n"
              "My Difficult Conversations Prep Kit walks you through it, with three school scenarios to practice on. Link in bio.\n\n"
              "#principallife #schoolleadership #assistantprincipal #parentcommunication #teachersofinstagram #teachertok",
         first_comment='Difficult Conversations Prep Kit: ' + U('/resources/difficult-conversations-prep-kit', 'social', 'fri')
                       + '\n\nPractice a parent call free with an AI parent: ' + U('/human-equation-suite/parent-call', 'social', 'fri')),
    dict(day='Sat Jan 16', date='2027-01-16', time='10:22', cta='Books', label='Parents carousel: turn your reluctant reader into a writer',
         kind='carousel', title='Reluctant Reader? Make Them a Writer', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'sat-writer-{i}.jpg' for i in range(1, 8)],
         text="Reluctant reader? Try making them a writer. ✏️📚\n\n"
              "In my book Technology, Reading & Digital Literacy I wrote: \"Technology has taken the writing process to the extreme through blogs, forums, and digital publishing.\"\n\n"
              "Readers become writers. Writers become readers. Swipe for 4 easy ideas. Save this, and share it with a parent who needs it. ❤️\n\n"
              "My books for parents and teachers: link in bio.\n\n"
              "#parentingtips #reluctantreaders #raisingreaders #kidswriting #literacy #momsofinstagram",
         first_comment='Technology, Reading & Digital Literacy and my other books: ' + U('/publications', 'social', 'sat')),
    dict(day='Sun Jan 17', date='2027-01-17', time='17:52', cta='Speaking', song='One More Year of Light',
         label='Video: "If we don\'t use technology to facilitate learning experiences, we aren\'t doing our jobs." (2015 virtual VSTE image)', kind='video',
         title='Technology and Our Jobs', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
         media=['sun-tech-m.mp4'], cover='sun-tech-cover.jpg',
         text="\"If we don't use technology to facilitate learning experiences, we aren't doing our jobs.\" From my book Technology, Reading & Digital Literacy. 💻\n\n"
              "That's a VSTE session from 2015, inside a virtual world.\n\n"
              "What's one learning experience tech made possible in your room? Tell me below. 👇\n\n"
              "I bring this message to schools and conferences as a keynote. Speaking: link in bio.\n\n"
              "#edtech #vste #teachersofinstagram #teachertok #schoolleadership #digitallearning",
         first_comment='Keynotes and school workshops: ' + U('/speaking', 'social', 'sun')),
]

linkedin = [
    dict(date='2027-01-11', story='Interview Files #8: never say "If I had more time"', text=
         "After a demo lesson, I almost always ask the candidate to reflect on it.\n\n"
         "That's the time to give honest answers about what worked and what didn't. But there's one phrase I wish candidates would retire: \"If I had more time, I would have added…\"\n\n"
         "Instead, hand the interviewer something written. Extension activities, or a project you would use to go with the lesson. You can't cover it in 20 minutes, but it shows you thought beyond the lesson.\n\n"
         "Going from saying what you could have done to demonstrating what should be done shows you're willing to go the extra mile.\n\n"
         "One more: if there are real students in the room, introduce yourself and ask their names before you start.\n\n"
         "Principals: what's the demo lesson move that wins you over?\n\n"
         "#TeacherHiring #TeacherInterview #SchoolLeadership #Education",
         first_comment='More tips like this are in my book Professional Interview Secrets: ' + U('/publications', 'linkedin', 'mon-li')),
    dict(date='2027-01-12', story='The textbook is not the curriculum', text=
         "The textbook is not the curriculum.\n\n"
         "The textbook is a resource. The curriculum is the standards, sequenced through your school's own curriculum maps. It's the teacher's job to pick the resources that fit the benchmark being taught. Sometimes that's the book. Sometimes it isn't.\n\n"
         "When we treat the book as the curriculum, we end up following it instead of actually teaching.\n\n"
         "Here's the test I'd offer any teacher: if the book disappeared tomorrow, could you still teach the standard?\n\n"
         "School leaders: how do you help teachers move from following the book to teaching the standard?\n\n"
         "#Curriculum #SchoolLeadership #Teaching #Principals",
         first_comment='I bring this conversation to schools in my keynotes and staff workshops: ' + U('/speaking', 'linkedin', 'tue-li')),
    dict(date='2027-01-13', story='Poll: everything routes to you (H.E.L.P. Team & Systems)', poll=True,
         question='Every urgent issue routes to you. What is the real problem?',
         options=['Unclear decision rights', 'Staff lack initiative', "I'm too available"], text=
         "School leaders, a quick one.\n\n"
         "Every urgent issue is coming directly to you, and staff are waiting for your answer before acting. What system weakness is really showing?\n\n"
         "If everything depends on you, the system is fragile. The fix usually isn't working harder. It's giving people a map for acting before they ask: decision thresholds, owners, and escalation criteria.\n\n"
         "Vote, then tell me in the comments what routine has helped you most.\n\n"
         "#SchoolLeadership #Principals #Delegation #Education",
         first_comment='Team & Systems Leadership is a free module in my H.E.L.P. course for school leaders: ' + U('/human-equation-suite/course/team-systems-leadership', 'linkedin', 'wed-li')),
    dict(date='2027-01-14', story="Dad's riding lesson: give the horse its head", text=
         "My dad grew up a farmer's kid, and he had a saying for everything.\n\n"
         "One of them came from riding: give the horse its head.\n\n"
         "A rider who sends too many messages down the reins confuses the horse. So loosen up. Let the horse make some of the decisions, and you get better results.\n\n"
         "I think about that every time I'm tempted to over-instruct, in a classroom or in a staff meeting. Too many messages down the reins, and people stop moving with confidence.\n\n"
         "Leaders: where could you loosen the reins this month?\n\n"
         "#SchoolLeadership #Leadership #Principals #Education",
         first_comment='I share lessons like these in my keynotes and school workshops: ' + U('/speaking', 'linkedin', 'thu-li')),
    dict(date='2027-01-15', story='Before a tense parent meeting (Difficult Conversations Prep Kit)', text=
         "Before a tense parent meeting, I want four things done.\n\n"
         "1. A five-minute reset, so I walk in steady.\n"
         "2. Facts separated from assumptions. What do I actually know? What am I guessing?\n"
         "3. A decision on what must be said, before the meeting, not in the middle of it.\n"
         "4. A responsible next step, so the conversation ends somewhere.\n\n"
         "Prepare. Don't script. A script is something you read at someone. Preparation keeps the human connection.\n\n"
         "School leaders: what's your routine before a hard conversation?\n\n"
         "#SchoolLeadership #ParentEngagement #Principals #Education",
         first_comment='I turned this into the Difficult Conversations Prep Kit, with three school scenarios to practice on: '
                       + U('/resources/difficult-conversations-prep-kit', 'linkedin', 'fri-li')),
]

threads_bluesky = [
    ('2027-01-11T18:30', 'mon-moretime-1.jpg', "Interview tip: after your demo lesson, never say \"If I had more time, I would have added…\" Hand them something written instead: extension activities or a project. Don't tell them. Show them. #TeacherHiring #EduSky"),
    ('2027-01-12T18:30', 'tue-textbook-1.jpg', "Honest take from a principal: the textbook is not the curriculum. It's a resource. The curriculum is the standards. The test: if the book disappeared tomorrow, could you still teach the standard? #SchoolLeadership #EduSky"),
    ('2027-01-13T18:30', 'wed-systems-cover.jpg', "Every urgent issue routes to you and staff wait for your answer. What's the real problem: unclear decision rights, staff initiative, or you being too available? If everything depends on you, the system is fragile. #EduSky"),
    ('2027-01-14T18:30', 'thu-literacy-quote.jpg', "\"Digital literacy is the ability to use current and future technologies and to understand what technologies we will use to accomplish which tasks.\" From The Future Ready Challenge. Who picks the tool: student or teacher? #EduSky"),
    ('2027-01-15T18:30', 'fri-convo-1.jpg', "Before a tense parent meeting: take a five-minute reset, separate facts from assumptions, decide what must be said, plan a responsible next step. Prepare, don't script. #SchoolLeadership #EduSky"),
    ('2027-01-16T11:30', 'sat-writer-1.jpg', "Parents: reluctant reader? Try making them a writer. A review for grandma, the next chapter of their favorite series, their writing read out loud at dinner. Readers become writers, and writers become readers. #EduSky"),
    ('2027-01-17T18:30', 'sun-tech-cover.jpg', "\"If we don't use technology to facilitate learning experiences, we aren't doing our jobs.\" From my book Technology, Reading & Digital Literacy. What did tech make possible in your room? #EduSky"),
]

P_R, P_L, P_C, P_T = '271482752476916644', '271482752476917455', '271482752476917457', '271482752476917458'
pins = [  # (when, image, board, title, description, link path)
    ('2027-01-11T09:15', 'mon-moretime-1.jpg', P_L, 'Demo lesson interview tip: never say "If I had more time"',
     'What to hand the interviewer instead. From Professional Interview Secrets.', '/publications'),
    ('2027-01-12T09:15', 'tue-textbook-1.jpg', P_C, 'The textbook is not the curriculum',
     'A principal on teaching the standard and choosing the resource.', '/speaking'),
    ('2027-01-13T09:15', 'wed-systems-cover.jpg', P_T, 'Free PD for school leaders: Team & Systems Leadership',
     'When everything routes to you, what is the real problem? A free module in the H.E.L.P. course.', '/human-equation-suite/course/team-systems-leadership'),
    ('2027-01-14T09:15', 'thu-literacy-quote.jpg', P_C, 'What digital literacy really means',
     'A quote from The Future Ready Challenge.', '/publications'),
    ('2027-01-15T09:15', 'fri-convo-1.jpg', P_L, '4 things to do before a tense parent meeting',
     'From the Difficult Conversations Prep Kit for school leaders.', '/resources/difficult-conversations-prep-kit'),
    ('2027-01-16T09:15', 'sat-writer-1.jpg', P_R, 'Reluctant reader? 4 ways to make them a writer',
     'Ideas for parents from Technology, Reading & Digital Literacy.', '/publications'),
    ('2027-01-17T09:15', 'mon-pbl-cover.jpg', P_T, 'Turn a unit into a project: free VIC lesson planner',
     'Give VIC your standard and ask it to rebuild the lesson as a project.', None),
]

# Thu Jan 7 swap (horse story), media in /social/2027-01-04/
swap = dict(
    ig=dict(id=472889678, text="My dad's riding lesson: give the horse its head. 🐴\n\n"
            "A rider who sends too many messages down the reins confuses the horse. So loosen up. Let the horse make some of the decisions, and you get better results.\n\n"
            "It works with kids, too. And with staff. Swipe for the rest. 👉\n\n"
            "Farm kids and riders: who taught you to loosen the reins? Teachers and leaders: where do you over-instruct? 👇\n\n"
            "I share lessons like these in my keynotes and school workshops. Link in bio.\n\n"
            "#horsemanship #farmkid #schoolleadership #principallife #teachersoftiktok #teachertok",
            first_comment='Keynotes and school workshops: https://www.drrobfurman.com/speaking?utm_source=social&utm_campaign=wk2027-01-04-thu-horse'),
    tb=dict(id=472890951, text="My dad's riding lesson: give the horse its head. Send too many messages down the reins and you confuse the horse. Loosen up, let it make some of the decisions, and you get better results. Same with kids. Same with staff. #SchoolLeadership #EduSky"),
    pin=dict(id=472891638, title="My dad's riding lesson: give the horse its head",
             desc='Too many messages down the reins confuse the horse. A lesson for teachers and school leaders.'),
)

if __name__ == '__main__':
    for t in threads_bluesky:
        assert len(t[2]) <= 300, (len(t[2]), t[2])
    assert len(swap['tb']['text']) <= 300, len(swap['tb']['text'])
    json.dump(dict(base=BASE, days=days, linkedin=linkedin, threads_bluesky=threads_bluesky, pins=pins, swap=swap),
              open('/home/claude/social/week15_posts.json', 'w'), indent=1)
    print('ok', [len(t[2]) for t in threads_bluesky], len(swap['tb']['text']))
