import base64, math, os
from playwright.sync_api import sync_playwright
from PIL import Image
T='/home/claude/ttf/'; b=lambda f: base64.b64encode(open(f,'rb').read()).decode()
FONTS=''.join(f"@font-face{{font-family:{n};src:url(data:font/ttf;base64,{b(T+f)})}}" for n,f in [('Fr','Fraunces-Light.ttf'),('Px','IBMPlexSans-Light.ttf'),('Pb','IBMPlexSans-SemiBold.ttf'),('Mo','IBMPlexMono-Regular.ttf')])+f"@font-face{{font-family:Tk;src:url(data:font/woff2;base64,{b('/home/claude/sitegen/fonts/tektur-700.woff2')})}}"
INK,TEAL,MUTE,LIME,PAPER,DARK='#14201C','#0F6B5C','#4A5A55','#A8C93A','#F3F6F1','#0C1512'
def contours(W,H,col,op,seed=3,n=13):
    o=''
    for k in range(n):
        y0=-20+k*H/(n-2); pts=[]
        for x in range(-40,W+80,40): pts.append(f'{x},{y0+24*math.sin(x/190+k*.55+seed)+14*math.sin(x/71+k*1.3)+8*math.sin(x/37+seed*2):.1f}')
        o+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="1" opacity="{op*(.5+.5*abs(math.sin(k*1.7))):.2f}"/>'
    return o
def cover():
    W,H=1700,400
    return W,H,f'''<body style="margin:0;width:{W}px;height:{H}px;background:{DARK};position:relative;overflow:hidden;color:#ECEBE3"><svg style="position:absolute;inset:0" viewBox="0 0 {W} {H}">{contours(W,H,'#4FB8A4',.42)}</svg>
<div style="position:absolute;left:70px;top:0;height:{H}px;display:flex;flex-direction:column;justify-content:center;gap:14px"><div style="font:400 17px Mo;letter-spacing:.3em;color:#4FB8A4">››› CURRICULUM VITAE</div><div style="font:300 118px Fr;letter-spacing:-.04em;line-height:.95">Jesse <span style="color:#4FB8A4;font-style:italic">Myer</span></div>
<div style="display:flex;align-items:baseline;gap:14px;line-height:1"><span style="font:300 44px Fr">Clarity</span><span style="font:300 28px Px;color:#A9B8B1">from</span><span style="font:700 38px Tk;color:#C9E265">complexity.</span></div></div>
<div style="position:absolute;right:70px;top:0;height:{H}px;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;gap:10px;font:400 17px Mo;letter-spacing:.12em;color:#A9B8B1;text-align:right"><div style="color:#C9E265">TECHNOLOGY LEADERSHIP</div><div>ENTERPRISE ARCHITECTURE</div><div>AI STRATEGY</div><div style="margin-top:16px;color:#ECEBE3">JESSEMYER.COM</div></div></body>'''
def radar():
    labs=['Business architecture','Application architecture','Data architecture','Technology architecture','Security architecture','AI and ML strategy','M&A integration']; me=[20,19,17,18,15,10,12]; cx,cy,R,mx=450,400,270,22
    pt=lambda i,v:(cx+R*v/mx*math.sin(2*math.pi*i/7), cy-R*v/mx*math.cos(2*math.pi*i/7)); poly=lambda d:' '.join(f'{pt(i,v)[0]:.1f},{pt(i,v)[1]:.1f}' for i,v in enumerate(d))
    o=f'<svg viewBox="0 0 900 800" width="900" height="800">'
    for rv in (5,10,15,20): o+=f'<polygon points="{poly([rv]*7)}" fill="none" stroke="{MUTE}" stroke-opacity=".28"/><text x="{cx+5}" y="{cy-R*rv/mx-4:.0f}" font-family="Mo" font-size="15" fill="{MUTE}">{rv} yrs</text>'
    for i in range(7):
        x,y=pt(i,mx); lx,ly=pt(i,mx+3.2); o+=f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{MUTE}" stroke-opacity=".28"/>'
        a='middle' if abs(lx-cx)<40 else ('start' if lx>cx else 'end'); w=labs[i].rsplit(' ',1)
        o+=f'<text x="{lx:.0f}" y="{ly-6:.0f}" text-anchor="{a}" font-family="Pb" font-size="21" fill="{INK}">{w[0]}</text><text x="{lx:.0f}" y="{ly+18:.0f}" text-anchor="{a}" font-family="Px" font-size="19" fill="{MUTE}">{w[1].replace("&","&amp;")}</text>'
    o+=f'<polygon points="{poly(me)}" fill="{TEAL}" fill-opacity=".2" stroke="{TEAL}" stroke-width="3.5"/>'+''.join(f'<circle cx="{pt(i,v)[0]:.1f}" cy="{pt(i,v)[1]:.1f}" r="7" fill="{LIME}" stroke="{TEAL}" stroke-width="2.5"/><text x="{pt(i,v-2.6)[0]:.1f}" y="{pt(i,v-2.6)[1]+6:.1f}" text-anchor="middle" font-family="Mo" font-size="16" fill="{TEAL}">{v}</text>' for i,v in enumerate(me))
    return 900,800,f'<body style="margin:0;background:#fff">{o}</svg></body>'
