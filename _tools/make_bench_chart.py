"""Bar chart of the time per RK3 step of torChannel and CaNS (torChannel repository, benchmarks/cans_rtx3080:
closed channel, 192 x 192 x 256, one NVIDIA GeForce RTX 3080). Writes _includes/chart/torchannel_bench.svg.
Colours come from CSS classes: ctc (torChannel), ccn (CaNS)."""
import os
# precision: (torChannel, CaNS), ms per step; CaNS has no mixed precision
data = {"double": (46.7, 70.2), "mixed": (28.7,), "single": (19.5, 21.1)}
names = ("torChannel", "CaNS"); cls = ("ctc", "ccn")
W, H, l, r, t, b = 440, 250, 48, 8, 40, 30
ymax = 80
Y = lambda v: t + (H - t - b) * (1 - v / ymax)
gw = (W - l - r) / len(data); bw = 50; gap = 2
out = []
for v in (0, 20, 40, 60, 80):
    out.append(f'<line class="grid" x1="{l}" x2="{W - r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>')
    out.append(f'<text class="tick" x="{l - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v} ms</text>')
for gi, (g, vals) in enumerate(data.items()):
    n = len(vals); x0 = l + gi * gw + (gw - (n * bw + (n - 1) * gap)) / 2
    for k, v in enumerate(vals):
        x = x0 + k * (bw + gap); y = Y(v)
        out.append(f'<path class="{cls[k]}" d="M{x:.1f},{Y(0):.1f} V{y + 4:.1f} q0,-4 4,-4 h{bw - 8} q4,0 4,4 V{Y(0):.1f} Z"><title>{names[k]}, {g} precision: {v} ms per step</title></path>')
        out.append(f'<text class="val" x="{x + bw / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle">{v}</text>')
    out.append(f'<text class="tick" x="{l + (gi + .5) * gw:.1f}" y="{H - 8}" text-anchor="middle">{g}</text>')
lx = l
for k in range(len(names)):
    out.append(f'<rect class="{cls[k]}" x="{lx}" y="4" width="12" height="12" rx="3"/><text class="leg" x="{lx + 18}" y="14">{names[k]}</text>')
    lx += 18 + len(names[k]) * 7.4 + 22
svg = (f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Milliseconds per RK3 time step, channel DNS on 192 × 192 × 256 points, one NVIDIA GeForce RTX 3080. '
       + "; ".join(f"{g} precision: " + ", ".join(f"{m} {v} ms" for m, v in zip(names, vals)) for g, vals in data.items()) + '.">' + "".join(out) + "</svg>\n")
p = os.path.join(os.path.dirname(__file__), "..", "_includes", "chart", "torchannel_bench.svg")
open(p, "w").write(svg); print("wrote", os.path.abspath(p))
