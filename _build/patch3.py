s=open('build.py').read()
def rep(a,b):
    global s
    assert a in s,a[:80]
    s=s.replace(a,b)
rep("TOPO = {k: open(f'/home/claude/sitegen/{k}.svg').read() for k in ('head', 'head_s', 'selfie')}",
"""TOPO = {k: open(f'/home/claude/sitegen/{k}.svg').read() for k in ('head', 'head_s', 'selfie', 'getaria', 'ph0', 'ph1', 'ph2', 'ph3', 'ph4', 'ph5')}
for d_ in ('lm', 'fonts'):
    os.makedirs(f'{OUT}/{d_}', exist_ok=True)
    for f_ in os.listdir(f'/home/claude/sitegen/{d_}'): shutil.copy(f'/home/claude/sitegen/{d_}/{f_}', f'{OUT}/{d_}/{f_}')
def lm(key, photo=None, r='', alt=''):
    return f'<div class="lm{" x" if photo else ""}">' + (f'<img src="{r}lm/{photo}.jpg" alt="{alt}" loading="lazy">' if photo else '') + TOPO[key] + '</div>'
def frame(key, title, sub, photo=None, r=''):
    return f'<figure class="fr">{lm(key, photo, r, title)}<figcaption><b>{title}</b><span>{sub}</span>' + ('' if photo else '<small>Photo to come</small>') + '</figcaption></figure>'
CH = '<i class="chev" aria-hidden="true"><b></b><b></b><b></b></i>'
GLOSS = {'TOGAF 9': 'The Open Group Architecture Framework, version 9: the most widely used method for developing and governing enterprise architecture.', 'TOGAF': 'The Open Group Architecture Framework: the most widely used method for developing and governing enterprise architecture.', 'ITIL': 'A framework of practices for IT service management: how services are designed, delivered and supported.', 'SAFe': 'Scaled Agile Framework: coordinates many agile teams on one large program.', 'ATAM': 'Architecture Tradeoff Analysis Method, from Carnegie Mellon: a structured way to test design decisions against quality goals.', 'SIPOC': 'Suppliers, Inputs, Process, Outputs, Customers: a one-page map of a process.', 'TCO': 'Total cost of ownership: what a system costs to buy, run and retire.', 'BCDR': 'Business continuity and disaster recovery: keeping critical functions running through a disruption.', 'M&amp;A': 'Mergers and acquisitions; here, integrating the technology of two companies.', 'Snowflake': 'A cloud data platform for warehousing and analytics.', 'Databricks': 'A cloud platform for data engineering, analytics and machine learning.', 'Kubernetes': 'An open-source system for running and scaling containerized applications.', 'Terraform': 'A tool for defining infrastructure as code.', 'Ansible': 'An automation tool for configuring servers and deploying software.', 'Amazon Bedrock': 'The AWS managed service for building with foundation models.', 'Model Context Protocol': 'An open standard for connecting AI models to tools and data.', 'PaaS': 'Platform as a service: a managed place to run applications without managing servers.', 'Cloud Foundry': 'An open-source platform as a service for deploying applications.', 'Salesforce Service Cloud': 'The Salesforce customer service and contact center platform.', 'Denodo': 'A data virtualization platform: one query layer over many sources.', 'Informatica': 'A data integration and data management platform.', 'architecture review boards': 'Governance bodies that review designs against standards before they are built.', 'FLOT': 'A four-drug chemotherapy regimen used for esophageal and stomach cancers.', 'DB2': 'The IBM relational database, common on mainframes.', 'COMSCC': 'COM Sports Car Club: a New England time-trial club.', 'SCDA': 'Sports Car Driving Association: runs track days across the Northeast.', 'OCR': 'Optical character recognition: turning scanned documents into text.', 'data lake': 'One low-cost store that holds raw data of every type for later analysis.', 'solution profiles': 'Short documents that frame a proposed solution: scope, options, risks and cost.'}
GK = sorted(GLOSS, key=len, reverse=True)
VOID = {'img', 'br', 'source', 'input', 'hr', 'path', 'circle', 'meta', 'link', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'use', 'stop'}
SKIPT = {'a', 'h1', 'h2', 'h3', 'h4', 'button', 'svg', 'script', 'style', 'nav', 'cite', 'small', 'figcaption', 'blockquote', 'canvas', 'iframe', 'video'}
def tips(html):
    used = set(); out = []; stack = []
    for part in re.split(r'(<[^>]+>)', html):
        if part.startswith('<'):
            m = re.match(r'<(/?)([a-zA-Z0-9]+)', part)
            if m:
                tag = m.group(2).lower()
                if m.group(1):
                    while stack:
                        if stack.pop()[0] == tag: break
                elif not part.endswith('/>') and tag not in VOID:
                    stack.append((tag, tag in SKIPT or bool(re.search(r'class="[^"]*\\b(tc|mono|btn|chip|tiny|tt|rail|who|stand|rt|cloud|by|tags|clients|turn|glance|flow)\\b', part))))
            out.append(part); continue
        if not part.strip() or any(f for _, f in stack) or not any(t in ('p', 'li') for t, _ in stack): out.append(part); continue
        hits = []
        for k in GK:
            if k in used: continue
            m = re.search(r'(?<![\\w-])' + re.escape(k) + r'(?![\\w-])', part)
            if m and not any(a < m.end() and m.start() < b for a, b, _ in hits): hits.append((m.start(), m.end(), k)); used.add(k)
        pos = 0; buf = ''
        for a, b, k in sorted(hits): buf += part[pos:a] + f'<span class="tt" tabindex="0" data-tip="{html_mod.escape(GLOSS[k], quote=True)}">{part[a:b]}</span>'; pos = b
        out.append(buf + part[pos:])
    return ''.join(out)""")
