import json, base64, io, html
from PIL import Image
P = json.load(open('/home/claude/social/week15_posts.json'))
O = '/home/claude/social/out/2027-01-11/'
def uri(f, w=420):
    im = Image.open(O + f).convert('RGB'); im.thumbnail((w, w * 2))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=70)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
E = html.escape
def uri2(f, w=300):
    im = Image.open('/home/claude/social/out/2027-01-04/' + f).convert('RGB'); im.thumbnail((w, w * 2))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=70)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
NET = {'instagram': 'Instagram', 'tiktok': 'TikTok', 'youtube': 'YouTube Shorts', 'facebook': 'Facebook', 'linkedin': 'LinkedIn'}
def tm(t):
    h, m = map(int, t.split(':')); return f"{(h-1)%12+1}:{m:02d} {'AM' if h<12 else 'PM'}"
cards = []
LI = {l['date']: l for l in P['linkedin']}
_seen = set()
for d in P['days']:
    video = d['media'][0].endswith('.mp4')
    if video:
        media = f'<a class="vid" href="{P["base"]}{d["media"][0]}" target="_blank" rel="noopener"><img src="{uri(d["cover"], 360)}" alt="Video cover for {E(d["label"])}"><span>Play video ▶</span></a>'
    elif len(d['media']) > 1:
        media = '<div class="strip">' + ''.join(f'<img src="{uri(m, 360)}" alt="Slide {i+1}">' for i, m in enumerate(d['media'])) + '</div>'
    else:
        media = f'<img class="single" src="{uri(d["media"][0], 420)}" alt="{E(d["label"])}">'
    meta = [f'<span class="chip cta">{E(d["cta"])}</span>']
    if d.get('song'): meta.append(f'<span class="chip">♪ {E(d["song"])}</span>')
    blocks = [f'<div class="post"><div class="when">{tm(d["time"])} · {", ".join(NET[n] for n in d["networks"])}</div><p class="cap">{E(d["text"])}</p>' +
              (f'<div class="fc"><b>First comment</b><p>{E(d["first_comment"])}</p></div>' if d.get('first_comment') else '') + '</div>']
    if d.get('youtube'):
        y = d['youtube']
        blocks.append(f'<div class="post li"><div class="when">{tm(d["time"])} · YouTube Shorts (video version, ♪ {E(d["song"])})</div><a class="vid" href="{P["base"]}{y["media"][0]}" target="_blank" rel="noopener"><img src="{uri(y["cover"], 300)}" alt="YouTube video cover"><span>Play video ▶</span></a><p class="cap">{E(y["text"])}</p></div>')
    if d.get('extra'):
        x = d['extra']
        blocks.insert(0, f'<div class="post"><div class="when">{tm(x["time"])} · {", ".join(NET[n] for n in x["networks"])} (story carousel)</div><div class="strip">' + ''.join(f'<img src="{uri(m, 360)}" alt="Slide {i+1}">' for i, m in enumerate(x['media'])) + f'</div><p class="cap">{E(x["text"])}</p><div class="fc"><b>First comment</b><p>{E(x["first_comment"])}</p></div></div>')
    if d['date'] in LI and d['date'] not in _seen:
        _seen.add(d['date']); l = LI[d['date']]
        blocks.append(f'<div class="post li"><div class="when">12:30 PM · LinkedIn ({"poll, " if l.get("poll") else ""}text only)</div><p class="cap">{E(l["text"])}</p>' + (('<div class="fc"><b>Poll: ' + E(l['question']) + '</b><p>' + ' · '.join(E(o) for o in l['options']) + '</p></div>') if l.get('poll') else '') +
                      (f'<div class="fc"><b>First comment</b><p>{E(l["first_comment"])}</p></div>' if l.get('first_comment') else '') + '</div>')
    if d.get('note'):
        blocks.append(f'<p class="note">{E(d["note"])}</p>')
    cards.append(f'''<section class="day" id="{d["date"]}"><header><div><div class="dname">{E(d["day"])}</div><h2>{E(d["label"])}</h2></div><div class="chips">{"".join(meta)}</div></header>
<div class="body"><div class="media {'wide' if len(d['media'])>1 else ''}">{media}</div><div class="posts">{"".join(blocks)}</div></div></section>''')


