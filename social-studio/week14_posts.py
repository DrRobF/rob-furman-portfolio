# Week of 2027-01-04 posts (Fri Jan 8 risers posts were already scheduled 2026-12-14 and are not rebuilt here).
import json
BASE = 'https://www.drrobfurman.com/social/2027-01-04/'
U = lambda path, src, camp: f'https://www.drrobfurman.com{path}?utm_source={src}&utm_campaign=wk2027-01-04-{camp}'
TT = '#teachersoftiktok #teachertok'

days = [
    dict(day='Mon Jan 4', date='2027-01-04', time='10:00', cta='Books (Professional Interview Secrets)',
         label='Interview Files #7: a teacher is a million-dollar investment (carousel)', kind='carousel',
         title='A Teacher Is a Million-Dollar Investment', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'mon-million-{i}.jpg' for i in range(1, 8)],
         text="In one year, I read over 1,000 resumes and held 100 first-round interviews. For five positions. 📄\n\n"
              "So here's how I want every teacher candidate to see the interview, from my side of the table:\n\n"
              "A teacher is a million-dollar investment. Swipe for the math. 👉\n\n"
              "Teachers on the job hunt: what makes YOU the one out of 1,000? 👇\n\n"
              "More stories from my years of hiring teachers are in my book Professional Interview Secrets. Link in bio.\n\n"
              f"#teacherinterview #newteacher #studentteacher #teacherjobs {TT}",
         first_comment='Professional Interview Secrets and my other books: ' + U('/publications', 'social', 'mon')),
    dict(day='Mon Jan 4', date='2027-01-04', time='17:52', cta='VIC tool', song='Low Light',
         label='Video: practice until mastery is achieved (VIC lesson planner)', kind='video',
         title='Practice Until Mastery, Not Until the Grade', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
         media=['mon-mastery-m.mp4'], cover='mon-mastery-cover.jpg',
         text="\"If we don't place a letter or number grade on learning, we can practice until mastery is achieved.\" 🎯\n\n"
              "That's from my book The Future Ready Challenge. Practice until they get it. Not until the grade.\n\n"
              "Teachers: what would your class practice if nothing was graded yet? 👇\n\n"
              "Give VIC your standard and ask for practice rounds that build to mastery. You review it, you change it, and it's still your lesson.\n\n"
              "Free for teachers: askvic.ai (link in bio)\n\n"
              f"{TT} #lessonplanning #mastery #teachersofinstagram #edtech",
         first_comment="Try VIC's free lesson planner: https://askvic.ai/?utm_source=social&utm_campaign=wk2027-01-04-mon"),
    dict(day='Tue Jan 5', date='2027-01-05', time='17:52', cta='Speaking',
         label="Carousel: answer from the students' point of view (Professional Interview Secrets)", kind='carousel',
         title='How to Brag in an Interview Without Sounding Arrogant', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'tue-pov-{i}.jpg' for i in range(1, 8)],
         text="How do you share your strengths in an interview without sounding arrogant? 🎤\n\n"
              "My favorite tip from my years of hiring teachers: answer every question from your students' point of view.\n\n"
              "Same answer. Same point. But now it's student-centered. Swipe for the before and after. 👉\n\n"
              "Teachers: say one thing you do in your classroom, from your students' point of view. 👇\n\n"
              "I share stories like this in my keynotes and school workshops. Link in bio.\n\n"
              f"#teacherinterview #newteacher #studentteacher #studentcentered {TT}",
         first_comment='Keynotes and school workshops: ' + U('/speaking', 'social', 'tue')
                       + '\n\nMore interview tips are in my book Professional Interview Secrets: ' + U('/publications', 'social', 'tue')),
    dict(day='Wed Jan 6', date='2027-01-06', time='17:52', cta='H.E.L.P. tool', song='This Is My Name',
         label='Video: H.E.L.P. course, Human Awareness ("Nobody listens here.")', kind='video',
         title='"Nobody Listens Here." What Do You Hear First?', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
         media=['wed-aware-m.mp4'], cover='wed-aware-cover.jpg',
         text="School leaders: A, B, C or D? 📞\n\n"
              "A parent keeps repeating: \"Nobody listens here.\" What leads your read?\n\n"
              "A. The complaint details\nB. The trust-rupture words\nC. The public optics risk\nD. Your staff's defense\n\n"
              "Comment your letter. 👇\n\n"
              "This is from Human Awareness, a free module in my H.E.L.P. course for school leaders. Pressure changes what humans notice first. Link in bio.\n\n"
              "#principallife #schoolleadership #assistantprincipal #parentcommunication #teachersofinstagram #teachertok",
         first_comment='Human Awareness, free in the H.E.L.P. course: ' + U('/human-equation-suite/course/human-awareness', 'social', 'wed')),
    dict(day='Thu Jan 7', date='2027-01-07', time='17:52', cta='Books', label='Quote card: knowledge is more important than money (debate)',
         kind='image', title='Is Knowledge Worth More Than Money?', networks=['instagram', 'tiktok', 'facebook'],
         media=['thu-knowledge-quote.jpg'],
         text="\"We now live in a knowledge economic state, where knowledge is more important than money.\" 💡\n\n"
              "I wrote that in my book Technology, Reading & Digital Literacy.\n\n"
              "First debate of the new year: agree or disagree? Tell me below 👇\n\n"
              "Technology, Reading & Digital Literacy and my other books: link in bio.\n\n"
              f"#futureready #teachersofinstagram {TT} #education #literacy",
         first_comment='My books for teachers and parents: ' + U('/publications', 'social', 'thu')),
    dict(day='Sat Jan 9', date='2027-01-09', time='10:22', cta='Books', label="Parents carousel: you can't be interested in something you don't know exists",
         kind='carousel', title='New Year, New Books: Show Them What Exists', networks=['instagram', 'tiktok', 'facebook'],
         media=[f'sat-exists-{i}.jpg' for i in range(1, 8)],
         text="You can't be interested in something you don't even know exists. 📚\n\n"
              "In my book Technology, Reading & Digital Literacy I wrote: \"We can't expect our children to develop a love of reading if we don't provide them with inspiration for doing so.\"\n\n"
              "New year, new books. Swipe for 4 ways to show your reader what's out there. Save this, and share it with a parent who needs it. ❤️\n\n"
              "My books for parents and teachers: link in bio.\n\n"
              "#parentingtips #reluctantreaders #raisingreaders #librarycard #literacy #momsofinstagram",
         first_comment='Technology, Reading & Digital Literacy and my other books: ' + U('/publications', 'social', 'sat')),
    dict(day='Sun Jan 10', date='2027-01-10', time='17:52', cta='Speaking', song='Every Version of You',
         label='Video: human creativity is the ultimate economic resource (headshot-blue photo)', kind='video',
         title='Human Creativity Is the Ultimate Resource', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
         media=['sun-creativity-m.mp4'], cover='sun-creativity-cover.jpg',
         text="\"Human creativity is the ultimate economic resource.\" From my book The Future Ready Challenge. 💡\n\n"
              "Where does creativity live in your school day? Tell me below. 👇\n\n"
              "I bring this message to schools and conferences as a keynote. Speaking: link in bio.\n\n"
              "#creativity #futureready #teachersofinstagram #teachertok #schoolleadership #tedx",
         first_comment='Keynotes and school workshops: ' + U('/speaking', 'social', 'sun')),
]

