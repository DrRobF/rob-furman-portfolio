# Week of 2026-12-14 captions and post plan (built 2026-12-03). Scheduled LIVE in Metricool (standing approval, Rob 2026-11-30).
import json
MON = '2026-12-14'
B = f'https://www.drrobfurman.com/social/{MON}/'
S = 'https://www.drrobfurman.com'
TZ = 'America/New_York'
U = lambda url, day, src='social': f"{url}{'&' if '?' in url else '?'}utm_source={src}&utm_campaign=wk{MON}-{day}"
PUB, SIM, SPEAK = S + '/publications', S + '/human-equation-suite/leadership-sim', S + '/speaking'
WWYD, URB, DCK = S + '/resources/what-would-you-do', S + '/human-equation-suite/urban-student-sim', S + '/resources/difficult-conversations-prep-kit'

days = [
 dict(day='Mon Dec 14', date='2026-12-14', time='10:00', cta='Books (Professional Interview Secrets)', label='Interview Files #4: the over-prepared tech setup (carousel)',
      title='He Spent 15 of His 20 Minutes Setting Up',
      kind='carousel', media=[f'mon-setup-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="A teacher candidate spent 15 of his 20 minutes setting up his technology. \U0001F50C\n\nWe give candidates about 20 minutes to teach a demo lesson, plus a few minutes to set up. He came (over)prepared: a smartboard, a laptop, cables, and more.\n\nHe had five minutes left to teach. Needless to say, it didn't end well.\n\nSwipe for the two things that keep you from ever being him. \U0001F449\n\nTeachers on the job hunt: what's in your demo lesson bag? \U0001F447\n\nMore stories from my years of hiring teachers are in my book Professional Interview Secrets. Link in bio.\n\n#teacherinterview #newteacher #studentteacher #teachersoftiktok #teachertok #teacherjobs",
      first_comment="Professional Interview Secrets and my other books: " + U(PUB, 'mon')),
 dict(day='Mon Dec 14', date='2026-12-14', time='17:52', cta='VIC tool', label='Video: you will find you have wings (VIC lesson planner)', song='This Is My Name',
      kind='video', media=['mon-wings-m.mp4'], cover='mon-wings-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='Instead of the Textbook, Find Your Wings',
      text="\"Instead of the textbook, find current resources on the internet. You will find you have wings.\" ✨\n\nThat's from my book The Future Ready Challenge.\n\nTeachers: what's one unit that needs wings this year? \U0001F447\n\nGive VIC your standard and tell it about your students. It drafts a lesson built for them. You review it, you change it, and it's still your lesson.\n\nFree for teachers: askvic.ai (link in bio)\n\n#teachersoftiktok #teachertok #lessonplanning #teachersofinstagram #edtech #futureready",
      first_comment="Try VIC's free lesson planner: " + U('https://askvic.ai/', 'mon')),
 dict(day='Tue Dec 15', date='2026-12-15', time='17:52', cta='Speaking', label='From my own interviewing days: the SMART answer (carousel)',
      title='Why Should We Hire You? My Answer Was an Acronym',
      kind='carousel', media=[f'tue-smart-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="\"Why should we hire you?\" When I was the one interviewing for jobs, my answer was an acronym. \U0001F393\n\nI laughed and said, \"Cause it's the SMART thing to do!\" Then I spelled it out.\n\nSwipe for all five letters. \U0001F449\n\nI practiced this answer and used it often during my interviewing days, because you can be sure that question is coming.\n\nTeachers and future principals: what's YOUR answer to \"Why should we hire you?\" \U0001F447\n\nI share stories like this in my keynotes and school workshops. Link in bio.\n\n#teacherinterview #assistantprincipal #principallife #newteacher #teachersoftiktok #teachertok",
      first_comment="Keynotes and school workshops: " + U(SPEAK, 'tue') + "\n\nMore interview stories and tips are in my book Professional Interview Secrets: " + U(PUB, 'tue')),
 dict(day='Wed Dec 16', date='2026-12-16', time='17:52', cta='H.E.L.P. tool', label='Video: urban student sim, 5th period science ("We only get to watch")', song='Better Than I Was',
      kind='video', media=['wed-watch-m.mp4'], cover='wed-watch-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='We Only Get to Watch',
      text="\"My stepbrother goes to a suburban school outside the city. He gets to actually do the experiments. We only get to watch.\" \U0001F9EA\n\nThat's Adam, a seventh grader, in 5th period science. His teacher changes the color of water, then tells the class to write what they saw. Adam writes: I saw water change colors.\n\nIf we don't give them the chance to think and to talk to others and defend their opinions, who will?\n\nTeachers: what's one way to put the beakers back in their hands? \U0001F447\n\nWalk Adam's whole school day in A Day in the Life of an Urban Student, a free simulation in my H.E.L.P. suite. Made for staff meetings and PD. Link in bio.\n\n#urbaneducation #scienceteacher #handsonlearning #teachersoftiktok #teachertok #teachersofinstagram",
      first_comment="Try the free simulation: " + U(URB, 'wed') + "\n\nAdam's story comes from my book From City Streets to The Classroom: " + U(PUB, 'wed')),
 dict(day='Thu Dec 17', date='2026-12-17', time='17:52', cta='Books', label='Quote card: assess mastery through real-world usage (debate)',
      title='Real-World Skill or Test?',
      kind='image', media=['thu-mastery-quote.jpg'], networks=['instagram', 'tiktok', 'facebook'],
      text="\"Assess mastery through real-world usage of that skill, as opposed to a flat, test-type assessment.\" \U0001F527\n\nI wrote that in The Future Ready Challenge. Midterms are coming in a lot of schools.\n\nSo, the debate: can a test ever show you real mastery, or do students have to use the skill to prove it? Agree or disagree? Tell me below \U0001F447\n\nThe Future Ready Challenge and my other books: link in bio.\n\n#assessment #futureready #teachersofinstagram #teachertok #teachersoftiktok #education",
      first_comment="My books for teachers and leaders: " + U(PUB, 'thu')),
 dict(day='Fri Dec 18', date='2026-12-18', time='17:52', cta='Paid product (WWYD deck)', label='What would you do? 8 real calls, 8 lessons (series recap carousel; video on YouTube)', song='Saints in the Sunlight',
      title='8 Real Calls From My Years as a Principal', kind='carousel', media=[f'fri-eight-{i}.jpg' for i in range(1, 11)], networks=['instagram', 'tiktok', 'facebook'],
      text="This fall I've shared real calls I made as a principal. Here are 8 of them. Birthday cookies. A \"stupid\" form. A vendor table at the school carnival. \U0001F914\n\nEach one taught me something I still lead by. Swipe for all 8 lessons. \U0001F449\n\nPrincipals and teachers: which one would you have called differently? Tell me below. \U0001F447\n\nAll 12 scenarios, each with what I actually chose, are in my What Would You Do? 12 School Leadership Scenarios deck, built for leadership teams and PD. Link in bio.\n\n#principallife #schoolleadership #assistantprincipal #whatwouldyoudo #teachersofinstagram #teachertok",
      first_comment="The full deck, all 12 scenarios: " + U(WWYD, 'fri') + "\n\nPractice decisions like these free: " + U(SIM, 'fri') + "\n\nFor the hard conversations that follow: my Difficult Conversations Prep Kit: " + U(DCK, 'fri'),
      youtube=dict(media=['fri-eight-m.mp4'], cover='fri-eight-cover.jpg', title='Real Calls I Made as a Principal: 4 Lessons',
                   text="Four real calls I made as a principal, and the lesson each one taught me. Which one would you have called differently? Comment below.\n\nAll 12 scenarios, each with what I actually chose, are in What Would You Do? 12 School Leadership Scenarios: " + U(WWYD, 'fri', 'youtube') + "\n\n#principal #schoolleadership #whatwouldyoudo")),
 dict(day='Sat Dec 19', date='2026-12-19', time='10:22', cta='Books', label='Parents: turn the family group chat into a book club (winter break carousel)',
      title='Turn the Family Group Chat Into a Book Club',
      kind='carousel', media=[f'sat-chat-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="Winter break idea: turn the family group chat into a book club. \U0001F4F1\U0001F4DA\n\nIn my book Technology, Reading & Digital Literacy I wrote: \"Technology can help students form meaningful connections to make communication stronger, clearer, and wider.\"\n\nSo use the screen they already love. Swipe for 3 easy ways to give your reader an audience this break. Save this, and share it with a parent who needs it. ❤️\n\nMy books for parents and teachers: link in bio.\n\n#parentingtips #reluctantreaders #raisingreaders #winterbreak #literacy #momsofinstagram",
      first_comment="Technology, Reading & Digital Literacy and my other books: " + U(PUB, 'sat')),
 dict(day='Sun Dec 20', date='2026-12-20', time='17:52', cta='Speaking', label='Video quote: student scholars go beyond us (TEDxUMD stage photo)', song='Every Version of You',
      kind='video', media=['sun-beyond-m.mp4'], cover='sun-beyond-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='Student Scholars Go Beyond Us',
      text="\"Student scholars go beyond us to become experts in a topic that may not even exist yet!\"\n\nFrom my book The Future Ready Challenge.\n\nTeachers: when did a student become the expert in your room? \U0001F447\n\nI bring this message to schools and conferences as a keynote. Speaking: link in bio.\n\n#futureready #teachersofinstagram #teachertok #studentvoice #tedx #education",
      first_comment="Keynotes and school workshops: " + U(SPEAK, 'sun')),
]

linkedin = [
 dict(day='Tue Dec 15', date='2026-12-15', cta='Books (Professional Interview Secrets)',
      text="I once had a teacher candidate come (over)prepared with loads of technology: a smartboard, a laptop, cables, and more.\n\nWe usually give candidates 20 minutes to teach a lesson, along with a few minutes to set up.\n\nBy the time he set up his equipment, he had already used 15 minutes of his time. He had just five minutes to try to teach his lesson.\n\nNeedless to say, it didn't end well.\n\nIf you're heading into demo-lesson season: take the time frame seriously. It's usually about 20 minutes. Don't try to shove multiple lessons into it. Practice in front of a friend or colleague until you can give a seamless, unrushed lesson in the time you're given.\n\nPrincipals: what's the most memorable demo lesson you've ever watched?\n\n#TeacherInterview #Education #Hiring #K12",
      first_comment="More stories and tips like this are in my book Professional Interview Secrets: " + U(PUB, 'tue-li', 'linkedin')),
 dict(day='Wed Dec 16', date='2026-12-16', cta='H.E.L.P. tool',
      text="In my book From City Streets to The Classroom, Adam, a seventh grader, walks into 5th period science.\n\nHis stepbrother goes to a suburban school outside the city and gets to actually do the experiments. Adam's class only gets to watch.\n\nHere's what I wrote about it:\n\n\"If there's any child that needs to be highly engaged using hands-on projects and materials, it's the inner city child!\"\n\n\"If we don't give them the chance to think and to talk to others and defend their opinions, who will? We must have quality teachers in control of the environment, and we must provide our staff with a good support system to make it work, but I think we'd be amazed at their enthusiasm if we give these students the opportunity to try.\"\n\nSchool leaders: who in your building gets to do, and who only gets to watch?\n\n#UrbanEducation #SchoolLeadership #HandsOnLearning #Education",
      first_comment="Walk Adam's whole school day in my free simulation, A Day in the Life of an Urban Student: " + U(URB, 'wed-li', 'linkedin') + "\n\nThe book: " + U(PUB, 'wed-li', 'linkedin')),
 dict(day='Thu Dec 17', date='2026-12-17', cta='Speaking',
      text="\"Why should we hire you?\"\n\nYou can be sure you'll get that question in an interview. So when I was interviewing for jobs, I worked on a unique and creative response.\n\nI created an acronym and laughingly responded, \"Cause it's the SMART thing to do!\"\n\nS: I'm student-centered.\nM: I'm a motivator.\nA: I am an administrator.\nR: I'm resourceful.\nT: I will forever be a teacher.\n\nI practiced this answer and used it often during my interviewing days.\n\nYou don't need an acronym. You do need to think about the question before you're sitting in the chair, so you won't stumble over the answer.\n\nPrincipals: what's the best answer to \"Why should we hire you?\" you've ever heard?\n\n#TeacherInterview #SchoolLeadership #Hiring #Education",
      first_comment="I share stories like this in my keynotes and school workshops: " + U(SPEAK, 'thu-li', 'linkedin')),
 dict(day='Fri Dec 18', date='2026-12-18', cta='Paid product (WWYD deck)',
      text="This fall I've shared real calls I made as a principal. Here are 8 of them, and the lesson each one taught me.\n\nThe Birthday Cookies: An adult's job is to notice before a child has to ask.\nThe \"Stupid\" Form: You do not have to win every argument to lead well.\nThe Noise During Reading: A rule should guide a classroom, not erase a child's humanity.\nThe Edited Field-Trip Form: Know the law. Lower the temperature. Keep the child at the center.\nJust This Once: A fair decision is not always an identical decision.\nThe Garage Door: Hold the adult accountable without making the child carry the blame.\nPermission to Say \"Shut Up\": Teach children to be strong enough to speak and wise enough to seek help.\nThe Vendor Table: Trust is built when people know the rules apply even to those with influence.\n\nPrincipals: which one would you have called differently?\n\n#SchoolLeadership #Principals #Leadership #K12",
      first_comment="All 12 scenarios, each with what I actually chose, are in my What Would You Do? deck for leadership teams and PD: " + U(WWYD, 'fri-li', 'linkedin')),
]

tb = [  # Threads + Bluesky, <= 300 chars, one a day
 ('2026-12-14T18:30', 'mon-setup-1.jpg', "A teacher candidate came (over)prepared: smartboard, laptop, cables. By the time he set it all up, 15 of his 20 minutes were gone. He had five minutes to teach. Demo-lesson tip: practice until it fits the time you're given. #EduSky"),
 ('2026-12-15T18:30', 'tue-smart-1.jpg', "\"Why should we hire you?\" My answer in my own interviewing days: \"Cause it's the SMART thing to do!\" Student-centered, Motivator, Administrator, Resourceful, and I will forever be a Teacher. What's your answer? #EduSky"),
 ('2026-12-16T18:30', 'wed-watch-cover.jpg', "\"My stepbrother goes to a suburban school outside the city. He gets to actually do the experiments. We only get to watch.\" If we don't give kids the chance to think, talk and defend their opinions, who will? #EduSky"),
 ('2026-12-17T18:30', 'thu-mastery-quote.jpg', "\"Assess mastery through real-world usage of that skill, as opposed to a flat, test-type assessment.\" From my book The Future Ready Challenge. Can a test ever show real mastery? #EduSky"),
 ('2026-12-18T18:30', 'fri-eight-1.jpg', "8 real calls I made as a principal, 8 lessons. One of them: \"You do not have to win every argument to lead well.\" Another: \"A fair decision is not always an identical decision.\" Which lesson took you longest to learn? #EduSky"),
 ('2026-12-19T11:30', 'sat-chat-1.jpg', "Parents: winter break idea. Turn the family group chat into a book club. Your child texts a grandparent one line about their book, the family asks back, someone reads a page on a video call. Reading is better when someone's listening. #EduSky"),
 ('2026-12-20T18:30', 'sun-beyond-cover.jpg', "\"Student scholars go beyond us to become experts in a topic that may not even exist yet!\" From The Future Ready Challenge. When did a student become the expert in your room? #EduSky"),
]
P_R, P_L, P_C, P_T = 'Reluctant Readers: Tips for Parents', 'School Leadership', 'Classroom Ideas', 'Free Teacher Tools'
pins = [  # (when, image, board, title, description, link)
 ('2026-12-14T09:15', 'mon-setup-1.jpg', P_L, 'Teacher demo lesson tip: plan the setup, too', "A candidate used 15 of his 20 minutes setting up his technology. A real story from my years of hiring teachers. From Professional Interview Secrets.", PUB),
 ('2026-12-15T09:15', 'tue-smart-1.jpg', P_L, 'Why should we hire you? A SMART answer', "My own answer from my interviewing days: Student-centered, Motivator, Administrator, Resourceful, Teacher.", SPEAK),
 ('2026-12-16T09:15', 'wed-watch-cover.jpg', P_T, 'A free urban student simulation for teacher PD', "Walk one seventh grader's whole school day. Made for staff meetings and PD. Free in the H.E.L.P. suite.", URB),
 ('2026-12-17T09:15', 'thu-mastery-quote.jpg', P_C, 'Assess mastery through real-world use', "A quote from my book The Future Ready Challenge. Real-world skill or flat test?", PUB),
 ('2026-12-18T09:15', 'fri-eight-1.jpg', P_L, '8 real principal decisions, 8 leadership lessons', "Lessons from real calls I made as a principal. All 12 scenarios are in my What Would You Do? deck.", WWYD),
 ('2026-12-19T09:15', 'sat-chat-1.jpg', P_R, 'Winter break reading: a family group chat book club', "3 easy ways to give your reader an audience over break. From Technology, Reading & Digital Literacy.", PUB),
 ('2026-12-20T09:15', 'mon-wings-cover.jpg', P_T, 'Instead of the textbook, find your wings', "Free VIC lesson planner: give it your standard and your students, and it drafts a lesson built for them.", 'https://askvic.ai/'),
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
        posts.append((f"{d['day']} {d['time']} WWYD video (YouTube only)", dt, yi))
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
json.dump(dict(base=B, days=days, linkedin=linkedin, threads_bluesky=tb, pins=pins), open('/home/claude/social/week11_posts.json', 'w'), indent=1, ensure_ascii=False)
json.dump(posts, open('/home/claude/social/week11_metricool.json', 'w'), indent=0, ensure_ascii=False)
print(len(posts), 'posts; max tb', max(len(t[2]) for t in tb))
for p in posts: print(p[0][:90])
