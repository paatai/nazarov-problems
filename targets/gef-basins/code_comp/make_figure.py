"""Local picture of a pendant zero (bridge / dual loop) in a GEF sample: basins (colour), zeros, saddles, maxima,
descending (blue) and ascending (red) separatrices.  Usage: python3 make_figure.py [SEED cx cy halfwidth]"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import gefms as G
import pipeline as PL

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 100014
c = complex(float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else complex(-8.4, 0.3)
hw = float(sys.argv[4]) if len(sys.argv) > 4 else 2.6

R = abs(c) + hw + 3.0
S = PL.compute_structure(seed, R, R - 0.5)
B, L = S.B, S.L
zh, mh = S.zh, S.mh
ng = 260
xs = np.linspace(c.real - hw, c.real + hw, ng)
ys = np.linspace(c.imag - hw, c.imag + hw, ng)
XX, YY = np.meshgrid(xs, ys)
pts = (XX + 1j * YY).ravel()
lab = G.flow_assign(pts, B, L, R + 0.5, S.Z, S.zcap, zh[0], zh[1], zh[2], 1e-8, 0.05, 40.0, 200000).reshape(ng, ng)

import colorsys

fig, ax = plt.subplots(figsize=(4.6, 4.6), dpi=90)
deg = np.zeros(len(S.Z), int)
for q in range(len(S.sidx)):
    for r in (0, 1):
        if S.st[q, r] == 1:
            deg[S.tg[q, r]] += 1
pend = [k for k in range(len(S.Z)) if deg[k] == 1 and abs(S.Z[k] - c) < hw]
pend = sorted(pend, key=lambda k: abs(S.Z[k] - c))[:1]
pal = np.array([colorsys.hsv_to_rgb((0.618034 * k) % 1.0, 0.28, 0.97) for k in range(len(S.Z))])
for k in pend:
    pal[k] = (0.98, 0.62, 0.25)
img = np.ones((ng, ng, 3))
ok = lab >= 0
img[ok] = pal[lab[ok]]
ax.imshow(img, origin="lower", extent=(xs[0], xs[-1], ys[0], ys[-1]), interpolation="nearest")
inbox = lambda p: abs(p.real - c.real) < hw + 1.5 and abs(p.imag - c.imag) < hw + 1.5
for q in range(len(S.sidx)):
    s = S.sad[S.sidx[q]]
    if not inbox(s):
        continue
    hp, _ = G.hprime(s, B, L)
    A = np.exp(-0.5j * np.angle(hp))
    for vec, sg, col, tpos, tcap, hh in ((1j * A, -1.0, "tab:blue", S.Z, S.zcap, zh), (-1j * A, -1.0, "tab:blue", S.Z, S.zcap, zh),
                                         (A, 1.0, "tab:red", S.mx, S.mcap, mh), (-A, 1.0, "tab:red", S.mx, S.mcap, mh)):
        _, path = G.trace_path(s + 1e-6 * vec, sg, B, L, R + 0.5, tpos, tcap, hh[0], hh[1], hh[2], 1e-10, 0.02,
                               40.0, 400000)
        ax.plot(path.real, path.imag, color=col, lw=0.9)
for arr, mk, col, sz in ((S.Z, "o", "k", 18), (S.sad, "x", "k", 22), (S.mx, "^", "tab:red", 26)):
    sel = np.array([inbox(p) for p in arr], bool)
    ax.scatter(arr[sel].real, arr[sel].imag, marker=mk, c=col, s=sz, zorder=5)
for k in pend:
    a = S.Z[k]
    ax.annotate("a", (a.real, a.imag), xytext=(4, 3), textcoords="offset points", fontsize=9, weight="bold")
    q = [q for q in range(len(S.sidx)) if k in (S.tg[q, 0], S.tg[q, 1])][0]
    s = S.sad[S.sidx[q]]
    b = S.Z[S.tg[q, 1] if S.tg[q, 0] == k else S.tg[q, 0]]
    m = S.mx[S.tg[q, 2]]
    for p, t in ((s, "s"), (b, "b"), (m, "m")):
        ax.annotate(t, (p.real, p.imag), xytext=(4, 3), textcoords="offset points", fontsize=9, weight="bold")
ax.set_xlim(xs[0], xs[-1])
ax.set_ylim(ys[0], ys[-1])
ax.set_aspect("equal")
ax.set_title(f"GEF seed {seed}: pendant zero a, bridge saddle s, dual loop to m", fontsize=8)
ax.tick_params(labelsize=7)
fig.tight_layout()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "pendant_example.png")
fig.savefig(out, dpi=90)
print("saved", out, os.path.getsize(out), "bytes")