linkedin = [
    dict(date='2027-01-04', story='Interview Files #7: million-dollar investment', text=
         "In one year alone, I analyzed over 1,000 resumes and conducted 100 first-round interviews to find the right people for five positions in our school district.\n\n"
         "So here's how I want every teacher candidate to see the interview, from the administrator's side of the table:\n\n"
         "A teacher is a million-dollar investment.\n\n"
         "Take the salary plus the benefits package and multiply it by 30 to 35 years of service. The district is taking a million-dollar gamble. When we make the right decision and hire the best person for the job, that gamble becomes a sound investment.\n\n"
         "So approach the interview as your opportunity to convince a school district to take a million-dollar gamble on you. Show up prepared, excited, and ready to show them your best. If you're one resume out of 1,000 and one interview out of 100, show your uniqueness, on paper and in person.\n\n"
         "Principals: how does your hiring process honor a decision that big?\n\n"
         "#TeacherHiring #SchoolLeadership #TeacherInterview #Education",
         first_comment='More stories and tips like this are in my book Professional Interview Secrets: ' + U('/publications', 'linkedin', 'mon-li')),
    dict(date='2027-01-05', story="Grandpap: the pig and the data", text=
         "My dad showed pigs at the county fair when he was a kid.\n\n"
         "One year he kept numbers and charts on his pig. All the data. And he got smoked.\n\n"
         "My grandpap, his dad, told him: \"You were so worried about keeping all this data, you forgot to feed the pig.\"\n\n"
         "I think about that a lot as an educator. Data matters. But don't get so caught up in the data that you forget to teach the kids.\n\n"
         "Educators: how do you keep the charts from crowding out the teaching?\n\n"
         "#SchoolLeadership #Education #DataDriven #Principals",
         first_comment='I share lessons like these in my keynotes and school workshops: ' + U('/speaking', 'linkedin', 'tue-li')),
    dict(date='2027-01-06', story="Grandpap: pull the weeds", text=
         "My grandpap taught my dad, and then me, to pull the weeds.\n\n"
         "Weeds aren't just ugly. Let them get out of hand and they will kill an entire garden. They ruin the soil and pull the nutrients away from the good plants, until the good plants starve.\n\n"
         "And don't be fooled. Some weeds are actually pretty. Some even smell good.\n\n"
         "A school works the same way. Let negativity take root and it can pull the nutrients out of a whole staff. Always do what's best for kids. Sometimes that means you have to pull the weeds.\n\n"
         "School leaders: how do you keep negativity from taking root in your building?\n\n"
         "#SchoolLeadership #SchoolCulture #Principals #Education",
         first_comment='Leading under pressure, free for school leaders in my H.E.L.P. course: ' + U('/human-equation-suite/course', 'linkedin', 'wed-li')),
    dict(date='2027-01-07', story="Grandpap: the strawberry stand", text=
         "When I was a kid, my grandpap let me sell strawberries by the side of the road.\n\n"
         "He taught me one trick. Keep a basket of the very best berries under the table. Every time someone buys a basket, add a few of the best ones before you hand it over.\n\n"
         "Always give them a little more than they expected.\n\n"
         "It works in schools, too. With families, with staff, with students: give them a little more than they expected.\n\n"
         "Educators: what's your \"few extra berries\" for the families at your school?\n\n"
         "#SchoolLeadership #FamilyEngagement #Principals #Education",
         first_comment='I share lessons like these in my keynotes and school workshops: ' + U('/speaking', 'linkedin', 'thu-li')),
]

