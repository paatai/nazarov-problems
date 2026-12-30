# Curated by Paata Ivanisvili
"""Numerical sanity checks for Section 13 of paper/dilation-transport (version 5).
Evidence only; no proof depends on them."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

rng = np.random.default_rng(13)

def phi_half(u, d):
    return (d * np.sqrt(u) + 1 - d) ** 2

print("1. identity 1-phi(u) = d(1-u) + d(1-d)(1-sqrt u)^2 for kappa = 1/2")
u = rng.random(1000); d = rng.random(1000)
print("   max error", np.max(np.abs(1 - phi_half(u, d) - d * (1 - u) - d * (1 - d) * (1 - np.sqrt(u)) ** 2)))

print("2. crossing needles in the unit square: LP value of the density problem")
print("   (k1 = both families, k2 = lower bound if vertical needles stop at c)")
def lp(N, delta, full=True):
    c = (1 - delta) / 2
    x = (np.arange(N) + .5) / N
    idx = lambda i, j: i * N + j          # i: first coordinate, j: second coordinate
    rows, rhs = [], []
    low = [j for j in range(N) if x[j] < c]
    for j in low:                          # horizontal needles at height x[j], all initial pieces
        for e in range(1, N + 1):
            rows.append([idx(i, j) for i in range(e)]); rhs.append(delta * e)
    for i in low:                          # vertical needles at abscissa x[i]
        top = N if full else len(low)
        for e in range(1, top + 1):
            rows.append([idx(i, j) for j in range(e)]); rhs.append(delta * e)
    A = lil_matrix((len(rows), N * N))
    for r, cols in enumerate(rows):
        A[r, cols] = 1.0
    res = linprog(-np.ones(N * N) / N ** 2, A_ub=A.tocsr(), b_ub=rhs, bounds=(0, 1), method="highs")
    return -res.fun
for delta, N in ((0.5, 40), (0.2, 40), (0.8, 40)):
    c = (1 - delta) / 2
    k1 = (1 - c) ** 2 + 2 * delta * c; k2 = 1 - c + delta * c
    print(f"   delta={delta}: LP(both)={lp(N, delta):.6f} k1={k1:.6f}; LP(vertical stop at c)={lp(N, delta, False):.6f} k2={k2:.6f}")

print("3. choice of l: (k1-d) v1 = d(1-d)(1-sqrt u)^2, L = 2R+4 or larger")
for delta in (0.1, 0.5, 0.9):
    c = (1 - delta) / 2; k1 = (1 - c) ** 2 + 2 * delta * c; k2 = 1 - c + delta * c
    L = 6 / delta + 4
    f = lambda l: (k1 - delta) * l * l / (4 * L * L) - delta * (1 - delta) * (1 - np.sqrt(1 - (1 + l * l) / (4 * L * L))) ** 2
    a, b = 1e-9, .5
    assert f(a) < 0 < f(b)
    for _ in range(200):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < 0 else (a, m)
    l = a; v1 = l * l / (4 * L * L); v2 = 1 / (4 * L * L); uu = 1 - v1 - v2
    print(f"   delta={delta}: L={L:.1f}, l={l:.5f}, value-(1-phi)={k1*v1+delta*v2-(1-phi_half(uu, delta)):.1e}, without crossing: excess={(k2-k1)*v1:.2e}")

print("4. the sets E(eps,tau): random shift for a measure with atoms, and all segments")
pts = np.array([[0.31, 0.12], [-0.2, 0.55], [0.05, -0.4]]); wts = np.array([.3, .25, .2])
grid = rng.uniform(-1, 1, (200000, 2)); grid = grid[np.sum(grid ** 2, 1) < 1]
f = lambda w: np.clip(1.2 - 1.5 * np.sqrt(np.sum((w - np.array([.1, .1])) ** 2, -1)), 0, 1)
for eps in (1e-2, 1e-3, 1e-4):
    taus = (np.arange(400) + .5) / 400
    def inE(w, tau):
        q = (np.sum(w ** 2, -1) / eps + tau) % 1.0
        return (q > 0) & (q < f(w))
    vals = [np.sum(wts * inE(pts, t)) + .25 * np.mean(inE(grid[:20000], t)) for t in taus]
    target = np.sum(wts * f(pts)) + .25 * np.mean(f(grid[:20000]))
    worst = 0
    r = (np.arange(200000) + .5) / 200000
    for _ in range(60):
        x, z = rng.uniform(-.9, .9, 2), rng.uniform(-.9, .9, 2)
        w = x + r[:, None] * (z - x); L = np.linalg.norm(z - x)
        worst = max(worst, abs(np.mean(inE(w, taus[7])) - np.mean(f(w))) * L)
    print(f"   eps={eps:g}: mean over tau of mu(E)={np.mean(vals):.5f}, int f dmu={target:.5f}, max over tau={np.max(vals):.5f}, worst segment error={worst:.4f}")

print("5. mu(h<=lam) = Q(lam) = M_kappa(u,1;1-lam) for the three pairs, n = 2")
def Q(u, k, lam):
    return u ** (1 - lam) if k == 0 else ((1 - lam) * u ** k + lam) ** (1 / k)
lam = np.array([0, .25, .5, .75])
# (E+), kappa = 1/3, disc |w-e2|<=1, p = 0, density c*w2^(1/k-2)
k, s = 1 / 3, .6
w = rng.uniform(-1, 1, (2000000, 2)); w = w[np.sum(w ** 2, 1) < 1] + np.array([0, 1])
j = np.sum(w ** 2, 1) / (2 * w[:, 1]); dens = w[:, 1] ** (1 / k - 2); h = (j - s) / (1 - s)
print("   (E+), kappa=1/3:", [f"{np.sum(dens*(h<=l))/np.sum(dens):.4f}/{Q(s**(1/k),k,l):.4f}" for l in lam])
# (E0): psi = y^2 on [-1,1], a = .7 ; integrate in t exactly
a = .7; y = np.linspace(-1, 1, 20001); m = np.exp(-y ** 2)
print("   (E0), kappa=0:", [f"{np.sum(np.exp(-y**2-(1-l)*a))/np.sum(m):.4f}/{Q(np.exp(-a),0,l):.4f}" for l in lam])
# (E-): kappa = -1, alpha = 2-y^2, S = 1.8 ; tail of t^(1/k-1) from rho/alpha is |k| (rho/alpha)^(1/k)
k, S = -1.0, 1.8; al = 2 - y ** 2
print("   (E-), kappa=-1:", [f"{np.sum((((1-l)*S+l)/al)**(1/k))/np.sum((1/al)**(1/k)):.4f}/{Q(S**(1/k),k,l):.4f}" for l in lam])

print("6. Remark on Borel sets and the rotated maps (disc, kappa = 1/2)")
for s, d in ((.5, .4), (.8, .3), (.3, .9)):
    t0 = max(s, 1 - d * (1 + s)); viol = 0
    for _ in range(2000):                 # x with direction not in O: T(x) = -x/s
        ax = s * np.sqrt(rng.random()); r = rng.random() * ax / s
        if r > s:
            viol = max(viol, max(r - t0, 0) - d * (ax + r))
    et = .5 * np.arccos(s); A1 = abs(d * s + (1 - d) * np.exp(1j * et)) ** 2
    print(f"   s={s}, d={d}: t0^2={t0**2:.4f} < phi={(d*s+1-d)**2:.4f}, worst violation={viol:.1e}; rotated: {A1:.6f} = {phi_half(s*s,d)-2*d*(1-d)*s*(1-np.cos(et)):.6f}")

print("7. the plan of the example with crossing needles (delta = 1/2)")
delta = .5; c = .25; R = 6.; L = 16.; l = 0.013983; eta = .5 * (1 - c) * l
vol = 4 * L * L; muG = (l * l + 1) / vol; u = 1 - muG; q = 1 / u - 1
def inG(p):
    return ((p[..., 0] > 0) & (p[..., 0] < l) & (p[..., 1] > 0) & (p[..., 1] < l)) | \
           ((p[..., 0] > 1) & (p[..., 0] < 2) & (p[..., 1] > 0) & (p[..., 1] < 1))
def dG(p):
    d1 = np.hypot(np.maximum(np.maximum(-p[..., 0], p[..., 0] - l), 0), np.maximum(np.maximum(-p[..., 1], p[..., 1] - l), 0))
    d2 = np.hypot(np.maximum(np.maximum(1 - p[..., 0], p[..., 0] - 2), 0), np.maximum(np.maximum(-p[..., 1], p[..., 1] - 1), 0))
    return np.minimum(d1, d2)
x = rng.uniform(-L, L, (400000, 2))
near = np.vstack([x, rng.uniform(-.1, .1, (400000, 2)), rng.uniform([.9, -.1], [2.1, 1.1], (400000, 2))])
near = near[(~inG(near)) & (dG(near) < R)]
strip = ((near[:, 0] > -eta) & (near[:, 0] < 0) & (near[:, 1] > 0) & (near[:, 1] < c * l)) | \
        ((near[:, 1] > -eta) & (near[:, 1] < 0) & (near[:, 0] > 0) & (near[:, 0] < c * l)) | \
        ((near[:, 0] > 1 - eta) & (near[:, 0] < 1) & (near[:, 1] > 0) & (near[:, 1] < 1))
N0 = near[~strip]
V = N0 + np.where(N0[:, 1:2] > 0, 1, -1) * np.array([0, R + 1])
t = np.linspace(0, 1, 4001)
hit = sum(int(inG(N0 + s * (V - N0)).sum()) for s in t[::40])
print("   points of N0:", len(N0), " segments [x,V(x)] that meet G on the grid:", hit,
      " V(x) in F and in K:", bool(np.all(dG(V) >= R) and np.all(np.abs(V) <= L)))
F = x[(~inG(x)) & (dG(x) >= R)][:4000]
y = np.where(rng.random((len(F), 1)) < .5, rng.uniform(0, l, (len(F), 2)), rng.uniform([1, 0], [2, 1], (len(F), 2)))
worst = 0
for a, b in zip(F[:2000], y[:2000]):
    seg = a + t[:, None] * (b - a); g = np.cumsum(inG(seg)) / len(t)
    ok = t > 0; worst = max(worst, np.max(g[ok] / t[ok]))
print(f"   far segments: largest density of G on an initial piece = {worst:.3f} <= delta = {delta}")
print(f"   masses: q*mu(C) - mu(G) = {q*u-muG:.1e}, q = {q:.4f} <= 1")
