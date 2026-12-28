#!/usr/bin/env python3
"""Builds the pages for Branched, Plantburgh Bids and Intelligence Center.
Terms and Privacy are read from each app's own lib/screens/legal_screen.dart, so the site and the app say the same thing.
Pictures come from each app's test/site_test.dart (invented businesses only). Run after either changes:
  python3 tools/gen_trio.py            (expects the app folders beside this repo)
LIVE stays False until an app is in a store: the product pages then ask search engines to leave them out."""
import html, json, os, re, shutil, subprocess
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DEV = os.path.dirname(SITE)
BASE = 'https://plantburgh.github.io/plantburgh-products'; MAIL = 'contact@plantburgh.com'; LIVE = False
WHO = 'Plantburgh Products LLC, a Pennsylvania company owned by Plantburgh LLC'
SAME = [('Do I need an account?', 'No. There is no sign-in, and what you type stays on your phone.'),
        ('Does it work with no signal?', None),
        ('Which languages does it speak?', 'English, Spanish, Chinese, Filipino, Vietnamese and Arabic. It follows your phone until you pick one.'),
        ('Can I move to a new phone?', None),
        ('Where can I get it?', 'It is in private testing and is not in the stores yet. Write to us if you want to hear when it is.')]
APPS = [
 dict(slug='branched', dir='branched', name='Branched', c=('#0f2a23', '#1f4a3c', '#f2c14e', '#f3efe2', '#b9cbbf'),
  title='Grow a few marketing ideas well.', lead='Branched keeps three ideas in front of you on each branch of your business, tells you the next small step, and asks for one number every Friday.',
  shots=[('1', 'Your whole business as a tree. Tap a branch to open it.'), ('2', 'Three ideas up front, and the one thing to do next.'), ('3', 'One number a week shows what is growing.'), ('4', 'The Friday check takes a minute.'), ('5', 'Ready-made branches for six kinds of business.')],
  points=[('Start from something', 'Pick a kind of business: home services, shop, food and drink, maker, app or lessons. Eighteen ready-made branches hold 54 ideas, and your own words are dropped into them.'),
          ('Or start blank', 'Name your own branches and write your own ideas. Every idea can be changed, put back or taken off.'),
          ('Three at a time', 'The rest wait on the branch with everything they had. Swap one in whenever you like.'),
          ('Words you can use', 'Each idea comes with something to say or send. Copy it, change it, share it.')],
  offline='Yes. Only opening a link and the check for a new version need the internet.', move='Yes. Save a copy under More, Your data, then bring it in on the new phone. You see what will change before it does.',
  extra=[('What if an idea goes quiet?', 'Nothing is cut. After four quiet Fridays it comes to the front so you can decide.'), ('Does it promise sales?', 'No. The ideas are suggestions. The Friday number shows you what is working for you.')],
  data='More, then Your data', erased='your branches, ideas, steps, notes, Friday numbers and settings, and any private idea file you loaded',
  help=[('How do I add a branch?', 'On the Tree tab, tap Add a branch. Pick a ready-made one or start blank.'), ('How do I change an idea?', 'Open it and tap Edit this idea. You can always put back the first words.'), ('Where do reminders live?', 'Under More, Reminders. The Friday check has its own day and hour.')]),
 dict(slug='plantburgh-bids', dir='plantburgh-bids', name='Plantburgh Bids', c=('#171d26', '#26303d', '#e8b04a', '#f6f1e6', '#b4bcc8'),
  title='Find public work. Know your price before you bid.', lead='Plantburgh Bids brings public jobs to a board, then walks you through each one: the scope, the people, the materials and the cost, down to what you keep.',
  shots=[('1', 'Jobs hang on a rail with the days left on each one.'), ('2', 'Search by word, distance and kind of work.'), ('3', 'Five lamps show what helps and what hurts.'), ('4', 'One bar from labor to profit.'), ('5', 'Papers collected once, ready for every bid.')],
  points=[('Set by your ZIP code', 'Type where you work and how far you go. Jobs are sorted into near you, your state, next door and further.'),
          ('Federal jobs, checked on your phone', 'The app reads the government\'s public list for the kinds of work you picked. Your state\'s own bid page is one tap away.'),
          ('A price you can explain', 'Labor, materials, gear, travel, overhead and profit, each on its own line. Move one and the price follows.'),
          ('Nothing slips', 'Closing days, your own dates and papers that run out can remind you before they matter.')],
  offline='Yes, for everything you have kept. Checking for new federal jobs and opening a notice need the internet.', move='Yes. Save a copy under More, Your data, then bring it in on the new phone. Site photos and paper files stay behind, so send those yourself.',
  extra=[('Does it send the bid for me?', 'No. It gets everything ready. You deliver and sign.'), ('Is it part of the government?', 'No. Plantburgh Bids is made by a private company and is not connected to SAM.gov or any agency. Always check the notice itself.')],
  data='More, then Your data', erased='your ZIP code, kept jobs, bids, price list, people, papers, files, site photos and settings, the federal jobs that were loaded, and any private job file',
  help=[('Why is the first check for jobs so big?', 'The first one reads two weeks of notices, about 40 MB. After that it is usually a few MB. Use Wi-Fi for the first one.'), ('Why is a job locked?', 'It needs a sign-up you have not finished, such as SAM.gov. The card says which one.'), ('How do I add a job from my town?', 'On Find, tap Add a job, or share the page to the app from your browser.')]),
 dict(slug='intelligence-center', dir='intelligence-center-app', name='Intelligence Center', c=('#efe4cd', '#fff8ea', '#b8352a', '#1d2a3f', '#5d5a50'), light=True,
  title='What waits on you, on one map.', lead='Intelligence Center puts each part of your business on its own island. A flag means something needs your yes or no. A vault holds what someone else needs if you cannot work.',
  shots=[('1', 'Flags show where you are needed.'), ('2', 'Each island has its own board of notes and things.'), ('3', 'The vault: a light that says you are here, and a drawer for each need.'), ('4', 'What to do, why, and how, in plain steps.'), ('5', 'Start a note, a task or a draft.')],
  points=[('Name your own islands', 'Up to six. Start from a set for a service business, a shop, a maker or a home, and change any name.'),
          ('Answer and move on', 'Yes, no or later. Later comes back as a flag on the day you pick.'),
          ('Write it down once', 'Sixteen starter cards cover the first hour, the first week, bills, insurance and who to call. Change any of them or add your own.'),
          ('Locked when you want', 'Open with your fingerprint, face or PIN. A saved copy can be closed with a passphrase.')],
  offline='Yes. Only opening a link and the check for a new version need the internet.', move='Yes. Save a copy under Settings, Your data, then bring it in on the new phone. Pictures you added are in the copy. A private file you loaded is not, so keep that file too.',
  extra=[('Does it contact my backup person for me?', 'No. The check-in reminds you, on your phone. Tell your backup person where the vault is.'), ('Should I keep passwords in it?', 'No. Write down where they are kept, not the passwords.')],
  data='Settings, then Your data', erased='your asks, notes, dates, drafts, things, pictures, playbooks, vault cards, names and settings, and any private file you loaded',
  help=[('How do I change my islands?', 'Settings, Your islands. You can add, rename or take one off, with undo.'), ('I forgot the passphrase on a saved copy.', 'We cannot open it, because we never have it. Save a new copy from the phone that still holds your things.'), ('How do I add my own things?', 'On Find, or on any island, tap Add a thing. It can hold a link and a picture.')]),
]
e = html.escape
def legal(app):
    s = open(f'{DEV}/{app["dir"]}/lib/screens/legal_screen.dart', encoding='utf-8').read(); day = re.search(r"updated = '([\d-]+)'", s)[1]
    def rows(part): return [(a.replace("\\'", "'"), b.replace("\\'", "'")) for a, b in re.findall(r"^    \('((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)'\),$", part, re.M)]
    cut = s.index('static const private'); t, p = rows(s[:cut]), rows(s[cut:]); assert len(t) >= 7 and len(p) >= 8, app['slug']; return day, t, p