if 'import html as html_mod' not in s: s='import html as html_mod\n'+s
rep("""<main>{contact(body, r)}</main>""","""<main>{tips(decor(contact(body, r)))}</main>""")
rep("def page(path, title, body, desc=''):","""def decor(b):
    b = re.sub(r'\\s*→</a>', CH + '</a>', b)
    return re.sub(r'(<p class="mono eyebrow"[^>]*>)', r'\\1' + CH.replace('class="chev"', 'class="chev l"'), b)
def page(path, title, body, desc=''):""")
a=s.index('<footer>'); b=s.index('</footer>',a)
s=s[:a]+"""<footer><div class="chk" aria-hidden="true"></div><div class="wrap"><span>Jesse Myer · Enterprise and AI architect · Clarity from complexity.</span><span class="fl"><a href="https://github.com/JesseMyer">{mi('github', r)}GitHub</a><a href="{LI}">{mi('linkedin', r)}LinkedIn</a><a href="https://myersmiles.com">{mi('flag', r)}MyersMiles.com</a><a href="https://hige.gg">{mi('robot', r)}Hige.GG</a><a href="https://github.com/JesseMyer/miskatonic">{mi('book', r)}Miskatonic</a><a href="https://icons8.com">Icons by Icons8</a></span></div>"""+s[b:]
rep("Enterprise and AI architect · Wittij Consulting","Enterprise and AI architect")
rep('aria-pressed="true">All 29</button>','aria-pressed="true">All</button>')
a=s.index('<p class="sub rise">What I delivered'); b=s.index('</p>',a)+4; s=s[:a]+s[b:]
rep("See all 29 projects &amp; perspectives","Projects &amp; Perspectives")
rep("<h1>Eight employers, <em>one through-line.</em></h1>","")
rep("'JPMorgan': 'bank'","'JPMorgan': 'chase'"); rep("'UnitedHealth': 'health'","'UnitedHealth': 'unitedhealth'")
rep("""<span class="av">{TOPO['head_s']}</span>""","""<span class="av">{lm('head_s', 'head', '', 'Jesse Myer')}</span>""")
rep("""''.join(f'<blockquote class="pull serif" style="margin:28px 0 0;font-size:34px">“{E(q)}”<cite>{E(w)}</cite></blockquote>' for q, w in RECS)""","""'<div class="cloud">' + ''.join(f'<figure class="s{(i * 3) % 5}"><q>{E(q)}</q><figcaption>{E(w)}</figcaption></figure>' for i, (q, w) in enumerate(RECS)) + '</div>'""")
rep("RECS = [('Jesse was indispensable.', 'Matthew Daniels, VP Chief Architect, Lincoln Financial'),","RECS = [('Jesse was indispensable.', 'Matthew Daniels, VP Chief Architect, Lincoln Financial'), ('strong, executable recommendations', 'Matthew Daniels, Lincoln Financial'), ('amazing presentations', 'Matthew Daniels, Lincoln Financial'),")
rep("aspect-ratio:4/3;object-fit:cover;object-position:82% 50%;background:#0D1412","aspect-ratio:1/1;object-fit:cover;object-position:100% 50%;background:#0D1412")
rep("""style="width:100%;border-radius:22px;aspect-ratio:4/3;object-fit:cover;background:var(--panel)">""","""style="width:100%;border-radius:22px;aspect-ratio:4/3;object-fit:contain;background:#0C1512">""")
rep("""    return f'<section class="sec"><p class="mono n">{n} · {label}</p>""","""    ic = next((v for k_, v in (('situ', 'compass'), ('task', 'checklist'), ('need', 'checklist'), ('action', 'automation'), ('solu', 'automation'), ('result', 'chart'), ('outcome', 'chart'), ('trade', 'scales'), ('lead', 'conference')) if k_ in label.lower()), 'flag'); FLOW.append((n, label, ic))
    return f'<section class="sec" id="s{n}"><p class="mono n">{mi(ic, "../")}{n} · {label}</p>""")
