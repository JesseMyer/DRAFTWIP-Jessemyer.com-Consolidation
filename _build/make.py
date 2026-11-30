import json,os,re,html
from playwright.sync_api import sync_playwright
from PIL import Image
OUT='/home/claude/site_out'; F='/home/claude/fonts/node_modules/@fontsource'
items={}
for f in sorted(os.listdir(OUT+'/p')):
    t=open(f'{OUT}/p/{f}').read(); slug=f[:-5]; m=re.search(r'<meta property="og:title" content="([^"]*)"',t); k=re.search(r'class="mono eyebrow"[^>]*>(?:<i.*?</i>)?([^<]+)',t)
    g=f'{OUT}/anim/{slug}.gif'; fr=f'/home/claude/og/{slug}.png'
    if os.path.exists(g):
        im=Image.open(g); im.seek(im.n_frames*2//3); im.convert('RGB').resize((720,540),Image.LANCZOS).save(fr)
    items[slug]=(html.unescape(m.group(1)).replace(' · Jesse Myer',''), html.unescape(k.group(1)).strip() if k else 'Perspective', fr if os.path.exists(fr) else '')
items['default']=('Clarity from complexity.','Enterprise and AI architect','')
tpl='''<html><head><style>@font-face{font-family:Fr;src:url(data:font/woff2;base64,%s)}@font-face{font-family:Px;src:url(data:font/woff2;base64,%s)}@font-face{font-family:Mo;src:url(data:font/woff2;base64,%s)}
body{margin:0;width:1200px;height:630px;background:#0C1512;color:#ECEBE3;display:flex;overflow:hidden;font-family:Px}.l{flex:1;padding:64px 56px;display:flex;flex-direction:column;justify-content:space-between;min-width:0}.k{font:400 20px Mo;letter-spacing:.18em;text-transform:uppercase;color:#4FB8A4}.t{font-family:Fr;font-size:%dpx;line-height:1.04;letter-spacing:-.03em}.b{font-size:26px;color:#AEBDB3}.b b{color:#C9E265;font-weight:200;font-family:Fr;font-style:italic}.r{width:%dpx;background:#101C18 url(data:image/png;base64,%s) center/cover}</style></head><body><div class="l"><div class="k">%s</div><div class="t">%s</div><div class="b">Jesse <b>Myer</b> · jessemyer.com</div></div>%s</body></html>'''
import base64
b64=lambda f: base64.b64encode(open(f,'rb').read()).decode() if f else ''
F1,F2,F3=b64(F+'/fraunces/files/fraunces-latin-200-normal.woff2'),b64(F+'/ibm-plex-sans/files/ibm-plex-sans-latin-200-normal.woff2'),b64(F+'/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2')
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':630})
    for slug,(t,k,fr) in items.items():
        size=96 if slug=='default' else (64 if len(t)<34 else 52 if len(t)<60 else 44)
        pg.set_content(tpl%(F1,F2,F3,size,470,b64(fr),html.escape(k),html.escape(t),'<div class="r"></div>' if fr else '')); pg.wait_for_timeout(250); pg.screenshot(path=f'/home/claude/og/_{slug}.png')
        Image.open(f'/home/claude/og/_{slug}.png').convert('RGB').save(f'{OUT}/og/{slug}.jpg',quality=84)
    b.close()
print(len(items))