def timeline():
    R=[('AOL',2005.5,2006.9),('Consulting: JPMorgan Chase, Citi and others',2006.9,2010.45),('Nationwide',2010.45,2013.8),('UnitedHealth Group',2013.8,2014.45),('Travelers',2014.45,2016.55),('Waste Management',2016.55,2017.95),('Aetna',2018.2,2018.65),('Wittij: Lincoln Financial, then NHPRI',2018.8,2026.92)]
    W,H=1700,470; x0,x1=420,1650; sx=lambda y:x0+(y-2005)*(x1-x0)/22; o=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
    for y in range(2005,2028,2): o+=f'<line x1="{sx(y):.0f}" y1="20" x2="{sx(y):.0f}" y2="{H-44}" stroke="{MUTE}" stroke-opacity=".18"/><text x="{sx(y):.0f}" y="{H-16}" text-anchor="middle" font-family="Mo" font-size="16" fill="{MUTE}">{y}</text>'
    for i,(n,a,z) in enumerate(R):
        y=34+i*50; cur=i==len(R)-1
        o+=f'<text x="{x0-18}" y="{y+6}" text-anchor="end" font-family="{"Pb" if cur else "Px"}" font-size="20" fill="{INK}">{n}</text><rect x="{sx(a):.0f}" y="{y-13}" width="{max(8,sx(z)-sx(a)):.0f}" height="26" rx="13" fill="{TEAL if cur else "#7FB8AC"}"/>'
        if cur: o+=f'<circle cx="{sx(z):.0f}" cy="{y}" r="9" fill="{LIME}" stroke="{TEAL}" stroke-width="3"/>'
    return W,H,f'<body style="margin:0;background:#fff">{o}</svg></body>'
def impact():
    R=[('Waste Management',3200,'$3.2B+','platform rescue of a $3B line of business'),('Lincoln Financial',847,'$847M+','M&A integration, consolidation, cloud readiness'),('UnitedHealth Group',320,'$320M+','governance across $2B+ of IT spend'),('Travelers',180,'$180M+','platform transformation and API marketplace'),('Nationwide',95,'$95M+','real-time credit and data virtualization')]
    W,H=1700,400; x0=330; o=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
    for i,(n,v,l,d) in enumerate(R):
        y=40+i*72; w=max(14,(W-x0-560)*math.sqrt(v/3200))
        o+=f'<text x="{x0-18}" y="{y+8}" text-anchor="end" font-family="Px" font-size="21" fill="{INK}">{n}</text><rect x="{x0}" y="{y-16}" width="{w:.0f}" height="34" rx="6" fill="{TEAL}" fill-opacity="{1-.14*i:.2f}"/><text x="{x0+w+16:.0f}" y="{y+2}" font-family="Fr" font-size="30" fill="{TEAL}">{l}</text><text x="{x0+w+16:.0f}" y="{y+24}" font-family="Px" font-size="16" fill="{MUTE}">{d}</text>'
    return W,H,f'<body style="margin:0;background:#fff">{o}</svg></body>'
with sync_playwright() as p:
    br=p.chromium.launch()
    for name,fn in (('cover',cover),('radar',radar),('timeline',timeline),('impact',impact)):
        W,H,body=fn(); pg=br.new_page(viewport={'width':W,'height':H},device_scale_factor=2); pg.set_content(f'<html><head><style>{FONTS}</style></head>{body}</html>'); pg.wait_for_timeout(350); pg.screenshot(path=f'art/{name}.png'); pg.close(); print(name,W,H)
    br.close()
# icons: tint the Icons8 masks
for k in ['compass','blueprint','layers','flag','graph','checklist','handshake','book','camera','chart','brain','shield','health','bank','truck','phone','scales','cloud','stethoscope','unitedhealth','chase','code','train','database']:
    f=f'/home/claude/sitegen/logo/{k}.png'
    if not os.path.exists(f): print('no',k); continue
    im=Image.open(f).convert('RGBA'); a=im.split()[3]; t=Image.new('RGBA',im.size,(15,107,92,255)); t.putalpha(a); t.save(f'art/i_{k}.png')
print(Image.open('art/i_compass.png').size)
