import base64, math, re
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
exec(open('/home/claude/banner/make.py').read().split('TRACK=')[0])   # FONTS, contours, nodes, W, H
b64=lambda f: base64.b64encode(open(f,'rb').read()).decode()
BG,INK,INK2,PRI,ACC='#0C1512','#ECEBE3','#A9B8B1','#4FB8A4','#C9E265'
CSS=f'''{FONTS}body{{margin:0;width:{W}px;height:{H}px;background:{BG};overflow:hidden;position:relative;font-family:Px;color:{INK}}}
.st{{position:absolute;left:0;width:{W}px}} .st img,.st svg{{position:absolute;inset:0;width:100%;height:100%;display:block}} .st img{{object-fit:cover;-webkit-mask-image:linear-gradient(100deg,transparent 0,transparent 55%,#000 73%);mask-image:linear-gradient(100deg,transparent 0,transparent 55%,#000 73%)}}
.topo path{{stroke:color-mix(in srgb,{PRI},{ACC} calc(var(--i)*10%));stroke-width:1.25;vector-effect:non-scaling-stroke;fill:none;opacity:.9}}.topo .ts{{stroke:{INK2};opacity:.4}}
.sh{{position:absolute;inset:0;background:linear-gradient(90deg,{BG} 0,rgba(12,21,18,.88) 32%,rgba(12,21,18,.55) 54%,transparent 70%)}}
.c{{position:absolute;left:540px;top:0;height:{H}px;display:flex;flex-direction:column;justify-content:center;gap:14px;max-width:640px}}
.k{{font:400 15px Mo;letter-spacing:.3em;text-transform:uppercase;color:{PRI}}}
.h{{font:200 72px Fr;letter-spacing:-.035em;line-height:.98}} .h b{{display:block;margin-top:6px;font:700 58px Tk;color:{ACC};letter-spacing:-.01em}}
.s{{font:200 23px Px;color:{INK2}}} .s strong{{font-weight:400;color:{INK}}}
.nums{{position:absolute;left:540px;right:210px;top:0;height:{H}px;display:flex;align-items:center;justify-content:space-between}} .nums div{{display:flex;flex-direction:column;gap:8px}} .nums b{{font:200 78px Fr;letter-spacing:-.04em;color:{INK};line-height:1}} .nums b i{{font-style:normal;color:{ACC}}} .nums span{{font:400 14px Mo;letter-spacing:.2em;text-transform:uppercase;color:{PRI}}}'''
def photo(key, ar, top, k, h, s, flip=False):
    svg=open(f'/home/claude/sitegen/{key}.svg').read()
    jpg='/home/claude/banner/abhero_m.jpg' if flip else f'/home/claude/sitegen/lm/{key}.jpg'
    if flip: svg=svg.replace('<svg','<svg style="transform:scaleX(-1);-webkit-mask-image:linear-gradient(to left,transparent 0,#000 16%);mask-image:linear-gradient(to left,transparent 0,#000 16%)"',1)
    hh=W/ar
    sx=' left:250px;' if flip else ''; ms=' style="max-width:470px"' if flip else ''
    mk=' style="-webkit-mask-image:linear-gradient(100deg,transparent 0,transparent 50%,#000 64%);mask-image:linear-gradient(100deg,transparent 0,transparent 50%,#000 64%)"' if flip else ''
    return f'<div class="st" style="top:{top}px;height:{hh:.0f}px;{sx}">{svg}<img{mk} src="data:image/jpeg;base64,{b64(jpg)}"></div><div class="sh"></div><div class="c"><div class="k">››› {k}</div><div class="h">{h}</div><div class="s"{ms}>{s}</div></div>'
wm=f'<svg style="position:absolute;inset:0" viewBox="0 0 {W} {H}">{contours(3,PRI,.34)}{nodes(930,44,360,104,ACC,11)}</svg><div class="c" style="left:540px;max-width:none"><div class="k">››› Jesse Myer &nbsp;·&nbsp; jessemyer.com</div><div style="display:flex;align-items:baseline;gap:18px;white-space:nowrap;line-height:1"><span style="font:200 86px Fr;letter-spacing:-.04em">Clarity</span><span style="font:200 48px Px;color:{INK2}">from</span><b style="font:700 70px Tk;color:{ACC}">complexity.</b></div><div class="s"><strong>Technology leadership.</strong> Architecture, AI and transformation.</div></div>'
nums=f'<svg style="position:absolute;inset:0" viewBox="0 0 {W} {H}">{contours(7,PRI,.3)}</svg><div class="nums">'+''.join(f'<div><b>{v}</b><span>{l}</span></div>' for v,l in [('20<i>+</i>','Years in technology'),('7','Fortune 100 firms'),('500<i>+</i>','Programs delivered'),('$3.3<i>B</i>','Largest M&amp;A led')])+'</div>'
S=[('1_wordmark',wm),
 ('2_leadership',photo('abhero',16/9,-345,'Technology leadership','I own the<br>architecture <b style="font-size:50px">and the roadmap.</b>','And I mentor the architects and engineers who carry the work forward.',flip=True)),
 ('3_numbers',nums),
 ('4_programs',photo('c00',1.5,-330,'Projects &amp; Perspectives','Twelve programs. <b>One format.</b>','Situation, task, action, result, and what each tradeoff cost.<br>jessemyer.com/perspectives')),
 ('5_myersmiles',photo('c13',1.5,-560,'Off the clock · MyersMiles','Track, camera, <b>cockpit.</b>','We photograph the events. I drive in them.'))]
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':W,'height':H},device_scale_factor=2)
    for n,body in S:
        pg.set_content(f'<html><head><style>{CSS}</style></head><body>{body}</body></html>'); pg.wait_for_timeout(500); f=f'/home/claude/banner/JesseMyer_LinkedIn_Carousel_{n}.png'; pg.screenshot(path=f); Image.open(f).convert('RGB').save(f,optimize=True)
    br.close()
ims=[Image.open(f'/home/claude/banner/JesseMyer_LinkedIn_Carousel_{n}.png').resize((W,H)) for n,_ in S]
sh=Image.new('RGB',(W,(H+8)*5),'#666')
for i,im in enumerate(ims):
    d=ImageDraw.Draw(im,'RGBA'); d.ellipse((34,196,302,464),fill=(200,200,200,120)); sh.paste(im,(0,i*(H+8)))
sh.save('/home/claude/shots/carousel.jpg',quality=84)
