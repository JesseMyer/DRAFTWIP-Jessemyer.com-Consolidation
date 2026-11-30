import math, random, sys
from PIL import Image, ImageDraw
W, H, S, N = 360, 270, 2, 30
BG = (12, 21, 18); TEAL = (79, 184, 164); LIME = (201, 226, 101); GOLD = (232, 185, 74); HOT = (232, 115, 74); CLAY = (217, 165, 138); DIM = (38, 58, 52); INK = (200, 214, 206)
TAU = math.tau
OS = int(sys.argv[2]) if len(sys.argv) > 2 else 1
def mix(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))
def fade(c, k): return mix(BG, c, max(0, min(1, k)))
class C:
    def __init__(s):
        s.im = Image.new("RGB", (W * S, H * S), BG); s.d = ImageDraw.Draw(s.im)
    def dot(s, x, y, r, c): s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=c)
    def ring(s, x, y, r, c, w=1): s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=c, width=int(w * S))
    def line(s, pts, c, w=1): s.d.line([(x * S, y * S) for x, y in pts], fill=c, width=int(w * S), joint="curve")
    def rect(s, x, y, w, h, c, fill=None, lw=1): s.d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], outline=c, fill=fill, width=int(lw * S))
    def arc(s, x, y, r, a0, a1, c, w=1): s.d.arc([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], math.degrees(a0), math.degrees(a1), fill=c, width=int(w * S))
    def out(s): return s.im.resize((W * OS, H * OS), Image.LANCZOS)
cx, cy = W / 2, H / 2
def funnel(c, t):
    R = random.Random(1)
    c.line([(60, 40), (160, 190), (160, 235)], DIM, 1.2); c.line([(300, 40), (200, 190), (200, 235)], DIM, 1.2)
    for i in range(70):
        ph = (R.random() + t) % 1; x0 = R.uniform(70, 290); y = 30 + ph * 215
        k = min(1, max(0, (y - 40) / 150)); half = 120 - 100 * k; x = cx + (x0 - cx) * (half / 120)
        keep = R.random() < 0.22; col = GOLD if keep else TEAL
        if not keep and ph > 0.55: col = fade(HOT, 1 - (ph - 0.55) * 3); x += (x0 - cx) * (ph - 0.55) * 1.6
        c.dot(x, y, 2.2 if keep else 1.6, col)
    c.ring(cx, 246, 9 + 3 * math.sin(t * TAU), GOLD, 1.5); c.dot(cx, 246, 3.5, GOLD)
def identity(c, t):
    for i in range(9):
        r = 22 + i * 11; a = t * TAU * (1 if i % 2 else -1) + i
        c.arc(cx, cy, r, a, a + 4.2 - i * 0.18, TEAL if i % 3 else LIME, 1.6)
        c.arc(cx, cy, r, a + 4.6, a + 5.6, DIM, 1.2)
    y = 30 + ((t * 2) % 1) * 210; c.line([(40, y), (320, y)], GOLD, 1.4)
    c.dot(cx, cy, 5, HOT)
def aidraw(c, t):
    boxes = [(50, 50, 70, 40), (145, 50, 70, 40), (240, 50, 70, 40), (95, 125, 70, 40), (195, 125, 70, 40), (145, 200, 70, 40)]
    links = [(0, 3), (1, 3), (1, 4), (2, 4), (3, 5), (4, 5)]
    p = t * (len(boxes) + 1.5)
    for i, (a, b) in enumerate(links):
        k = max(0, min(1, p - max(a, b) - 0.3))
        if k > 0:
            x0, y0 = boxes[a][0] + 35, boxes[a][1] + 40; x1, y1 = boxes[b][0] + 35, boxes[b][1]
            c.line([(x0, y0), (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)], DIM, 1.3)
    for i, (x, y, w, h) in enumerate(boxes):
        k = max(0, min(1, p - i))
        if k > 0: c.rect(x, y, w * k, h, TEAL if i % 2 else LIME, fill=fade(TEAL if i % 2 else LIME, 0.14 * k), lw=1.3)
    i = min(len(boxes) - 1, int(p)); x, y, w, h = boxes[i]; k = max(0, min(1, p - i))
    c.dot(x + w * k, y + h / 2, 4, GOLD); c.ring(x + w * k, y + h / 2, 8, GOLD, 1)
