import html
def sk(cols, links, W=1000, H=560, left=200, right=250, nw=12, gap=12, label='', fx=None):
    n = len(cols); xs = [left + (fx[i] if fx else i / (n - 1)) * (W - left - right - nw) for i in range(n)]
    tot = max(sum(v for _, v, _ in c) for c in cols); scale = (H - 40 - gap * (max(len(c) for c in cols) - 1)) / tot
    ys = []
    for c in cols:
        h = sum(v for _, v, _ in c) * scale + gap * (len(c) - 1); y = (H - h) / 2; col = []
        for _, v, _ in c: col.append([y, v * scale]); y += v * scale + gap
        ys.append(col)
    o = f'<svg class="sk" viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(label)}">'
    oo = [[0] * len(c) for c in cols]; ii = [[0] * len(c) for c in cols]
    for ci, a, b, v, cl in links:
        h = v * scale; y0 = ys[ci][a][0] + oo[ci][a] + h / 2; y1 = ys[ci + 1][b][0] + ii[ci + 1][b] + h / 2; oo[ci][a] += h; ii[ci + 1][b] += h
        x0 = xs[ci] + nw; x1 = xs[ci + 1]; mx = (x0 + x1) / 2; d = f'M{x0:.0f} {y0:.1f}C{mx:.0f} {y0:.1f} {mx:.0f} {y1:.1f} {x1:.0f} {y1:.1f}'
        o += f'<path class="b c{cl}" d="{d}" stroke-width="{max(1.5, h - 1):.1f}"/><path class="f c{cl}" d="{d}"/>'
    for ci, c in enumerate(cols):
        for (name, v, cl), (y, h) in zip(c, ys[ci]):
            o += f'<rect class="n c{cl}" x="{xs[ci]:.0f}" y="{y:.1f}" width="{nw}" height="{max(2, h):.1f}" rx="3"/>'
            first = ci == 0; tx = xs[ci] - 10 if first else xs[ci] + nw + 10
            parts = name.split('|'); 
            o += f'<text x="{tx:.0f}" y="{y + h / 2 + (4 if len(parts) == 1 else -3):.1f}" text-anchor="{"end" if first else "start"}">{html.escape(parts[0])}' + (f'<tspan class="s" x="{tx:.0f}" dy="15">{html.escape(parts[1])}</tspan>' if len(parts) > 1 else '') + '</text>'
    return o + '</svg>'
P = [('Prescreen of One', 0, 0), ('The Switchboard', 1, 0), ('The Wreck in 3D', 2, 0), ('Vision AI Seed', 3, 0), ('Liberty Life M&A', 4, 1), ('Cloud Readiness', 4, 1), ('Bare Metal to Platform', 2, 1), ('The Alternate', 4, 1), ('Signal from Noise', 4, 2), ('Burning Platform', 3, 2), ('Comp Consolidation', 4, 2), ('Governance at Scale', 5, 2)]
E1 = [('Nationwide', 1, 4), ('Aetna', 1, 4), ('Travelers', 2, 4), ('Waste Management', 2, 4), ('Lincoln Financial|via Wittij Consulting', 5, 4), ('UnitedHealth Group', 1, 4)]
L = [('Live customer and media', 4, 0), ('Cloud migration and platform', 4, 1), ('Data, scale and governance', 4, 2)]
links = [(0, e, i, 1, l) for i, (_, e, l) in sorted(enumerate(P), key=lambda t: (t[1][1], t[0]))] + [(1, i, l, 1, l) for i, (_, e, l) in enumerate(P)] + [(2, i, 0, 4, i) for i in range(3)]
open('sk1.svg', 'w').write(sk([E1, [(n, 1, l) for n, e, l in P], L, [('One story format|S T A R, tradeoffs, leadership', 12, 4)]], links, W=1180, H=600, left=170, right=240, gap=10, fx=[0, .27, .58, 1], label='Sankey diagram: six employers flow into twelve programs, three lanes and one story format'))
S = [('Squarespace site|17 essays, 181 assets', 17, 0), ('12 Programs site|12 projects, 60+ animations', 12, 1), ('Bio site|impact, radar, 19 photos', 8, 2), ('LinkedIn and CV|roles, recommendations', 5, 3)]
O = [('Projects & Perspectives|30 pages', 29, 1), ('Experience|one page, six sections', 8, 2), ('About|story, portfolio, contact', 5, 3)]
open('sk2.svg', 'w').write(sk([S, [('One generator|Python, one command', 42, 4)], O], [(0, i, 0, v, c) for i, (_, v, c) in enumerate(S)] + [(1, 0, i, v, c) for i, (_, v, c) in enumerate(O)], H=420, left=210, right=250, gap=16, label='Sankey diagram: four sources flow through one generator into three sections of one site'))
print(len(open('sk1.svg').read()), len(open('sk2.svg').read()))