threads_bluesky = [
    ('2027-01-04T18:30', 'mon-million-1.jpg', "In one year I read over 1,000 resumes and held 100 first-round interviews for five jobs. From my side of the table, a teacher is a million-dollar investment: salary plus benefits, times 30 to 35 years. Show them why you're worth it. #EduSky"),
    ('2027-01-05T18:30', 'tue-pov-1.jpg', "Interview tip: answer from your students' point of view. Not \"I've got this stoplight method that works for me.\" Try \"We use the stoplight method, which allows the kids to see where they are.\" Same point, student-centered. #EduSky"),
    ('2027-01-06T18:30', 'wed-aware-cover.jpg', "A parent keeps repeating: \"Nobody listens here.\" What do you hear first: the complaint details, the trust-rupture words, the optics, or your staff's defense? Pressure changes what humans notice first. #EduSky"),
    ('2027-01-07T18:30', 'thu-knowledge-quote.jpg', "\"We now live in a knowledge economic state, where knowledge is more important than money.\" From my book Technology, Reading & Digital Literacy. First debate of the new year: agree or disagree? #EduSky"),
    ('2027-01-09T11:30', 'sat-exists-1.jpg', "Parents: you can't be interested in something you don't even know exists. New year, new books: a library card, a new series by an author they love, a first chapter read out loud. Show them what's out there. #EduSky"),
    ('2027-01-10T18:30', 'sun-creativity-cover.jpg', "\"Human creativity is the ultimate economic resource.\" From my book The Future Ready Challenge. Where does creativity live in your school day? #EduSky"),
]

pins = [
    ('2027-01-04T09:15', 'mon-million-1.jpg', '271482752476917455', 'Teacher interview tip: you are a million-dollar investment',
     'Over 1,000 resumes, 100 interviews, five jobs. How a principal sees your interview. From Professional Interview Secrets.', '/publications', 'pin-mon-million'),
    ('2027-01-05T09:15', 'tue-pov-1.jpg', '271482752476917455', "Interview tip: answer from your students' point of view",
     'How to share your strengths in a teacher interview without sounding arrogant.', '/speaking', 'pin-tue-pov'),
    ('2027-01-06T09:15', 'wed-aware-cover.jpg', '271482752476917458', 'Free PD for school leaders: Human Awareness',
     'When a parent says "Nobody listens here," what do you hear first? A free module in the H.E.L.P. course.', '/human-equation-suite/course/human-awareness', 'pin-wed-aware'),
    ('2027-01-07T09:15', 'thu-knowledge-quote.jpg', '271482752476917457', 'Knowledge is more important than money',
     'A quote from my book Technology, Reading & Digital Literacy.', '/publications', 'pin-thu-knowledge'),
    ('2027-01-09T09:15', 'sat-exists-1.jpg', '271482752476916644', 'New year, new books: 4 ideas for parents',
     "You can't be interested in something you don't even know exists. From Technology, Reading & Digital Literacy.", '/publications', 'pin-sat-exists'),
    ('2027-01-10T09:15', 'mon-mastery-cover.jpg', '271482752476917458', 'Practice until mastery: free VIC lesson planner',
     'Give VIC your standard and ask for practice rounds that build to mastery.', None, 'pin-sun-vic'),
]

if __name__ == '__main__':
    for t in threads_bluesky:
        assert len(t[2]) <= 300, (len(t[2]), t[2])
    json.dump(dict(base=BASE, days=days, linkedin=linkedin, threads_bluesky=threads_bluesky, pins=pins),
              open('/home/claude/social/week14_posts.json', 'w'), indent=1)
    print('ok', [len(t[2]) for t in threads_bluesky])