def strata(c, t):
    R = random.Random(4); sweep = 30 + t * 230
    for i in range(7):
        y0 = 45 + i * 32
        c.line([(x, y0 + 5 * math.sin(x / 38 + i * 1.7)) for x in range(20, 345, 6)], fade(CLAY, 0.25 + 0.1 * i) if y0 < sweep else DIM, 1.1)
    for i in range(16):
        x = R.uniform(40, 320); y = R.uniform(60, 245); col = [TEAL, GOLD, HOT, LIME][i % 4]
        if y < sweep: c.rect(x, y, 13, 8, col, fill=fade(col, min(1, (sweep - y) / 40) * 0.8), lw=1)
        else: c.rect(x, y, 13, 8, DIM)
    c.line([(20, sweep), (340, sweep)], LIME, 1.5)
def eudaimonia(c, t):
    for i in range(6):
        r = 18 + ((i + t) % 6) * 24; c.arc(cx, 240, r, math.pi, TAU, fade(GOLD if i % 2 else LIME, 1 - r / 165), 1.6)
    for i in range(24):
        a = i / 24 * TAU + t * TAU; rr = 30 + i * 4.6; x = cx + math.cos(a) * rr; y = 240 - abs(math.sin(a)) * rr - i * 1.2
        c.dot(x, y, 2, TEAL if i % 3 else HOT)
    c.dot(cx, 240, 9, GOLD); c.line([(30, 241), (330, 241)], DIM, 1.2)
def zui(c, t):
    for i in range(7):
        k = ((i + t) % 7) / 7; s = 0.06 * (1 / 0.06) ** k; w = 300 * s; h = 220 * s
        col = [TEAL, LIME, GOLD][i % 3]; c.rect(cx - w / 2 + 20 * (1 - s), cy - h / 2 - 12 * (1 - s), w, h, fade(col, 0.25 + 0.75 * math.sin(k * math.pi)), lw=1.4)
    c.dot(cx + 20, cy - 12, 3, HOT)
def slinky(c, t):
    steps = [(40 + i * 56, 205 - i * 30) for i in range(6)]
    for x, y in steps: c.line([(x, y), (x + 56, y), (x + 56, y - 30)], DIM, 1.3)
    p = t * 4; i = int(p); k = p - i; x0, y0 = steps[i + 1][0] + 20, steps[i + 1][1]; x1, y1 = steps[i][0] + 20, steps[i][1]
    for j in range(14):
        u = j / 13; e = min(1, k * 1.6) if u > 0.5 else max(0, k * 1.6 - 0.6)
        x = x0 + (x1 - x0) * e * u + 0; arch = math.sin(u * math.pi) * 46 * math.sin(min(1, k) * math.pi)
        y = y0 + (y1 - y0) * e * u - arch
        c.ring(x + (x1 - x0) * (1 - u) * max(0, k * 1.6 - 0.6) * 0, y - 9, 11, [TEAL, LIME][j % 2], 1.3)
def adapt(c, t):
    for g in range(5):
        n = 3 + ((g + int(t * 5)) % 5); k = (t * 5) % 1; r = 26 + g * 24
        pts = []
        for i in range(61):
            a = i / 60 * TAU; rn = r * (1 + 0.16 * math.cos(n * a + t * TAU)); rn2 = r * (1 + 0.16 * math.cos((n + 1) * a + t * TAU))
            rr = rn + (rn2 - rn) * k; pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
        c.line(pts, [TEAL, LIME, GOLD, HOT, CLAY][g], 1.4)
def story(c, t):
    f = lambda u: 215 - 150 * (math.sin(u * math.pi) ** 2) * (0.35 + 0.65 * u) - 10 * u
    pts = [(30 + u * 3, f(u / 100)) for u in range(0, 101, 2)]
    c.line(pts, DIM, 1.3); k = int(t * 50) + 1; c.line(pts[:k + 1], TEAL, 2)
    for u, col in [(0.12, CLAY), (0.38, LIME), (0.72, GOLD), (0.95, CLAY)]:
        on = t >= u; c.ring(30 + u * 300, f(u), 6, col if on else DIM, 1.4)
        if on: c.dot(30 + u * 300, f(u), 2.5, col)
    c.dot(30 + t * 300, f(t), 5, HOT); c.line([(30, 228), (330, 228)], DIM, 1)
