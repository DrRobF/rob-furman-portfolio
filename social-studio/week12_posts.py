# Week of 2026-12-21 captions and post plan (built 2026-12-10). Scheduled LIVE in Metricool (standing approval, Rob 2026-11-30).
# Christmas week: Thu Dec 24 and Fri Dec 25 main posts at 10:00 AM.
import json
MON = '2026-12-21'
B = f'https://www.drrobfurman.com/social/{MON}/'
S = 'https://www.drrobfurman.com'
TZ = 'America/New_York'
U = lambda url, day, src='social': f"{url}{'&' if '?' in url else '?'}utm_source={src}&utm_campaign=wk{MON}-{day}"
PUB, SIM, SPEAK = S + '/publications', S + '/human-equation-suite/leadership-sim', S + '/speaking'
URB, PAIK = S + '/human-equation-suite/urban-student-sim', S + '/resources/principal-ai-starter-kit'
VIC = 'https://askvic.ai/'

days = [
 dict(day='Mon Dec 21', date='2026-12-21', time='10:00', cta='Books (Professional Interview Secrets)', label='Interview Files #5: the candidates who did their homework (carousel)',
      title='He Clearly Looked Me Up Before the Interview',
      kind='carousel', media=[f'mon-homework-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="One teacher candidate had clearly looked me up before the interview. \U0001F50E\n\nHe'd learned I was into literacy and technology. So when I asked a question about technology, he led his answer with: \"I know you're into technology, so I know you'll appreciate this new app I found…\"\n\nIt showed me he did his homework. And it was a good way to connect.\n\nSwipe for the line another candidate used, and the tip. \U0001F449\n\nTeachers on the job hunt: what do you research before an interview? \U0001F447\n\nMore stories from my years of hiring teachers are in my book Professional Interview Secrets. Link in bio.\n\n#teacherinterview #newteacher #studentteacher #teacherjobs #teachersoftiktok #teachertok",
      first_comment="Professional Interview Secrets and my other books: " + U(PUB, 'mon')),
 dict(day='Mon Dec 21', date='2026-12-21', time='17:52', cta='VIC tool', label='Video: Pennsylvania state fish, a real problem (VIC lesson planner)', song='Already Won',
      kind='video', media=['mon-trout-m.mp4'], cover='mon-trout-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='A Real Problem Beats a Worksheet',
      text="\"Students used Google Scholar to ensure a healthy habitat for Pennsylvania state fish.\" \U0001F41F\n\nThat's from my book The Future Ready Challenge. That's not a worksheet. That's a real problem.\n\nTeachers: what real problem could your students solve this year? \U0001F447\n\nGive VIC your standard and the problem. It drafts a lesson built around it. You review it, you change it, and it's still your lesson.\n\nFree for teachers: askvic.ai (link in bio)\n\n#teachersoftiktok #teachertok #lessonplanning #scienceteacher #teachersofinstagram #edtech",
      first_comment="Try VIC's free lesson planner: " + U(VIC, 'mon')),
 dict(day='Tue Dec 22', date='2026-12-22', time='17:52', cta='Speaking', label='I asked a Disney recruiter how he picks (carousel)',
      title='I Asked a Recruiter How He Picks From Thousands',
      kind='carousel', media=[f'tue-standout-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="I asked a Disney recruiter how he picks from thousands of applications. \U0001F4CB\n\nHis answer: \"Without a doubt, it all comes down to finding those applicants who display leadership qualities, which is often achieved through volunteer efforts.\"\n\nHiring teachers is no different. Swipe for the difference between volunteering that's good and volunteering that gets you noticed. \U0001F449\n\nFuture teachers: what's one project you led from start to finish? \U0001F447\n\nI share stories like this in my keynotes and school workshops. Link in bio.\n\n#studentteacher #futureteacher #educationmajor #teacherinterview #teachersoftiktok #teachertok",
      first_comment="Keynotes and school workshops: " + U(SPEAK, 'tue') + "\n\nMore interview stories and tips are in my book Professional Interview Secrets: " + U(PUB, 'tue')),
 dict(day='Wed Dec 23', date='2026-12-23', time='17:52', cta='H.E.L.P. tool', label='Video: urban student sim, "Don\'t you want to hear why?" (City Streets ch. 8)', song="You're Safe Now",
      kind='video', media=['wed-why-m.mp4'], cover='wed-why-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title="Don't You Want to Hear Why?",
      text="\"Yo! Don't you want to hear why I shoved him?\" \U0001F5E3️\n\nThat's Adam, a seventh grader, in gym class. The security guard's answer: \"It isn't my job to figure out what happened.\"\n\nNo one listened. Adam ended up in In School Suspension. Once again his needs fell on deaf ears.\n\nWe cannot afford to become numb or immune to what our students are trying to tell us.\n\nTeachers and leaders: when a kid says \"listen,\" what's your first move? \U0001F447\n\nWalk Adam's whole school day in A Day in the Life of an Urban Student, a free simulation in my H.E.L.P. suite. Made for staff meetings and PD. Link in bio.\n\n#urbaneducation #studentvoice #schoolleadership #teachersoftiktok #teachertok #teachersofinstagram",
      first_comment="Try the free simulation: " + U(URB, 'wed') + "\n\nAdam's story comes from my book From City Streets to The Classroom: " + U(PUB, 'wed')),
 dict(day='Thu Dec 24', date='2026-12-24', time='10:00', cta='Paid product (Principal AI Starter Kit)', label='Quote card: fall behind on technology (debate, Christmas Eve)',
      title='Can the Adults Catch Up, Too?',
      kind='image', media=['thu-catchup-quote.jpg'], networks=['instagram', 'tiktok', 'facebook'],
      text="\"Once they fall behind on the latest technologies, the learning curve will make it difficult to catch up.\" \U0001F4BB\n\nI wrote that in The Future Ready Challenge. A lot of kids will unwrap new tech tomorrow.\n\nHere's the debate: does it apply to the adults in the building, too? Agree or disagree? Tell me below \U0001F447\n\nPrincipals: if AI is on your list for January, my Principal AI Starter Kit gives you one workflow to start with, 24 prompts, and a 30-day plan, with privacy and judgment intact. Link in bio.\n\n#principallife #schoolleadership #aiineducation #edtech #futureready #teachertok",
      first_comment="The Principal AI Starter Kit: " + U(PAIK, 'thu') + "\n\nThe Future Ready Challenge and my other books: " + U(PUB, 'thu')),
 dict(day='Fri Dec 25', date='2026-12-25', time='10:00', cta='Books (From City Streets to The Classroom)', label='Christmas Day: instill hope in a child (carousel; video on YouTube)', song='Better In The Quiet',
      title='The Best Way to Fight Hopelessness', kind='carousel', media=[f'fri-hope-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="Merry Christmas. \U0001F384\n\nIn my book From City Streets to The Classroom, I wrote: \"The best way to fight hopelessness is to instill hope in a child.\"\n\nSwipe for the four kinds of hope I believe every child deserves. \U0001F449\n\nTeachers: tell me about a student you're rooting for in the new year. ❤️\n\nThe whole story is in my book. Link in bio.\n\n#teachersofinstagram #teachertok #teachersoftiktok #urbaneducation #christmas #education",
      first_comment="From City Streets to The Classroom and my other books: " + U(PUB, 'fri'),
      youtube=dict(media=['fri-hope-m.mp4'], cover='fri-hope-cover.jpg', title='The Best Way to Fight Hopelessness',
                   text="\"The best way to fight hopelessness is to instill hope in a child.\" From my book From City Streets to The Classroom. Merry Christmas to every adult who gives a child hope.\n\nThe book: " + U(PUB, 'fri', 'youtube') + "\n\n#teachers #education #urbaneducation")),
 dict(day='Sat Dec 26', date='2026-12-26', time='10:22', cta='Books', label='Parents: new tablet under the tree? Put a book on it (carousel)',
      title='New Tablet? Put a Book on It',
      kind='carousel', media=[f'sat-tablet-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="New tablet under the tree? Put a book on it. \U0001F381\U0001F4DA\n\nIn my book Technology, Reading & Digital Literacy I wrote: \"Soon, all books may be available online or on handheld devices.\"\n\nSo before the games take over the new screen, swipe for 3 easy ways to make it a reading device, too. Save this, and share it with a parent who needs it. ❤️\n\nMy books for parents and teachers: link in bio.\n\n#parentingtips #reluctantreaders #raisingreaders #ebooks #literacy #momsofinstagram",
      first_comment="Technology, Reading & Digital Literacy and my other books: " + U(PUB, 'sat')),
 dict(day='Sun Dec 27', date='2026-12-27', time='17:52', cta='Speaking', label='Video quote: futurists, start making changes now (headshot-gray photo)', song='One More Year of Light',
      kind='video', media=['sun-futurists-m.mp4'], cover='sun-futurists-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='Start Making Changes Now',
      text="\"Futurists realize if we don't start making changes now we are going to start losing the next generation.\"\n\nFrom my book The Future Ready Challenge.\n\nA new year starts this week. What's the one change your school can't wait on? \U0001F447\n\nI bring this message to schools and conferences as a keynote. Speaking: link in bio.\n\n#futureready #schoolleadership #teachersofinstagram #teachertok #newyear #education",
      first_comment="Keynotes and school workshops: " + U(SPEAK, 'sun')),
]

linkedin = [
 dict(day='Mon Dec 21', date='2026-12-21', cta='Books (Professional Interview Secrets)',
      text="Before an interview, do you research the interviewer?\n\nI once had a teacher candidate who had clearly looked me up. He'd learned that I was into literacy and technology. So when he answered a question related to technology, he led with, \"I know you're into technology, so I know you'll appreciate this new app I found…\"\n\nIt was a nice way to show me he did his homework, and a good way to connect.\n\nAnother candidate said, in casual conversation, \"I heard the soccer team did really well this year.\" That told me she was interested in more than landing the job. She was interested in the school and the school district where she was hoping to work.\n\nYou're not looking to show off by rattling off statistics. But some background on the district, the community, and even your interviewer helps you strategize your answers.\n\nPrincipals: what's the best sign you've seen that a candidate did their homework on your school?\n\n#TeacherInterview #Hiring #SchoolLeadership #Education",
      first_comment="More stories and tips like this are in my book Professional Interview Secrets: " + U(PUB, 'mon-li', 'linkedin')),
 dict(day='Tue Dec 22', date='2026-12-22', cta='Speaking',
      text="I once asked a Disney recruiter, \"I'm sure you receive thousands of applications. How do you find a way to separate them?\"\n\nHe said, \"Without a doubt, it all comes down to finding those applicants who display leadership qualities, which is often achieved through volunteer efforts.\"\n\nHiring teachers isn't that different. If I'm looking at 500 resumes, it seems like everyone has a dual certification and a 3.5 GPA or better.\n\nHanding out water at a charity relay race is good. Serving on the committee that planned and organized the relay is even better, because it shows you took the initiative to enter into a project and see it through to completion.\n\nTo every future teacher: volunteering shows you're ready and willing to go the extra mile, which is exactly what we're looking for in an exceptional educator.\n\nHiring managers: what on a resume makes you stop and read it twice?\n\n#TeacherHiring #FutureTeachers #Leadership #Education",
      first_comment="I share stories like this in my keynotes and school workshops: " + U(SPEAK, 'tue-li', 'linkedin')),
 dict(day='Wed Dec 23', date='2026-12-23', cta='H.E.L.P. tool',
      text="In my book From City Streets to The Classroom, Adam, a seventh grader, shoves another boy in the kickball line during gym.\n\nHe yells to the security guard, \"Don't you want to hear why I shoved him?\"\n\nThe answer: \"It isn't my job to figure out what happened. Tell the principal what you have to say.\"\n\nThe principal is too busy. Adam is sent to In School Suspension. Once again, his needs fall on deaf ears.\n\nI wrote that one of the biggest problems in urban education is that students have no voice, and even when they try to use their voice, no one is listening.\n\n\"We cannot afford to become numb or immune to what our students are trying to tell us.\"\n\nI also suggested something simple: a time out space in lieu of detention, where students can take a deep breath and write down their feelings and an explanation. It might give the adults a look inside the minds of their students.\n\nSchool leaders: in your building, who is the adult a student can tell \"why\" to?\n\n#UrbanEducation #StudentVoice #SchoolLeadership #Education",
      first_comment="Walk Adam's whole school day in my free simulation, A Day in the Life of an Urban Student: " + U(URB, 'wed-li', 'linkedin') + "\n\nThe book: " + U(PUB, 'wed-li', 'linkedin')),
 dict(day='Thu Dec 24', date='2026-12-24', cta='Books (Professional Interview Secrets)',
      text="If you interviewed for a teaching job this fall and you're spending this break waiting for a call, this one's for you.\n\nMy dad, a principal, gave me some solid advice a long time ago, and it gave me real comfort. He said that once you leave your first-round interview and you've given your all, you must be satisfied and let it go.\n\nSchool hiring timelines can, and often do, change countless times. Many schools will let you know if you didn't get the position. Many others won't. You'll simply drive yourself crazy waiting for that call or email.\n\nSo feel good knowing you gave them your best. Then let it go, and enjoy the holiday.\n\nI dedicated my interview book to my dad with this quote: \"My father didn't tell me how to live. He lived and let me watch him do it.\" (Clarence Budington Kelland)\n\nWhose advice do you still hear in your head?\n\n#TeacherInterview #Leadership #Education #Principals",
      first_comment="More interview advice is in my book Professional Interview Secrets: " + U(PUB, 'thu-li', 'linkedin')),
 dict(day='Fri Dec 25', date='2026-12-25', cta='Books (From City Streets to The Classroom)',
      text="Merry Christmas.\n\nIn my book From City Streets to The Classroom, I wrote:\n\n\"The best way to fight hopelessness is to instill hope in a child:\nHope for a bright future\nHope that someone cares\nHope that they can become someone someday\nHope that they can break out of the cycle of hopelessness.\"\n\nI asked readers to imagine a school day filled with engaging learning activities and supported by caring adults.\n\nTo every teacher, principal, secretary, custodian, bus driver and cafeteria worker who gives a child that kind of day: thank you. Our kids are depending on us, and you show up.\n\nWho was the adult who gave you hope when you were a kid?\n\n#Education #Teachers #SchoolLeadership #UrbanEducation",
      first_comment="From City Streets to The Classroom: " + U(PUB, 'fri-li', 'linkedin')),
]

tb = [  # Threads + Bluesky, <= 300 chars, one a day
 ('2026-12-21T18:30', 'mon-homework-1.jpg', "A teacher candidate had clearly looked me up: \"I know you're into technology, so I know you'll appreciate this new app I found…\" Another said, \"I heard the soccer team did really well this year.\" Both did their homework. Do you? #EduSky"),
 ('2026-12-22T18:30', 'tue-standout-1.jpg', "I asked a Disney recruiter how he separates thousands of applications: \"It all comes down to finding those applicants who display leadership qualities.\" Handing out water at the relay is good. Planning the relay is better. #EduSky"),
 ('2026-12-23T18:30', 'wed-why-cover.jpg', "\"Yo! Don't you want to hear why I shoved him?\" \"It isn't my job to figure out what happened.\" We cannot afford to become numb or immune to what our students are trying to tell us. #EduSky"),
 ('2026-12-24T11:30', 'thu-catchup-quote.jpg', "\"Once they fall behind on the latest technologies, the learning curve will make it difficult to catch up.\" From my book The Future Ready Challenge. Does that apply to the adults in the building, too? #EduSky"),
 ('2026-12-25T11:30', 'fri-hope-1.jpg', "Merry Christmas. \"The best way to fight hopelessness is to instill hope in a child.\" Hope for a bright future. Hope that someone cares. Hope that they can become someone someday. From my book From City Streets to The Classroom. #EduSky"),
 ('2026-12-26T11:30', 'sat-tablet-1.jpg', "Parents: new tablet under the tree? Put a book on it before the games. Borrow e-books from your library. Read the same book on your device and talk about it at dinner. Same screen, new story. #EduSky"),
 ('2026-12-27T18:30', 'sun-futurists-cover.jpg', "\"Futurists realize if we don't start making changes now we are going to start losing the next generation.\" From The Future Ready Challenge. A new year starts this week. What change can't wait? #EduSky"),
]
P_R, P_L, P_C, P_T = '271482752476916644', '271482752476917455', '271482752476917457', '271482752476917458'  # Reluctant Readers, School Leadership, Classroom Ideas, Free Teacher Tools
pins = [  # (when, image, board, title, description, link)
 ('2026-12-21T09:15', 'mon-homework-1.jpg', P_L, 'Teacher interview tip: do your homework on the school', "Two candidates who researched the school, and the interviewer, before the interview. From my book Professional Interview Secrets.", PUB),
 ('2026-12-22T09:15', 'tue-standout-1.jpg', P_L, 'How to stand out as a teacher candidate', "A recruiter's answer on separating thousands of applications, and what it means for future teachers.", SPEAK),
 ('2026-12-23T09:15', 'wed-why-cover.jpg', P_T, 'A free urban student simulation for staff PD', "Walk one seventh grader's whole school day. Made for staff meetings and PD. Free in the H.E.L.P. suite.", URB),
 ('2026-12-24T09:15', 'thu-catchup-quote.jpg', P_C, 'Fall behind on technology and it is hard to catch up', "A quote from my book The Future Ready Challenge. Does it apply to the adults, too?", PAIK),
 ('2026-12-25T09:15', 'fri-hope-1.jpg', P_C, 'The best way to fight hopelessness is to instill hope', "From my book From City Streets to The Classroom.", PUB),
 ('2026-12-26T09:15', 'sat-tablet-1.jpg', P_R, 'New tablet? Make it a reading device', "3 easy ways to put books on a new holiday tablet. From Technology, Reading & Digital Literacy.", PUB),
 ('2026-12-27T09:15', 'mon-trout-cover.jpg', P_T, 'Teach with a real problem: free VIC lesson planner', "Free VIC lesson planner: give it your standard and a real-world problem, and it drafts a lesson built around it.", VIC),
]

def base(dt, text, media, providers, first=''):
    return dict(draft=False, autoPublish=True, text=text, firstCommentText=first, media=media, providers=[{'network': n} for n in providers],
                publicationDate={'dateTime': dt + ':00', 'timezone': TZ}, shortener=False, descendants=[], smartLinkData={'ids': []})


posts = []
for d in days:
    dt = f"{d['date']}T{d['time']}"
    info = base(dt, d['text'], [B + m for m in d['media']], d['networks'], d['first_comment'])
    vid = d['kind'] == 'video'
    info['instagramData'] = {'type': 'REEL' if vid else 'POST'}
    info['tiktokData'] = {'autoAddMusic': not vid, 'privacyOption': 'PUBLIC_TO_EVERYONE', 'title': d['title'][:90]}
    info['facebookData'] = {'type': 'REEL', 'title': d['title']} if vid else {'type': 'POST'}
    if 'youtube' in d['networks']:
        info['youtubeData'] = {'title': d['title'], 'type': 'short', 'privacy': 'public', 'madeForKids': False, 'category': 'EDUCATION'}
    if vid:
        info['videoThumbnailUrl'] = B + d['cover']
    posts.append((f"{d['day']} {d['time']} {d['label']}", dt, info))
    if isinstance(d.get('youtube'), dict):
        y = d['youtube']
        yi = base(dt, y['text'], [B + m for m in y['media']], ['youtube'])
        yi['youtubeData'] = {'title': y['title'], 'type': 'short', 'privacy': 'public', 'madeForKids': False, 'category': 'EDUCATION'}
        yi['videoThumbnailUrl'] = B + y['cover']
        posts.append((f"{d['day']} {d['time']} video (YouTube only)", dt, yi))
for l in linkedin:
    dt = f"{l['date']}T12:30"
    li = base(dt, l['text'], [], ['linkedin'], l['first_comment'])
    if 'poll' in l:
        assert len(l['poll']['question']) <= 140 and all(len(o) <= 30 for o in l['poll']['options'])
        li['linkedinData'] = {'type': 'poll', 'previewIncluded': False, 'poll': {'question': l['poll']['question'],
                              'options': [{'text': o} for o in l['poll']['options']], 'settings': {'duration': 'THREE_DAYS'}}}
    else:
        li['linkedinData'] = {'type': 'post', 'previewIncluded': False}
    posts.append((f"{l['day']} 12:30 LinkedIn", dt, li))
for when, img, text in tb:
    assert len(text) <= 300, (when, len(text))
    i = base(when, text, [B + img], ['threads', 'bluesky'])
    i['threadsData'] = {}; i['blueskyData'] = {'postLanguages': ['en']}
    posts.append((f"{when} Threads+Bluesky", when, i))
for when, img, board, title, desc, link in pins:
    assert len(title) <= 100
    i = base(when, desc, [B + img], ['pinterest'])
    i['pinterestData'] = {'boardId': board, 'pinTitle': title, 'pinLink': U(link, 'pin-' + img[:-4], 'pinterest'), 'pinNewFormat': True}
    posts.append((f"{when} Pinterest: {title}", when, i))
for p in posts:
    assert '—' not in p[2]['text'] and '—' not in p[2].get('firstCommentText', ''), p[0]
json.dump(dict(base=B, days=days, linkedin=linkedin, threads_bluesky=tb, pins=pins), open('/home/claude/social/week12_posts.json', 'w'), indent=1, ensure_ascii=False)
json.dump(posts, open('/home/claude/social/week12_metricool.json', 'w'), indent=0, ensure_ascii=False)
print(len(posts), 'posts; max tb', max(len(t[2]) for t in tb))
for p in posts: print(p[0][:90])
