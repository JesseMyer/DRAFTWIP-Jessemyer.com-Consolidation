from playwright.sync_api import sync_playwright
from PIL import Image
OUT = '/home/claude/site_out'; svg = open(OUT + '/favicon.svg').read()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 512, 'height': 512})
    pg.set_content(f'<body style="margin:0;background:transparent">{svg.replace("<svg ", "<svg width=512 height=512 ")}</body>'); pg.screenshot(path='/tmp/ic.png', omit_background=True); b.close()
im = Image.open('/tmp/ic.png').convert('RGBA')
im.save(OUT + '/icon-512.png'); im.resize((192, 192), Image.LANCZOS).save(OUT + '/icon-192.png')
bg = Image.new('RGB', (512, 512), '#0C1512'); bg.paste(im, (0, 0), im); bg.resize((180, 180), Image.LANCZOS).save(OUT + '/apple-touch-icon.png')
im.save(OUT + '/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
print('icons ok')
