s=open('build.py').read()
def rep(a,b):
    global s
    assert a in s,a[:80]
    s=s.replace(a,b)
# files
rep("CAR = json.load(open('/home/claude/sitegen/car/meta.json'))","CAR = json.load(open('/home/claude/sitegen/car/meta.json'))\nfor f_ in os.listdir('/home/claude/sitegen/files'): shutil.copy('/home/claude/sitegen/files/' + f_, f'{OUT}/files/{f_}')")
# latest row
rep("body = convert(j['body'], e['slug']);","e['y'] = j['publishOn']; body = convert(j['body'], e['slug']);")
rep("""    return f'<div class="sech" id="archive"><div class="chips" role="group" aria-label="Filter by topic">{chips}</div></div><div class="grid" id="archive-grid">'""","""    new = sorted([i for i in order if i.get('y')], key=lambda i: i['y'], reverse=True)[:3]
    latest = '<div class="latest"><p class="mono">' + CH.replace('class="chev"', 'class="chev l"') + 'Latest</p><div class="grid lg3">' + ''.join(card(i, r) for i in new) + '</div></div>' if new else ''
    return f'{latest}<div class="sech" id="archive"><div class="chips" role="group" aria-label="Filter by topic">{chips}</div></div><div class="grid" id="archive-grid">'""")
# about copy: we
rep("I have been official photographer at more than 40 events; I drive the events I photograph.","We have been the official photographers at more than 40 events, and I drive in the events we photograph.")
rep("I drive in the events I photograph. That perspective cannot be faked.","We photograph the events; I also drive in them. That perspective cannot be faked.")
rep("That time behind the wheel shapes every shot: I know the line","That time behind the wheel shapes every shot we take: I know the line")
# magazine layout
rep("    mins = max(1, round(len(sp.get_text(' ').split()) / 230))","""    run = []; first = [True]
    def flush():
        ps = [x for x in run if x.name == 'p']
        if len(ps) >= 4 and sum(len(x.get_text()) for x in ps) > 1300:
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
    mins = max(1, round(len(sp.get_text(' ').split()) / 230))""")
# home carousel
a=s.index("STRIP = '<section class=\"sec frames-sec\">"); b=s.index("\n",a)
s=s[:a]+"""def mini(key, title, sub): return f'<figure class="sl ph">{lm(key, key, "", title)}<figcaption><b>{title}</b><span>{sub}</span></figcaption></figure>'
STRIP = '<section class="sec frames-sec"><div class="car mini"><div class="carhd"><div><p class="mono n" style="margin:0">' + mi('flag') + 'Off the clock</p><h2 style="margin:8px 0 0">Track, camera, <em>cockpit.</em></h2></div><div><button type="button" class="cb" data-d="-1" aria-label="Previous photo">‹</button><button type="button" class="cb" data-d="1" aria-label="Next photo">›</button></div></div><div class="cv">' + mini('c00', 'C8 Z06 at speed', 'COMSCC and SCDA') + mini('getaria', 'Getaria', 'Basque Country, Spain') + mini('c04', 'Orange C8 Z06', 'Lime Rock Park') + mini('c08', 'BMW E36 on the uphill', 'Lime Rock Park') + mini('c13', 'Historic festival', 'Lime Rock Park') + mini('c18', 'C7 Z51 in the paddock', 'Virginia International Raceway') + '</div></div><p class="ss"><a class="und" href="about.html#myersmiles">The full portfolio →</a></p></section>'"""+s[b:]
a=s.index("(function(){var v=document.querySelector('.cv');"); b=s.index("})})();",a)+7
s=s[:a]+"""document.querySelectorAll('.car').forEach(function(car){var v=car.querySelector('.cv'),c=car.querySelector('.cc b'),n=v.children.length;function w(){return v.children[0].getBoundingClientRect().width}function cur(){return Math.round(v.scrollLeft/w())}function go(i){var mx=Math.round((v.scrollWidth-v.clientWidth)/w());if(i>mx)i=0;if(i<0)i=mx;v.scrollTo({left:i*w(),behavior:'smooth'})}
car.querySelectorAll('.cb').forEach(function(b){b.addEventListener('click',function(){go(cur()+ +b.dataset.d)})});if(c)v.addEventListener('scroll',function(){c.textContent=Math.min(n,cur()+1)},{passive:true});v.setAttribute('tabindex','0');v.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(cur()+1);if(e.key==='ArrowLeft')go(cur()-1)})});"""+s[b:]
# experience: impact detail, equity, rail, downloads
a=s.index("IMPACT = '<section class=\"sec wide\">"); s=s[:a]+open('exp_defs.txt').read()+s[a:]
rep("IMPACT = '<section class=\"sec wide\">","IMPACT = '<section class=\"sec wide\" id=\"impact\">")
rep("""+ treemap() + '</section>'""","""+ treemap() + '<div class="totbar"><span>Total estimated value influenced across 7 engagements</span><b>$4.7B+</b></div><div class="meth"><p class="mono">How each figure was calculated</p>' + ''.join(f'<div><b>{E(n_)}</b><span>{E(m_)}</span></div>' for n_, m_ in METH) + '</div></section>'""")
rep("""HOW = '<section class="sec">""","""HOW = '<section class="sec" id="how">""")
rep("""RADAR = '<section class="sec wide">""","""RADAR = '<section class="sec wide" id="comp">""")
rep("""for n, t, b, k in ROLES) + '</section>' + IMPACT + RADAR""","""for n, t, b, k in ROLES) + '</section>' + IMPACT + EQUITY + RADAR""")
rep("""' + HOW + '<section class="exp">'""","""' + HOW + '<section class="exp" id="roles">'""")
rep("""exp += '<section class="sec"><p class="mono n">Credentials</p>""","""exp += '<section class="sec" id="creds"><p class="mono n">Credentials</p>""")
rep("""<h2><span>Detailed CV and resume, </span><em>on request.</em></h2><a class="btn lg" href="about.html#contact">Ask for the CV →</a>""","""<h2><span>Read enough? </span><em>Let’s talk.</em></h2><a class="btn lg" href="about.html#contact">Get in touch →</a>""")
rep("page('experience.html', 'Experience · Jesse Myer', exp,","""DL = '<div class="dl">' + f'<a href="files/Jesse_Myer_Detailed_CV_2026.docx" download>{mi("notebook")}Detailed CV<small>Word</small></a><a href="files/JesseMyer_ATS_Resume_2026.pdf" download>{mi("checklist")}Resume<small>PDF</small></a><a href="files/JesseMyer_ATS_Resume_2026.txt" download>{mi("code")}Resume<small>Plain text</small></a></div>'
h_ = exp.index('</div></section>'); c_ = exp.rindex('<section class="cta"')
ERAIL = '<aside class="rail"><p class="mono">Experience</p><nav aria-label="On this page"><p class="mono">On this page</p>' + ''.join(f'<a href="#{i_}">{t_}</a>' for i_, t_ in (('how', 'How I work'), ('roles', 'Roles and recognition'), ('impact', 'Financial impact'), ('equity', 'Impact over time'), ('comp', 'Core competencies'), ('creds', 'Credentials'))) + '</nav></aside>'
exp = exp[:h_] + DL + '</div></section><div class="art exp-art">' + ERAIL + '<div class="exp-main">' + exp[h_ + 16:c_] + '</div></div>' + exp[c_:]
page('experience.html', 'Experience · Jesse Myer', exp,""")
open('build.py','w').write(s)
open('site.css','a').write(open('add5.css').read())
