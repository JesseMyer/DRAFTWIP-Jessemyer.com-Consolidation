import re, html, glob, os
OUT = '/home/claude/site_out'
FIX = {'index.html': 'Jesse Myer is an enterprise and AI architect: TOGAF 9 Master Architect, 20+ years across seven Fortune 100 firms. Projects, essays and experience.', 'perspectives.html': 'Twelve delivered programs and eighteen essays on enterprise architecture, AI, data, cloud and transformation, from architect Jesse Myer.', 'experience.html': 'Roles, calculated financial impact, core competencies, recommendations and credentials for enterprise and AI architect Jesse Myer. CV download.', 'about.html': 'About Jesse Myer: Army brat to enterprise architect, stage 3 cancer survivor, MyersMiles motorsports photographer and track driver. Get in touch.'}
def cut(d): return d if len(d) <= 158 else d[:156].rsplit(' ', 1)[0].rstrip(',;:.') + '…'
n = 0
for f in ['index.html', 'perspectives.html', 'experience.html', 'about.html'] + sorted(glob.glob(OUT + '/p/*.html')):
    p = f if f.startswith('/') else f'{OUT}/{f}'; t = open(p).read(); key = os.path.relpath(p, OUT)
    if key in FIX: d = FIX[key]
    else:
        st = re.search(r'<p class="stand">(.*?)</p>', t, re.S); st = html.unescape(re.sub(r'<[^>]+>', '', st.group(1))).strip() if st else ''
        body = re.search(r'<article class="prose[^"]*">(.*?)</article>', t, re.S); first = ''
        if body:
            m = re.search(r'<p>(.{60,}?)</p>', body.group(1), re.S); first = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
        else:
            m = re.search(r'<section class="sec"[^>]*>.*?<p[^>]*class="ss"[^>]*>(.{60,}?)</p>', t, re.S); first = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
        d = re.sub(r'\s+', ' ', (st.rstrip('. ') + '. ' if st else '') + first).strip()
    d = html.escape(cut(d), quote=True)
    t, k = re.subn(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), t); n += k
    t = re.sub(r'("@type": "Article".*?"description": ")[^"]*(")', lambda m: m.group(1) + html.unescape(d).replace('"', "'") + m.group(2), t, count=1)
    open(p, 'w').write(t)
print('descriptions set', n)
