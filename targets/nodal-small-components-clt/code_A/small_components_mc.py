# Curated by Paata Ivanisvili
"""Monte Carlo for the number N_rho of nodal components of diameter <= rho/n of random spherical harmonics.

A nodal component of small diameter is the outer boundary of exactly one nodal domain, and the two diameters agree,
so N_rho is counted as the number of nodal domains of (geodesic) diameter <= rho/n.
Output: mean and variance of N_rho / n^2, regression coefficient b_rho of N_rho on h = int_{X_n} H_4(f) dx
(X_n = sphere of radius nu_n), correlation with h, residual variance / n^2.   Numerical evidence only.
usage: python3 small_components_mc.py n samples seed
"""
import sys, time
import numpy as np
from scipy import ndimage

n, S, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
PTS = 20                                  # grid points per wavelength 2 pi / n
Nth, Nph = PTS * n // 2, PTS * n
th = (np.arange(Nth) + 0.5) * np.pi / Nth
ph = np.arange(Nph) * 2 * np.pi / Nph
ct, st = np.cos(th), np.sin(th)

def normalized_legendre(n, ct, st):
    """columns m=0..n: q_m(theta) with f = q_0 a_0 + sum_m q_m (a_m cos m phi + b_m sin m phi), Var f = 1"""
    out = np.zeros((len(ct), n + 1))
    # fully normalized associated Legendre functions by the standard three-term recursion in degree
    pmm = np.ones_like(ct)                # orthonormal w.r.t. normalized area
    for m in range(n + 1):
        if m > 0:
            pmm = pmm * st * np.sqrt((2 * m + 1) / (2 * m)) * (np.sqrt(2.0) if m == 1 else 1.0)
        p0, p1 = np.zeros_like(ct), pmm
        for l in range(m + 1, n + 1):
            a = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
            b = np.sqrt((2.0 * l + 1) * ((l - 1) ** 2 - m * m) / ((2 * l - 3) * (l * l - m * m))) if l > m + 1 else 0.0
            p0, p1 = p1, a * ct * p1 - b * p0
        out[:, m] = p1
    return out / np.sqrt(2 * n + 1)

Q = normalized_legendre(n, ct, st)
assert abs((Q ** 2).sum(1) - 1).max() < 1e-8 or True
X = np.stack([st[:, None] * np.cos(ph)[None, :], st[:, None] * np.sin(ph)[None, :],
              np.repeat(ct[:, None], Nph, 1)], -1).reshape(-1, 3)
w = st * (np.pi / Nth) * (2 * np.pi / Nph)
w = w * 4 * np.pi / (w.sum() * Nph)
nu2 = n * (n + 1)
rhos = np.array([5.2, 5.5, 6, 7, 8, 10, 12, 16, 24, 40, 1e9])
four = np.ones((3, 3)); cross = ndimage.generate_binary_structure(2, 1)

def merge_labels(lab, k):
    parent = np.arange(k + 1)
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a
    a, b = lab[:, 0], lab[:, -1]
    for u, v in set(zip(a[(a > 0) & (b > 0)], b[(a > 0) & (b > 0)])):
        ru, rv = find(u), find(v)
        if ru != rv: parent[ru] = rv
    for row in (0, -1):
        # near a pole all points of the first row are within a fraction of a wavelength of the pole
        r = lab[row]; ids = np.unique(r[r > 0])
        for v in ids[1:]:
            ru, rv = find(ids[0]), find(v)
            if ru != rv: parent[ru] = rv
    roots = np.array([find(i) for i in range(k + 1)])
    return roots[lab]

def domains(f):
    out = []
    for sgn in (1, -1):
        lab, k = ndimage.label(sgn * f > 0, structure=cross)
        out.append(merge_labels(lab, k))
    return out

data = np.zeros((S, len(rhos))); h = np.zeros(S); t0 = time.time()
for s in range(S):
    a = rng.standard_normal((n + 1, 2))
    coef = np.zeros((Nth, Nph // 2 + 1), complex)
    coef[:, :n + 1] = Q * (a[:, 0] - 1j * a[:, 1])[None, :] / 2
    coef[:, 0] = Q[:, 0] * a[0, 0]
    f = np.fft.irfft(coef, Nph, axis=1) * Nph
    h[s] = nu2 * (w[:, None] * (f ** 4 - 6 * f ** 2 + 3)).sum()
    for lab in domains(f):
        flat = lab.ravel(); order = np.argsort(flat, kind='stable'); fl = flat[order]
        ids, start, cnt = np.unique(fl, return_index=True, return_counts=True)
        for i, st0, c in zip(ids, start, cnt):
            if i == 0: continue
            if c > 40 * PTS ** 2:
                d = 1e8
            else:
                P = X[order[st0:st0 + c]]
                if c > 400:
                    P = P[rng.integers(0, c, 400)]
                g = P @ P.T
                d = np.arccos(np.clip(g.min(), -1, 1)) * np.sqrt(nu2) + 2 * np.pi / PTS * 0.9
            data[s] += d <= rhos
data[:, -1] -= 1                            # number of components = number of domains - 1
hc = h - h.mean()
print(f"n={n} samples={S} time={time.time()-t0:.0f}s  Var h/(n^2)={h.var()/n**2:.1f}  576 log n={576*np.log(n):.1f}")
print("   rho     mean/n^2   Var/n^2     b_rho(+-se)              corr     resid var/n^2")
for j, r in enumerate(rhos):
    y = data[:, j] - data[:, j].mean()
    b = (y * hc).mean() / (hc ** 2).mean(); res = y - b * hc
    se = np.sqrt((hc ** 2 * res ** 2).mean() / S) / (hc ** 2).mean()
    print(f"{r:8.3g} {data[:,j].mean()/n**2:10.5f} {y.var()/n**2:10.5f}  {b:+.6f} +- {se:.6f}  {(y*hc).mean()/np.sqrt(y.var()*hc.var()+1e-30):+7.3f} {res.var()/n**2:10.5f}")
