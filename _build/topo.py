import sys, numpy as np, cv2
from PIL import Image, ImageDraw
from skimage import measure
def grade(im):
    g = np.array(im.convert('L')).astype(np.float32) / 255; g = np.clip((g - .03) / .94, 0, 1) ** .95
    lo = np.array([12, 21, 18], np.float32); mid = np.array([120, 132, 122], np.float32); hi = np.array([240, 238, 228], np.float32)
    o = np.where(g[..., None] < .5, lo + (mid - lo) * (g[..., None] * 2), mid + (hi - mid) * (g[..., None] * 2 - 1))
    return Image.fromarray(o.astype(np.uint8))
def emit(paths, w, h, out, label):
    svg = [f'<svg class="topo" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" fill="none" stroke-linecap="round" stroke-linejoin="round" preserveAspectRatio="xMidYMid slice">']
    for li in sorted(set(l for l, _ in paths)):
        d = ''.join('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in p) for l, p in paths if l == li)
        svg.append(f'<path style="--i:{li}" d="{d}"/>')
    svg.append('</svg>'); s = ''.join(svg); open(out, 'w').write(s); print(out, len(s) // 1024, 'KB')
def field(L, levels, eps=1.0, minlen=24):
    paths = []
    for li, lv in enumerate(np.linspace(0.08, 0.92, levels)):
        for cn in measure.find_contours(L, lv):
            if len(cn) < minlen: continue
            p = cv2.approxPolyDP(cn[:, ::-1].astype(np.float32).reshape(-1, 1, 2), eps, False).reshape(-1, 2)
            if len(p) >= 4: paths.append((li, p))
    return paths
def scene(src, box, out, w=640, h=480, levels=10, sigma=4.5):
    im = Image.open(src).convert('RGB').crop(box).resize((w, h), Image.LANCZOS); im.save(out.replace('.svg', '.jpg'), quality=86)
    L = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(6, 6)).apply(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2LAB)[:, :, 0]).astype(np.float32)
    L = cv2.GaussianBlur(L, (0, 0), sigma); lo, hi = np.percentile(L, [3, 97]); emit(field(np.clip((L - lo) / (hi - lo), 0, 1), levels), w, h, out, 'Contour rendering of a photograph')
def noise(seed, out, w=640, h=480, levels=11, kind='terrain'):
    r = np.random.default_rng(seed); L = np.zeros((h, w), np.float32)
    for s_, amp in ((70, 1.0), (34, .45), (16, .18)): L += amp * cv2.GaussianBlur(r.standard_normal((h, w)).astype(np.float32), (0, 0), s_) * s_
    if kind == 'track':
        yy, xx = np.mgrid[0:h, 0:w]; t = np.linspace(0, 2 * np.pi, 400); cx = w / 2 + (w * .3 + 40 * np.sin(3 * t + seed)) * np.cos(t); cy = h / 2 + (h * .28 + 30 * np.cos(2 * t + seed)) * np.sin(t)
        m = np.zeros((h, w), np.uint8); cv2.polylines(m, [np.stack([cx, cy], 1).astype(np.int32)], True, 255, 14); L += 2.2 * L.std() * cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 9)
    lo, hi = np.percentile(L, [2, 98]); emit(field(np.clip((L - lo) / (hi - lo), 0, 1), levels, 1.2, 30), w, h, out, 'Contour placeholder')
