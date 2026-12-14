# Week of 2026-12-28 captions and post plan (built 2026-12-14 at Rob's request to fill the schedule). Scheduled LIVE (standing approval).
# New Year's week: Thu Dec 31 and Fri Jan 1 main posts at 10:00 AM.
import json
MON = '2026-12-28'
B = f'https://www.drrobfurman.com/social/{MON}/'
S = 'https://www.drrobfurman.com'
TZ = 'America/New_York'
U = lambda url, day, src='social': f"{url}{'&' if '?' in url else '?'}utm_source={src}&utm_campaign=wk{MON}-{day}"
PUB, SPEAK = S + '/publications', S + '/speaking'
URB, TDAP, ART = S + '/human-equation-suite/urban-student-sim', S + '/resources/teacher-directed-ai-prompts', S + '/articles/ai-teaching-change'
VIC = 'https://askvic.ai/'

days = [
 dict(day='Mon Dec 28', date='2026-12-28', time='10:00', cta='Books (Professional Interview Secrets)', label='Interview Files #6: the email with a better answer (carousel)',
      title='He Emailed Me to Change His Answer',
      kind='carousel', media=[f'mon-email-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="A teacher candidate emailed me after the interview. He wanted to change one of his answers. ✉️\n\nHe wrote: \"I was thinking about that answer I gave you, and I didn't really like it at all. I wanted to provide you with a different answer.\"\n\nI appreciated that email. Swipe for why, and the one caution before you send one. \U0001F449\n\nTeachers on the job hunt: have you ever wanted a do-over on an interview answer? \U0001F447\n\nMore stories from my years of hiring teachers are in my book Professional Interview Secrets. Link in bio.\n\n#teacherinterview #newteacher #studentteacher #teacherjobs #teachersoftiktok #teachertok",
      first_comment="Professional Interview Secrets and my other books: " + U(PUB, 'mon')),
 dict(day='Mon Dec 28', date='2026-12-28', time='17:52', cta='VIC tool', label='Video: teamwork takes leadership to a new dimension (VIC lesson planner)', song='One Beat I Decide',
      kind='video', media=['mon-lead-m.mp4'], cover='mon-lead-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='Let Every Student Lead',
      text="\"In the 21st century, teamwork takes the concept of leadership to a new dimension.\" \U0001F91D\n\nThat's from my book The Future Ready Challenge. Not one leader. Everyone leads at some point.\n\nTeachers: who hasn't had a turn to lead in your room yet? \U0001F447\n\nGive VIC your standard and ask for a lesson where every student takes a turn leading. You review it, you change it, and it's still your lesson.\n\nFree for teachers: askvic.ai (link in bio)\n\n#teachersoftiktok #teachertok #lessonplanning #studentleadership #teachersofinstagram #edtech",
      first_comment="Try VIC's free lesson planner: " + U(VIC, 'mon')),
 dict(day='Tue Dec 29', date='2026-12-29', time='17:52', cta='Speaking', label='My deal breaker as an interviewer (hot-take carousel)',
      title='The Demo Lesson That Is a Deal Breaker for Me',
      kind='carousel', media=[f'tue-dealbreaker-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="My honest take as an interviewer: there's one demo lesson that's a deal breaker for me. \U0001F6A6\n\nA BrainPOP video, then a task card from Teachers Pay Teachers. We've seen it hundreds of times. It shows me absolutely nothing about you as an innovative educator.\n\nTo be fair, none of these tried-and-true strategies are wrong or bad. They're just not unique. Swipe for what I want instead. \U0001F449\n\nPrincipals: what's the demo lesson you've seen a hundred times? Teachers: what's something you created? \U0001F447\n\nI share stories like this in my keynotes and school workshops. Link in bio.\n\n#teacherinterview #demolesson #newteacher #studentteacher #teachersoftiktok #teachertok",
      first_comment="Keynotes and school workshops: " + U(SPEAK, 'tue') + "\n\nMore interview stories and tips are in my book Professional Interview Secrets: " + U(PUB, 'tue')),
 dict(day='Wed Dec 30', date='2026-12-30', time='17:52', cta='H.E.L.P. tool', label='Video: urban student sim, consequence vs punishment (City Streets ch. 9)', song='Better Than I Was',
      kind='video', media=['wed-consequence-m.mp4'], cover='wed-consequence-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='Consequence or Punishment?',
      text="\"This is where all the kids go when the teachers just don't want to deal with them anymore.\" ⚖️\n\nThat's Adam, a seventh grader, describing detention.\n\nIn my book From City Streets to The Classroom I wrote: we need to understand the difference between consequence and punishment. Consequences are designed to help change behavior. Punishment, on the other hand, is about control.\n\nTeachers and leaders: at your school, is time out of class a consequence or a punishment? \U0001F447\n\nWalk Adam's whole school day in A Day in the Life of an Urban Student, a free simulation in my H.E.L.P. suite. Made for staff meetings and PD. Link in bio.\n\n#urbaneducation #classroommanagement #schoolleadership #teachersoftiktok #teachertok #teachersofinstagram",
      first_comment="Try the free simulation: " + U(URB, 'wed') + "\n\nAdam's story comes from my book From City Streets to The Classroom: " + U(PUB, 'wed')),
 dict(day='Thu Dec 31', date='2026-12-31', time='10:00', cta='Books', label="Quote card: knowledge is more important than money (debate, New Year's Eve)",
      title='Is Knowledge Worth More Than Money?',
      kind='image', media=['thu-knowledge-quote.jpg'], networks=['instagram', 'tiktok', 'facebook'],
      text="\"We now live in a knowledge economic state, where knowledge is more important than money.\" \U0001F4A1\n\nI wrote that in my book Technology, Reading & Digital Literacy.\n\nLast debate of the year: agree or disagree? Tell me below \U0001F447\n\nTechnology, Reading & Digital Literacy and my other books: link in bio.\n\n#futureready #teachersofinstagram #teachertok #teachersoftiktok #education #newyearseve",
      first_comment="My books for teachers and parents: " + U(PUB, 'thu')),
 dict(day='Fri Jan 1', date='2027-01-01', time='10:00', cta='Paid product (Teacher Directed AI Prompts)', label="New Year's Day: AI is here, how should teaching change? (carousel)",
      title='I Remember When the Internet Was Going to Replace Us',
      kind='carousel', media=[f'fri-ai-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="Happy New Year! \U0001F389 I remember when the internet was going to replace teachers.\n\nThen Google search was going to ruin research. Now AI can produce the whole paper, and we're having familiar conversations again.\n\nMy take: we have to ride the horse in the direction it is heading. Swipe for how I'd start. \U0001F449\n\nTeachers: what's your AI rule for 2027? \U0001F447\n\nMy Teacher Directed AI Prompts Across Subjects has six complete prompts and 36 subject adaptations that help students question, explain, and revise their own thinking. Link in bio.\n\n#aiineducation #teachersoftiktok #teachertok #teachersofinstagram #edtech #newyear",
      first_comment="Teacher Directed AI Prompts Across Subjects: " + U(TDAP, 'fri') + "\n\nRead the full article and try three free prompts: " + U(ART, 'fri')),
 dict(day='Sat Jan 2', date='2027-01-02', time='10:22', cta='Books', label="Parents: one New Year's goal, a family reading streak (carousel)",
      title='One New Year’s Goal: A Reading Streak',
      kind='carousel', media=[f'sat-goal-{i}.jpg' for i in range(1, 8)], networks=['instagram', 'tiktok', 'facebook'],
      text="One New Year's goal for your family: a reading streak. \U0001F4DA✅\n\nIn my book Technology, Reading & Digital Literacy I wrote: \"The reluctant reader jobs of the past may very well be obsolete by the time our students enter the workforce.\"\n\nSo start small. Swipe for 4 steps to a streak your kids will want to keep. Save this, and share it with a parent who needs it. ❤️\n\nMy books for parents and teachers: link in bio.\n\n#parentingtips #reluctantreaders #raisingreaders #newyeargoals #literacy #momsofinstagram",
      first_comment="Technology, Reading & Digital Literacy and my other books: " + U(PUB, 'sat')),
 dict(day='Sun Jan 3', date='2027-01-03', time='17:52', cta='Speaking', label='Video quote: collaborate in multiple locations (TEDxYouth stage photo)', song='Saints in the Sunlight',
      kind='video', media=['sun-collab-m.mp4'], cover='sun-collab-cover.jpg', networks=['instagram', 'tiktok', 'youtube', 'facebook'],
      title='Collaboration Will Be a Must',
      text="\"The ability to collaborate with multiple people in multiple locations will be a must.\"\n\nFrom my book The Future Ready Challenge.\n\nTeachers: how do your students collaborate beyond your walls? \U0001F447\n\nI bring this message to schools and conferences as a keynote. Speaking: link in bio.\n\n#futureready #collaboration #teachersofinstagram #teachertok #tedx #education",
      first_comment="Keynotes and school workshops: " + U(SPEAK, 'sun')),
]

linkedin = [
 dict(day='Mon Dec 28', date='2026-12-28', cta='Books (Professional Interview Secrets)',
      text="When you come out of an interview, you'll likely feel like \"I nailed it\" or \"I blew it.\" Either way, it's a logical time to debrief what worked, what didn't, and store it away for the next interview.\n\nEvery good educator should have learned about the benefits of reflecting.\n\nI once had a candidate write to me after the interview and say, \"I was thinking about that answer I gave you, and I didn't really like it at all. I wanted to provide you with a different answer.\"\n\nI appreciated that email. It showed me he took a moment to reflect on the interview.\n\nI'm not saying you should email interviewers with pleas to edit your answers. But if you find yourself wishing you'd said something different, reaching out can show the interviewer you took the time to reflect.\n\nPrincipals: would an email like that help or hurt a candidate with you?\n\n#TeacherInterview #Hiring #Reflection #Education",
      first_comment="More stories and tips like this are in my book Professional Interview Secrets: " + U(PUB, 'mon-li', 'linkedin')),
 dict(day='Tue Dec 29', date='2026-12-29', cta='Speaking',
      text="At the end of almost every interview: \"Do you have any questions for us?\"\n\nIf you have valid, meaningful questions, now's your time to ask. If you don't, don't create one because you think you should.\n\nI can't tell you how many candidates have asked if we have any professional development opportunities. Every school has PD opportunities, so this is simply not a valid question.\n\nA few more to skip: anything the school's website or a simple Google search can answer, and what the position pays.\n\nI know many colleges tell students that asking questions at the end shows the interviewer you're still engaged. But asking questions with obvious answers, or just to look like a go-getter, won't get you very far.\n\nPrincipals: what's the best question a candidate has ever asked you?\n\n#TeacherInterview #Hiring #SchoolLeadership #Education",
      first_comment="I share stories like this in my keynotes and school workshops: " + U(SPEAK, 'tue-li', 'linkedin')),
 dict(day='Wed Dec 30', date='2026-12-30', cta='H.E.L.P. tool',
      text="In my book From City Streets to The Classroom, Adam's school day starts at the front door and the metal detectors. No backpack today. No homework, again.\n\nHere is what I wrote about that moment:\n\n\"As administrators and teachers, we may not necessarily be able to fix a child's home life. But we can make sure we have two major things taken care of or else we've failed them: they must have a full belly, and they must feel safe.\"\n\n\"As soon as these kids get through the front door of the school, they must feel 100 percent safe from exterior threats and interior threats. If we don't accomplish this, they cannot learn.\"\n\nSchool leaders: as you plan for January, what does your front door feel like to a kid like Adam?\n\n#UrbanEducation #SchoolLeadership #SchoolSafety #Education",
      first_comment="Walk Adam's whole school day in my free simulation, A Day in the Life of an Urban Student: " + U(URB, 'wed-li', 'linkedin') + "\n\nThe book: " + U(PUB, 'wed-li', 'linkedin')),
 dict(day='Thu Dec 31', date='2026-12-31', cta='Books (From City Streets to The Classroom)',
      text="As the year ends, I keep thinking about the year I took a job as the music teacher in a Pittsburgh city middle school.\n\nWas it perfect? Absolutely not. I often felt unsafe, and there were days when I thought I hadn't made a dent in the problem.\n\nBut I, alongside a handful of other dedicated educators in that school, stuck in there because we knew those kids needed us. We knew it was up to us to connect with the kids and make them want to come back the next day.\n\nI began to retell those stories into a handheld recorder as I drove home every day.\n\nTo every educator who stuck in there this year: thank you. Who are you going back for in January?\n\n#Education #Teachers #UrbanEducation #SchoolLeadership",
      first_comment="From City Streets to The Classroom: " + U(PUB, 'thu-li', 'linkedin')),
 dict(day='Fri Jan 1', date='2027-01-01', cta='Paid product (Teacher Directed AI Prompts)',
      text="Happy New Year.\n\nI remember the concerns teachers raised when the internet began finding its way into schools. Would it replace us? Then Google search was going to ruin research. Copy and paste gave students another way to turn someone else's words into a paper.\n\nNow AI can produce the whole paper, and we are having familiar conversations again.\n\nI understand the concern. But we also have to ride the horse in the direction it is heading.\n\nThe approach that interests me most begins with the student's own thinking. A student writes an initial argument. Then a teacher-provided prompt asks AI to challenge it. What would someone who disagrees say? Which claim needs more evidence?\n\nI would consider an assignment remarkably successful if a student examined AI's suggestions, disagreed with most of them, and could explain why. That is a debate.\n\nTeachers and leaders: what's your AI rule for 2027?\n\n#AIinEducation #Teaching #EdTech #Education",
      first_comment="The full article, with three free prompts: " + U(ART, 'fri-li', 'linkedin') + "\n\nTeacher Directed AI Prompts Across Subjects (six prompts, 36 subject adaptations): " + U(TDAP, 'fri-li', 'linkedin')),
]

tb = [
 ('2026-12-28T18:30', 'mon-email-1.jpg', "A candidate emailed me after his interview: \"I was thinking about that answer I gave you, and I didn't really like it at all. I wanted to provide you with a different answer.\" I appreciated it. It showed he reflected. #EduSky"),
 ('2026-12-29T18:30', 'tue-dealbreaker-1.jpg', "Interview tip: before you answer, ask yourself, \"Am I giving them an answer they've probably already heard 60 or 70 times?\" Then talk about something you created. #EduSky"),
 ('2026-12-30T18:30', 'wed-consequence-cover.jpg', "Consequences are designed to help change behavior. Punishment, on the other hand, is about control. From my book From City Streets to The Classroom. Which one does your detention room do? #EduSky"),
 ('2026-12-31T11:30', 'thu-knowledge-quote.jpg', "\"We now live in a knowledge economic state, where knowledge is more important than money.\" From Technology, Reading & Digital Literacy. Last debate of the year: agree or disagree? #EduSky"),
 ('2027-01-01T11:30', 'fri-ai-1.jpg', "Happy New Year. I remember when the internet was going to replace teachers. Now it's AI. My take: we have to ride the horse in the direction it is heading. Let students write first, then let AI challenge them. #EduSky"),
 ('2027-01-02T11:30', 'sat-goal-1.jpg', "Parents: one New Year's goal. A family reading streak. Pick a time, not a page count. Read where they can see you. Mark the calendar together. Talk about your books. Small, every day, together. #EduSky"),
 ('2027-01-03T18:30', 'sun-collab-cover.jpg', "\"The ability to collaborate with multiple people in multiple locations will be a must.\" From The Future Ready Challenge. How do your students collaborate beyond your walls? #EduSky"),
]
P_R, P_L, P_C, P_T = '271482752476916644', '271482752476917455', '271482752476917457', '271482752476917458'  # Reluctant Readers, School Leadership, Classroom Ideas, Free Teacher Tools
pins = [
 ('2026-12-28T09:15', 'mon-email-1.jpg', P_L, 'Teacher interview tip: the follow-up email', "A candidate wrote to change one of his answers after the interview. Why I appreciated it. From Professional Interview Secrets.", PUB),
 ('2026-12-29T09:15', 'tue-dealbreaker-1.jpg', P_L, 'Demo lesson tip: show something you created', "An interviewer's honest take on the demo lessons we've seen hundreds of times.", SPEAK),
 ('2026-12-30T09:15', 'wed-consequence-cover.jpg', P_T, 'A free urban student simulation for staff PD', "Walk one seventh grader's whole school day. Made for staff meetings and PD. Free in the H.E.L.P. suite.", URB),
 ('2026-12-31T09:15', 'thu-knowledge-quote.jpg', P_C, 'Knowledge is more important than money', "A quote from my book Technology, Reading & Digital Literacy.", PUB),
 ('2027-01-01T09:15', 'fri-ai-1.jpg', P_C, 'AI in the classroom: let students write first', "Students write their own argument, then AI challenges it. Six complete prompts in Teacher Directed AI Prompts Across Subjects.", TDAP),
 ('2027-01-02T09:15', 'sat-goal-1.jpg', P_R, "New Year's family reading streak", "4 small steps to a family reading streak. From Technology, Reading & Digital Literacy.", PUB),
 ('2027-01-03T09:15', 'mon-lead-cover.jpg', P_T, 'Let every student lead: free VIC lesson planner', "Give VIC your standard and ask for a lesson where every student takes a turn leading.", VIC),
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
json.dump(dict(base=B, days=days, linkedin=linkedin, threads_bluesky=tb, pins=pins), open('/home/claude/social/week13_posts.json', 'w'), indent=1, ensure_ascii=False)
json.dump(posts, open('/home/claude/social/week13_metricool.json', 'w'), indent=0, ensure_ascii=False)
print(len(posts), 'posts; max tb', max(len(t[2]) for t in tb))
for p in posts: print(p[0][:90])