def text(b): return re.sub(re.escape(MAIL), f'<a href="mailto:{MAIL}">{MAIL}</a>', e(b, quote=False))
def doc(app, kind, title, day, short, rows):
    nav = ' '.join(f'<a href="{h}">{n}</a>' for h, n in [('./', app['name']), ('privacy.html', 'Privacy'), ('terms.html', 'Terms'), ('delete.html', 'Delete your data'), ('support.html', 'Support')])
    body = '\n'.join(f'<h2>{e(a, quote=False)}</h2>\n<p>{text(b)}</p>' for a, b in rows)
    open(f'{SITE}/{app["slug"]}/{kind}.html', 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{app['name']}: {title}</title>
<link rel="canonical" href="{BASE}/{app['slug']}/{kind}.html">
<link rel="stylesheet" href="../docs.css">
</head>
<body>
<div class="wrap">
<div class="top"><span class="tag">Plantburgh Products</span>{nav}</div>
<h1>{app['name']}: {title}</h1>
<p class="muted">Last updated: {day} · {WHO}</p>
{f'<div class="short"><p>{short}</p></div>' if short else ''}
{body}
<p class="muted">Questions: <a href="mailto:{MAIL}">{MAIL}</a></p>
</div>
</body>
</html>
''')
def product(app, faq):
    bg, card, acc, ink, dim = app['c']; light = app.get('light'); url = f'{BASE}/{app["slug"]}/'
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}, ensure_ascii=False).replace('</', '<\\/')
    shots = ''.join(f'<figure><img src="img/{n}.webp" width="390" height="844" alt="{e(t)}"{" loading=lazy" if i else ""}><figcaption>{e(t, quote=False)}</figcaption></figure>' for i, (n, t) in enumerate(app['shots']))
    points = ''.join(f'<div class="card"><h3>{e(a, quote=False)}</h3><p>{e(b, quote=False)}</p></div>' for a, b in app['points'])
    qs = ''.join(f'<details><summary>{e(q, quote=False)}</summary><p>{text(a)}</p></details>' for q, a in faq)
    edge = 'rgba(80,60,20,.22)' if light else 'rgba(255,255,255,.16)'; low = '#cdbf9f' if light else 'rgba(0,0,0,.45)'
    open(f'{SITE}/{app["slug"]}/index.html', 'w', encoding='utf-8').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{app['name']}: {e(app['title'], quote=False)}</title>
<meta name="description" content="{e(app['lead'])}">
{'' if LIVE else '<meta name="robots" content="noindex">'}
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/markdown" href="index.md">
<link rel="icon" href="img/icon.webp">
<meta property="og:title" content="{app['name']}: {e(app['title'])}"><meta property="og:description" content="{e(app['lead'])}"><meta property="og:image" content="{url}img/icon.webp"><meta property="og:url" content="{url}">
<script type="application/ld+json">{ld}</script>
<style>
@font-face{{font-family:Fraunces;src:url(../fonts/fraunces-700.ttf);font-weight:700;font-display:swap}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;color:{ink};background:linear-gradient({card},{bg} 640px);background-color:{bg};font:17px/1.6 -apple-system,system-ui,"Segoe UI",Roboto,sans-serif}}
.wrap{{max-width:1080px;margin:0 auto;padding:22px 20px 64px}}
a{{color:{acc}}}h1,h2,h3{{font-family:Fraunces,Georgia,serif;line-height:1.15;margin:0}}
.top{{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14.5px}}.top b{{margin-right:auto}}
.hero{{padding:52px 0 12px;max-width:720px}}.hero img{{width:92px;height:92px;border-radius:21px;box-shadow:0 10px 22px rgba(0,0,0,.35)}}
h1{{font-size:clamp(34px,6vw,54px);margin:22px 0 14px}}.lead{{font-size:19px;color:{dim};margin:0 0 22px}}
.note{{display:inline-block;padding:9px 16px;border-radius:12px;font-weight:600;background:{card};border:1px solid {edge};box-shadow:0 4px 0 {low}}}
.shots{{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;margin:26px -20px 0;padding:16px 20px 30px}}
figure{{margin:0;flex:0 0 250px;scroll-snap-align:center}}figure img{{display:block;width:250px;height:auto;border-radius:28px;border:6px solid #10141a;box-shadow:0 16px 30px rgba(0,0,0,.38)}}
figcaption{{font-size:14.5px;color:{dim};padding:14px 6px 0}}
h2{{font-size:29px;margin:44px 0 18px}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:20px}}
.card,details{{background:{card};border:1px solid {edge};border-radius:18px;padding:20px 22px;box-shadow:0 6px 0 {low},0 14px 24px rgba(0,0,0,.16)}}
.card h3{{font-size:20px;margin-bottom:8px}}.card p,details p{{margin:0;color:{dim}}}details{{margin-bottom:16px}}summary{{cursor:pointer;font-weight:650}}details p{{padding-top:10px}}
footer{{margin-top:48px;font-size:14.5px;color:{dim};display:flex;flex-wrap:wrap;gap:6px 18px}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
<div class="wrap">
<nav class="top"><b>Plantburgh Products</b><a href="#questions">Questions</a><a href="support.html">Support</a></nav>
<header class="hero"><img src="img/icon.webp" width="92" height="92" alt="{app['name']} logo"><h1>{e(app['title'], quote=False)}</h1><p class="lead">{e(app['lead'], quote=False)}</p><span class="note">In private testing. Not in the stores yet.</span></header>
<main>
<div class="shots" tabindex="0" role="region" aria-label="Pictures of {app['name']}">{shots}</div>
<h2>What it does</h2><div class="cards">{points}</div>
<h2 id="questions">Questions</h2>{qs}
</main>
<footer><span>{app['name']} is made by {WHO}.</span><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="delete.html">Delete your data</a><a href="support.html">Support</a><a href="mailto:{MAIL}">{MAIL}</a></footer>
</div>
</body>
</html>
''')
    md = [f"# {app['name']}: {app['title']}", '', app['lead'], '', 'In private testing. Not in the stores yet.', '', '## What it does', ''] + [f'- **{a}.** {b}' for a, b in app['points']] + ['', '## Questions', ''] + [x for q, a in faq for x in (f'### {q}', '', a, '')] + [f"{app['name']} is made by {WHO}. {MAIL}", '', f'[Privacy]({url}privacy.html) · [Terms]({url}terms.html) · [Delete your data]({url}delete.html) · [Support]({url}support.html)', '']
    open(f'{SITE}/{app["slug"]}/index.md', 'w', encoding='utf-8').write('\n'.join(md))