def fui(c, t):
    for i, (r, sp, col) in enumerate([(92, 1, TEAL), (76, -2, LIME), (58, 3, GOLD), (40, -1, HOT)]):
        a = t * TAU * sp; c.arc(120, cy, r, a, a + 2.2 + i * 0.5, col, 2); c.arc(120, cy, r, a + 3.4, a + 4.0, DIM, 1.4)
    for i in range(36):
        a = i / 36 * TAU; c.line([(120 + math.cos(a) * 100, cy + math.sin(a) * 100), (120 + math.cos(a) * (106 if i % 3 else 110), cy + math.sin(a) * (106 if i % 3 else 110))], DIM, 1)
    for i in range(9):
        h = 14 + 62 * abs(math.sin(t * TAU + i * 0.9)); c.rect(238 + i * 12, 205 - h, 7, h, TEAL, fill=fade([TEAL, LIME, GOLD][i % 3], 0.75))
    for i in range(4): c.line([(238, 60 + i * 14), (238 + 40 + 60 * abs(math.sin(t * TAU * 2 + i)), 60 + i * 14)], fade(INK, 0.5), 1.4)
def film(c, t):
    off = (t * 96) % 96
    for row, y in enumerate((70, 150)):
        for i in range(-1, 6):
            x = i * 96 - (off if row == 0 else 96 - off) + 10; hi = (i + int(t * 4) + row) % 4 == 0
            c.rect(x, y, 84, 56, GOLD if hi else DIM, fill=fade(GOLD, 0.2) if hi else None, lw=1.6 if hi else 1.1)
            for j in range(5): c.rect(x + 6 + j * 16, y - 9, 7, 4, DIM); c.rect(x + 6 + j * 16, y + 61, 7, 4, DIM)
            if hi: c.line([(x + 34, y + 16), (x + 56, y + 28), (x + 34, y + 40), (x + 34, y + 16)], LIME, 1.6)
def city(c, t):
    R = random.Random(11)
    for gx in range(7):
        for gy in range(5):
            if R.random() < 0.85:
                h = R.uniform(0.2, 1); c.rect(34 + gx * 43, 34 + gy * 43, 30, 30, fade(TEAL, 0.3 + 0.5 * h), fill=fade(TEAL, 0.10 + 0.25 * h * (0.6 + 0.4 * math.sin(t * TAU + gx + gy))))
    for i in range(6):
        y = 28 + i * 43; x = ((t + i * 0.37) % 1) * 320 + 20; c.dot(x, y, 2.6, [GOLD, LIME, HOT][i % 3]); c.line([(x - 26, y), (x, y)], fade([GOLD, LIME, HOT][i % 3], 0.5), 1.3)
    for i in range(8):
        x = 28 + i * 43; y = ((t * 1.0 + i * 0.29) % 1) * 230 + 20; c.dot(x, y, 2.2, CLAY)
def circos(c, t):
    R = random.Random(5); segs = 9
    for i in range(segs):
        a0 = i / segs * TAU + 0.05 + t * 0.7; c.arc(cx, cy, 104, a0, a0 + TAU / segs - 0.1, [TEAL, LIME, GOLD, HOT, CLAY][i % 5], 5)
    for i in range(14):
        a = R.uniform(0, TAU) + t * 0.7; b = a + R.uniform(1.2, 4.4); k = 0.5 + 0.5 * math.sin(t * TAU + i)
        pts = []
        for u in range(21):
            v = u / 20; x = (1 - v) ** 2 * math.cos(a) + v * v * math.cos(b); y = (1 - v) ** 2 * math.sin(a) + v * v * math.sin(b)
            pts.append((cx + x * 97, cy + y * 97))
        c.line(pts, fade([TEAL, GOLD, LIME, HOT][i % 4], 0.25 + 0.65 * k), 1.2)
def neural(c, t):
    layers = [3, 5, 5, 2]; pos = []
    for li, n in enumerate(layers): pos.append([(60 + li * 80, cy + (j - (n - 1) / 2) * 44) for j in range(n)])
    R = random.Random(9)
    for li in range(3):
        for a in pos[li]:
            for b in pos[li + 1]:
                c.line([a, b], DIM, 1); ph = (t + R.random()) % 1
                if R.random() < 0.5:
                    c.dot(a[0] + (b[0] - a[0]) * ph, a[1] + (b[1] - a[1]) * ph, 2, [LIME, GOLD, TEAL][li])
    for li, L in enumerate(pos):
        for j, (x, y) in enumerate(L):
            k = 0.5 + 0.5 * math.sin(t * TAU - li * 1.4 + j); c.dot(x, y, 8, fade(TEAL, 0.25 + 0.6 * k)); c.ring(x, y, 8, TEAL, 1.3)
    c.ring(pos[3][0][0], pos[3][0][1], 13 + 2 * math.sin(t * TAU), HOT, 1.4)
