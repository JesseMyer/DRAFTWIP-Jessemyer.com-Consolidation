import html as html_mod
import json, re, os, shutil, html, subprocess, sys
from bs4 import BeautifulSoup
from PIL import Image
OUT = '/home/claude/site_out'; EXP = '/mnt/user-data/uploads/jessemyer_com_export/'; STAR = '/home/claude/jessemyer/12projectsstar/'
TH = '/home/claude/design/thumbs2/'; HERO = '/home/claude/design/hero/'; HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
shutil.rmtree(OUT, ignore_errors=True)
for d in ('css', 'js', 'img/p', 'anim', 'media', 'p', 'files'): os.makedirs(f'{OUT}/{d}')
import base64 as b64_
open(f'{OUT}/css/site.css', 'w').write(open(f'{HERE}/site.css').read() + '\n' + ''.join((lambda d: f'.i-{f_[:-4]}{{-webkit-mask-image:url(data:image/png;base64,{d});mask-image:url(data:image/png;base64,{d})}}')(b64_.b64encode(open(f'/home/claude/sitegen/logo/{f_}', 'rb').read()).decode()) for f_ in sorted(os.listdir('/home/claude/sitegen/logo')) if f_.endswith('.png')))
shutil.copy('/home/claude/design/up/grain.png', f'{OUT}/img/grain.png')
TOPO = {k: open(f'/home/claude/sitegen/{k}.svg').read() for k in ('head', 'head_s', 'selfie', 'getaria', 'abhero') + tuple(f'c{i:02d}' for i in range(19))}
CAR = json.load(open('/home/claude/sitegen/car/meta.json'))
for f_ in os.listdir('/home/claude/sitegen/files'): shutil.copy('/home/claude/sitegen/files/' + f_, f'{OUT}/files/{f_}')
for d_ in ('lm', 'fonts'):
    os.makedirs(f'{OUT}/{d_}', exist_ok=True)
    for f_ in os.listdir(f'/home/claude/sitegen/{d_}'): shutil.copy(f'/home/claude/sitegen/{d_}/{f_}', f'{OUT}/{d_}/{f_}')
def lm(key, photo=None, r='', alt='', lazy=False):
    if lazy: open(f'{OUT}/lm/{key}.svg', 'w').write(TOPO[key])
    return f'<div class="lm{" x" if photo else ""}"' + (f' data-topo="{r}lm/{key}.svg"' if lazy else '') + '>' + (f'<img src="{r}lm/{photo}.jpg" alt="{alt}" loading="lazy">' if photo else '') + ('' if lazy else TOPO[key]) + '</div>'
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
                    stack.append((tag, tag in SKIPT or bool(re.search(r'class="[^"]*\b(tc|mono|btn|chip|tiny|tt|rail|stand|rt|cloud|by|clients|turn|glance|flow)\b', part)), tag in ('p', 'li') or 'class="tags"' in part))
            out.append(part); continue
        if not part.strip() or any(f for _, f, _ in stack) or not any(al for _, _, al in stack): out.append(part); continue
        hits = []
        for k in GK:
            if k in used: continue
            m = re.search(r'(?<![\w-])' + re.escape(k) + r'(?![\w-])', part)
            if m and not any(a < m.end() and m.start() < b for a, b, _ in hits): hits.append((m.start(), m.end(), k)); used.add(k)
        pos = 0; buf = ''
        for a, b, k in sorted(hits): buf += part[pos:a] + f'<span class="tt" tabindex="0" data-tip="{html_mod.escape(GLOSS[k], quote=True)}">{part[a:b]}</span>'; pos = b
        out.append(buf + part[pos:])
    return ''.join(out)
star = json.load(open('/home/claude/design/star.json')); man = json.load(open(EXP + 'manifest.json'))
url2file = {a['url']: a['file'] for a in man['assets'] if 'file' in a}
TOPICS = {'cloud': 'Cloud, platform and resilience', 'cust': 'Customer and channel', 'data': 'Data, AI and governance', 'xf': 'Transformation', 'craft': 'Architecture practice'}
YR = re.compile(r',?\s*\b(?:in |since )?(?:19[89]\d|20[0-2]\d)(?:\s+(?:to|TO)\s+(?:present|Q\d\s+)?(?:(?:19|20)\d\d)?)?\b')
def scrub(s):
    if not isinstance(s, str): return s
    s = s.replace('SQL Server 2016', 'SQL Server').replace('DMA 2012 BENCHMARKS', 'DMA BENCHMARKS')
    s = YR.sub('', s); s = re.sub(r'\s+([.,;:])', r'\1', s); s = re.sub(r'^[\s:,·]+', '', s); s = re.sub(r',\s*\(', ' (', s); s = re.sub(r'\s{2,}', ' ', s)
    return s.replace('—', ',').strip(' ·')
def em(s): return re.sub(r'\*(.+?)\*', r'<em>\1</em>', E(scrub(s)))
PROG = [('bcdr', 'the-alternate', 'cloud'), ('liberty', 'liberty-life-m-and-a', 'cloud'), ('cloud', 'cloud-readiness', 'cloud'), ('paas', 'bare-metal-to-platform', 'cloud'), ('datasci', 'signal-from-noise', 'data'), ('comp', 'comp-consolidation', 'data'), ('burning', 'burning-platform', 'data'), ('govern', 'governance-at-scale', 'data'), ('prescreen', 'prescreen-of-one', 'cust'), ('aetna', 'the-switchboard', 'cust'), ('vision', 'vision-ai-seed', 'cust'), ('wreck', 'the-wreck-in-3d', 'cust')]
ESS = [('ai-assisted-job-search', 'The AI-Assisted Job Search', 'Field notes from a senior search run on a purpose-built AI toolchain.', 'data'), ('identity-insurance-2125', 'Identity Insurance 2125', 'Blue-ocean markets, a century ahead of us.', 'xf'), ('can-ai-do-ea-work', 'Can AI do EA work?', 'ChatGPT and Midjourney, put through an architect’s paces.', 'data'), ('enterprise-architecture-archaeology', 'Enterprise Architecture Archaeology', 'Sifting the strata of systems for what still matters.', 'craft'), ('digital-transformation-3-enterprise-eudaimonia', 'Digital Transformation 3.0: Enterprise Eudaimonia', 'Part three of three; what a flourishing enterprise looks like.', 'xf'), ('zui-architecture-template', 'ZUI Architecture Template', 'Two free zoomable templates for architecture modeling.', 'craft'), ('digital-transformation-3-how', 'Digital Transformation 3.0: How?', 'Part two; dexterity, product focus, simpler governance.', 'xf'), ('digital-transformation-3-adapt-or-die', 'Digital Transformation 3.0: Adapt or Die', 'Part one; adaptability as the core tenet.', 'xf'), ('storytelling-for-architects', 'Storytelling for Architects', 'Leadership is storytelling; tips from unfamiliar places.', 'craft'), ('fui-animated-gifs-zero-ui', 'FUI, Animated GIFs and Zero UI', 'Engaging presentations and artifacts.', 'craft'), ('minimum-viable-product-in-hollywood', 'Minimum Viable Product in Hollywood', 'A studio’s MVP experiment, and what any enterprise can take from it.', 'xf'), ('urban-planning-and-big-data', 'Urban Planning Theories and Big Data', 'A science born of industrial change, applied to the enterprise.', 'craft'), ('data-visualization-for-architects', 'Data Visualization for Architects', 'The tools and people that made me a better presenter.', 'craft'), ('a-case-for-ai-for-ea', 'A Case for A.I. for E.A.', 'Why machine learning is the inevitable future of the practice.', 'data'), ('seeing-the-vertical', 'Seeing the Vertical', 'The different questions an enterprise architect asks.', 'craft'), ('rethinking-ea-training', 'Rethinking EA Training', 'How architects should actually be taught.', 'craft'), ('what-do-you-do', 'What Do You Do?', 'The question that is always hard to answer.', 'craft')]
decks = {d['key']: d for d in star['decks']}
items = []
for k, slug, tp in PROG:
    d = decks[k]; shutil.copy(f'{TH}p_{k}.gif', f'{OUT}/anim/{slug}.gif'); items.append(dict(kind='p', key=k, slug=slug, topic=tp, t=d['name'], l=scrub(d['one']), d=d))
ess = []
for i, (slug, t, l, tp) in enumerate(ESS):
    shutil.copy(f'{TH}a_{i:02d}.gif', f'{OUT}/anim/{slug}.gif'); shutil.copy(f'{HERO}a_{i:02d}.gif', f'{OUT}/anim/{slug}-hero.gif')
    ess.append(dict(kind='e', slug=slug, topic=tp, t=t, l=l, post=man['posts'][i]))
order = []
for i in range(17):
    if i < 12: order.append(items[i])
    order.append(ess[i])
