s=open('build.py').read()
def rep(a,b,cnt=None):
    global s
    assert a in s,a[:80]
    s=s.replace(a,b) if cnt is None else s.replace(a,b,cnt)
BASE='https://jessemyer.com/'
# ---- head / SEO
rep("""def page(path, title, body, desc=''):""","""BASE = 'https://jessemyer.com/'; SITEMAP = []; OGS = []
PERSON = {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Jesse Myer', 'url': BASE, 'jobTitle': 'Enterprise and AI Architect', 'description': 'Enterprise and AI architect. TOGAF 9 Master Architect with 20+ years across seven Fortune 100 firms.', 'address': {'@type': 'PostalAddress', 'addressLocality': 'East Haddam', 'addressRegion': 'CT', 'addressCountry': 'US'}, 'sameAs': ['https://www.linkedin.com/in/jessemyer', 'https://github.com/JesseMyer', 'https://myersmiles.com'], 'knowsAbout': ['Enterprise architecture', 'AI strategy', 'TOGAF', 'M&A integration', 'Cloud architecture', 'Data architecture']}
def page(path, title, body, desc='', kind='website', og=None, year=None, base=False):
    if len(title) > 60 and ' · Jesse Myer' in title:
        t0 = title.replace(' · Jesse Myer', ''); t0 = re.split(r'[:,;] ', t0)[0] if len(re.split(r'[:,;] ', t0)[0]) >= 18 else t0
        title = (t0 if len(t0) <= 46 else t0[:46].rsplit(' ', 1)[0]) + ' · Jesse Myer'
    if len(desc) < 110:
        m_ = re.search(r'<p(?: class="(?:stand|ss|lede)")?>(.{90,}?)</p>', body, re.S); extra = re.sub(r'\\s+', ' ', html_mod.unescape(re.sub(r'<[^>]+>', '', m_.group(1)))).strip() if m_ else 'Enterprise and AI architect Jesse Myer: twenty years turning complicated technology estates into plans that can be executed.'
        desc = (desc.rstrip('. ') + '. ' if desc else '') + extra
    if len(desc) > 158: desc = desc[:156].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    url = BASE + ('' if path == 'index.html' else path); ogi = BASE + 'og/' + (og or 'default') + '.jpg'
    if path != '404.html': SITEMAP.append(url)
    ld = [dict(PERSON)] if path in ('index.html', 'about.html') else []
    if kind == 'article':
        a_ = {'@context': 'https://schema.org', '@type': 'Article', 'headline': title.replace(' · Jesse Myer', ''), 'description': desc, 'url': url, 'image': ogi, 'author': {'@type': 'Person', 'name': 'Jesse Myer', 'url': BASE}}
        if year and int(str(year)[:4]) >= 2022: a_['datePublished'] = str(year)[:10]
        ld.append(a_); ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Projects & Perspectives', 'item': BASE + 'perspectives.html'}, {'@type': 'ListItem', 'position': 2, 'name': title.replace(' · Jesse Myer', ''), 'item': url}]})
    SEO = ('<base href="/">' if base else '') + f'<link rel="canonical" href="{url}"><link rel="icon" href="{"/" if base else ""}{"" if base else "R_"}favicon.svg" type="image/svg+xml"><meta name="author" content="Jesse Myer"><meta property="og:site_name" content="Jesse Myer"><meta property="og:type" content="{"article" if kind == "article" else "website"}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ogi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{ogi}">' + ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)""")