def vertical(c, t):
    names = [CLAY, TEAL, LIME, GOLD, TEAL]
    for i, col in enumerate(names):
        y = 44 + i * 44; c.rect(34, y, 292, 26, fade(col, 0.45), fill=fade(col, 0.08))
        for j in range(8): c.rect(44 + j * 35, y + 7, 22, 12, fade(col, 0.35))
    x = 50 + (0.5 - 0.5 * math.cos(t * TAU)) * 260
    c.rect(x - 9, 34, 18, 222, HOT, fill=None, lw=1.5)
    for i in range(5): c.dot(x, 57 + i * 44, 4, GOLD)
    c.line([(x, 34), (x, 256)], fade(HOT, 0.6), 1)
def stairs(c, t):
    n = 7; pts = [(40, 232)]
    for i in range(n): pts += [(40 + i * 40, 232 - (i + 1) * 26), (40 + (i + 1) * 40, 232 - (i + 1) * 26)]
    c.line(pts, DIM, 1.4); p = t * n; i = int(p); k = p - i
    for j in range(i + 1): c.rect(42 + j * 40, 232 - (j + 1) * 26 + 3, 36, 4, fade([TEAL, LIME][j % 2], 0.9), fill=fade([TEAL, LIME][j % 2], 0.6))
    x = 60 + i * 40 + 40 * k; y = 232 - (i + 1) * 26 - 9 - 26 * min(1, k * 1.4) * (1 if True else 0) - 20 * math.sin(min(1, k) * math.pi)
    c.dot(x, min(y, 232 - (i + 1) * 26 - 9) if k < 0.02 else y, 6, GOLD); c.ring(320, 232 - n * 26 - 22, 9 + 2 * math.sin(t * TAU), HOT, 1.4)
def compass(c, t):
    c.ring(cx, cy, 100, DIM, 1.3); c.ring(cx, cy, 84, fade(TEAL, 0.5), 1)
    for i in range(48):
        a = i / 48 * TAU; r0 = 100; r1 = 92 if i % 4 else 86; c.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1)], fade(INK, 0.5 if i % 12 else 1), 1)
    a = -math.pi / 2 + 1.5 * math.exp(-3 * t) * math.cos(t * TAU * 3) + 0.25 * math.sin(t * TAU)
    tip = (cx + math.cos(a) * 74, cy + math.sin(a) * 74); tail = (cx - math.cos(a) * 74, cy - math.sin(a) * 74); n = (math.cos(a + math.pi / 2) * 9, math.sin(a + math.pi / 2) * 9)
    c.d.polygon([(tip[0] * S, tip[1] * S), ((cx + n[0]) * S, (cy + n[1]) * S), ((cx - n[0]) * S, (cy - n[1]) * S)], fill=HOT)
    c.d.polygon([(tail[0] * S, tail[1] * S), ((cx + n[0]) * S, (cy + n[1]) * S), ((cx - n[0]) * S, (cy - n[1]) * S)], fill=fade(INK, 0.55))
    c.dot(cx, cy, 5, GOLD)
    for i in range(12):
        ang = i / 12 * TAU + t * TAU / 3; c.dot(cx + math.cos(ang) * 118, cy + math.sin(ang) * 118, 1.8, [TEAL, LIME, CLAY][i % 3])
SCENES = [funnel, identity, aidraw, strata, eudaimonia, zui, slinky, adapt, story, fui, film, city, circos, neural, vertical, stairs, compass]
out = sys.argv[1]
for i, fn in enumerate(SCENES):
    frames = []
    for f in range(N):
        c = C(); fn(c, f / N); frames.append(c.out().convert("P", palette=Image.ADAPTIVE, colors=48))
    frames[0].save(f"{out}/a_{i:02d}.gif", save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True, disposal=1)
print("ok", len(SCENES))
