"""The only vertex of degree two in the run `gef_skeleton.py 1500 11` (stopped after 650 samples):
sample 617.  The sample is generated again and the vertex is recomputed with finer steps.
"""
from collections import Counter
import numpy as np
import gef_skeleton as G
from skeleton_tools import split, trace

SAMPLE = 617
M, C = G.setup()
rng = np.random.default_rng(11)
for t in range(1, SAMPLE + 1):                       # same random numbers as in gef_skeleton.run
    zeta = (rng.normal(size=G.K) + 1j * rng.normal(size=G.K)) / np.sqrt(2)
    off = rng.random() * .05
S = G.Sample(M, C, zeta)
g = np.arange(-G.RW - 1, G.RW + 1.001, .16)
X, Y = np.meshgrid(g, g)
z = (X + 1j * Y).ravel() + off
z = z[abs(z) < G.RW + 1]


def step(w):
    F = S.L(w) - np.conj(w)
    A = S.dL(w)
    return (-np.conj(A) * F - np.conj(F)) / (abs(A) ** 2 - 1)


cr = G.uniq(G.newton(step, z, 40, 1e-8))
ze = G.uniq(G.newton(S.step0, z, 40, 1e-9))
mx, sd, e = split(S.dL, cr)
inw = abs(sd) < G.RW
sd, e = sd[inw], e[inw]
n = len(sd)
asc, _ = trace(S.L, np.concatenate([sd + 2e-4 * 1j * e, sd - 2e-4 * 1j * e]), -1, maxima=mx, h=.004, nmax=6000, rm=.002, rout=G.RW + .9)
deg = Counter(asc[asc >= 0].tolist())
for k in range(len(mx)):
    if abs(mx[k]) < G.RC and deg.get(k, 0) <= 2:
        m = mx[k]
        who = np.nonzero(asc == k)[0] % n
        print("maximum", np.round(m, 5), " |L'| = %.4f (< 1)" % abs(S.dL(np.array([m])))[0], " degree", deg.get(k, 0))
        print("saddles", np.round(sd[who], 4), " |L'| =", np.round(abs(S.dL(sd[who])), 4), "(> 1)")
        des, _ = trace(S.L, np.concatenate([sd[who] + 2e-4 * e[who], sd[who] - 2e-4 * e[who]]), 1, zeros=ze, h=.004, nmax=6000, rz=.003, rout=G.RW + .9)
        print("their descending separatrices end at the zeros", np.round(ze[des], 4))
        th = 2 * np.pi * (np.arange(3600) + .5) / 3600
        ends, _ = trace(S.L, m + 3e-3 * np.exp(1j * th), 1, zeros=ze, h=.004, nmax=6000, rz=.003, rout=G.RW + .9)
        print("3600 trajectories from the maximum end at", {str(np.round(ze[i], 4)): c for i, c in Counter(ends.tolist()).items() if i >= 0},
              " unfinished:", int((ends < 0).sum()))
