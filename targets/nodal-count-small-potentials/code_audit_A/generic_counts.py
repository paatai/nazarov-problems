# Curated by Paata Ivanisvili
"""The same count for a potential without symmetries in a neighbourhood of V_eps:
V = x2^2 + 2 x3^2 + eps x1^4 + eta * W, W a random polynomial of degree <= 4 (all monomials, even and odd), sup|W| = 1.
usage: generic_counts.py n L t eps eta lo hi ppw nmax seed
Prints also the counts for random combinations of the two real eigenfunctions of each quasi-degenerate pair."""
import sys, time
import numpy as np, scipy.linalg as sla
from sphere_nodal import *

n, L = int(sys.argv[1]), int(sys.argv[2]); t, eps, eta, lo, hi = map(float, sys.argv[3:8]); ppw, nmax, seed = map(int, sys.argv[8:11])
rng = np.random.default_rng(seed)
mono = [(a, b, c) for a in range(5) for b in range(5 - a) for c in range(5 - a - b) if a + b + c > 0]
co = rng.normal(size=len(mono))
P = rng.normal(size=(20000, 3)); P /= np.linalg.norm(P, axis=1)[:, None]
ev = lambda Q: sum(c * Q[:, 0] ** a * Q[:, 1] ** b * Q[:, 2] ** d for c, (a, b, d) in zip(co, mono))
co = co / np.abs(ev(P)).max()
terms = [(1.0, (0, 2, 0)), (2.0, (0, 0, 2)), (eps, (4, 0, 0))] + [(eta * c, m) for c, m in zip(co, mono)]
# saddle value of the average, computed on a grid of the sphere of great circles: average over circles by quadrature (exact for degree 4)
def Vfun(Q): return sum(c * Q[..., 0] ** a * Q[..., 1] ** b * Q[..., 2] ** d for c, (a, b, d) in terms)
def average(w):
    w = w / np.linalg.norm(w)
    u = np.cross(w, [0.3, 0.5, 0.8]); u /= np.linalg.norm(u); v = np.cross(w, u)
    s = np.arange(16) * np.pi / 8
    return Vfun(np.cos(s)[:, None] * u + np.sin(s)[:, None] * v).mean()
from scipy.optimize import root
def grad(y):   # y in the chart e2 + (y0, 0, y1)
    h = 1e-5; f = lambda y0, y1: average(np.array([y0, 1.0, y1]))
    return [(f(y[0] + h, y[1]) - f(y[0] - h, y[1])) / (2 * h), (f(y[0], y[1] + h) - f(y[0], y[1] - h)) / (2 * h)]
r = root(grad, [0.0, 0.0]); saddle = average(np.array([r.x[0], 1.0, r.x[1]]))
t0 = time.time()
H, B = hamiltonian(n, terms, t, L)
A = H.toarray(); k0 = sum(2 * l + 1 for l in range(B.l0, n))
w, v = sla.eigh(A, subset_by_index=[k0, k0 + 2 * n], overwrite_a=True)
mu = w / t
sel = np.nonzero((mu > saddle + lo) & (mu < saddle + hi))[0]
print(f"n={n} L={L} t={t} eps={eps} eta={eta} seed={seed}: saddle value {saddle:.4f} at (y={np.round(r.x,3)}), {len(sel)} shifts in the window, eigenvalues in [{w[0]:.3f},{w[-1]:.3f}] [{time.time()-t0:.1f}s]", flush=True)
if len(sel) > nmax:
    s0 = np.linspace(0, len(sel) - 2, nmax // 2).astype(int); sel = sel[np.unique(np.concatenate([s0, s0 + 1]))]
D = []
for j in sel:
    d, info = count(B, v[:, j], ppw)
    D.append(d); gap = min(abs(mu[j] - mu[j - 1]), abs(mu[j + 1] - mu[j]))
    print(f"  mu-saddle={mu[j]-saddle:.5f} gap={gap:.1e} D={d} D/n^2={d/n**2:.4f} D/n={d/n:.2f} exact crossings={info['crossings']}", flush=True)
for j in range(0, len(sel) - 1):
    if sel[j + 1] == sel[j] + 1 and mu[sel[j + 1]] - mu[sel[j]] < 1e-6:
        th = rng.uniform(0, np.pi); d, _ = count(B, np.cos(th) * v[:, sel[j]] + np.sin(th) * v[:, sel[j + 1]], ppw)
        print(f"  random combination of the pair at mu-saddle={mu[sel[j]]-saddle:.5f}: D={d} D/n={d/n:.2f}", flush=True)
D = np.array(D); print(f"mean D/n^2 = {D.mean()/n**2:.4f}, max {D.max()/n**2:.4f}, mean D/n = {D.mean()/n:.2f}  [{time.time()-t0:.1f}s]")
