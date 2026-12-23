"""Bar chart of torChannel step times (README, "Performance notes": channel DNS, ms per step, one NVIDIA GB10).
Writes _includes/chart/torchannel_bench.svg. Colours come from CSS classes p64, pmx, p32."""
import os
data = {"256³": (249, 119, 102), "384³": (865, 408, 317), "512³": (1961, 948, 747)}
names = ("float64", "mixed", "float32"); cls = ("p64", "pmx", "p32")
W, H, l, r, t, b = 440, 250, 44, 8, 40, 30
ymax = 2000
Y = lambda v: t + (H - t - b) * (1 - v / ymax)
gw = (W - l - r) / 3; bw = 26; gap = 2
out = []
for v in (0, 1000, 2000):
    out.append(f'<line class="grid" x1="{l}" x2="{W - r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>')
    out.append(f'<text class="tick" x="{l - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v / 1000:g} s</text>')
for gi, (g, vals) in enumerate(data.items()):
    x0 = l + gi * gw + (gw - (3 * bw + 2 * gap)) / 2
    for k, v in enumerate(vals):
        x = x0 + k * (bw + gap); y = Y(v); h = Y(0) - y
        out.append(f'<path class="{cls[k]}" d="M{x:.1f},{Y(0):.1f} V{y + 4:.1f} q0,-4 4,-4 h{bw - 8} q4,0 4,4 V{Y(0):.1f} Z"><title>{g}, {names[k]}: {v} ms per step</title></path>')
        if gi == 2:
            out.append(f'<text class="val" x="{x + bw / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle">{v / 1000:.2f}</text>')
    out.append(f'<text class="tick" x="{x0 + 1.5 * bw + gap:.1f}" y="{H - 8}" text-anchor="middle">{g}</text>')
# legend
lx = l
for k in range(3):
    out.append(f'<rect class="{cls[k]}" x="{lx}" y="8" width="12" height="12" rx="3"/><text class="leg" x="{lx + 18}" y="18">{names[k]}</text>')
    lx += 18 + len(names[k]) * 7.4 + 22
svg = (f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Seconds per time step of channel DNS with AB2 on one NVIDIA GB10. '
       + "; ".join(f"{g}: float64 {a} ms, mixed {m} ms, float32 {f} ms" for g, (a, m, f) in data.items()) + '.">' + "".join(out) + "</svg>\n")
p = os.path.join(os.path.dirname(__file__), "..", "_includes", "chart", "torchannel_bench.svg")
open(p, "w").write(svg); print("wrote", os.path.abspath(p))
