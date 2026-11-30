p = '/home/claude/sitegen/build.py'; s = open(p).read(); n = 0
def rep(a, b):
    global s, n
    assert s.count(a) >= 1, a[:80]; s = s.replace(a, b); n += 1
# logos as embedded CSS classes (work from file://)
rep("""def mi(k, r='', cls='mi'): return f'<i class="{cls}" style="-webkit-mask-image:url({r}img/logo/{k}.png);mask-image:url({r}img/logo/{k}.png)" aria-hidden="true"></i>'""", """def mi(k, r='', cls='mi'): return f'<i class="{cls} i-{k}" aria-hidden="true"></i>'""")
rep("""style="-webkit-mask-image:url(img/logo/{LOGO[n]}.png);mask-image:url(img/logo/{LOGO[n]}.png)"></i>'""", """"></i>'.replace('" ">', f' i-{LOGO[n]}">')""")
rep("shutil.copy(f'{HERE}/site.css', f'{OUT}/css/site.css')", """import base64 as b64_
open(f'{OUT}/css/site.css', 'w').write(open(f'{HERE}/site.css').read() + '\\n' + ''.join((lambda d: f'.i-{f_[:-4]}{{-webkit-mask-image:url(data:image/png;base64,{d});mask-image:url(data:image/png;base64,{d})}}')(b64_.b64encode(open(f'/home/claude/sitegen/logo/{f_}', 'rb').read()).decode()) for f_ in sorted(os.listdir('/home/claude/sitegen/logo')) if f_.endswith('.png')))""")
# lazy contours via script (works from file://)
rep("fetch(u).then(function(r){return r.text()}).then(function(x){if(x.indexOf('<svg')===0)t.insertAdjacentHTML('beforeend',x)}).catch(function(){})", "(TPQ[u]=TPQ[u]||[]).push(t);var sc=document.createElement('script');sc.src=u.replace(/\\\\.svg$/,'.js');sc.async=true;document.head.appendChild(sc)")
rep("var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('offs'", "var TPQ={};window.__tp=function(k,x){for(var u in TPQ){if(u.slice(-k.length)===k){TPQ[u].forEach(function(t){t.insertAdjacentHTML('beforeend',x)});delete TPQ[u]}}};\\nvar io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('offs'")
rep("open(f'{OUT}/favicon.svg', 'w')", "for f_ in os.listdir(f'{OUT}/lm'):\n    if f_.endswith('.svg'): open(f'{OUT}/lm/{f_[:-4]}.js', 'w').write('window.__tp&&__tp(' + json.dumps('lm/' + f_) + ',' + json.dumps(open(f'{OUT}/lm/{f_}').read()) + ');')\nopen(f'{OUT}/favicon.svg', 'w')")
rep("('head', 'head_s', 'selfie', 'getaria')", "('head', 'head_s', 'selfie', 'getaria', 'abhero')")
# copy
rep('Open to <strong>CTO, Chief Enterprise Architect and VP Architecture</strong> roles.', 'Open to <strong>Enterprise Architect and Technology Leadership</strong> roles.')
rep('<p class="mono eyebrow rise" style="margin:0 0 10px 8px">The archive · {len(order)} perspectives</p>', '')
rep('East Haddam, Connecticut; remote-native.', 'Connecticut, New England, United States; remote-native')
rep("'addressLocality': 'East Haddam', 'addressRegion': 'CT'", "'addressRegion': 'CT'")
rep("'jobTitle': 'Enterprise and AI Architect',", "'jobTitle': 'Enterprise and AI Architect', 'worksFor': {'@type': 'Organization', 'name': 'Wittij Consulting'},")
rep('Savanna and I live in East Haddam, Connecticut, and co-own', 'Savanna and I live in Connecticut and co-own')
# Wittij context
rep("'Enterprise Architect and AI Practitioner · Wittij Consulting · current'", "'Enterprise Architect and AI Practitioner · Wittij Consulting, advising NHPRI · current'")
rep("'Enterprise Architect and AI Strategist · Wittij Consulting'", "'Enterprise Architect and AI Strategist · Wittij Consulting, advising Lincoln Financial Group'")
rep("('Lincoln Financial Group', 'Insurance and retirement')", "('Lincoln Financial Group', 'Insurance and retirement; advised through Wittij Consulting')")
rep("Find the real constraint, draw it so everyone can see it, and say plainly what it will take.</p>\n<h2>Still here", "Find the real constraint, draw it so everyone can see it, and say plainly what it will take.</p>\n<p>Today I work at Wittij Consulting as an enterprise architect and AI advisor. Through Wittij I advised the Chief Architect's office at Lincoln Financial Group, and I now advise NHPRI.</p>\n<h2>Still here")
rep("E(scrub(d['where'].split('·')[0])) + '</span>'", "E(scrub(d['where'].split('·')[0]).strip() + (' · through Wittij Consulting' if 'Lincoln' in d['where'] else '')) + '</span>'")
# about header
a0 = s.index("about = '<section class=\"art-head\">"); a1 = s.index('\n', a0)
s = s[:a0] + """about = '<section class="ab-hero"><div class="lm x"><img src="lm/abhero.jpg" alt="Jesse Myer stepping out of a black Corvette Stingray, number 82" fetchpriority="high">' + TOPO['abhero'] + '</div><div class="ab-t"><p class="mono eyebrow">About</p><h1>Track, camera, <em>cockpit.</em></h1><p class="stand">Enterprise architect on the clock. Off it: co-owner of MyersMiles, track driver, photographer and student pilot.</p></div></section>'""" + s[a1:]; n += 1
# long-form layout
rep("    run = []; first = [True]\n", """    words_ = len(sp.get_text(' ').split()); dense = words_ > 1400 or len(sp.find_all(['h2', 'h3'])) > 12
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
""")
rep("if len(ps) >= 3 and sum(len(x.get_text()) for x in ps) > 900:", "if len(ps) >= 2 and sum(len(x.get_text()) for x in ps) > 620:")
rep("""<article class="prose">{sp}</article>""", """<article class="prose{' dense' if dense else ''}">{sp}</article>""")
open(p, 'w').write(s); print('ok', n)