rep("def vid(k, name, alt):","FLOW = []\ndef vid(k, name, alt):")
rep("""    page(f'p/{it["slug"]}.html', d['name'] + ' · Jesse Myer', body, scrub(d['one']))""","""    flow = '<section class="sec flowsec"><div class="flow">' + ''.join(f'<a href="#s{n}">{mi(ic, "../")}<small>{n}</small><b>{E(label)}</b></a>' for n, label, ic in FLOW) + '</div>' + (f'<div class="bign"><b>{E(scrub(str(d["big"])))}</b><span>{E(scrub(d.get("bigCap") or ""))}</span></div>' if d.get('big') else '') + '</section>'
    i_ = body.index('</section>') + 10; body = body[:i_] + flow + body[i_:]; FLOW.clear()
    page(f'p/{it["slug"]}.html', d['name'] + ' · Jesse Myer', body, scrub(d['one']))""")
rep("""    rail = f'<aside class="rail"><p class="mono">{E(topic)}</p><p class="rt">{mins} min read</p>'""","""    tic = {'Cloud': 'cloud', 'Customer': 'headset', 'Data': 'database', 'Transformation': 'workflow', 'Architecture': 'blueprint', 'About': 'flag'}; ic = next((v for k_, v in tic.items() if k_.lower() in topic.lower()), 'layers')
    nf = len(sp.find_all('img')); glance = f'<div class="glance"><span>{mi(ic, back)}{E(topic)}</span><span>{mi("book", back)}{mins} min read<i class="bar" style="--v:{min(1, mins / 14):.2f}"></i></span>' + (f'<span>{mi("layers", back)}{len(toc)} sections</span>' if len(toc) > 1 else '') + (f'<span>{mi("camera", back)}{nf} figures</span>' if nf else '') + CH + '</div>'
    rail = f'<aside class="rail"><p class="mono">{E(topic)}</p><p class="rt">{mins} min read</p>'""")
rep("""    return f'<div class="progress" aria-hidden="true"></div><div class="art">{rail}""","""    return f'<div class="progress" aria-hidden="true"></div>{glance}<div class="art">{rail}""")
a=s.index('about_body = """'); b=s.index("about = '<section class=\"art-head\">")
s=s[:a]+open('about_body.txt').read()+s[b:]
rep("""<div class="tp big">' + TOPO['head'] + '</div>""","""<div class="tp big">' + lm('head', 'head', '', 'Jesse Myer') + '</div>""")
rep("""about += article(about_body, 'About', '').replace('TOPO_SELFIE', TOPO['selfie'])""","""FRAMES = '<section class="sec frames-sec"><p class="mono n">' + mi('camera') + 'Field log</p><h2>Track <em>and travel.</em></h2><div class="frames">' + frame('ph0', 'Lime Rock Park', 'Lakeville, Connecticut') + frame('getaria', 'Getaria', 'Basque Country, Spain', 'getaria') + frame('ph1', 'Watkins Glen International', 'New York') + frame('ph3', 'Edinburgh', 'Scotland') + frame('ph2', 'Circuit of the Americas', 'Austin, Texas') + frame('ph4', 'Night sky', 'East Haddam, Connecticut') + '</div></section>'
about += article(about_body, 'About', '').replace('TOPO_SELFIE', lm('selfie', 'selfie', '', 'Jesse Myer in Getaria')) + FRAMES""")
rep("page('index.html', 'Jesse Myer · Enterprise and AI Architect', home,","""STRIP = '<section class="sec frames-sec"><p class="mono n">' + mi('flag') + 'Off the clock</p><h2>Track, camera, <em>cockpit.</em></h2><div class="frames">' + frame('ph0', 'Lime Rock Park', 'Lakeville, Connecticut') + frame('getaria', 'Getaria', 'Basque Country, Spain', 'getaria') + frame('ph1', 'Watkins Glen International', 'New York') + '</div><p class="ss"><a class="und" href="about.html">More about me →</a></p></section>'
i_ = home.rindex('<section class="cta"'); home = home[:i_] + STRIP + home[i_:]
page('index.html', 'Jesse Myer · Enterprise and AI Architect', home,""")
open('build.py','w').write(s)
open('site.css','a').write(open('add3.css').read())