rep("""<meta name="description" content="{E(desc)}">{FONTS}""","""<meta name="description" content="{E(desc)}">{SEO.replace("R_", r)}{FONTS}""")
rep("""</script></head><body>
<div class="grain" aria-hidden="true"></div>
<header class="nav"><a class="brand" href="{r}index.html">Jesse <em>Myer</em></a><nav aria-label="Primary">""","""</script></head><body>
<a class="skip" href="#main">Skip to content</a><div class="grain" aria-hidden="true"></div>
<header class="nav"><a class="brand" href="{r}index.html">Jesse <em>Myer</em></a><button class="mb" id="mb" type="button" aria-expanded="false" aria-controls="pn" aria-label="Menu"><i></i><i></i><i></i></button><nav aria-label="Primary" id="pn">""")
rep("""<main>{tips(decor(contact(body, r)))}</main>""","""<main id="main">{tips(decor(contact(body, r)))}</main>""")
# article pages: kind, og, year
rep("""+ article(body, TOPICS[e['topic']]) + related(e), e['l'])""","""+ article(body, TOPICS[e['topic']]) + related(e), e['l'], kind='article', og=e['slug'], year=j['publishOn'])""")
rep("""    page(f'p/{it["slug"]}.html', d['name'] + ' · Jesse Myer', body, scrub(d['one']))""","""    page(f'p/{it["slug"]}.html', d['name'] + ' · Jesse Myer', body, scrub(d['one']), kind='article', og=it['slug'])""")
rep("""The pattern:</strong> {E(scrub(d["pattern"]))}</p></section>'""","""The pattern:</strong> {E(scrub(d["pattern"]))}</p>' + (f'<p class="ss"><strong>Why it still matters:</strong> {E(scrub(d["aws"]))}</p>' if d.get('aws') else '') + '</section>'""")
rep("""<p class="mono eyebrow">Experience</p><p class="stand">""","""<h1 class="vh">Experience</h1><p class="mono eyebrow">Experience</p><p class="stand">""")
# hero positioning
rep("""<canvas></canvas></em></h1></div><div class="txt">""","""<canvas></canvas></em></h1></div><div class="txt"><p class="pos">Open to <strong>CTO, Chief Enterprise Architect and VP Architecture</strong> roles. I take ownership of the architecture function, the technology roadmap, and the hard calls between them.</p>""")
# alt text + video for heavy gifs
rep("""            if os.path.getsize(src) > 900_000:""","""            if os.path.getsize(src) > 300_000:
                out = f'img/p/{slug}-{n}.mp4'; w = min(900, im.size[0]) // 2 * 2
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vf', f'scale={w}:-2:flags=lanczos', '-c:v', 'libx264', '-crf', '27', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'{OUT}/{out}'], check=True)
                im.seek(min(im.n_frames - 1, 2)); im.convert('RGB').save(f'{OUT}/{out[:-4]}.jpg', quality=78)
            elif os.path.getsize(src) > 900_000_000:""")
rep("def convert(body_html, slug):","""def media(loc, alt, slug):
    alt = alt or ('Figure from ' + slug.replace('-', ' '))
    if loc.endswith('.mp4'): return f'<video class="lv" muted loop playsinline preload="none" poster="../{loc[:-4]}.jpg" data-src="../{loc}" aria-label="{E(alt)}"></video>'
    return f'<img src="../{loc}" alt="{E(alt)}" loading="lazy">'
def convert(body_html, slug):""")
import re as _re
m=_re.search(r'<img src="\.\./\{loc\}" alt="\{E\(im\.get\("alt"\) or cap or ""\)\}" loading="lazy">', s); assert m
s=s.replace(m.group(0), """' + media(loc, im.get("alt") or cap, slug) + f'""")
rep("""''.join(f'<img src="../{i}" alt="" loading="lazy">' for i in ims)""","""''.join(media(i, '', slug) for i in ims)""")
# heading normalization in article()
rep("    run = []; first = [True]","""    prev = 1
    for h_ in sp.find_all(['h2', 'h3', 'h4']):
        lv = int(h_.name[1]); lv = min(lv, prev + 1); lv = max(lv, 2); h_.name = f'h{lv}'; prev = lv
    run = []; first = [True]""")
# lazy topo
rep("""def lm(key, photo=None, r='', alt=''):
    return f'<div class="lm{" x" if photo else ""}">' + (f'<img src="{r}lm/{photo}.jpg" alt="{alt}" loading="lazy">' if photo else '') + TOPO[key] + '</div>'""","""def lm(key, photo=None, r='', alt='', lazy=False):
    if lazy: open(f'{OUT}/lm/{key}.svg', 'w').write(TOPO[key])
    return f'<div class="lm{" x" if photo else ""}"' + (f' data-topo="{r}lm/{key}.svg"' if lazy else '') + '>' + (f'<img src="{r}lm/{photo}.jpg" alt="{alt}" loading="lazy">' if photo else '') + ('' if lazy else TOPO[key]) + '</div>'""")
