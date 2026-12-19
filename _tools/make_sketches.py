"""Generate the line sketches in _includes/sketch/ (run once: python3 _tools/make_sketches.py).

They are illustrations, not data, except where a comment says the numbers come from a paper.
Colours come from CSS: stroke="currentColor" for ink, class "r" for the red accent,
"b" for the blue accent and "f" for faint lines.
"""
import math
import os
import random

OUT = os.path.join(os.path.dirname(__file__), "..", "_includes", "sketch")
os.makedirs(OUT, exist_ok=True)


def svg(name, w, h, body, label):
    with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
        f.write(
            f'<svg class="sk" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" '
            f'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</svg>\n'
        )


def svg_vb(name, vb, body, label):
    with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
        f.write(
            f'<svg class="sk" viewBox="{vb}" role="img" aria-label="{label}" '
            f'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</svg>\n'
        )


def path(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


# ---------------------------------------------------------------- hero: wall with agents
def hero():
    random.seed(7)
    # wall plate corners (isometric-ish): A front-left, B front-right, C back-right, D back-left
    A, B, C, D = (40, 330), (420, 400), (700, 250), (320, 180)

    def at(u, v, lift=0.0):  # u along A->B (span), v along A->D (streamwise), lift upwards
        x = A[0] + u * (B[0] - A[0]) + v * (D[0] - A[0])
        y = A[1] + u * (B[1] - A[1]) + v * (D[1] - A[1]) - lift
        return x, y

    b = []
    plate = [A, B, C, D, A]
    b.append(f'<path class="fill" d="{path(plate)}Z"/>')
    thick = [(A[0], A[1]), (A[0], A[1] + 12), (B[0], B[1] + 12), (C[0], C[1] + 12), (C[0], C[1])]
    b.append(f'<path class="f" d="{path(thick)}"/>')
    # patch grid
    n_u, n_v = 6, 8
    for i in range(1, n_u):
        b.append(f'<path class="f" d="{path([at(i / n_u, 0), at(i / n_u, 1)])}"/>')
    for j in range(1, n_v):
        b.append(f'<path class="f" d="{path([at(0, j / n_v), at(1, j / n_v)])}"/>')
    # blowing (up, red) and suction (down, blue) arrows at patch centres
    for i in range(n_u):
        for j in range(n_v):
            u, v = (i + 0.5) / n_u, (j + 0.5) / n_v
            s = math.sin(2.2 * j + 1.7 * i) + 0.6 * random.uniform(-1, 1)
            L = 14 + 18 * min(1, abs(s))
            x, y = at(u, v)
            if s > 0:
                b.append(f'<path class="r" d="M{x:.1f},{y:.1f} l0,{-L:.1f} m-5,7 l5,-7 l5,7"/>')
            else:
                b.append(f'<path class="b" d="M{x:.1f},{y - L:.1f} l0,{L:.1f} m-5,-7 l5,7 l5,-7"/>')
    # near-wall streaks above the plate
    for k, u0 in enumerate([0.12, 0.3, 0.5, 0.68, 0.86]):
        pts = []
        for t in range(0, 41):
            v = t / 40
            u = u0 + 0.035 * math.sin(6.5 * v + k * 1.3)
            pts.append(at(u, v, lift=78 + 6 * math.sin(3 * v + k)))
        b.append(f'<path class="{"r" if k % 2 else "b"} soft" d="{path(pts)}"/>')
    # detection plane outline
    plane = [at(0, 0, 120), at(1, 0, 120), at(1, 1, 120), at(0, 1, 120), at(0, 0, 120)]
    b.append(f'<path class="f dash" d="{path(plane)}"/>')
    # flow direction arrow
    x0, y0 = at(-0.16, 0.05)
    x1, y1 = at(-0.16, 0.42)
    b.append(f'<path d="M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}" stroke-width="3"/>')
    ang = math.atan2(y1 - y0, x1 - x0)
    for da in (2.6, -2.6):
        b.append(f'<path d="M{x1:.1f},{y1:.1f} l{12 * math.cos(ang + da):.1f},{12 * math.sin(ang + da):.1f}" stroke-width="3"/>')
    svg_vb("hero", "40 120 680 290", "".join(b), "Sketch of a channel wall split into patches, each blowing or sucking, under wavy near-wall streaks")


# ---------------------------------------------------------------- WHNO: step, Fourier ringing, Walsh
def whno():
    W, H, m = 240, 150, 16
    def X(x): return m + x * (W - 2 * m)
    def Y(y): return H / 2 - y * 48
    step = lambda x: 1.0 if 0.25 < x < 0.75 else -1.0
    # truncated Fourier series of the square pulse (7 odd terms): ringing near the jumps
    def four(x, n=9):
        s = 0.0
        for k in range(1, 2 * n, 2):
            s += (4 / (math.pi * k)) * math.sin(k * math.pi * (2 * x - 0.5))
        return s
    xs = [i / 400 for i in range(401)]
    b = [f'<path class="f" d="{path([(X(0), Y(0)), (X(1), Y(0))])}"/>']
    b.append(f'<path class="b" d="{path([(X(x), Y(four(x))) for x in xs])}"/>')
    walsh = [(X(0), Y(-1)), (X(.25), Y(-1)), (X(.25), Y(1)), (X(.75), Y(1)), (X(.75), Y(-1)), (X(1), Y(-1))]
    b.append(f'<path class="r" stroke-width="3" d="{path(walsh)}"/>')
    svg("whno", W, H, "".join(b), "A square pulse: a truncated Fourier series rings at the jumps, a Walsh function fits it exactly")


# ---------------------------------------------------------------- RBC: rolls over heated wall
def rbc():
    W, H = 240, 150
    b = ['<rect class="f" x="16" y="22" width="208" height="100" rx="2"/>']
    for cx, d in ((68, 1), (172, -1)):
        b.append(f'<ellipse cx="{cx}" cy="72" rx="40" ry="32"/>')
        # arrow heads on the rolls
        y = 40 if d == 1 else 104
        b.append(f'<path d="M{cx - 6 * d},{y - 6} l{8 * d},6 l{-8 * d},6"/>')
    # segmented wall heaters
    for i in range(8):
        cls = "r" if i in (1, 2, 5, 6) else "b"
        b.append(f'<path class="{cls}" stroke-width="5" d="M{20 + i * 26},132 l20,0"/>')
    svg("rbc", W, H, "".join(b), "Two convection rolls in a box above a wall split into heated and cooled segments")


# ---------------------------------------------------------------- ES: numbers from the paper
def es():
    W, H = 240, 150
    vals = [("before", 19.0, "b"), ("opposition", 22.5, "f dash"), ("refined", 25.7, "r")]  # % DR, paper abstract
    b = []
    base = 126
    for i, (lab, v, cls) in enumerate(vals):
        x = 40 + i * 64
        h = v / 26 * 100
        b.append(f'<rect class="{cls} bar" x="{x}" y="{base - h:.1f}" width="36" height="{h:.1f}" rx="2"/>')
        b.append(f'<text x="{x + 18}" y="{base - h - 8:.1f}" text-anchor="middle">{v:.1f}%</text>')
        b.append(f'<text class="lab" x="{x + 18}" y="{base + 16}" text-anchor="middle">{lab}</text>')
    b.append(f'<path class="f" d="M24,{base} L216,{base}"/>')
    svg("es", W, H + 4, "".join(b), "Drag reduction: 19.0% before refinement, 22.5% for opposition control, 25.7% after refinement")


# ---------------------------------------------------------------- offline vs closed loop (schematic)
def offline():
    W, H = 240, 150
    b = ['<path class="f" d="M24,20 L24,126 L220,126"/>']
    b.append('<path class="b" d="M24,32 L216,32"/>')
    pts = [(24 + t * 1.92, 32 + 90 * (1 - math.exp(-((t / 38) ** 2)))) for t in range(0, 101)]
    b.append(f'<path class="r" d="{path(pts)}"/>')
    b.append('<text x="214" y="24" text-anchor="end">offline</text>')
    b.append('<text x="214" y="114" text-anchor="end">in the loop</text>')
    svg("offline", W, H, "".join(b), "Sketch: correlation stays high offline and drops once the estimator is in the loop")


# ---------------------------------------------------------------- streaks: wavy vs straight
def streaks():
    W, H = 240, 150
    b = []
    for k in range(4):
        y = 30 + k * 26
        wav = [(20 + t * 2, y + 6 * math.sin(t / 7 + k)) for t in range(0, 46)]
        b.append(f'<path class="b" d="{path(wav)}"/>')
        b.append(f'<path class="r" d="M140,{y} L220,{y}"/>')
    b.append('<path class="f" d="M120,20 L120,130"/>')
    svg("streaks", W, H, "".join(b), "Wavy near-wall streaks on the left, straightened streaks on the right")


# ---------------------------------------------------------------- torChannel: stretched staggered grid
def torchannel():
    # Wall-normal faces from torChannel's utils.generate_grid (symmetric tanh, gamma = 2.6),
    # with far fewer points than a real run so the lines stay visible.
    W, H = 480, 244
    gx0, gx1, gy0, gy1 = 8, 288, 14, 214
    gamma, nz, nx = 2.6, 22, 14
    zf = [0.5 * (1 + math.tanh(gamma * (-1 + 2 * k / nz)) / math.tanh(gamma)) for k in range(nz + 1)]
    Y = lambda z: gy1 - z * (gy1 - gy0)
    X = lambda i: gx0 + i * (gx1 - gx0) / nx
    b = []
    for k in range(1, nz):
        b.append(f'<path class="f" stroke-width="1" d="M{gx0},{Y(zf[k]):.1f} L{gx1},{Y(zf[k]):.1f}"/>')
    for i in range(1, nx):
        b.append(f'<path class="f" stroke-width="1" d="M{X(i):.1f},{gy0} L{X(i):.1f},{gy1}"/>')
    b.append(f'<path stroke-width="3" d="M{gx0},{gy0} L{gx1},{gy0} M{gx0},{gy1} L{gx1},{gy1}"/>')
    # highlighted cell near the bottom wall, and a magnified copy on the right
    ci, ck = 9, 6
    cx0, cx1, cz0, cz1 = X(ci), X(ci + 1), Y(zf[ck]), Y(zf[ck + 1])
    b.append(f'<rect class="r" x="{cx0:.1f}" y="{cz1:.1f}" width="{cx1 - cx0:.1f}" height="{cz0 - cz1:.1f}"/>')
    mx0, mx1, my0, my1 = 362, 462, 60, 160
    b.append(f'<path class="f dash" d="M{cx1:.1f},{cz1:.1f} L{mx0},{my0} M{cx1:.1f},{cz0:.1f} L{mx0},{my1}"/>')
    b.append(f'<rect x="{mx0}" y="{my0}" width="{mx1 - mx0}" height="{my1 - my0}"/>')
    mc, mz = (mx0 + mx1) / 2, (my0 + my1) / 2
    b.append(f'<circle cx="{mc}" cy="{mz}" r="4" fill="currentColor"/>')
    b.append(f'<path class="r" stroke-width="2.6" d="M{mx0 - 14},{mz} L{mx0 + 14},{mz} M{mx0 + 8},{mz - 5} L{mx0 + 14},{mz} L{mx0 + 8},{mz + 5}"/>')
    b.append(f'<path class="b" stroke-width="2.6" d="M{mc},{my1 + 14} L{mc},{my1 - 14} M{mc - 5},{my1 - 8} L{mc},{my1 - 14} L{mc + 5},{my1 - 8}"/>')
    b.append(f'<text x="{mx0 + 18}" y="{mz - 8}">u</text><text x="{mc + 9}" y="{my1 - 10}">w</text><text x="{mc + 8}" y="{mz - 6}">p</text>')
    b.append(f'<text class="lab" x="{(gx0 + gx1) / 2}" y="{H - 2}" text-anchor="middle">x (and y): periodic, FFT</text>')
    b.append(f'<text class="lab" x="{gx1 + 14}" y="{gy0 + 4}">wall</text><text class="lab" x="{gx1 + 14}" y="{gy1 + 4}">wall</text>')
    svg("torchannel", W, H, "".join(b), "A channel grid clustered at both walls, with one cell magnified: pressure at the centre, u and w on the faces")


hero(); whno(); rbc(); es(); offline(); streaks(); torchannel()
print("sketches written to", os.path.abspath(OUT))