def webp(src, to, w): subprocess.run(['cwebp', '-quiet', '-q', '84', '-resize', str(w), '0', src, '-o', to], check=True)
os.makedirs(f'{SITE}/fonts', exist_ok=True); shutil.copy(f'{DEV}/branched/assets/fonts/fraunces-700-normal.ttf', f'{SITE}/fonts/fraunces-700.ttf')
for app in APPS:
    os.makedirs(f'{SITE}/{app["slug"]}/img', exist_ok=True); src = f'{DEV}/{app["dir"]}'
    webp(f'{src}/ios/Runner/Assets.xcassets/AppIcon.appiconset/Icon-App-1024x1024@1x.png', f'{SITE}/{app["slug"]}/img/icon.webp', 384)
    for n, _ in app['shots']: webp(f'{src}/test/shots/site_{n}.png', f'{SITE}/{app["slug"]}/img/{n}.webp', 780)
    faq = [(q, a or (app['offline'] if 'signal' in q else app['move'])) for q, a in SAME[:4]] + app['extra'] + SAME[4:]
    product(app, faq); day, terms, private = legal(app)
    doc(app, 'terms', 'Terms of Use', day, '', terms); doc(app, 'privacy', 'Privacy Policy', day, '', private)
    doc(app, 'delete', 'Delete your data', day, f"<b>{app['name']} has no account.</b> Everything is on your phone, and we hold nothing about you to delete.", [
        ('Erase it in the app', f"Open {app['data']}, and choose Erase. You can save a copy first. Erase removes {app['erased']}."),
        ('Uninstall', 'Uninstalling the app also deletes what it kept on the phone.'),
        ('Copies you saved', 'Copies you saved or shared somewhere else stay there until you delete them yourself.')])
    doc(app, 'support', 'Support', day, '', [('Contact', f'Email {MAIL}. We never ask for a password or payment details by email.')] + app['help'] + [('How do I move to a new phone?', app['move']), ('How do I delete my data?', 'See Delete your data at the top of this page.')])
    plans = f'{SITE}/{app["slug"]}/plans.json'
    if not os.path.exists(plans): open(plans, 'w').write(json.dumps({'_readme': f"{app['name']} update gate. minBuild above an install's build = it must update; latestBuild above it = a soft new-version card once. 0 = nobody is asked. Raise latestBuild only after a build is live in that store.", 'update': {'android': {'minBuild': 0, 'latestBuild': 0}, 'ios': {'minBuild': 0, 'latestBuild': 0}}}, indent=2) + '\n')
    print(app['slug'], 'done')
