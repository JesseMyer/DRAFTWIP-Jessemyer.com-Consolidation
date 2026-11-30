# Package site_out for Cloudflare Pages: extensionless URLs, headers, redirects.
import os, re, shutil
SRC, DST = '/home/claude/site_out', '/home/claude/deploy/site'
shutil.rmtree('/home/claude/deploy', ignore_errors=True); shutil.copytree(SRC, DST)
for d in ('perspective', 'about-1', 'contact', 'curriculum-vitae'): shutil.rmtree(f'{DST}/{d}', ignore_errors=True)
for f in ('redirects.json', 'pages.json'):
    if os.path.exists(f'{DST}/{f}'): os.remove(f'{DST}/{f}')
B = 'https://jessemyer.com/'
def absu(m):
    p = m.group(1)
    return B + ('' if p == 'index' else p)
def rel(m):
    q, pre, name, frag = m.group(1), m.group(2) or '', m.group(3), m.group(4) or ''
    return f'href={q}{pre}{"" if name == "index" else name}{frag}{q}' if (pre or name != 'index') else f'href={q}./{frag}{q}'
n = 0
for root, _, files in os.walk(DST):
    for f in files:
        if not f.endswith(('.html', '.xml')): continue
        p = os.path.join(root, f); s = open(p, encoding='utf-8').read(); o = s
        s = re.sub(re.escape(B) + r'([A-Za-z0-9/_-]+)\.html', absu, s)
        if f.endswith('.html'):
            s = re.sub(r'href=(["\'])((?:\.\./|p/)*)([A-Za-z0-9_-]+)\.html(#[A-Za-z0-9_-]*)?\1', rel, s)
            s = re.sub(r'href=(["\'])/([A-Za-z0-9/_-]+)\.html(#[A-Za-z0-9_-]*)?\1', lambda m: f'href={m.group(1)}/{"" if m.group(2) == "index" else m.group(2)}{m.group(3) or ""}{m.group(1)}', s)
        if s != o: open(p, 'w', encoding='utf-8').write(s); n += 1
from PIL import Image as _I
_dims = {}; nd = 0
def _wh(m, root):
    global nd
    tag = m.group(0)
    if ' width=' in tag or 'data:' in tag: return tag
    src = re.search(r' src="([^"]+)"', tag)
    if not src or src.group(1).startswith('http'): return tag
    fp = os.path.normpath(os.path.join(root, src.group(1)))
    if fp not in _dims:
        try: _dims[fp] = _I.open(fp).size
        except Exception: _dims[fp] = None
    if not _dims[fp]: return tag
    nd += 1; return tag[:-1] + f' width="{_dims[fp][0]}" height="{_dims[fp][1]}">'
for root, _, files in os.walk(DST):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f); s = open(p, encoding='utf-8').read()
            o = re.sub(r'<figure[^>]*>.*?</figure>', lambda fm: re.sub(r'<img [^>]*>', lambda m: _wh(m, root), fm.group(0)), s, flags=re.S)
            if o != s: open(p, 'w', encoding='utf-8').write(o)
print('img dimensions added:', nd)
r = [l.replace('.html ', ' ') for l in open(f'{DST}/_redirects').read().splitlines() if l.strip()]
r += ['/files/Jesse_Myer_Detailed_CV_2026.docx /files/JesseMyer_CV_2026.docx 301', '/files/JesseMyer_ATS_Resume_2026.pdf /files/JesseMyer_Resume_2026.pdf 301', '/files/JesseMyer_ATS_Resume_2026.txt /files/JesseMyer_Resume_2026.txt 301', '/perspective /perspectives 301', '/perspective/* /perspectives 301', '/home / 301', '/resume /experience 301', '/cv /experience 301']
_s = set(); r = [l for l in r if not (l.split()[0] in _s or _s.add(l.split()[0]))]
open(f'{DST}/_redirects', 'w').write('\n'.join(r) + '\n')
open(f'{DST}/_headers', 'w').write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=31536000

https://draftwip-jessemyer-com-consolidation.jessemyer.workers.dev/*
  X-Robots-Tag: noindex

/anim/*
  Cache-Control: public, max-age=2592000
/img/*
  Cache-Control: public, max-age=2592000
/lm/*
  Cache-Control: public, max-age=2592000
/media/*
  Cache-Control: public, max-age=2592000
/og/*
  Cache-Control: public, max-age=2592000
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/css/*
  Cache-Control: public, max-age=3600
/js/*
  Cache-Control: public, max-age=3600
''')
left = []
for root, _, files in os.walk(DST):
    for f in files:
        if f.endswith('.html'):
            s = open(os.path.join(root, f), encoding='utf-8').read()
            left += [(f, x) for x in re.findall(r'(?:href|content)="[^"]*\.html[^"]*"', s) if 'http' not in x or 'jessemyer.com' in x]
print('rewrote', n, 'files; leftover .html refs:', len(left), left[:6]); print(len(r), 'redirects')
