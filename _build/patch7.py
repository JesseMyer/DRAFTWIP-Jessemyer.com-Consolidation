p = '/home/claude/sitegen/build.py'; s = open(p).read(); n = 0
def rep(a, b, cnt=1):
    global s, n
    assert s.count(a) >= 1, a[:70]; s = s.replace(a, b) if cnt == 0 else s.replace(a, b, cnt); n += 1
rep('and the hard calls between them.</p>', 'and the hard calls between them, and I mentor the architects and engineers who carry the work forward.</p>')
# native article
rep("old2new = {e['post']['fullUrl']", """NAT = dict(kind='e', slug='twelve-programs-one-site', topic='data', t='Twelve Programs, One Site', l='How twelve programs became one story format and three websites became one, and the toolchain that did the work.', y='2026-11-25', native=True)
shutil.copy(f'{TH}a_17.gif', f'{OUT}/anim/{NAT["slug"]}.gif'); shutil.copy(f'{HERO}a_17.gif', f'{OUT}/anim/{NAT["slug"]}-hero.gif')
order.insert(0, NAT)
old2new = {e['post']['fullUrl']""")
rep("# ---------- programs", """e = NAT; body = open('/home/claude/sitegen/art17.html').read(); assert '—' not in body
anim = f'<img src="../anim/{e["slug"]}-hero.gif" alt="" style="width:100%;border-radius:22px;aspect-ratio:4/3;object-fit:contain;background:#0C1512">'
art = article(body, TOPICS[e['topic']]).replace('SANKEY1', open('/home/claude/sitegen/sk1.svg').read()).replace('SANKEY2', open('/home/claude/sitegen/sk2.svg').read())
page(f'p/{e["slug"]}.html', 'Twelve Programs, One Site: How the STAR Alignment Was Built · Jesse Myer', head(e, 'Twelve Programs, <em>One Site</em>', E(e['l']), anim, '2026') + art + related(e), e['l'], kind='article', og=e['slug'], year=e['y'])
# ---------- programs""")
rep('The archive · 29 perspectives', 'The archive · {len(order)} perspectives') if 'The archive · 29 perspectives' in s else None
# SEO head
rep('<meta name="author" content="Jesse Myer">', '<link rel="icon" href="{"/" if base else "R_"}favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="{"/" if base else "R_"}apple-touch-icon.png"><link rel="manifest" href="{"/" if base else "R_"}site.webmanifest"><link rel="alternate" type="application/rss+xml" title="Jesse Myer: Projects &amp; Perspectives" href="{BASE}feed.xml"><meta name="theme-color" content="#0C1512"><meta name="robots" content="{"noindex,follow" if path == "404.html" else "index,follow,max-image-preview:large,max-snippet:-1"}"><meta name="author" content="Jesse Myer"><meta property="og:locale" content="en_US">{ART_}<meta property="og:image:alt" content="{E(title)}"><meta name="twitter:image:alt" content="{E(title)}">')
rep("    SEO = ('<base href=\"/\">'", "    ART_ = ('<meta property=\"article:author\" content=\"Jesse Myer\">' + (f'<meta property=\"article:published_time\" content=\"{str(year)[:10]}\">' if year and int(str(year)[:4]) >= 2022 else '')) if kind == 'article' else ''\n    if path == 'index.html': ld.append({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Jesse Myer', 'url': BASE, 'description': 'Enterprise and AI architect. Clarity from complexity.', 'inLanguage': 'en-US', 'author': {'@type': 'Person', 'name': 'Jesse Myer'}})\n    if path == 'perspectives.html': ld.append({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Projects & Perspectives', 'url': url, 'hasPart': [{'@type': 'Article', 'headline': i['t'], 'url': BASE + 'p/' + i['slug'] + '.html'} for i in order]})\n    SEO = ('<base href=\"/\">'")
# 404
rep('<p class="mono eyebrow">Off track</p><h1>That page <em>is not here.</em></h1>', '<p class="n404" aria-hidden="true">404</p><p class="mono eyebrow">Off track</p><h1>That page <em>is not here.</em></h1>')
rep('<p class="ss"><a class="btn lg" href="perspectives.html">Projects &amp; Perspectives →</a></p>', '<p class="e404"><a class="btn lg" href="perspectives.html">Projects &amp; Perspectives →</a><a class="btn lg" href="experience.html">Experience</a><a class="btn lg" href="about.html">About</a><a class="btn lg" href="index.html">Home</a></p>')
# sitemap lastmod, manifest, feed, cv redirect
rep("''.join(f'<url><loc>{u}</loc></url>\\n' for u in SITEMAP)", "''.join(f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\\n' for u in SITEMAP)")
rep("open(f'{OUT}/robots.txt', 'w')", """import datetime, email.utils
TODAY = datetime.date.today().isoformat()
json.dump({'name': 'Jesse Myer', 'short_name': 'Jesse Myer', 'description': 'Enterprise and AI architect. Clarity from complexity.', 'start_url': '/', 'display': 'minimal-ui', 'background_color': '#0C1512', 'theme_color': '#0C1512', 'icons': [{'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}, {'src': '/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, open(f'{OUT}/site.webmanifest', 'w'), indent=1)
def rfc(d): return email.utils.format_datetime(datetime.datetime.fromisoformat(d[:10] + 'T12:00:00+00:00'))
fe = sorted([i for i in order if i.get('y')], key=lambda i: i['y'], reverse=True)
open(f'{OUT}/feed.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Jesse Myer: Projects &amp; Perspectives</title><link>' + BASE + '</link><atom:link href="' + BASE + 'feed.xml" rel="self" type="application/rss+xml"/><description>Essays and delivered programs from an enterprise and AI architect.</description><language>en-us</language>\\n' + ''.join(f'<item><title>{E(i["t"])}</title><link>{BASE}p/{i["slug"]}.html</link><guid>{BASE}p/{i["slug"]}.html</guid><pubDate>{rfc(i["y"])}</pubDate><description>{E(i["l"])}</description></item>\\n' for i in fe) + '</channel></rss>\\n')
open(f'{OUT}/humans.txt', 'w').write('Author: Jesse Myer, enterprise and AI architect\\nSite: https://jessemyer.com\\nContact: https://www.linkedin.com/in/jessemyer\\nBuilt with: Python generator, Claude, Cursor, Git, Pillow, gifsicle, ffmpeg, Playwright\\n')
open(f'{OUT}/robots.txt', 'w')""")
rep("'/contact': 'about.html'})", "'/contact': 'about.html', '/curriculum-vitae': 'experience.html'})")
open(p, 'w').write(s); print('ok', n)