NAT = dict(kind='e', slug='twelve-programs-one-site', topic='data', t='Twelve Programs, One Site', l='How twelve programs became one story format and three websites became one, and the toolchain that did the work.', y='2026-11-25', native=True)
shutil.copy(f'{TH}a_17.gif', f'{OUT}/anim/{NAT["slug"]}.gif'); shutil.copy(f'{HERO}a_17.gif', f'{OUT}/anim/{NAT["slug"]}-hero.gif')
order.insert(0, NAT)
old2new = {e['post']['fullUrl']: 'p/' + e['slug'] + '.html' for e in ess}
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,100..600;1,9..144,100..600&family=IBM+Plex+Mono:wght@300;400&family=IBM+Plex+Sans:ital,wght@0,100;0,200;0,300;0,400;0,600;1,200;1,300&display=swap">'
JS = """(function(){var r=document.documentElement,k='jm-theme';try{var s=localStorage.getItem(k);if(s)r.dataset.theme=s}catch(e){}
var b=document.getElementById('tgl');function lab(){b.setAttribute('aria-pressed',r.dataset.theme==='light'?'true':'false')}if(b){lab();b.addEventListener('click',function(){r.dataset.theme=r.dataset.theme==='light'?'dark':'light';try{localStorage.setItem(k,r.dataset.theme)}catch(e){}lab()})}
var chips=[].slice.call(document.querySelectorAll('.chip')),cards=[].slice.call(document.querySelectorAll('#archive-grid .card')),cnt=document.getElementById('cnt');
function pick(v){chips.forEach(function(c){c.setAttribute('aria-pressed',c.dataset.t===v?'true':'false')});var n=0;cards.forEach(function(c){var on=v==='all'||c.dataset.t===v;c.hidden=!on;if(on)n++});if(cnt)cnt.textContent=n+(v==='all'?' perspectives, one list':' perspectives')}
chips.forEach(function(c){c.addEventListener('click',function(){pick(c.dataset.t)})});
var g=document.querySelector('.hero .ghost');if(g&&matchMedia('(pointer:fine)').matches)addEventListener('mousemove',function(e){g.style.translate=((e.clientX/innerWidth-.5)*-40).toFixed(1)+'px '+((e.clientY/innerHeight-.5)*-26).toFixed(1)+'px'});
})();
(function(){var em=document.querySelector('.cx'),cv=em&&em.querySelector('canvas'),w=em&&em.querySelector('.cxw');if(!cv||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var x=cv.getContext('2d'),P=26,dpr=Math.min(2,devicePixelRatio||1),W=0,H=0,seeds=[],br=[],t0=0,f=0,root=document.documentElement;
function col(n){return getComputedStyle(root).getPropertyValue(n).trim()}
function size(){var r=em.getBoundingClientRect();W=r.width+P*2;H=r.height+P*2;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+'px';cv.style.height=H+'px';x.setTransform(dpr,0,0,dpr,0,0);seeds=[];var tn=w.firstChild,rg=document.createRange();for(var i=0;i<tn.length;i++){rg.setStart(tn,i);rg.setEnd(tn,i+1);var b=rg.getBoundingClientRect();seeds.push({x:b.left-r.left+P+b.width/2,y0:b.top-r.top+P+b.height*.36,y1:b.bottom-r.top+P-b.height*.27,w:b.width})}}
function reset(){br=[];seeds.forEach(function(s){var n=1+(Math.random()*2|0);for(var k=0;k<n;k++){var up=Math.random()<.55;br.push({pts:[{x:s.x+(Math.random()-.5)*s.w*.7,y:up?s.y0:s.y1}],a:(up?-1:1)*Math.PI/2+(Math.random()-.5)*1.3,len:0,max:7+Math.random()*13,d:Math.random()*2400,kids:0})}});t0=performance.now();em.classList.remove('gl')}
function step(b){var p=b.pts[b.pts.length-1];b.a+=(Math.random()-.5)*.6;var q={x:p.x+Math.cos(b.a)*3,y:p.y+Math.sin(b.a)*3};b.pts.push(q);b.len+=3;if(b.len>6&&b.kids<2&&Math.random()<.1&&br.length<150){b.kids++;br.push({pts:[q],a:b.a+(Math.random()<.5?-1:1)*(.6+Math.random()*.7),len:0,max:b.max*.65,d:0,kids:1})}}
function draw(now){var t=now-t0;f++;x.clearRect(0,0,W,H);var gl=t>5400&&t<5950;
if(t<4600&&f%3===0)br.forEach(function(b){if(t>b.d&&b.len<b.max)step(b)});
if(t<5950){var c1=col('--acc'),c2=col('--acc'),c3=col('--hot');x.lineWidth=1;br.forEach(function(b,i){if(b.pts.length<2)return;x.strokeStyle=c1;x.globalAlpha=.75;x.beginPath();b.pts.forEach(function(p,j){var ox=gl?(Math.random()-.5)*8:0;j?x.lineTo(p.x+ox,p.y):x.moveTo(p.x+ox,p.y)});x.stroke();var e=b.pts[b.pts.length-1];x.globalAlpha=1;x.fillStyle=i%5===0?c3:c2;x.beginPath();x.arc(e.x+(gl?(Math.random()-.5)*12:0),e.y,b.len>=b.max?2.2:1.5,0,7);x.fill()});
if(gl){em.classList.add('gl');x.setTransform(1,0,0,1,0,0);for(var k=0;k<6;k++){var y=Math.random()*cv.height|0,h=(4+Math.random()*16)*dpr|0;x.drawImage(cv,0,y,cv.width,h,(Math.random()-.5)*40*dpr,y,cv.width,h)}x.setTransform(dpr,0,0,dpr,0,0)}}
else em.classList.remove('gl');
if(t>7800)reset();requestAnimationFrame(draw)}
size();reset();addEventListener('resize',function(){size();reset()});if(document.fonts&&document.fonts.ready)document.fonts.ready.then(function(){size();reset()});requestAnimationFrame(draw)})();
(function(){var mb=document.getElementById('mb'),h=document.querySelector('header.nav');if(mb){mb.addEventListener('click',function(){var o=h.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false')});h.querySelectorAll('nav a').forEach(function(a){a.addEventListener('click',function(){h.classList.remove('open')})})}
if(!('IntersectionObserver' in window))return;
var TPQ={};window.__tp=function(k,x){for(var u in TPQ){if(u.slice(-k.length)===k){TPQ[u].forEach(function(t){t.insertAdjacentHTML('beforeend',x)});delete TPQ[u]}}};\nvar io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('offs',!e.isIntersecting);if(e.isIntersecting&&e.target.dataset.topo){var t=e.target,u=t.dataset.topo;delete t.dataset.topo;(TPQ[u]=TPQ[u]||[]).push(t);var sc=document.createElement('script');sc.src=u.replace(/\\.svg$/,'.js');sc.async=true;document.head.appendChild(sc)}})},{rootMargin:'160px'});
document.querySelectorAll('.lm,.chev,.rdr,.tm').forEach(function(e){io.observe(e)});
var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;var p=v.play();if(p&&p.catch)p.catch(function(){})}else if(v.src)v.pause()})},{rootMargin:'200px'});
if(matchMedia('(prefers-reduced-motion: reduce)').matches){document.querySelectorAll('video.lv').forEach(function(v){v.controls=true;v.preload='metadata';v.src=v.dataset.src})}else document.querySelectorAll('video.lv').forEach(function(v){vo.observe(v)})})();
document.querySelectorAll('.car').forEach(function(car){var v=car.querySelector('.cv'),c=car.querySelector('.cc b'),n=v.children.length;function w(){return v.children[0].getBoundingClientRect().width}function cur(){return Math.round(v.scrollLeft/w())}function go(i){var mx=Math.round((v.scrollWidth-v.clientWidth)/w());if(i>mx)i=0;if(i<0)i=mx;v.scrollTo({left:i*w(),behavior:'smooth'})}
car.querySelectorAll('.cb').forEach(function(b){b.addEventListener('click',function(){go(cur()+ +b.dataset.d)})});if(c)v.addEventListener('scroll',function(){c.textContent=Math.min(n,cur()+1)},{passive:true});v.setAttribute('tabindex','0');v.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(cur()+1);if(e.key==='ArrowLeft')go(cur()-1)})});"""

JS += """
(function(){var T=[].slice.call(document.querySelectorAll('.prose figure img,.prose .gal img,.duo img,.lm img')).filter(function(i){return !i.closest('a,.av,nav,button')});if(!T.length||!window.HTMLDialogElement)return;
var d=document.createElement('dialog');d.className='zd';d.setAttribute('aria-label','Full image');d.innerHTML='<button type="button" class="zx" aria-label="Close full image">Close</button><figure><img alt=""><figcaption></figcaption></figure>';document.body.appendChild(d);
var im=d.querySelector('img'),cp=d.querySelector('figcaption'),last;
function open(i,from){last=from;im.src=i.currentSrc||i.src;im.alt=i.alt||'';var f=i.closest('figure'),c=f&&f.querySelector('figcaption');cp.textContent=c?c.textContent:(i.alt&&i.alt.indexOf('Figure from')!==0?i.alt:'');d.showModal()}
d.addEventListener('click',function(e){if(e.target!==im)d.close()});d.addEventListener('close',function(){im.removeAttribute('src');if(last&&last.focus)last.focus()});
T.forEach(function(i){var b=document.createElement('button');b.type='button';b.className='zb';b.setAttribute('aria-label','View full image'+(i.alt?': '+i.alt:''));b.innerHTML='<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M9.5 2H14v4.5M14 2 9 7M6.5 14H2V9.5M2 14l5-5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var h=i.closest('.lm')||i.parentNode;if(getComputedStyle(h).position==='static')h.style.position='relative';h.classList.add('zh');h.appendChild(b);b.addEventListener('click',function(e){e.stopPropagation();open(i,b)});
(i.closest('.lm')||i).addEventListener('click',function(){open(i,b)})})})();
"""
open(f'{OUT}/js/site.js', 'w').write(JS)
LI = 'https://www.linkedin.com/in/jessemyer'
CONTACT = os.environ.get('CONTACT_EMAIL', '').strip()
EM1 = f' <a href="mailto:{CONTACT}">Email works too.</a>' if CONTACT else ''
EM2 = f' <a href="mailto:{CONTACT}">Email works too: {CONTACT}</a>' if CONTACT else ''
def contact(b, r):
    return re.sub(r'<a class="btn lg" href="(?:\.\./)?about\.html#contact">([^<]*)</a>', lambda m: f'<div class="reach"><a class="btn lg" href="{LI}">{mi("linkedin", r)}{m.group(1).replace("Get in touch", "Message me on LinkedIn").replace("Ask for the CV", "Ask for the CV on LinkedIn")}</a><p class="tiny">LinkedIn is the preferred way to reach me.{EM1}</p></div>', b)
def mi(k, r='', cls='mi'): return f'<i class="{cls} i-{k}" aria-hidden="true"></i>'
SW = '<span class="sw"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg><i></i></span>'
def decor(b):
    b = re.sub(r'\s*→</a>', CH + '</a>', b)
    return re.sub(r'(<p class="mono eyebrow"[^>]*>)', r'\1' + CH.replace('class="chev"', 'class="chev l"'), b)
