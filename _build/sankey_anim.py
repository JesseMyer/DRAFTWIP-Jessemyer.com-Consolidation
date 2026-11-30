import sys, math, random
from PIL import Image, ImageDraw
def make(out, S):
    W, H = 360 * S, 270 * S; random.seed(4); bg = (12, 21, 18); cols = [(79, 184, 164), (201, 226, 101), (232, 185, 74), (232, 115, 74)]
    A = [(40 * S, (50 + i * 34) * S) for i in range(6)]; B = [(150 * S, (22 + i * 20.5) * S) for i in range(12)]; C = [(250 * S, (70 + i * 65) * S) for i in range(3)]; D = [(326 * S, 135 * S)]
    eb = [0, 1, 2, 2, 3, 3, 4, 4, 4, 4, 4, 5]; bl = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2]; random.shuffle(bl)
    links = [(A[eb[i]], B[i], bl[i]) for i in range(12)] + [(B[i], C[bl[i]], bl[i]) for i in range(12)] + [(C[i], D[0], i) for i in range(3)]
    def bez(p, q, t):
        mx = (p[0] + q[0]) / 2; a = (1 - t) ** 3; b = 3 * (1 - t) ** 2 * t; c = 3 * (1 - t) * t * t; d = t ** 3
        return (a * p[0] + b * mx + c * mx + d * q[0], a * p[1] + b * p[1] + c * q[1] + d * q[1])
    frames = []
    for f in range(36):
        im = Image.new('RGB', (W, H), bg); dr = ImageDraw.Draw(im, 'RGBA')
        for p, q, l in links:
            pts = [bez(p, q, t / 24) for t in range(25)]; dr.line(pts, fill=cols[l] + (70,), width=max(1, int(2.2 * S)))
            for k in range(2):
                t = ((f / 36) + k * .5 + (p[1] % 7) / 7) % 1; x, y = bez(p, q, t); r = 2.2 * S; dr.ellipse((x - r, y - r, x + r, y + r), fill=cols[l] + (255,))
        for grp, w, h, c in ((A, 5, 22, (174, 189, 179)), (B, 5, 13, (236, 235, 227)), (C, 6, 44, None), (D, 7, 150, (201, 226, 101))):
            for i, (x, y) in enumerate(grp): dr.rectangle((x - w * S / 2, y - h * S / 2, x + w * S / 2, y + h * S / 2), fill=(cols[i] if c is None else c) + (255,))
        frames.append(im.quantize(colors=48, method=Image.Quantize.MEDIANCUT))
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=70, loop=0, optimize=True)
make('/home/claude/design/thumbs2/a_17.gif', 1); make('/home/claude/design/hero/a_17.gif', 2)