def run(src, box, rot, out, fx=.5, size=560, levels=11, sigma=4.2, eps=0.9, minlen=26):
    im = Image.open(src).convert('RGB').crop(box).rotate(rot, resample=Image.BICUBIC, expand=False)
    c = int(min(im.size) * 0.06); im = im.crop((c, c, im.size[0] - c, im.size[1] - c)).resize((size, size), Image.LANCZOS)
    im.save(out.replace('.svg', '.jpg').replace('_s.jpg', '.jpg'), quality=86) if size > 300 else None
    a = np.array(im)
    k = 280; sm = cv2.resize(a[:, :, ::-1], (k, k)); gm = np.full((k, k), cv2.GC_PR_BGD, np.uint8)
    cv2.ellipse(gm, (int(k * fx), int(k * .42)), (int(k * .2), int(k * .27)), 0, 0, 360, cv2.GC_PR_FGD, -1); cv2.ellipse(gm, (int(k * fx), int(k * .44)), (int(k * .1), int(k * .15)), 0, 0, 360, cv2.GC_FGD, -1)
    cv2.rectangle(gm, (int(k * (fx - .3)), int(k * .78)), (int(k * (fx + .3)), k), cv2.GC_PR_FGD, -1); cv2.rectangle(gm, (int(k * (fx - .12)), int(k * .86)), (int(k * (fx + .12)), k), cv2.GC_FGD, -1)
    gm[:int(k * .05), :] = cv2.GC_BGD; gm[:int(k * .6), :int(k * .06)] = cv2.GC_BGD; gm[:int(k * .6), -int(k * .06):] = cv2.GC_BGD
    cv2.grabCut(sm, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_MASK)
    fg = ((gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(fg); fg = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); m = cv2.GaussianBlur(cv2.resize(fg.astype(np.float32), (size, size)), (0, 0), size / 180)
    Image.fromarray((np.array(im) * m[..., None]).astype(np.uint8)).save(out.replace('.svg', '_m.jpg'))
    L = cv2.cvtColor(a, cv2.COLOR_RGB2LAB)[:, :, 0]
    L = cv2.createCLAHE(clipLimit=2.2, tileGridSize=(6, 6)).apply(L).astype(np.float32)
    L = cv2.GaussianBlur(L, (0, 0), sigma)
    lo, hi = np.percentile(L[m > 0.5], [3, 97]); L = np.clip((L - lo) / (hi - lo), 0, 1)
    L = L * m + (-0.2) * (1 - m)
    paths = []
    for li, lv in enumerate(np.linspace(0.06, 0.94, levels)):
        for cn in measure.find_contours(L, lv):
            if len(cn) < minlen: continue
            p = cv2.approxPolyDP(cn[:, ::-1].astype(np.float32).reshape(-1, 1, 2), eps, False).reshape(-1, 2)
            if len(p) < 4: continue
            paths.append((li, p))
    # silhouette
    for cn in measure.find_contours(m, 0.5):
        if len(cn) > 200:
            p = cv2.approxPolyDP(cn[:, ::-1].astype(np.float32).reshape(-1, 1, 2), 1.2, False).reshape(-1, 2); paths.append((-1, p))
    svg = [f'<svg class="topo" viewBox="0 0 {size} {size}" role="img" aria-label="Contour line portrait of Jesse Myer" fill="none" stroke-linecap="round" stroke-linejoin="round" preserveAspectRatio="xMidYMid slice">']
    for li in sorted(set(l for l, _ in paths)):
        d = ''.join('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in p) for l, p in paths if l == li)
        svg.append(f'<path class="t{"s" if li < 0 else li}" style="--i:{max(li, 0)}" d="{d}"/>')
    svg.append('</svg>'); s = ''.join(svg); open(out, 'w').write(s)
    pv = Image.new('RGB', (size * 2, size * 2), (12, 21, 18)); dr = ImageDraw.Draw(pv)
    for l, p in paths:
        t = max(l, 0) / (levels - 1); col = (int(79 + (201 - 79) * t), int(184 + (226 - 184) * t), int(164 + (101 - 164) * t))
        dr.line([(x * 2, y * 2) for x, y in p], fill=col, width=2)
    pv.save(out.replace('.svg', '.png')); print(out, len(s) // 1024, 'KB', len(paths), 'paths')
H = '/mnt/user-data/uploads/a1cc51d2-image.jpg'; S = '/mnt/user-data/uploads/3ddeade7-image.jpg'
import json, os
def car(i):
    im = Image.open(f'/home/claude/sitegen/car/src{i:02d}.png').convert('RGB'); g = np.array(im.convert('L')).astype(np.float32); w, h = im.size
    x0, y0, x1, y1 = 0, 0, w, h
    while x1 - x0 > w * .7 and g[:, x1 - 1].mean() > 232: x1 -= 1
    while x1 - x0 > w * .7 and g[:, x0].mean() > 232: x0 += 1
    while y1 - y0 > h * .7 and g[y1 - 1, :].mean() > 232: y1 -= 1
    while y1 - y0 > h * .7 and g[y0, :].mean() > 232: y0 += 1
    pad = 6 if (x0, y0, x1, y1) != (0, 0, w, h) else 0; im = im.crop((x0 + pad, y0 + pad, x1 - pad, y1 - pad))
    if i == 4: w, h = im.size; im = im.crop((int(w * .06), int(h * .1), int(w * .9), int(h * .96)))
    w, h = im.size; t = 1.5
    if w / h > t: nw = int(h * t); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / t); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im.resize((1200, 800), Image.LANCZOS).save(f'/home/claude/sitegen/lm/c{i:02d}.jpg', quality=82)
    sm = im.resize((480, 320), Image.LANCZOS)
    L = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(6, 6)).apply(cv2.cvtColor(np.array(sm), cv2.COLOR_RGB2LAB)[:, :, 0]).astype(np.float32)
    L = cv2.GaussianBlur(L, (0, 0), 4.6); lo, hi = np.percentile(L, [3, 97]); emit(field(np.clip((L - lo) / (hi - lo), 0, 1), 8, 1.1, 26), 480, 320, f'/home/claude/sitegen/c{i:02d}.svg', 'Contour rendering of the photograph')
for i in range(19): car(i)