rep("""TOPO[f'c{i:02d}'] + f'</div><div class="side">""","""('' if i >= 2 else TOPO[f'c{i:02d}']) + f'</div><div class="side">""")
rep("""f'<div class="sl"><div class="lm x">' +""","""f'<div class="sl"><div class="lm x"' + (f' data-topo="lm/c{i:02d}.svg"' if i >= 2 and not open(f'{OUT}/lm/c{i:02d}.svg', 'w').write(TOPO[f'c{i:02d}']) is None else '') + '>' +""")
rep("""def mini(key, title, sub): return f'<figure class="sl ph">{lm(key, key, "", title)}""","""MINI_N = [0]
def mini(key, title, sub):
    MINI_N[0] += 1; return f'<figure class="sl ph">{lm(key, key, "", title, lazy=MINI_N[0] > 3)}""")
# JS
rep("document.querySelectorAll('.car').forEach(function(car){","""(function(){var mb=document.getElementById('mb'),h=document.querySelector('header.nav');if(mb){mb.addEventListener('click',function(){var o=h.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false')});h.querySelectorAll('nav a').forEach(function(a){a.addEventListener('click',function(){h.classList.remove('open')})})}
if(!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('offs',!e.isIntersecting);if(e.isIntersecting&&e.target.dataset.topo){var t=e.target,u=t.dataset.topo;delete t.dataset.topo;fetch(u).then(function(r){return r.text()}).then(function(x){if(x.indexOf('<svg')===0)t.insertAdjacentHTML('beforeend',x)}).catch(function(){})}})},{rootMargin:'160px'});
document.querySelectorAll('.lm,.chev,.rdr,.tm').forEach(function(e){io.observe(e)});
var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.src&&v.dataset.src)v.src=v.dataset.src;var p=v.play();if(p&&p.catch)p.catch(function(){})}else if(v.src)v.pause()})},{rootMargin:'200px'});
if(matchMedia('(prefers-reduced-motion: reduce)').matches){document.querySelectorAll('video.lv').forEach(function(v){v.controls=true;v.preload='metadata';v.src=v.dataset.src})}else document.querySelectorAll('video.lv').forEach(function(v){vo.observe(v)})})();
document.querySelectorAll('.car').forEach(function(car){""")
# tail: sitemap, robots, favicon, 404, redirects
s += '''
page('404.html', 'Page not found · Jesse Myer', '<section class="art-head"><div class="wrap"><p class="mono eyebrow">Off track</p><h1>That page <em>is not here.</em></h1><p class="stand">The site was rebuilt and some addresses moved. The work is all still here.</p><p class="ss"><a class="btn lg" href="perspectives.html">Projects &amp; Perspectives →</a></p></div></section>', 'Page not found.', base=True)
open(f'{OUT}/favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0C1512"/><path d="M14 46 28 18h4L18 46Z" fill="#4FB8A4"/><text x="32" y="45" font-family="Georgia,serif" font-style="italic" font-size="30" fill="#C9E265" text-anchor="middle">JM</text></svg>')
open(f'{OUT}/robots.txt', 'w').write('User-agent: *\\nAllow: /\\nSitemap: ' + BASE + 'sitemap.xml\\n')
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\\n' + ''.join(f'<url><loc>{u}</loc></url>\\n' for u in SITEMAP) + '</urlset>\\n')
RED = dict(json.load(open(f'{OUT}/redirects.json'))); RED.update({'/perspective': 'perspectives.html', '/about-1': 'about.html', '/contact': 'about.html'})
lines = []
for old, new in RED.items():
    d_ = OUT + old.rstrip('/'); os.makedirs(d_, exist_ok=True)
    open(d_ + '/index.html', 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved · Jesse Myer</title><link rel="canonical" href="{BASE}{new}"><meta http-equiv="refresh" content="0; url=/{new}"><meta name="robots" content="noindex"></head><body><p>This page moved to <a href="/{new}">{BASE}{new}</a>.</p></body></html>')
    lines.append(f'{old} /{new} 301'); lines.append(f'{old}/ /{new} 301')
open(f'{OUT}/_redirects', 'w').write('\\n'.join(lines) + '\\n')
json.dump([(u.replace(BASE, '') or 'index.html') for u in SITEMAP], open('/home/claude/sitegen/pages.json', 'w'))
'''
open('build.py','w').write(s)
open('site.css','a').write(open('add6.css').read())
