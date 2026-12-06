"""Picture of the double edge (lens) in GEF sample 201963: basins, zeros, saddles, maxima, descending (blue) and
ascending (red) separatrices, with a zoom on the saddle-maximum-saddle triple.  Usage: python3 make_lens_figure.py"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import colorsys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import gefms as G
import pipeline as PL

seed = 201963
c = complex(-4.62, -14.80)
hw = 1.5
a0, b0 = complex(-5.6418528569, -15.5256721588), complex(-3.5222847388, -14.0391813141)
m0 = complex(-4.72337606704655, -14.840218430032634)
R = abs(c) + hw + 3.0
S = PL.compute_structure(seed, R, R - 0.5)
B, L = S.B, S.L
zh, mh = S.zh, S.mh
ng = 240
xs = np.linspace(c.real - hw, c.real + hw, ng)
ys = np.linspace(c.imag - hw, c.imag + hw, ng)
XX, YY = np.meshgrid(xs, ys)
lab = G.flow_assign((XX + 1j * YY).ravel(), B, L, R + 0.5, S.Z, S.zcap, zh[0], zh[1], zh[2], 1e-8, 0.05, 40.0,
                    200000).reshape(ng, ng)
pal = np.array([colorsys.hsv_to_rgb((0.618034 * k) % 1.0, 0.25, 0.97) for k in range(len(S.Z))])
ia, ib = int(np.argmin(np.abs(S.Z - a0))), int(np.argmin(np.abs(S.Z - b0)))
pal[ia] = (0.98, 0.70, 0.35)
pal[ib] = (0.55, 0.75, 0.98)
img = np.ones((ng, ng, 3))
img[lab >= 0] = pal[lab[lab >= 0]]

paths = []
for q in range(len(S.sidx)):
    s = S.sad[S.sidx[q]]
    if abs(s.real - c.real) > hw + 1.0 or abs(s.imag - c.imag) > hw + 1.0:
        continue
    hp, _ = G.hprime(s, B, L)
    A = np.exp(-0.5j * np.angle(hp))
    for vec, sg, col, tpos, tcap, hh in ((1j * A, -1.0, "tab:blue", S.Z, S.zcap, zh), (-1j * A, -1.0, "tab:blue", S.Z, S.zcap, zh),
                                         (A, 1.0, "tab:red", S.mx, S.mcap, mh), (-A, 1.0, "tab:red", S.mx, S.mcap, mh)):
        _, path = G.trace_path(s + 1e-7 * vec, sg, B, L, R + 0.5, tpos, tcap, hh[0], hh[1], hh[2], 1e-11, 0.005,
                               40.0, 800000)
        paths.append((path, col))

fig, ax = plt.subplots(figsize=(4.8, 4.8), dpi=90)
ax.imshow(img, origin="lower", extent=(xs[0], xs[-1], ys[0], ys[-1]), interpolation="nearest")
for path, col in paths:
    ax.plot(path.real, path.imag, color=col, lw=0.8)


def pts(ax, box):
    for arr, mk, col, sz in ((S.Z, "o", "k", 16), (S.sad, "x", "k", 20), (S.mx, "^", "tab:red", 22)):
        sel = (np.abs(arr.real - box[0]) < box[2]) & (np.abs(arr.imag - box[1]) < box[2])
        ax.scatter(arr[sel].real, arr[sel].imag, marker=mk, c=col, s=sz, zorder=5)


pts(ax, (c.real, c.imag, hw))
for p, t in ((S.Z[ia], "a"), (S.Z[ib], "b")):
    ax.annotate(t, (p.real, p.imag), xytext=(4, 3), textcoords="offset points", fontsize=9, weight="bold")
ax.set_xlim(xs[0], xs[-1])
ax.set_ylim(ys[0], ys[-1])
ax.set_aspect("equal")
ax.tick_params(labelsize=7)
ax.set_title(f"GEF seed {seed}: double edge a-b (lens), zoom at right", fontsize=8)
ins = ax.inset_axes([0.60, 0.04, 0.38, 0.38])
zw = 0.14
for path, col in paths:
    ins.plot(path.real, path.imag, color=col, lw=0.9)
pts(ins, (m0.real, m0.imag, zw))
sad_near = S.sad[np.abs(S.sad - m0) < zw]
for k, s in enumerate(sorted(sad_near, key=lambda z: z.imag, reverse=True)):
    ins.annotate(f"s{k+1}", (s.real, s.imag), xytext=(3, 2), textcoords="offset points", fontsize=7)
ins.annotate("m", (m0.real, m0.imag), xytext=(3, 2), textcoords="offset points", fontsize=7)
ins.set_xlim(m0.real - zw, m0.real + zw)
ins.set_ylim(m0.imag - zw, m0.imag + zw)
ins.set_aspect("equal")
ins.set_xticks([])
ins.set_yticks([])
ins.set_facecolor("white")
ax.indicate_inset_zoom(ins, edgecolor="0.3")
fig.tight_layout()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "lens_example.png")
fig.savefig(out, dpi=90)
print("saved", out, os.path.getsize(out), "bytes")