def tb_html():
    rows=''.join(f'<li><span class="when">{E(w.replace("T"," "))}</span><p class="cap">{E(t)}</p></li>' for w,img,t in P['threads_bluesky'])
    return '<section class="day"><header><div><div class="dname">Every day</div><h2>Threads and Bluesky (one story hook a day)</h2></div></header><ul class="plain">'+rows+'</ul></section>'
def pin_html():
    rows=''.join(f'<li><img src="{uri(img,160)}" alt="Pin image"><div><span class="when">{E(w.replace("T"," "))} · {E(b)}</span><p class="cap"><b>{E(t)}</b><br>{E(dsc)}</p></div></li>' for w,img,b,t,dsc,l in P['pins'])
    return '<section class="day"><header><div><div class="dname">Every day</div><h2>Pinterest pins (one at 9:15 AM daily)</h2></div></header><ul class="plain pins">'+rows+'</ul></section>'
horse_strip = ''.join(f'<img src="{uri2(f"thu-horse-{i}.jpg", 300)}" alt="Horse story slide {i}">' for i in range(1, 8))
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Week of January 11 Social Plan</title>
<meta name="claude:search" content="A weekly social media plan laid out like a planner: one band per day with carousel slides, video covers, captions, first comments and LinkedIn posts, plus daily Threads, Bluesky and Pinterest posts. A content calendar and review page for an educator's scheduled posts.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Source+Sans+3:wght@400;600;700&display=swap">
<style>
/* layout: a planner week, one day per band, media left and copy right */
:root{{--bg:#f3f5fa;--panel:#ffffff;--ink:#14213d;--muted:#5a6680;--line:#dde3ee;--accent:#2f6bdc;--gold:#b7791f;--gold-bg:#fbf1dc;
--display:"Fraunces",Georgia,serif;--body:"Source Sans 3",system-ui,sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#0f1b33;--panel:#17253f;--ink:#e8eefb;--muted:#a9b6cf;--line:#2a3b5c;--accent:#6ea0ff;--gold:#f2b84b;--gold-bg:#3a2f17;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#0f1b33;--panel:#17253f;--ink:#e8eefb;--muted:#a9b6cf;--line:#2a3b5c;--accent:#6ea0ff;--gold:#f2b84b;--gold-bg:#3a2f17;color-scheme:dark}}
body{{background:var(--bg);color:var(--ink);font:17px/1.5 var(--body);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:28px 60px}}
.wrap{{max-width:1080px;margin:0 auto;display:flex;flex-direction:column;gap:22px}}
h1{{font:800 clamp(30px,5vw,46px)/1.1 var(--display);margin:0;text-wrap:balance}}
h2{{font:600 22px/1.25 var(--display);margin:2px 0 0;text-wrap:balance}}
.lede{{color:var(--muted);max-width:68ch;margin:6px 0 0}}
.finding{{background:var(--gold-bg);border-left:4px solid var(--gold);padding:16px 18px;border-radius:6px}}
.finding b{{color:var(--gold)}} .finding p{{margin:6px 0 0}}
.go{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px 18px}}
.go ul{{margin:8px 0 0;padding-left:20px}}
.day{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:18px}}
.day header{{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:flex-start;border-bottom:1px solid var(--line);padding-bottom:12px}}
.dname{{text-transform:uppercase;letter-spacing:.08em;font-size:13px;font-weight:700;color:var(--accent)}}
.chips{{display:flex;gap:6px;flex-wrap:wrap}}
.chip{{font-size:13px;border:1px solid var(--line);border-radius:999px;padding:3px 10px;color:var(--muted)}}
.chip.cta{{border-color:var(--accent);color:var(--accent);font-weight:700}}
.body{{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:20px;margin-top:14px}}
.media.wide{{grid-column:1/-1}}
.media img{{border-radius:8px;display:block}}
.strip{{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px}} .strip img{{width:190px;flex:0 0 auto}}
.vid{{position:relative;display:block;max-width:240px}} .vid img{{width:100%}}
.vid span{{position:absolute;left:10px;bottom:10px;background:var(--accent);color:#fff;font-weight:700;font-size:14px;padding:4px 10px;border-radius:999px}}
.single{{width:100%;max-width:300px}}
.posts{{display:flex;flex-direction:column;gap:14px;min-width:0}}
.media.wide + .posts{{grid-column:1/-1}}
.when{{font-weight:700;font-size:14px;color:var(--muted);font-variant-numeric:tabular-nums}}
.cap{{white-space:pre-wrap;margin:6px 0 0;overflow-wrap:anywhere}}
.li{{border-top:1px dashed var(--line);padding-top:12px}}
.fc{{margin-top:8px;background:var(--bg);border-radius:6px;padding:10px 12px;font-size:15px}} .fc p{{margin:4px 0 0;white-space:pre-wrap;overflow-wrap:anywhere}}
ul.plain{{list-style:none;padding:0;margin:14px 0 0;display:flex;flex-direction:column;gap:12px}} .pins li{{display:flex;gap:12px;align-items:flex-start}} .pins img{{width:80px;border-radius:6px;flex:0 0 auto}} .pins li div{{min-width:0}}
.note{{color:var(--muted);font-style:italic;margin:0}}
a{{color:var(--accent)}} a:focus-visible{{outline:2px solid var(--accent);outline-offset:2px}}
@media (max-width:700px){{.body{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<div class="wrap">
<div><div class="dname">Dr. Rob Furman · Social autopilot</div><h1>Week of January 11</h1>
<p class="lede">27 posts for Mon Jan 11 to Sun Jan 17 are already scheduled live in Metricool. I also swapped one boring post in the week of Jan 4 for one of your dad's stories. Tell me anything you want changed or pulled.</p></div>
<div class="finding"><b>What's working (TikTok, last 30 days)</b>
<p>Your real stories and hot takes keep winning: the music teacher they said wouldn't last 1,035 views, band trips 936, the Garage Door WWYD 903, your SMART answer 864, the over-prepared tech setup 783 and the smartboard hot take 661. Book-quote videos sat at 97 to 148. So this week leads with Interview Files #8 and a new hot take from you: "the textbook is not the curriculum."</p>
<p><b>Gumroad:</b> no sales in the last 30 days. The Principal AI Starter Kit (12 views) and the WWYD deck (11) got the most looks. Friday this week sells the Difficult Conversations Prep Kit, the one that sold alongside the deck in October.</p></div>
<div class="go"><b>The swap: Thursday Jan 7</b>
<p>Your dad's riding lesson, "give the horse its head," was saved but never posted. It now replaces the plain "knowledge economy" quote card on Thu Jan 7 at 5:52 PM (Instagram, TikTok, Facebook), with the Threads/Bluesky post and the pin swapped too. The cover is the photo of you on the horse, cropped so the kids in the background aren't in it. It also runs on LinkedIn Thu Jan 14.</p>
<div class="strip" style="margin-top:10px">{horse_strip}</div></div>
<div class="go"><b>The week at a glance</b>
<ul><li>All five calls to action: VIC (Mon video), H.E.L.P. (Wed Team &amp; Systems module), a paid product (Fri: Difficult Conversations Prep Kit), the books (Mon, Thu, Sat) and speaking (Tue and Sun).</li>
<li>LinkedIn, Mon to Fri at 12:30: "If I had more time", the textbook take, a poll on "everything routes to you", your dad's horse lesson, and the four things before a tense parent meeting.</li>
<li>Sunday uses your 2015 virtual-world VSTE screenshot for the first time.</li>
<li>Threads and Bluesky get one post a day. Pinterest gets one pin a day.</li>
<li>Your own Dec 22 band-guide posts at 7 PM (Dec 28, Dec 30, Jan 3, Jan 6) are untouched. The "Media pipeline test" TikTok draft on Dec 28 is still a draft: I left it alone since it looks like your test.</li>
<li><b>The story bank is empty again.</b> Every story you've given me is now scheduled. More of your dad's garden sayings and your band and music stories would make the next weeks much stronger than book quotes.</li></ul></div>
{"".join(cards)}{tb_html()}{pin_html()}
</div></body></html>'''
open('/home/claude/social/review/week-of-jan-11.html', 'w').write(page)
print(len(page)//1024, 'KB')