BASE = 'https://jessemyer.com/'; SITEMAP = []; OGS = []
PERSON = {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Jesse Myer', 'url': BASE, 'image': BASE + 'lm/head.jpg', 'jobTitle': 'Enterprise and AI Architect', 'worksFor': {'@type': 'Organization', 'name': 'Wittij Consulting'}, 'description': 'Enterprise and AI architect. TOGAF 9 Master Architect with 20+ years across seven Fortune 100 firms.', 'address': {'@type': 'PostalAddress', 'addressRegion': 'CT', 'addressCountry': 'US'}, 'sameAs': ['https://www.linkedin.com/in/jessemyer', 'https://github.com/JesseMyer', 'https://myersmiles.com'], 'knowsAbout': ['Enterprise architecture', 'AI strategy', 'TOGAF', 'M&A integration', 'Cloud architecture', 'Data architecture']}
TITLES = {'p/digital-transformation-3-adapt-or-die.html': 'Digital Transformation 3.0: Adapt or Die · Jesse Myer', 'p/digital-transformation-3-how.html': 'Digital Transformation 3.0: How? · Jesse Myer', 'p/digital-transformation-3-enterprise-eudaimonia.html': 'Digital Transformation 3.0: Enterprise Eudaimonia · Myer'}
def page(path, title, body, desc='', kind='website', og=None, year=None, base=False):
    title = TITLES.get(path, title)
    if len(title) > 60 and ' · Jesse Myer' in title and path not in TITLES:
        t0 = title.replace(' · Jesse Myer', ''); t0 = re.split(r'[:,;] ', t0)[0] if len(re.split(r'[:,;] ', t0)[0]) >= 18 else t0
        title = (t0 if len(t0) <= 46 else t0[:46].rsplit(' ', 1)[0]) + ' · Jesse Myer'
    if len(desc) < 110:
        m_ = re.search(r'<p(?: class="(?:stand|ss|lede)")?>(.{90,}?)</p>', body, re.S); extra = re.sub(r'\s+', ' ', html_mod.unescape(re.sub(r'<[^>]+>', '', m_.group(1)))).strip() if m_ else 'Enterprise and AI architect Jesse Myer: twenty years turning complicated technology estates into plans that can be executed.'
        desc = (desc.rstrip('. ') + '. ' if desc else '') + extra
    if len(desc) > 158: desc = desc[:156].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    url = BASE + ('' if path == 'index.html' else path); ogi = BASE + 'og/' + (og or 'default') + '.jpg'
    if path != '404.html': SITEMAP.append(url)
    ld = [dict(PERSON)] if path in ('index.html', 'about.html') else ([{'@context': 'https://schema.org', '@type': 'ProfilePage', 'name': 'Experience · Jesse Myer', 'url': BASE + 'experience.html', 'mainEntity': {k: v for k, v in PERSON.items() if k != '@context'}}] if path == 'experience.html' else [])
    if kind == 'article':
        a_ = {'@context': 'https://schema.org', '@type': 'Article', 'headline': title.replace(' · Jesse Myer', '').replace(' · Myer', ''), 'description': desc, 'url': url, 'mainEntityOfPage': url, 'inLanguage': 'en-US', 'image': ogi, 'author': {'@type': 'Person', 'name': 'Jesse Myer', 'url': BASE}, 'publisher': {'@type': 'Person', 'name': 'Jesse Myer', 'url': BASE}}
        if year and int(str(year)[:4]) >= 2022: a_['datePublished'] = str(year)[:10]
        ld.append(a_); ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Projects & Perspectives', 'item': BASE + 'perspectives.html'}, {'@type': 'ListItem', 'position': 2, 'name': title.replace(' · Jesse Myer', ''), 'item': url}]})
    ART_ = ('<meta property="article:author" content="Jesse Myer">' + (f'<meta property="article:published_time" content="{str(year)[:10]}">' if year and int(str(year)[:4]) >= 2022 else '')) if kind == 'article' else ''
    if path == 'index.html': ld.append({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Jesse Myer', 'url': BASE, 'description': 'Enterprise and AI architect. Clarity from complexity.', 'inLanguage': 'en-US', 'author': {'@type': 'Person', 'name': 'Jesse Myer'}})
    if path == 'perspectives.html': ld.append({'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Projects & Perspectives', 'url': url, 'hasPart': [{'@type': 'Article', 'headline': i['t'], 'url': BASE + 'p/' + i['slug'] + '.html'} for i in order]})
    SEO = ('<base href="/">' if base else '') + f'<link rel="canonical" href="{url}"><link rel="icon" href="{"/" if base else ""}{"" if base else "R_"}favicon.svg" type="image/svg+xml"><link rel="icon" href="{"/" if base else "R_"}favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="{"/" if base else "R_"}apple-touch-icon.png"><link rel="manifest" href="{"/" if base else "R_"}site.webmanifest"><link rel="alternate" type="application/rss+xml" title="Jesse Myer: Projects &amp; Perspectives" href="{BASE}feed.xml"><meta name="theme-color" content="#0C1512"><meta name="robots" content="{"noindex,follow" if path == "404.html" else "index,follow,max-image-preview:large,max-snippet:-1"}"><meta name="author" content="Jesse Myer"><meta property="og:locale" content="en_US">{ART_}<meta property="og:image:alt" content="{E(title)}"><meta name="twitter:image:alt" content="{E(title)}"><meta property="og:site_name" content="Jesse Myer"><meta property="og:type" content="{"article" if kind == "article" else "website"}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ogi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{ogi}">' + ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
    r = '../' if '/' in path else ''
    doc = f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}">{SEO.replace("R_", r)}{FONTS}<link rel="stylesheet" href="{r}css/site.css"><script>try{{var t=localStorage.getItem('jm-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script></head><body>
<a class="skip" href="#main">Skip to content</a><div class="grain" aria-hidden="true"></div>
<header class="nav"><a class="brand" href="{r}index.html">Jesse <em>Myer</em></a><button class="mb" id="mb" type="button" aria-expanded="false" aria-controls="pn" aria-label="Menu"><i></i><i></i><i></i></button><nav aria-label="Primary" id="pn"><a href="{r}perspectives.html">{mi('layers', r)}Projects &amp; Perspectives</a><a href="{r}experience.html">{mi('checklist', r)}Experience</a><a href="{r}about.html">{mi('flag', r)}About</a></nav><button class="tgl" id="tgl" type="button" aria-label="Switch between dark and light" aria-pressed="false">{SW}</button><a class="btn" href="{LI}" title="LinkedIn is the preferred way to reach me">{mi('linkedin', r)}Get in touch<small>via LinkedIn</small></a></header>
<main id="main">{tips(decor(contact(body, r)))}</main>
<footer><div class="chk" aria-hidden="true"></div><div class="wrap"><span>Jesse Myer · Clarity from complexity.</span><span class="fl"><a href="https://github.com/JesseMyer">{mi('github', r)}GitHub</a><a href="{LI}">{mi('linkedin', r)}LinkedIn</a><a href="https://myersmiles.com">{mi('flag', r)}MyersMiles.com</a><a href="https://hige.gg">{mi('robot', r)}Hige.GG</a><a href="https://github.com/JesseMyer/miskatonic">{mi('book', r)}Miskatonic</a><a href="https://icons8.com">Icons by Icons8</a></span></div></footer>
<script src="{r}js/site.js"></script></body></html>'''
    open(f'{OUT}/{path}', 'w', encoding='utf-8').write(doc)
def card(it, r=''):
    return f'<a class="card" data-t="{it["topic"]}" href="{r}p/{it["slug"]}.html"><span class="th"><img src="{r}anim/{it["slug"]}.gif" alt="" loading="lazy" width="360" height="270"></span><span class="mono k">{E(TOPICS[it["topic"]])}</span><span class="t">{E(it["t"])}</span><span class="l">{E(it["l"])}</span></a>'
def archive(r=''):
    chips = '<button class="chip" type="button" data-t="all" aria-pressed="true">All</button>' + ''.join(f'<button class="chip" type="button" data-t="{k}" aria-pressed="false">{E(v)}</button>' for k, v in TOPICS.items())
    new = sorted([i for i in order if i.get('y')], key=lambda i: i['y'], reverse=True)[:3]
    latest = ''
    return f'{latest}<div class="sech" id="archive"><div class="chips" role="group" aria-label="Filter by topic">{chips}</div></div><div class="grid" id="archive-grid">' + ''.join(card(i, r) for i in order) + '</div>'
# ---------- images
GIFSICLE = '/tmp/wm/node_modules/gifsicle/vendor/gifsicle'; OWN_ANIM = {'zui-architecture-template'}
def wmgif(src, dst, im):
    # original frames, one small domain mark in the quietest corner, URL in the GIF comment block
    from PIL import ImageStat
    W, H = im.size; tw, th = 96, 16; best = None
    for name, (x, y) in {'br': (W - tw - 8, H - th - 6), 'bl': (8, H - th - 6), 'tr': (W - tw - 8, 6), 'tl': (8, 6)}.items():
        sd = 0; lum = 0
        for fr in (0, im.n_frames // 2, im.n_frames - 1):
            im.seek(fr); st = ImageStat.Stat(im.convert('L').crop((x, y, x + tw, y + th))); sd += st.stddev[0]; lum += st.mean[0] / 3
        if best is None or sd < best[0] - 2: best = (sd, name, lum)
    _, name, lum = best; xy = {'br': 'x=w-tw-8:y=h-th-7', 'bl': 'x=8:y=h-th-7', 'tr': 'x=w-tw-8:y=7', 'tl': 'x=8:y=7'}[name]; col = 'white@0.6' if lum < 128 else 'black@0.5'
    tmp = dst + '.tmp.gif'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-filter_complex', f"[0:v]drawtext=fontfile=/home/claude/ttf/IBMPlexMono-Regular.ttf:text='jessemyer.com':fontsize=11:fontcolor={col}:{xy},split[a][b];[a]palettegen=stats_mode=full:reserve_transparent=0[p];[b][p]paletteuse=dither=none:diff_mode=rectangle", tmp], check=True)
    subprocess.run([GIFSICLE, '-O3', '--comment', 'https://jessemyer.com', tmp, '-o', dst], check=True); os.remove(tmp); print('watermarked', dst, name, os.path.getsize(dst) // 1024, 'KB')
imgcache = {}
def asset(url, slug):
    url = url.split('?')[0]; f = url2file.get(url)
    if not f: return None
    if f in imgcache: return imgcache[f]
    src = EXP + f; n = len([1 for v in imgcache.values() if v.startswith(f'img/p/{slug}-')]) + 1
    try:
        im = Image.open(src); fmt = im.format; anim = getattr(im, 'is_animated', False)
        if anim:
            out = f'img/p/{slug}-{n}.gif'
            if slug in OWN_ANIM: wmgif(src, f'{OUT}/{out}', im)
            else: shutil.copy(src, f'{OUT}/{out}')
        else:
            alpha = im.mode in ('RGBA', 'LA', 'P') and 'transparency' in im.info or im.mode in ('RGBA', 'LA')
            if im.size[0] > 1400: im = im.resize((1400, int(im.size[1] * 1400 / im.size[0])), Image.LANCZOS)
            if alpha: out = f'img/p/{slug}-{n}.png'; im.save(f'{OUT}/{out}', optimize=True)
            else: out = f'img/p/{slug}-{n}.jpg'; im.convert('RGB').save(f'{OUT}/{out}', quality=82, optimize=True)
    except Exception as ex:
        print('IMG FAIL', f, ex); return None
    imgcache[f] = out; return out
review = []
OK_TAGS = {'p', 'h2', 'h3', 'h4', 'ul', 'ol', 'li', 'a', 'em', 'strong', 'blockquote', 'br', 'code', 'pre', 'sup', 'sub'}
def clean_text(node):
    for el in node.find_all(True):
        if el.name == 'h1': el.name = 'h2'
        if el.name not in OK_TAGS: el.unwrap(); continue
        href = el.get('href') if el.name == 'a' else None; el.attrs = {}
        if href:
            h = href.replace('https://jessemyer.com', '').replace('http://jessemyer.com', '').replace('https://www.jessemyer.com', '')
            if h in old2new: href = '../' + old2new[h]
            elif h.startswith('/s/'): href = '../files/' + h[3:]
            elif h.startswith('/perspective'): href = '../perspectives.html'
            elif h.startswith('/'): href = '../about.html'
            el['href'] = href
    for p in node.find_all(['p', 'h2', 'h3', 'h4']):
        if not p.get_text(strip=True) and not p.find('br'): p.decompose()
    return node.decode_contents().strip()
def media(loc, alt, slug):
    alt = alt or ('Figure from ' + slug.replace('-', ' '))
    return f'<img src="../{loc}" alt="{E(alt)}" loading="lazy">'
def convert(body_html, slug):
    soup = BeautifulSoup(body_html, 'html.parser'); out = []
    for b in soup.select('.sqs-block'):
        t = b.get('data-sqsp-block') or ('gallery' if 'gallery-block' in ' '.join(b.get('class', [])) else '')
        if t == 'text':
            c = b.select_one('.sqs-html-content')
            if c: out.append(clean_text(c))
        elif t == 'image-classic':
            im = b.find('img')
            if not im: continue
            u = im.get('data-src') or im.get('data-image') or im.get('src') or ''; loc = asset(u, slug)
            cap = b.select_one('.image-caption'); cap = cap.get_text(' ', strip=True) if cap else ''
            if loc:
                small = 'float' in ' '.join(b.get('class', []))
                out.append(f'<figure{" class=\"sm\"" if small else ""}>' + media(loc, im.get("alt") or cap, slug) + f'' + (f'<figcaption>{E(cap)}</figcaption>' if cap else '') + '</figure>')
                review.append((slug, url2file.get(u.split('?')[0], '?'), loc))
        elif t == 'gallery':
            ims = [asset(i.get('data-src') or i.get('data-image') or i.get('src') or '', slug) for i in b.find_all('img')]; ims = [i for i in dict.fromkeys(ims) if i]
            if ims: out.append('<figure><div class="gal">' + ''.join(media(i, '', slug) for i in ims) + '</div></figure>')
        elif t == 'quote':
            q = b.find('blockquote'); src = b.select_one('.source')
            if q:
                txt = q.get_text(' ', strip=True).strip('“”"“” ')
                out.append(f'<blockquote class="pull">“{E(txt)}”' + (f'<cite>{E(src.get_text(" ", strip=True).lstrip("—- "))}</cite>' if src and src.get_text(strip=True) else '') + '</blockquote>')
        elif t == 'video':
            s = html.unescape(str(b)); m = re.search(r'youtube(?:-nocookie)?\.com/(?:embed/|watch\?v=)([\w-]{11})|youtu\.be/([\w-]{11})', s); v = re.search(r'vimeo\.com/(?:video/)?(\d{6,})', s)
            if m: out.append(f'<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/{m.group(1) or m.group(2)}" title="Embedded video" loading="lazy" allowfullscreen></iframe></div>')
            elif v: out.append(f'<div class="vid"><iframe src="https://player.vimeo.com/video/{v.group(1)}" title="Embedded video" loading="lazy" allowfullscreen></iframe></div>')
        elif t == 'button':
            a = b.find('a')
            if a and a.get('href'):
                h = a['href']; h = '../files/' + h[3:] if h.startswith('/s/') else h
                out.append(f'<p class="dl"><a class="btn" href="{E(h)}">{E(a.get_text(" ", strip=True))} →</a></p>')
    return '\n'.join(o for o in out if o)
def related(cur, n=3):
    same = [i for i in order if i['topic'] == cur['topic'] and i['slug'] != cur['slug']]; rest = [i for i in order if i['topic'] != cur['topic']]
    return '<section class="next"><p class="mono eyebrow">Keep reading</p><div class="grid" style="margin-top:26px">' + ''.join(card(i, '../') for i in (same + rest)[:n]) + '</div></section>'
TITLE_FX = {
    'zui-architecture-template': ('PowerPoint 365', 'ZUI Architecture <em>Template</em>', ''),
    'urban-planning-and-big-data': ('Digital Transformation through', 'Urban Planning Theories and <em>Big Data</em>', ''),
    'can-ai-do-ea-work': ('', 'Can AI do <em>EA work?</em>', 'ChatGPT + Midjourney'),
    'ai-assisted-job-search': ('', 'The AI-Assisted <em>Job Search</em>', 'An architect\'s field notes, still in progress'),
    'fui-animated-gifs-zero-ui': ('', 'FUI, Animated GIFs and <em>Zero UI</em>', 'Engaging presentations and artifacts'),
    'a-case-for-ai-for-ea': ('', 'A Case for A.I. <em>for E.A.</em>', '')}
def title_fx(slug, title):
    # kicker, main and subtitle, with the size stepped by the length of the main line
    if slug in TITLE_FX: k, m, sub = TITLE_FX[slug]
    else:
        k = sub = ''; m = title.strip()
        if ':' in m:
            a, b_ = [x.strip() for x in m.split(':', 1)]
            if a.startswith('Digital Transformation 3.0'): k, m = a, b_
            else: m, sub = a, b_
        elif m.count(',') == 1 and all(len(x.split()) >= 2 for x in m.split(',')): m, sub = [x.strip() for x in m.split(',')]
        w = m.split(' '); m = E(' '.join(w[:-1])) + (' ' if len(w) > 1 else '') + '<em>' + E(w[-1]) + '</em>'
        if sub: sub = sub[0].upper() + sub[1:]
    n = len(re.sub(r'<[^>]+>', '', m)); cls = 's1' if n <= 16 else 's2' if n <= 30 else 's3'
    return cls, (f'<small class="ttk">{E(k)}</small>' if k else '') + f'<span class="ttm">{m}</span>' + (f'<small class="tts">{E(sub)}</small>' if sub else '')
def head(it, title_html, stand, anim_html, year=None, hc=''):
    by = '<div class="by"><span>Jesse Myer' + (f' · {year}' if year else '') + '</span></div>'
    return f'<section class="art-head"><div class="plexus par-s" style="inset:-10% 0;mask-image:radial-gradient(800px 500px at 75% 40%,#000,transparent 75%)" aria-hidden="true"></div><div class="wrap" style="max-width:1328px;display:flex;flex-wrap:wrap;gap:48px;align-items:center"><div style="flex:1 1 520px;min-width:0"><p class="mono eyebrow">{E(TOPICS[it["topic"]])}</p><h1{hc}>{title_html}</h1><p class="stand">{stand}</p>{by}</div><div style="flex:1 1 420px;min-width:0">{anim_html}</div></div></section>'
def article(body, topic, back='../'):
    sp = BeautifulSoup(body, 'html.parser'); toc = []
    for bq in sp.find_all('blockquote'):
        for h in bq.find_all(['h2', 'h3', 'h4']):
            h.name = 'p'; h['class'] = ['bqc' if re.match(r'\s*[-–]', h.get_text()) else 'bqh']
            if h['class'] == ['bqc']:
                for t_ in h.find_all(string=True):
                    if t_.strip(): t_.replace_with(re.sub(r'^\s*[-–]\s*', '', t_)); break
    for n, h in enumerate(sp.find_all('h2'), 1):
        h['id'] = f's{n}'; t = h.get_text(' ', strip=True)
        if t: toc.append((h['id'], t))
    prev = 1
    for h_ in sp.find_all(['h2', 'h3', 'h4']):
        lv = int(h_.name[1]); lv = min(lv, prev + 1); lv = max(lv, 2); h_.name = f'h{lv}'; prev = lv
    words_ = len(sp.get_text(' ').split()); dense = words_ > 1400 or len(sp.find_all(['h2', 'h3'])) > 12
    def kl(x): return x.get('class') or []
    def tops(): return [c for c in list(sp.contents) if getattr(c, 'name', None)]
    segs = []; cur = None
    for c_ in tops():
        if c_.name == 'h3': cur = [c_]; segs.append(cur)
        elif c_.name == 'h2' or cur is None: cur = None; segs.append(None)
        else: cur.append(c_)
    def okg(g_): return g_ is not None and len(g_) >= 2 and len(g_) <= 5 and all(x.name in ('h3', 'p', 'ul', 'ol') and not x.find('img') for x in g_) and sum(len(x.get_text()) for x in g_) < 760
    i_ = 0
    while i_ < len(segs):
        j_ = i_
        while j_ < len(segs) and okg(segs[j_]): j_ += 1
        if j_ - i_ >= 2:
            w_ = sp.new_tag('div'); w_['class'] = ['h3g']; segs[i_][0].insert_before(w_)
            for g_ in segs[i_:j_]:
                c2 = sp.new_tag('div'); c2['class'] = ['h3c']; w_.append(c2)
                for x in g_: c2.append(x.extract())
        i_ = max(j_, i_ + 1)
    def big(x): return (x.name == 'figure' and 'sm' not in kl(x) and 'skf' not in kl(x) and 'tp' not in kl(x) and not x.find(class_='gal') and (x.find('img') or x.find('video'))) or (x.name == 'div' and 'vid' in kl(x))
    tt = tops(); i_ = 0
    while i_ < len(tt):
        j_ = i_
        while j_ < len(tt) and big(tt[j_]): j_ += 1
        if j_ - i_ >= 2:
            for k_ in range(i_, j_ - 1, 2):
                w_ = sp.new_tag('div'); w_['class'] = ['duo']; tt[k_].insert_before(w_); w_.append(tt[k_].extract()); w_.append(tt[k_ + 1].extract())
        i_ = max(j_, i_ + 1)
    for l_ in [x for x in tops() if x.name in ('ul', 'ol')]:
        li = l_.find_all('li', recursive=False); ln = [len(x.get_text()) for x in li]
        if len(li) >= 4 and not l_.find('img') and not l_.find(['ul', 'ol']): l_['class'] = kl(l_) + ['lc3' if len(li) >= 6 and max(ln) < 60 else 'lc2']
    run = []; first = [True]
    def flush():
        ps = [x for x in run if x.name == 'p']
        if len(ps) >= 2 and sum(len(x.get_text()) for x in ps) > 620:
            w_ = sp.new_tag('div'); w_['class'] = ['cols']; run[0].insert_before(w_)
            for x in run: w_.append(x.extract())
        run.clear()
    for c_ in [c for c in list(sp.contents) if getattr(c, 'name', None)]:
        if c_.name == 'p' and first[0]: first[0] = False; continue
        if (c_.name == 'p' and not c_.get('class')) or (c_.name == 'figure' and 'sm' in (c_.get('class') or []) and 'tp' not in (c_.get('class') or [])): run.append(c_)
        else: flush()
    flush()
    for i_, f_ in enumerate(sp.find_all('figure', class_='sm')):
        if 'tp' not in f_.get('class'): f_['class'] = f_.get('class') + [f'sh{i_ % 3}']
    for i_, f_ in enumerate([f for f in sp.find_all('figure') if 'sm' not in (f.get('class') or []) and f.find('img') and not f.find(class_='gal')]): f_['class'] = (f_.get('class') or []) + [f'v{i_ % 3}']
    mins = max(1, round(len(sp.get_text(' ').split()) / 230))
    tic = {'Cloud': 'cloud', 'Customer': 'headset', 'Data': 'database', 'Transformation': 'workflow', 'Architecture': 'blueprint', 'About': 'flag'}; ic = next((v for k_, v in tic.items() if k_.lower() in topic.lower()), 'layers')
    nf = len(sp.find_all('img')); glance = f'<div class="glance"><span>{mi(ic, back)}{E(topic)}</span><span>{mi("book", back)}{mins} min read<i class="bar" style="--v:{min(1, mins / 14):.2f}"></i></span>' + (f'<span>{mi("layers", back)}{len(toc)} sections</span>' if len(toc) > 1 else '') + (f'<span>{mi("camera", back)}{nf} figures</span>' if nf else '') + CH + '</div>'
    rail = f'<aside class="rail"><p class="mono">{E(topic)}</p><p class="rt">{mins} min read</p>'
    if len(toc) > 1: rail += '<nav aria-label="In this piece"><p class="mono">In this piece</p>' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in toc) + '</nav>'
    rail += f'<a class="back" href="{back}perspectives.html">← All Projects &amp; Perspectives</a></aside>'
    return f'<div class="progress" aria-hidden="true"></div>{glance}<div class="art">{rail}<article class="prose{' dense' if dense else ''}">{sp}</article></div>'
# ---------- essays
dash_total = 0
for e in ess:
    j = json.load(open(EXP + 'posts/' + e['post']['slug'] + '.json')); e['y'] = j['publishOn']; body = convert(j['body'], e['slug']); body = re.sub(r'\s*—\s*', ', ', body); dash_total += body.count('—')
    anim = f'<img src="../anim/{e["slug"]}-hero.gif" alt="" style="width:100%;border-radius:22px;aspect-ratio:4/3;object-fit:contain;background:#0C1512">'
    page(f'p/{e["slug"]}.html', j['title'] + ' · Jesse Myer', head(e, title_fx(e['slug'], j['title'])[1], E(e['l']), anim, j['publishOn'][:4], hc=f' class="{title_fx(e["slug"], j["title"])[0]}"') + article(body, TOPICS[e['topic']]) + related(e), e['l'], kind='article', og=e['slug'], year=j['publishOn'])
e = NAT; body = open('/home/claude/sitegen/art17.html').read(); assert '—' not in body
anim = f'<img src="../anim/{e["slug"]}-hero.gif" alt="" style="width:100%;border-radius:22px;aspect-ratio:4/3;object-fit:contain;background:#0C1512">'
art = article(body, TOPICS[e['topic']]).replace('SANKEY1', open('/home/claude/sitegen/sk1.svg').read()).replace('SANKEY2', open('/home/claude/sitegen/sk2.svg').read())
page(f'p/{e["slug"]}.html', 'Twelve Programs, One Site: How the STAR Alignment Was Built · Jesse Myer', head(e, 'Twelve Programs, <em>One Site</em>', E(e['l']), anim, '2026') + art + related(e), e['l'], kind='article', og=e['slug'], year=e['y'])
# ---------- programs
BEH = [('Start from the person served', [0]), ('Own the outcome', [1, 13, 8]), ('Simplify, then invent', [2, 9, 7]), ('Go to the evidence', [11, 3, 4, 6]), ('Say the hard thing', [12, 10]), ('Grow people, mind the footprint', [5, 14, 15])]
def mask(path, fy, fx=0.0):
    fr = path + '.png'; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-frames:v', '1', fr], check=True)
    im = Image.open(fr).convert('RGB'); W, H = im.size; x = int(W * fx); y = int(H * fy); r, g, b = im.getpixel((min(W - 1, x + 6), H - 3)); os.remove(fr); tmp = path + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-vf', f'drawbox=x={x}:y={y}:w={W - x}:h={H - y}:color=0x{r:02x}{g:02x}{b:02x}:t=fill', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', tmp], check=True); os.replace(tmp, path)
FLOW = []
def vid(k, name, alt):
    if name == 'ring' and k in ('prescreen', 'wreck'): return ''
    for ext in ('mp4', 'jpg'): shutil.copy(f'{STAR}media/{k}_{name}.{ext}', f'{OUT}/media/{k}_{name}.{ext}')
    if name == 'ring': mask(f'{OUT}/media/{k}_{name}.mp4', 0.95 if k == 'burning' else 0.928)
    return f'<video class="anim" autoplay muted loop playsinline preload="none" poster="../media/{k}_{name}.jpg" aria-label="{E(scrub(alt))}"><source src="../media/{k}_{name}.mp4" type="video/mp4"></video>'
def kp(rows):
    rows = [r for r in rows if not re.fullmatch(r'(19|20)\d\d', r[0].strip())]
    return '<div class="kp">' + ''.join(f'<div><b>{E(scrub(r[0]))}</b><span>{E(scrub(r[1]))}</span></div>' for r in rows) + '</div>' if rows else ''
def sec(n, label, title, sub, inner):
    ic = next((v for k_, v in (('situ', 'compass'), ('task', 'checklist'), ('need', 'checklist'), ('action', 'automation'), ('solu', 'automation'), ('result', 'chart'), ('outcome', 'chart'), ('trade', 'scales'), ('lead', 'conference')) if k_ in label.lower()), 'flag'); FLOW.append((n, label, ic))
    return f'<section class="sec" id="s{n}"><p class="mono n">{mi(ic, "../")}{n} · {label}</p><h2>{em(title)}</h2>' + (f'<p class="ss">{E(scrub(sub))}</p>' if sub else '') + inner + '</section>'
for it in items:
    d = it['d']; k = it['key']; T = d['titles']
    for ext in ('mp4', 'jpg'): shutil.copy(f'{STAR}media/{k}_cover.{ext}', f'{OUT}/media/{k}_cover.{ext}')
    if k == 'vision': mask(f'{OUT}/media/{k}_cover.mp4', 0.94, 0.5)
    anim = f'<video autoplay muted loop playsinline poster="../media/{k}_cover.jpg" aria-label="{E(scrub(d["cover"]["alt"]))}" style="width:100%;border-radius:22px;aspect-ratio:1/1;object-fit:cover;object-position:100% 50%;background:#0D1412"><source src="../media/{k}_cover.mp4" type="video/mp4"></video>'
    c = d['cover']
    s1 = f'<div class="pairs"><div><div><small>The old way</small><p>{E(scrub(c["old"]))}</p></div><div><small>The new way</small><p>{E(scrub(c["neu"]))}</p></div></div></div><p class="body" style="margin-top:30px"><strong>The objective:</strong> {E(scrub(d["p"]["objective"]))}</p>' + kp(d['p'].get('stats') or []) + vid(k, 'lanes', d['p']['alt'])
    s2 = '<div class="pairs">' + ''.join(f'<div><div><small>The business needed</small><p>{E(scrub(r[0]))}</p></div><div><small>So the architecture had to</small><p>{E(scrub(r[1]))}</p></div></div>' for r in d['n']['rows']) + '</div>' + kp(d['n']['kp']) + vid(k, 'needs', d['n']['alt'])
    s3 = vid(k, 'flow', d['s']['alt']) + '<div class="tags">' + ''.join(f'<span>{E(scrub(t))}</span>' for t in d.get('tech', [])) + '</div>'
    o = d['o']; s4 = kp(o.get('results') or []) + vid(k, 'ring', o['alt']) + '<ul class="lessons">' + ''.join(f'<li>{E(scrub(x))}</li>' for x in o['carry']) + '</ul>'
    s5 = '<div class="pairs three">' + ''.join(f'<div><div><small>The decision</small><p>{E(scrub(r[0]))}</p></div><div><small>What drove it</small><p>{E(scrub(r[1]))}</p></div><div><small>What it cost</small><p>{E(scrub(r[2]))}</p></div></div>' for r in d['t']['at']) + '</div>' + vid(k, 'uplift', d['t']['alt'])
    beh = ''
    for name, idx in BEH:
        ev = [scrub(d['lp'][i]) for i in idx if i < len(d['lp']) and d['lp'][i]]
        if ev: beh += f'<div><h3>{E(name)}</h3>' + ''.join(f'<p>{E(x)}</p>' for x in ev) + '</div>'
    s6 = f'<div class="beh">{beh}</div><p class="note">The framing is adapted from Amazon’s Leadership Principles; the behaviors and the evidence are mine.</p>'
    close = f'<section class="sec"><blockquote class="pull serif" style="margin:0;font-size:clamp(34px,4.4vw,60px)">“{E(scrub(o["close"]))}”</blockquote><p class="ss"><strong>The pattern:</strong> {E(scrub(d["pattern"]))}</p>' + (f'<p class="ss"><strong>Why it still matters:</strong> {E(scrub(d["aws"]))}</p>' if d.get('aws') else '') + '</section>'
    body = head(it, em(d.get('coverTitle') or d['name']), E(scrub(d['one'])) + ' <span style="color:var(--mute)">' + E(scrub(d['where'].split('·')[0]).strip() + (' · through Wittij Consulting' if 'Lincoln' in d['where'] else '')) + '</span>', anim)
    body += sec('01', 'Situation', T[0], d['p']['sub'], s1) + sec('02', 'Task', T[1], d['n']['sub'], s2) + sec('03', 'Action', T[2], d['s']['sub'], s3) + sec('04', 'Result', T[3], o['sub'], s4) + sec('05', 'Tradeoffs', T[4], 'Nothing here was free. Each decision, what drove it, and what it cost.', s5) + sec('06', 'Leadership', 'How I *led* it', '', s6) + close + related(it)
    flow = '<section class="sec flowsec"><div class="flow">' + ''.join(f'<a href="#s{n}">{mi(ic, "../")}<small>{n}</small><b>{E(label)}</b></a>' for n, label, ic in FLOW) + '</div>' + (f'<div class="bign"><b>{E(scrub(str(d["big"])))}</b><span>{E(scrub(d.get("bigCap") or ""))}</span></div>' if d.get('big') else '') + '</section>'
    i_ = body.index('</section>') + 10; body = body[:i_] + flow + body[i_:]; FLOW.clear()
    page(f'p/{it["slug"]}.html', d['name'] + ' · Jesse Myer', body, scrub(d['one']), kind='article', og=it['slug'])
# ---------- home
TRACK = 'M620 470L230 470C150 470 90 430 90 360C90 300 130 270 170 230C210 190 220 120 290 90C350 64 400 110 450 110C500 110 520 50 600 56C680 62 740 110 730 180C722 236 660 240 610 250C540 264 500 250 440 280C390 305 400 360 460 372C530 386 600 350 670 372C730 392 730 470 620 470Z'
turns = [('Turn one', 'Projects &amp; Perspectives', '#perspectives', 0, 30), ('Turn two', 'The stack', '#stack', 34, -6), ('Turn three', 'Experience', 'experience.html', 80, 24), ('Turn four', 'About', 'about.html', 50, 56), ('Turn five', 'Contact', 'about.html#contact', 64, 97)]
CLIENTS = [('NHPRI', 'Current engagement, through Wittij Consulting', 1), ('Lincoln Financial Group', 'Insurance and retirement; advised through Wittij Consulting'), ('Aetna', 'Health insurance'), ('Waste Management', 'Environmental services'), ('Travelers', 'Property and casualty insurance'), ('UnitedHealth Group', 'Healthcare'), ('Nationwide', 'Insurance and banking'), ('JPMorgan Chase', 'Banking'), ('AOL', 'Consumer internet')]
LOGO = {'Claude': 'claude', 'Claude Code': 'claude', 'OpenAI GPT': 'chatgpt', 'Microsoft 365 Copilot': 'mscopilot', 'GitHub Copilot': 'github', 'GitHub': 'github', 'Cursor': 'cursor', 'Perplexity': 'perplexity', 'Midjourney': 'midjourney', 'IBM Watson': 'ibm', 'IBM API Connect': 'ibm', 'DB2': 'ibm', 'IBM mainframe': 'ibm', 'IBM WebSphere': 'ibm', 'Oracle': 'oracle', 'Salesforce': 'salesforce', 'Salesforce Service Cloud': 'salesforce', 'Kubernetes': 'kubernetes', 'Terraform': 'terraform', 'Tableau': 'tableau', 'Unity': 'unity', 'Java and J2EE': 'java', 'Visio': 'visio', 'Gemini Pro': 'sparkle', 'NotebookLM': 'notebook', 'Dataiku': 'workflow', 'Azure Machine Learning': 'brain', 'Model Context Protocol': 'plug', 'Agent orchestration': 'robot', 'Azure OpenAI': 'cloud', 'Vector stores': 'database', 'Miskatonic': 'book', 'RDF and Turtle ontologies': 'graph', 'AWS': 'cloud', 'Microsoft Azure': 'cloud', 'AWS CloudFormation': 'blueprint', 'Cloud Foundry': 'cloud', 'Genesys Cloud CX': 'headset', 'ServiceNow': 'ticket', 'Kong': 'api', 'Ansible': 'automation', 'Databricks': 'bricks', 'Amazon Bedrock': 'layers', 'Snowflake': 'snowflake', 'Informatica': 'workflow', 'Denodo': 'database', 'SAS': 'chart', 'Blue Prism': 'prism', 'Intel RealSense': 'camera', 'Lucidchart': 'flowchart', 'Sparx EA': 'blueprint', 'Archi': 'blueprint', 'draw.io': 'flowchart', 'TOGAF': 'compass', 'SAFe': 'train', 'SEI ATAM': 'scales', 'ITIL': 'checklist', 'SIPOC': 'workflow', 'TCO modeling': 'accounting', 'Architecture review boards': 'conference', 'SQL Server': 'sql', '.NET': 'code', 'Avaya': 'phone'}
CO = {'NHPRI': 'stethoscope', 'Lincoln': 'accounting', 'Aetna': 'health', 'Waste Management': 'truck', 'Travelers': 'shield', 'UnitedHealth': 'unitedhealth', 'Nationwide': 'shield', 'JPMorgan': 'chase', 'AOL': 'cloud', 'Wittij': 'handshake', 'MyersMiles': 'flag'}
def coi(name, cls='mi co'):
    for k, v in CO.items():
        if k.lower() in name.lower(): return mi(v, '', cls)
    return ''
os.makedirs(f'{OUT}/img/logo', exist_ok=True)
for f in os.listdir('/home/claude/sitegen/logo'): shutil.copy('/home/claude/sitegen/logo/' + f, f'{OUT}/img/logo/{f}')
BANDS = [('Now · AI and agents', '--acc', 1, ['Claude', 'Claude Code', 'Gemini Pro', 'OpenAI GPT', 'Microsoft 365 Copilot', 'GitHub Copilot', 'Cursor', 'NotebookLM', 'Perplexity', 'Midjourney', 'Azure Machine Learning', 'IBM Watson', 'Model Context Protocol', 'Agent orchestration', 'Azure OpenAI', 'Vector stores', 'Miskatonic', 'RDF and Turtle ontologies']), ('Cloud and platform', '--pri', 0, ['AWS', 'Microsoft Azure', 'AWS CloudFormation', 'Oracle', 'Cloud Foundry', 'Salesforce Service Cloud', 'Genesys Cloud CX', 'ServiceNow', 'IBM API Connect', 'Kong', 'Terraform', 'Ansible', 'Databricks', 'GitHub']), ('Architecture, strategy and standards', '--pri', 0, ['Kubernetes', 'Amazon Bedrock', 'Snowflake']), ('Data, integration and modeling', '--gold', 0, ['Informatica', 'Denodo', 'Tableau', 'SAS', 'Salesforce', 'Blue Prism', 'Unity', 'Intel RealSense', 'Lucidchart', 'Sparx EA', 'Archi', 'Visio', 'draw.io']), ('Methods', '--hot', 0, ['TOGAF', 'SAFe', 'SEI ATAM', 'ITIL', 'SIPOC', 'TCO modeling', 'Architecture review boards']), ('Foundations I still read fluently', '--clay', 0, ['DB2', 'IBM mainframe', 'SQL Server', '.NET', 'Java and J2EE', 'IBM WebSphere', 'Avaya'])]
def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def bands():
    h = ''
    for i, (lab, col, big, names) in enumerate(BANDS):
        chips = ''.join(f'<span class="tc" data-logo="{slugify(n)}"{" aria-hidden=\"true\"" if j >= len(names) else ""}>' + (f'<i class="lg{" w" if LOGO[n] in ("oracle", "ibm") else ""}" "></i>'.replace('" ">', f' i-{LOGO[n]}">') if n in LOGO else '<i></i>') + f'{E(n)}</span>' for j, n in enumerate(names * 2))
        h += f'<span class="mono lab wrap" style="color:var({col})">{E(lab)}</span><div class="tband{" big" if big else ""}" style="--c:var({col})"><div class="tick{" r" if i % 2 else ""}">{chips}</div></div>'
    return h
home = f'''<section class="hero" id="top"><div class="plexus par-s" style="inset:-10% 0;mask-image:radial-gradient(900px 600px at 72% 45%,#000,transparent 75%)" aria-hidden="true"></div><div class="ghost par-m" style="left:30%;top:-8%;font-size:clamp(300px,44vw,640px)" aria-hidden="true">JM</div>
<div class="wrap in"><div class="hl"><h1 aria-label="Clarity from complexity."><span aria-hidden="true"><i class="clar" data-t="Clarity">Clarity</i> from</span><em class="cx" aria-hidden="true"><b class="cxw">complexity</b>.<canvas></canvas></em></h1></div><div class="txt"><p class="pos">Open to <strong>Technology Leadership</strong> roles. I take ownership of the architecture function and the technology roadmap, and I mentor the architects and engineers who carry the work forward.</p>
<div class="who"><span class="av">{lm('head_s', 'head', '', 'Jesse Myer')}</span><p><strong style="font-weight:600;color:var(--ink)">TOGAF 9 Master Architect</strong> · SEI CPAA<br><em style="font-weight:200">Connecticut, New England, United States; remote-native</em></p></div></div>
<div class="circuit"><div class="box"><div class="radar" aria-hidden="true"></div><svg viewBox="0 0 800 520" aria-hidden="true"><path class="t0" pathLength="1000" d="{TRACK}"/><path class="t1" pathLength="1000" d="{TRACK}"/><path class="l1" pathLength="1000" d="{TRACK}"/><path class="l2" pathLength="1000" d="{TRACK}"/></svg>''' + ''.join(f'<a class="turn" href="{h}" style="left:{x}%;top:{y}%"><i></i><span><span class="mono">{a}</span><b>{b}</b></span></a>' for a, b, h, x, y in turns) + f'''</div></div></div></section>
<section class="band2" id="perspectives"><div class="ghost par-m" style="right:-2%;top:2%;font-size:clamp(260px,40vw,600px)" aria-hidden="true">№</div><div class="plexus par-s" style="inset:-4% 0;opacity:.5;mask-image:linear-gradient(180deg,transparent,#000 20%,#000 80%,transparent)" aria-hidden="true"></div>
<div class="wrap" style="position:relative"><h2 class="mast rise"><span class="pre">Projects <em>&amp;</em></span>Per<em>spec</em>tives</h2>
{archive()}</div></section>
<section><div class="wrap stats"><div class="rise"><b>20+</b><p><em>years</em> in technology</p></div><div class="rise"><b>7</b><p><strong style="font-weight:600;color:var(--ink)">Fortune 100</strong> firms</p></div><div class="rise"><b>$3.3B</b><p>largest <strong style="font-weight:600;color:var(--ink)">M&amp;A</strong> led</p></div><div class="rise"><b>500+</b><p>programs <em>delivered</em></p></div></div>
<div class="wrap"><p class="mono eyebrow" style="margin:0 0 30px">Where the work happened</p><div class="clients">''' + ''.join(f'<a href="experience.html#{"roles" if c[0] == "AOL" else "role-" + c[0].split()[0].lower()}"{" class=\"now\"" if len(c) > 2 else ""}>{coi(c[0])}<b>{E(c[0])}</b><span>{E(c[1])}</span></a>' for c in CLIENTS) + f'''</div></div></section>
<section class="stack" id="stack"><div class="wrap row" style="align-items:baseline;padding-bottom:22px"><h2 class="h2">The working <em>stack</em></h2><p class="lede" style="font-size:21px">What I build with <strong>today</strong>, what I run it on, and the foundations I can still read fluently when a modernization starts.</p></div>{bands()}</section>
<section class="cta"><div class="wrap"><h2><span>Hardest problem first. </span><em>Let’s talk.</em></h2><a class="btn lg" href="about.html#contact">Get in touch →</a></div></section>'''
MINI_N = [0]
def mini(key, title, sub):
    MINI_N[0] += 1; return f'<figure class="sl ph">{lm(key, key, "", title, lazy=MINI_N[0] > 3)}<figcaption><b>{title}</b><span>{sub}</span></figcaption></figure>'
STRIP = '<section class="sec frames-sec"><div class="car mini"><div class="carhd"><div><p class="mono n" style="margin:0">' + mi('flag') + 'Off the clock</p><h2 style="margin:8px 0 0">Track, camera, <em>cockpit.</em></h2></div><div><button type="button" class="cb" data-d="-1" aria-label="Previous photo">‹</button><button type="button" class="cb" data-d="1" aria-label="Next photo">›</button></div></div><div class="cv">' + mini('c00', 'C8 Z06 at speed', 'COMSCC and SCDA') + mini('getaria', 'Getaria', 'Basque Country, Spain') + mini('c04', 'Orange C8 Z06', 'Lime Rock Park') + mini('c08', 'BMW E36 on the uphill', 'Lime Rock Park') + mini('c13', 'Historic festival', 'Lime Rock Park') + mini('c18', 'C7 Z51 in the paddock', 'Virginia International Raceway') + '</div></div><p class="ss"><a class="und" href="about.html#myersmiles">The full portfolio →</a></p></section>'
i_ = home.rindex('<section class="cta"'); home = home[:i_] + STRIP + home[i_:]
page('index.html', 'Jesse Myer · Clarity from complexity', home, 'Enterprise and AI architect. Clarity from complexity.')
page('perspectives.html', 'Projects & Perspectives · Jesse Myer', f'<section class="band2 pp" style="background:var(--bg)"><div class="wrap"><p class="mono eyebrow" style="margin:60px 0 10px 8px">The archive</p><h1 class="mast"><span class="pre">Projects <em>&amp;</em></span>Per<em>spec</em>tives</h1>{archive()}</div></section>', 'Programs delivered and essays written, in one archive.')
# ---------- experience
def rel(keys): return '<p class="rel">' + ''.join(f'<a href="p/{i["slug"]}.html">{E(i["t"])} →</a>' for i in items if i['key'] in keys) + '</p>'
ROLES = [('NHPRI', 'Enterprise Architect and AI Practitioner · Wittij Consulting, advising NHPRI · current', '<p>Embedded through Wittij Consulting, building the architecture practice and governing a portfolio in motion.</p><ul><li>Data modernization: consolidation onto a lake</li><li>Claims for the Provider Portal</li><li>Architecture governance: architecture review boards and options analysis</li><li>Security architecture: assessments, models and views for regulators</li><li>Architecture audit material for HIPAA and related reviews</li><li>Architecture practices: TOGAF with the Wittij method</li><li>Application catalog: creation and normalization</li><li>Project solution profiles and logical designs</li><li>Stewardship of the Finance replatform to Oracle</li></ul>', []),
 ('Lincoln Financial Group', 'Enterprise Architect and AI Strategist · Wittij Consulting, advising Lincoln Financial Group', '<p>Advisor to the Chief Architect across every line of business, in a portfolio of 1,200+ vendors, 2,000+ systems and multiple petabytes of data. Senior advisor to the architecture, solution and cloud review boards, steering 300+ submissions a year; solution architect on 70+ programs.</p>', ['liberty', 'bcdr', 'cloud', 'datasci', 'comp']),
 ('Aetna', 'Lead Program Architect and Channel Domain Lead', '<p>Led ten solution and integration architects consolidating contact center and customer service platforms across 12+ lines of business and 24 instances, for 50M+ members. Owned architecture governance for inbound and outbound channels.</p>', ['aetna']),
 ('Waste Management', 'Chief Architect, National Accounts', '<p>Strategic technology leadership for a $3B+ line of business serving national clients across 49 states. Forecast a platform overload before it became an outage, built the architecture practice where none existed, and mentored a technical analyst through the proof of concept that later grew into a 100+ person Vision AI team.</p>', ['burning', 'vision']),
 ('Travelers', 'Senior Enterprise Architect and Emerging Technology Champion', '<p>Technology strategy and standards across 26+ business units and $18B in annual underwriting. Lead enterprise architect on a $1B+ operating model transformation; domain lead for API management; proofs of technology in VR, AR and 3D scanning.</p>', ['paas', 'wreck']),
 ('UnitedHealth Group', 'Governance Board, Enterprise Architecture Practices', '<p>Ran architecture governance and compliance in a $2B+ annual IT spend: 1,500+ program and project reviews a year across 55+ Agile teams, with the review process matured to keep pace with delivery.</p>', ['govern']),
 ('Nationwide', 'Enterprise Architect', '<p>Owned architecture for the exclusive and independent channel portfolio. Core contributor to a complete TOGAF metamodel repository cataloging 200+ IS services. Architected Prescreen of One, winner of the Nationwide CEO Award.</p>', ['prescreen']),
 ('JPMorgan Chase, AOL and consulting', 'Lead Software Architect; Software Developer and QA Engineer', '<p>Early career in software: a mainframe-to-web mortgage servicing portal at JPMorgan Chase, and kernel-level testing and KPI frameworks on AIM and AOL at 100M+ users, plus consulting engagements across retail, advertising and state government.</p>', [])]
CERTS = ['TOGAF 9 Certified Master Architect', 'SEI CPAA, Carnegie Mellon', 'ITIL v3', 'AWS Certified Cloud Practitioner', 'IEEE Digital Transformation Expert', 'Wittij People Centric Architecture']
BUB = {'Lincoln': [('Jesse was indispensable.', 'Matthew Daniels, VP Chief Architect'), ('strong, executable recommendations is one of his super powers', 'Matthew Daniels, VP Chief Architect'), ('perhaps the most skilled data visualizer I have encountered in my career', 'Michelle Tinley, Enterprise Architect'), ('what’s politically survivable', 'James DiPadua, Technology Leader'), ('always thrilled when he is involved in a project', 'Greg Cohoon, Enterprise Architect Leader, my manager'), ('he has a gift for inspiring teams', 'Christopher Carriero, Enterprise Architect'), ('simplify complex challenges and communicate effectively with stakeholders at all levels', 'Jim O’Grady, Data Strategist and Architect'), ('instantly likeable', 'Bernard Ong, Principal Data Scientist'), ('his infographics and charts are spectacular!', 'Jason Lee, VP Enterprise Tech, Versant Media')], 'Waste Management': [('I always feel deeply indebted to his generous sharing of advice and coaching.', 'Katya Suvorova, Senior Director Software Development')], 'Nationwide': [('strong technical skills combined with great communication skills', 'Chandra Sharma, who hired me at Nationwide Bank')]}
def bubs(name):
    q = next((v for k_, v in BUB.items() if k_.lower() in name.lower()), [])
    return '<div class="bubs">' + ''.join(f'<figure class="bub b{i % 3}"><q>{E(t_)}</q><figcaption>{E(w_)}</figcaption></figure>' for i, (t_, w_) in enumerate(q)) + '</div>' if q else ''
HOW = '<section class="sec" id="how"><p class="mono n">' + mi('compass') + 'Operating model</p><h2>How I <em>work.</em></h2><p class="ss">The technical credentials speak for themselves. What colleagues consistently highlight is harder to teach: the experience of working alongside me.</p><div class="how"><div>' + mi('cloud') + '<h3>Remote-native</h3><p>Trained at AOL in a 24-hour, globally distributed “rising sun” organization: async across every time zone before most teams called it distributed work. Over a decade of high-stakes remote architecture delivery across Fortune 100 portfolios.</p></div><div>' + mi('blueprint') + '<h3>Whiteboard when it counts</h3><p>Deep in-office experience too: complex architecture workshops and executive whiteboards. My view: remote-capable teams spend less time commuting and more time ideating. Work quality up. Team energy up.</p></div><div>' + mi('handshake') + '<h3>Soft skills are the superpower</h3><p>Technical depth is table stakes. What clients name: the ability to enter the most politically charged environment and tell you what is technically right and politically survivable, without torching a relationship.</p></div></div></section>'
IMP = [('$3.2B+', 'Waste Management', 'Business-of-record platform rescue: identified and resolved imminent failure before it materialized.', 'Directly attributed', 3200), ('$847M+', 'Lincoln Financial', '$3.3B M&A integration, interface reduction, BCDR consolidation and cloud readiness across 600+ systems.', 'Gartner EA ROI benchmark', 847), ('$320M+', 'UnitedHealth Group', '1,500+ annual architecture reviews across $2B+ of IT spend.', 'Gartner benchmark', 320), ('$180M+', 'Travelers', '$1B+ PaaS transformation and API marketplace.', 'Forrester TEI', 180), ('$95M+', 'Nationwide', 'Real-time credit integration and data virtualization for 250+ systems.', 'McKinsey benchmark', 95), ('$60M+', 'Aetna', 'Contact center consolidation: 24 instances, 12 lines of business.', 'Forrester TEI', 60)]
def treemap():
    tot = sum(v[4] for v in IMP); w0 = IMP[0][4] / tot * 100; rest = tot - IMP[0][4]; h1 = IMP[1][4] / rest * 100; r2 = IMP[2][4] + IMP[3][4]; r3 = IMP[4][4] + IMP[5][4]; h2 = (100 - h1) * r2 / (r2 + r3) ; h3 = 100 - h1 - h2
    box = [(0, 0, w0, 100), (w0, 0, 100 - w0, h1), (w0, h1, (100 - w0) * IMP[2][4] / r2, h2), (w0 + (100 - w0) * IMP[2][4] / r2, h1, (100 - w0) * IMP[3][4] / r2, h2), (w0, h1 + h2, (100 - w0) * IMP[4][4] / r3, h3), (w0 + (100 - w0) * IMP[4][4] / r3, h1 + h2, (100 - w0) * IMP[5][4] / r3, h3)]
    return '<div class="ttm">' + ''.join(f'<div class="t t{i}" style="left:{x:.2f}%;top:{y:.2f}%;width:{w:.2f}%;height:{h:.2f}%"><div><b>{E(v[0])}</b><strong>{coi(v[1], "mi")}{E(v[1])}</strong><p>{E(v[2])}</p><small>{E(v[3])}</small></div></div>' for i, (v, (x, y, w, h)) in enumerate(zip(IMP, box))) + '</div>'
METH = [('Waste Management', 'Directly attributed and documented. No benchmark applied.'), ('Lincoln Financial', 'Conservative estimate applying Gartner EA ROI benchmarks (441% average five-year return) to documented program outcomes.'), ('UnitedHealth Group', 'Gartner research: ungoverned architecture decisions cost $500K to $5M each to reverse. 1,500+ annual reviews at a 10% prevention rate.'), ('Travelers', 'Forrester Total Economic Impact method: net present value of technology investments, applied to the PaaS migration and API marketplace.'), ('Nationwide', 'McKinsey Global Institute: architecture-led digital transformation delivers 15 to 25% IT cost reduction. Applied to the 250+ system data virtualization program.'), ('Aetna', 'Forrester Total Economic Impact method, applied to the contact center consolidation.')]
EQ = [('Travelers', 'TRV', '+42%', [85,87,88,90,91,89,93,96,98,95,99,102,104,107,109,111,108,113,116,114,118,119,121,121], [('$85', 'Entry'), ('$121', 'Exit'), ('+$36', 'Per share')], 'Led the $1B+ platform modernization. Travelers outperformed the broader insurance sector during this window.'), ('Waste Management', 'WM', '+38%', [57,58,60,59,62,64,63,66,68,70,69,72,73,74,76,77,78,79], [('$57', 'Entry'), ('$79', 'Exit'), ('+$22', 'Per share')], 'Prevented a $3B+ National Accounts platform failure that would have materialized during this window.'), ('UnitedHealth Group', 'UNH', '+28%', [73,76,78,80,82,84,88,91,93], [('$73', 'Entry'), ('$93', 'Exit'), ('+$20', 'Per share')], 'Matured the architecture technical review process across 55+ agile teams. Stronger governance reduces failed projects and technical debt.'), ('Lincoln Financial', 'LNC', '$3.3B M&A integrated', [52,54,58,62,64,60,55,48,42,38,46,52,58,62,55,50,48,44,40,38], [('$52', 'Entry'), ('$3.3B', 'M&A integrated'), ('7+ yrs', 'Tenure')], 'The stock was hit by industry-wide interest rate cycles and bond market forces. The Liberty Life integration I led built the operational base that helped Lincoln weather them.')]
def spark(d):
    lo, hi = min(d), max(d); pts = [(i * 300 / (len(d) - 1), 78 - (v - lo) / (hi - lo) * 66) for i, v in enumerate(d)]; ln = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<svg class="spark" viewBox="0 0 300 84" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,84 {ln} 300,84"/><polyline pathLength="1" points="{ln}"/></svg>'
EQUITY = '<section class="sec wide" id="equity"><p class="mono n">' + mi('chart') + 'Impact over time</p><h2>Company equity <em>during my tenure.</em></h2><p class="ss">Public market performance while I was embedded. Correlation is illustrative; the notes say where my work met business performance.</p><div class="eq">' + ''.join(f'<div><div class="eqh"><span>{coi(n_, "mi")}<b>{E(n_)}</b> <small>{t_}</small></span><em>{E(bd)}</em></div>{spark(d_)}<div class="eqs">' + ''.join(f'<span><b>{E(a_)}</b>{E(b_)}</span>' for a_, b_ in st) + f'</div><p>{E(tx)}</p></div>' for n_, t_, bd, d_, st, tx in EQ) + '</div><p class="note">Stock data approximate from public markets. Individual architect contributions are not independently verifiable from equity price; the direct impact estimates above are the more precise measure.</p></section>'
IMPACT = '<section class="sec wide" id="impact"><p class="mono n">' + mi('chart') + 'Calculated financial impact</p><h2>$4.7B+ of value, <em>mapped.</em></h2><p class="ss">Estimated value influenced across the engagements, sized by amount. Conservative estimates applying published Gartner, Forrester and McKinsey benchmarks to documented outcomes; only the Waste Management figure is directly attributed.</p>' + treemap() + '<div class="totbar"><span>Total estimated value influenced across 7 engagements</span><b>$4.7B+</b></div><div class="meth"><p class="mono">How each figure was calculated</p>' + ''.join(f'<div><b>{E(n_)}</b><span>{E(m_)}</span></div>' for n_, m_ in METH) + '</div></section>'
import math
def radar():
    labs = ['Business architecture', 'Application architecture', 'Data architecture', 'Technology architecture', 'Security architecture', 'AI and ML strategy', 'M&A integration']; me = [20, 19, 17, 18, 15, 10, 12]; avg = [8, 9, 7, 8, 6, 2, 2]; cx, cy, R, mx = 300, 250, 175, 22
    pt = lambda i, v: (cx + R * v / mx * math.sin(2 * math.pi * i / 7), cy - R * v / mx * math.cos(2 * math.pi * i / 7))
    poly = lambda d: ' '.join(f'{pt(i, v)[0]:.1f},{pt(i, v)[1]:.1f}' for i, v in enumerate(d))
    o = '<svg class="rdr" viewBox="-80 0 760 500" role="img" aria-label="Radar chart: years of depth across seven architecture domains, compared with an industry average">'
    for rv in (5, 10, 15, 20): o += f'<polygon class="rg" points="{poly([rv] * 7)}"/><text class="rl" x="{cx + 4}" y="{cy - R * rv / mx - 3:.0f}">{rv} yrs</text>'
    for i in range(7):
        x, y = pt(i, mx); lx, ly = pt(i, mx + 3.4); o += f'<line class="rg" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}"/><text class="rt2" x="{lx:.0f}" y="{ly + 4:.0f}" text-anchor="{"middle" if abs(lx - cx) < 20 else "start" if lx > cx else "end"}">{E(labs[i])}</text>'
    o += f'<polygon class="ra" points="{poly(avg)}"/><g class="rme"><polygon points="{poly(me)}"/>' + ''.join(f'<circle cx="{pt(i, v)[0]:.1f}" cy="{pt(i, v)[1]:.1f}" r="4.5" style="--d:{i * .35:.2f}s"><title>{E(labs[i])}: {v} years</title></circle>' for i, v in enumerate(me)) + '</g></svg>'
    return o
_bs = BeautifulSoup(open('/home/claude/bio_strip.html').read(), 'html.parser').find(id='competencies')
COMP = ''
for dom in _bs.select('.comp-domain')[:3]:
    COMP += '<div><h3>' + E(dom.select_one('.comp-domain-title').get_text(' ', strip=True).split(' ', 1)[1]) + '</h3><ul>' + ''.join('<li><strong>' + E(it.strong.get_text(strip=True)) + '</strong> ' + E(it.get_text(' ', strip=True).split(' - ', 1)[1].replace(' - ', ': ').replace('—', ',')) + '</li>' for it in dom.select('.comp-skill-text') if ' - ' in it.get_text(' ', strip=True)) + '</ul></div>'
RADAR = '<section class="sec wide" id="comp"><p class="mono n">' + mi('graph') + 'Technical domains</p><h2>Core <em>competencies.</em></h2><p class="ss">Technology-agnostic by philosophy. Multi-domain by practice.</p><div class="radwrap"><div>' + radar() + '</div><div><p class="leg"><i class="me"></i>Jesse Myer<i class="av"></i>Industry average</p><p class="note">Years active by enterprise architecture domain. Industry averages: Gartner Enterprise Architecture Practitioner Survey 2023, as cited on my bio; my figures from documented program outcomes.</p></div></div><div class="comp">' + COMP + '</div></section>'
RECS = [('Jesse was indispensable.', 'Matthew Daniels, VP Chief Architect, Lincoln Financial'), ('strong, executable recommendations', 'Matthew Daniels, Lincoln Financial'), ('amazing presentations', 'Matthew Daniels, Lincoln Financial'), ('perhaps the most skilled data visualizer I have encountered in my career', 'Michelle Tinley, Enterprise Architect, Lincoln Financial'), ('A rare gem and valuable asset for any company he works for.', 'Bernard Ong, Principal Data Scientist'), ('always thrilled when he is involved in a project', 'Greg Cohoon, Enterprise Architect Leader, Lincoln Financial'), ('exactly who you want in the room', 'James DiPadua, Technology Leader'), ('a deep understanding of their architecture and trade-offs', 'Katya Suvorova, Waste Management'), ('strong technical skills combined with great communication skills', 'Chandra Sharma, Nationwide Bank')]
exp = '<section class="art-head"><div class="wrap"><h1 class="vh">Experience</h1><p class="mono eyebrow">Experience</p><p class="stand">Walk into the hardest estate in the building, map it honestly, and leave a plan that survives contact with the organization.</p></div></section>' + HOW + '<section class="exp" id="roles">' + ''.join(f'<div class="role" id="role-{n.split()[0].lower()}"><div>{coi(n)}<h3>{E(n)}</h3><p class="rt">{E(t)}</p></div><div>{b}{rel(k) if k else ""}{bubs(n)}</div></div>' for n, t, b, k in ROLES) + '</section>' + IMPACT + EQUITY + RADAR
exp += '<section class="sec" id="creds"><p class="mono n">Credentials</p><h2>Certified, <em>and practiced.</em></h2><div class="tags">' + ''.join(f'<span>{E(c)}</span>' for c in CERTS) + '</div></section><section class="cta"><div class="wrap"><h2><span>Read enough? </span><em>Let’s talk.</em></h2><a class="btn lg" href="about.html#contact">Get in touch →</a></div></section>'
DL = '<div class="dl">' + f'<a href="files/JesseMyer_CV_2026.pdf" download>{mi("notebook")}Detailed CV<small>PDF</small></a><a href="files/JesseMyer_CV_2026.docx" download>{mi("notebook")}Detailed CV<small>Word</small></a><a href="files/JesseMyer_Resume_2026.pdf" download>{mi("checklist")}Resume<small>PDF</small></a><a href="files/JesseMyer_Resume_2026.docx" download>{mi("checklist")}Resume<small>Word</small></a><a href="files/JesseMyer_Resume_2026.txt" download>{mi("code")}Resume<small>Plain text</small></a></div>'
h_ = exp.index('</div></section>'); c_ = exp.rindex('<section class="cta"')
ERAIL = '<aside class="rail"><p class="mono">Experience</p><nav aria-label="On this page"><p class="mono">On this page</p>' + ''.join(f'<a href="#{i_}">{t_}</a>' for i_, t_ in (('how', 'How I work'), ('roles', 'Roles and recognition'), ('impact', 'Financial impact'), ('equity', 'Impact over time'), ('comp', 'Core competencies'), ('creds', 'Credentials'))) + '</nav></aside>'
exp = exp[:h_] + DL + '</div></section><div class="art exp-art">' + ERAIL + '<div class="exp-main">' + exp[h_ + 16:c_] + '</div></div>' + exp[c_:]
page('experience.html', 'Experience · Jesse Myer', exp, 'Roles, credentials and recognition.')
# ---------- about
about_body = """
<p>I turn complicated estates into decisions people can act on. Technology-agnostic by philosophy, multi-domain by practice, and after twenty years across seven Fortune 100 firms it is still the part of the job I enjoy most.</p>
<h2>Where it started</h2>
<p>Born in Texas to New Yorkers who went looking for something different, then raised as an Army brat: Fort Knox, then Fairbanks, Alaska, where you walk to school at forty below and learn to play hockey because there is ice everywhere. My first computer time was at my father's detachment, watching soldiers fly MicroProse flight simulators. I was hooked on the spot.</p>
<blockquote class="pull">“You can outrun a moose, but you can’t outrun a bear.”<cite>Growing up in Alaska</cite></blockquote>
<p>The family settled in Columbus, Ohio, and I lost both parents to cancer while I was in high school. I buried myself in the early internet: CompuServe, Prodigy, AOL, and hand-written HTML on GeoCities and Tripod. My parents' friends and my godparents stayed close, and that is where I learned what people showing up actually looks like.</p>
<h2>How I got into the work</h2>
<p>I landed a QA job at AOL while studying computer science at Ohio State, back when the client and Instant Messenger carried a very large share of the internet. I worked my way into building automated test programs, and left school because the work was moving faster than the curriculum.</p>
<p>From there the scope kept widening: engineering, solution architecture, then enterprise architecture across insurance, healthcare, financial services and industrial. The through line never changed. Find the real constraint, draw it so everyone can see it, and say plainly what it will take.</p>
<p>Today I work at Wittij Consulting as an enterprise architect and AI advisor. Through Wittij I advised the Chief Architect's office at Lincoln Financial Group, and I now advise NHPRI.</p>
<h2>Still here, sharper than ever</h2>
<p>I was diagnosed with stage 3 esophageal cancer. Treatment was an esophagectomy and reconstruction, five rounds of FLOT chemotherapy, and time in the ICU. I beat it.</p>
<p>I now volunteer as a Survivorship Advocate at Yale Smilow Cancer Hospital.</p>
<p>I'm still here. The experience reinforced the philosophy I have always brought to this work: zero wishful thinking, a clear path forward, and the honesty to tell you what you need to hear. You remember the good people more than the projects you completed. Thank you, Yale Smilow Cancer Hospital.</p>
<div class="vid"><iframe src="https://www.youtube-nocookie.com/embed/YdfjKOq7Ysw" title="The comeback" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
<p class="cap">The comeback. <a href="https://www.youtube.com/watch?v=YdfjKOq7Ysw">Watch on YouTube</a></p>
<h2>Off the clock</h2>
<figure class="sm tp">TOPO_SELFIE</figure>
<p>Savanna and I live in Connecticut and operate <a href="https://myersmiles.com">MyersMiles</a>, a motorsports and travel media company built where racing meets honest storytelling. I am an active COMSCC and SCDA competitor: my Corvette C8 Z06 at Lime Rock, Watkins Glen, Mid-Ohio, VIR and Thompson, and arrive-and-drive Porsche GT3s at COTA. We have been the official photographers at more than 40 events, and I drive in the events we photograph.</p>
<p>The rest is Fuji mirrorless, FPV drones, astrophotography, a private pilot certificate in progress, travel built around history, good scotch, red wine, and restaurants worth the flight.</p>
<h2>HIGE</h2>
<p>My gaming home is <a href="https://hige.gg">HIGE</a>, a guild established in 1995 and still rolling thirty years on. <a href="https://hige.gg">hige.gg</a> is where the crew lives now: a multi-stream grid for watching everyone live, field reports from whatever we are playing, and a gallery of screenshots and art.</p>
"""
about = '<section class="ab-hero"><div class="lm x"><img src="lm/abhero.jpg" alt="Jesse Myer stepping out of a black Corvette Stingray, number 82" fetchpriority="high">' + TOPO['abhero'] + '</div><div class="ab-t"><p class="mono eyebrow">About</p><h1>Track, camera, <em>cockpit.</em></h1></div><p class="ab-s">Enterprise architect on the clock. Off it: operator of MyersMiles, track driver, photographer and student pilot.</p></section>'
TRK = [('Lime Rock Park', 'Lakeville, CT · home circuit', 16), ('Thompson Speedway', 'Thompson, CT', 7), ('Palmer Motorsports Park', 'Palmer, MA', 5), ('Watkins Glen International', 'Watkins Glen, NY', 3), ('New Hampshire Motor Speedway', 'Loudon, NH', 2), ('Pocono Raceway', 'Long Pond, PA', 1), ('Virginia International Raceway', 'Alton, VA', 1), ('Circuit of The Americas', 'Austin, TX · Porsche GT3', 1), ('Mid-Ohio Sports Car Course', 'Lexington, OH · Gridlife', 1)]
def slide(i, r=''):
    m = CAR[i]; return f'<div class="sl"><div class="lm x"' + (f' data-topo="lm/c{i:02d}.svg"' if i >= 2 and not open(f'{OUT}/lm/c{i:02d}.svg', 'w').write(TOPO[f'c{i:02d}']) is None else '') + '>' + f'<img src="{r}lm/c{i:02d}.jpg" alt="{E(m["title"])}"' + ('' if i < 2 else ' loading="lazy"') + '>' + ('' if i >= 2 else TOPO[f'c{i:02d}']) + f'</div><div class="side"><small>Photo {i + 1} of {len(CAR)}</small><b>{E(m["title"].replace(" - ", ": "))}</b><span class="loc">{E(m["loc"])}</span><span class="badge">{E(m["sport"])}</span><p>{E(m["context"].replace(" - ", ": "))}</p><span class="cam">{E(m["camera"])}</span></div></div>'
FRAMES = '<section class="sec frames-sec" id="myersmiles"><p class="mono n">' + mi('camera') + 'MyersMiles</p><h2>Motorsports, travel, <em>and the art of seeing.</em></h2><div class="mm"><div><p>Savanna and I operate <a href="https://myersmiles.com">MyersMiles</a>, a media company built at the intersection of racing and authentic storytelling. We photograph the events; I also drive in them. That perspective cannot be faked.</p><p>Most motorsports photographers watch the action. I am in it. That time behind the wheel shapes every shot we take: I know the line, the braking zones, and the exact moment a car is at its limit.</p><p>Every photograph is individually edited and calibrated. No batch processing. No shortcuts.</p><div class="facts"><div><b>40+</b><span>Events photographed</span></div><div><b>7+</b><span>Years active</span></div><div><b>4</b><span>Continents covered</span></div><div><b>Pilot</b><span>Private certificate in progress</span></div></div></div><div class="trk"><p class="mono">Track history · 9 circuits</p>' + ''.join(f'<div><span><b>{E(n_)}</b><i>{E(l_)}</i></span><em style="--v:{c_ / 16:.3f}"></em><strong>{c_}x</strong></div>' for n_, l_, c_ in TRK) + '</div></div><div class="car"><div class="carhd"><p class="mono">Photography portfolio</p><div><button type="button" class="cb" data-d="-1" aria-label="Previous photo">‹</button><span class="cc"><b>1</b> / ' + str(len(CAR)) + '</span><button type="button" class="cb" data-d="1" aria-label="Next photo">›</button></div></div><div class="cv">' + ''.join(slide(i) for i in range(len(CAR))) + '</div></div></section>'
about += article(about_body, 'About', '').replace('TOPO_SELFIE', lm('selfie', 'selfie', '', 'Jesse Myer in Getaria')) + FRAMES + f'<section class="cta" id="contact"><div class="wrap"><h2><span>Hardest problem first. </span><em>Let’s talk.</em></h2><div class="reach"><a class="btn lg" href="{LI}">{mi('linkedin')}Message me on LinkedIn →</a><p class="tiny">LinkedIn is the preferred way to reach me.{EM2}</p></div></div></section>'
page('about.html', 'About · Jesse Myer', about, 'About Jesse Myer, and how to get in touch.')
json.dump({k: v for k, v in old2new.items()}, open(f'{OUT}/redirects.json', 'w'), indent=1)
json.dump(review, open('/home/claude/sitegen/images_used.json', 'w'), indent=0)
print('pages', len(os.listdir(f'{OUT}/p')) + 4, 'post images', len(imgcache), 'em-dashes left in essay bodies', dash_total)
for f in ('EnterpriseArchitectureZUITemplateDark.pptx', 'EnterpriseArchitectureZUITemplateLight.pptx'):
    src = '/mnt/user-data/uploads/jessemyer_com_export/' + f
    if os.path.exists(src): shutil.copy(src, f'{OUT}/files/{f}')

page('404.html', 'Page not found · Jesse Myer', '<section class="art-head"><div class="wrap"><p class="n404" aria-hidden="true">404</p><p class="mono eyebrow">Off track</p><h1>That page <em>is not here.</em></h1><p class="stand">The site was rebuilt and some addresses moved. The work is all still here.</p><p class="e404"><a class="btn lg" href="perspectives.html">Projects &amp; Perspectives →</a><a class="btn lg" href="experience.html">Experience</a><a class="btn lg" href="about.html">About</a><a class="btn lg" href="index.html">Home</a></p></div></section>', 'Page not found.', base=True)
for f_ in os.listdir(f'{OUT}/lm'):
    if f_.endswith('.svg'): open(f'{OUT}/lm/{f_[:-4]}.js', 'w').write('window.__tp&&__tp(' + json.dumps('lm/' + f_) + ',' + json.dumps(open(f'{OUT}/lm/{f_}').read()) + ');')
open(f'{OUT}/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0C1512"/><path d="M14 46 28 18h4L18 46Z" fill="#4FB8A4"/><text x="32" y="45" font-family="Georgia,serif" font-style="italic" font-size="30" fill="#C9E265" text-anchor="middle">JM</text></svg>')
import datetime, email.utils
TODAY = datetime.date.today().isoformat()
json.dump({'name': 'Jesse Myer', 'short_name': 'Jesse Myer', 'description': 'Enterprise and AI architect. Clarity from complexity.', 'start_url': '/', 'display': 'minimal-ui', 'background_color': '#0C1512', 'theme_color': '#0C1512', 'icons': [{'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}, {'src': '/favicon.svg', 'sizes': 'any', 'type': 'image/svg+xml'}]}, open(f'{OUT}/site.webmanifest', 'w'), indent=1)
def rfc(d): return email.utils.format_datetime(datetime.datetime.fromisoformat(d[:10] + 'T12:00:00+00:00'))
fe = sorted([i for i in order if i.get('y')], key=lambda i: i['y'], reverse=True)
open(f'{OUT}/feed.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Jesse Myer: Projects &amp; Perspectives</title><link>' + BASE + '</link><atom:link href="' + BASE + 'feed.xml" rel="self" type="application/rss+xml"/><description>Essays and delivered programs from an enterprise and AI architect.</description><language>en-us</language>\n' + ''.join(f'<item><title>{E(i["t"])}</title><link>{BASE}p/{i["slug"]}.html</link><guid>{BASE}p/{i["slug"]}.html</guid><pubDate>{rfc(i["y"])}</pubDate><description>{E(i["l"])}</description></item>\n' for i in fe) + '</channel></rss>\n')
open(f'{OUT}/humans.txt', 'w').write('Author: Jesse Myer, enterprise and AI architect\nSite: https://jessemyer.com\nContact: https://www.linkedin.com/in/jessemyer\nBuilt with: Python generator, Claude, Cursor, Git, Pillow, gifsicle, ffmpeg, Playwright\n')
open(f'{OUT}/robots.txt', 'w').write('User-agent: *\nAllow: /\nSitemap: ' + BASE + 'sitemap.xml\n')
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in SITEMAP) + '</urlset>\n')
RED = dict(json.load(open(f'{OUT}/redirects.json'))); RED.update({'/perspective': 'perspectives.html', '/about-1': 'about.html', '/contact': 'about.html', '/curriculum-vitae': 'experience.html'})
lines = []
for old, new in RED.items():
    d_ = OUT + old.rstrip('/'); os.makedirs(d_, exist_ok=True)
    open(d_ + '/index.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved · Jesse Myer</title><link rel="canonical" href="{BASE}{new}"><meta http-equiv="refresh" content="0; url=/{new}"><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="/{new}">{BASE}{new}</a>.</p></body></html>')
    lines.append(f'{old} /{new} 301'); lines.append(f'{old}/ /{new} 301')
open(f'{OUT}/_redirects', 'w').write('\n'.join(lines) + '\n')
json.dump([(u.replace(BASE, '') or 'index.html') for u in SITEMAP], open('/home/claude/sitegen/pages.json', 'w'))
