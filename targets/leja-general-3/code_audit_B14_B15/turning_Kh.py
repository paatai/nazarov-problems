# Curated by Paata Ivanisvili
# B15, Section 3, "boundary of K_h": constant of the toothed curve against the constant of the boundary of K_0.
# K_0 = {|xi| <= e^del} for a random dendrite with exact exterior map psi (farthest.py), a closed analytic Jordan domain with narrow parts.
# K_h = {|xi| <= e^(del+(m-a)/N)} u N wedges (half angle arctan th0 in the coordinate zz = N(log xi-del)-m).
# Constant = max over pairs of vertices of min(diam of the two arcs)/distance.
import numpy as np, sys, io, contextlib
from turning import constant
src = open('farthest.py').read(); src = src[:src.index("def test(")]
exec(src)

def curve0(sl, dl, n):
    z, _ = psi(np.exp(dl + 2j * np.pi * np.arange(n) / n), sl); return z

def curveh(sl, dl, N, m, a, th0, q):
    s = np.concatenate([[.03 * a], np.linspace(.2 * a, a, q)])
    one = np.concatenate([(-s - 1j * th0 * s)[::-1], [0j], -s + 1j * th0 * s, -a + 1j * (th0 * a + (2 * np.pi - 2 * th0 * a) * np.arange(1, 4) / 4)])
    zz = (one[None, :] + 2j * np.pi * np.arange(N)[:, None]).ravel()
    z, _ = psi(np.exp(dl + (m + zz) / N), sl); return z

print("comb alone (straight, 40 teeth, a=1, th0=0.1): constant %.2f" % constant(np.concatenate([curveh((np.zeros(0), np.zeros(0)), 0., 40, 1., 1., .1, 4)]))[0])
for seed in range(4):
    rng = np.random.default_rng(100 + seed); sl = make(6, .4, 1.5)
    for dl in (.2, .1):
        c0, a0 = constant(curve0(sl, dl, 4000)); row = []
        for N, m in ((150, 12), (300, 16), (600, 22)):
            c, arg = constant(curveh(sl, dl, N, m, 1., .1, 3)); row.append("N=%d, m=%d (m/N=%.3f): %.2f" % (N, m, m / N, c))
        print("dendrite %d, del=%.2f: constant of the boundary of K_0 %.2f | of K_h: " % (seed, dl, c0) + "  ".join(row), flush=True)

print("narrow bodies, th0=0.3 (comb constant %.2f): the boundary of K_0 dominates"%constant(curveh((np.zeros(0),np.zeros(0)),0.,40,1.,1.,.3,4))[0])
for seed in range(4):
    rng = np.random.default_rng(200 + seed); sl = make(4, 1.5, 4.)
    for dl in (.04, .015):
        c0, a0 = constant(curve0(sl, dl, 7000)); row = []
        for N, m in ((250, 6), (500, 6), (1000, 6)):
            c, arg = constant(curveh(sl, dl, N, m, 1., .3, 2)); row.append("N=%d (m/N=%.3f): %.2f" % (N, m / N, c))
        print("dendrite %d, del=%.3f: constant of the boundary of K_0 %.2f | of K_h (m=6): " % (seed, dl, c0) + "  ".join(row), flush=True)
