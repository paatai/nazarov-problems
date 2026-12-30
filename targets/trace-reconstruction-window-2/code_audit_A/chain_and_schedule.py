# Curated by Paata Ivanisvili
# N203, hostile audit A. (1) Lemma 5.4: the algebra of the phase chain with its explicit constants, on random and on nearly
# phase-linear data (the dangerous case: all ratios r(t) = B_y/B_x close to e^{iat}).  (2) Section 7: scale schedule of UB2 with
# mu = 5.84, exact recursion in logarithms, and the final comparison for q from e^{-10^6} to 1-10^{-12} and log n up to 10^{300}.
# (3) the numerical remarks of Section 8 (thresholds 5.49 and 4.40; not used in the theorem).
import numpy as np, math
from mpmath import mpf
rng = np.random.default_rng(3)

def chain(J, a, noise, spread, trials):
    """returns the largest ratio |r(lam)-1| / ((160J+8) eps e^{max(2R,g+R)}) over admissible instances (E absorbed in g), and their number"""
    best = 0; cnt = 0
    for _ in range(trials):
        y = np.cumsum(rng.uniform(0.3, 1, J)); lam = y[-1]
        t = rng.uniform(-40, 40, J - 1); tp = t - y[:-1]
        pts = np.concatenate([t, tp, [lam]])
        Bx = np.exp(-rng.uniform(0, spread, len(pts)) + 2j * np.pi * rng.random(len(pts)))
        r = np.exp(1j * a * pts) * (1 + noise * (rng.standard_normal(len(pts)) + 1j * rng.standard_normal(len(pts))))
        By = Bx * r; m = np.maximum(abs(Bx), abs(By)); U = max(1.0, m.max()); g = np.log(U / m)
        T, Tp, L = slice(0, J - 1), slice(J - 1, 2 * J - 2), 2 * J - 2
        prods = [abs(abs(By)**2 - abs(Bx)**2)]
        px, py = Bx[T] * Bx[Tp].conj(), By[T] * By[Tp].conj()
        prods.append(abs(py[:1] - px[:1])); prods.append(abs(py[1:] * py[:-1].conj() - px[1:] * px[:-1].conj()))
        prods.append(np.array([abs(By[L] * py[-1].conj() - Bx[L] * px[-1].conj())]))
        eps = max(p.max() for p in prods if len(p)) * (1 + 1e-12) + 1e-300
        R = (g[T] + g[Tp]).max()
        if (4 * eps > m**2).any() or 8 * eps * math.exp(2 * R) > 0.5: continue
        cnt += 1
        best = max(best, abs(r[L] - 1) / ((160 * J + 8) * eps * math.exp(max(2 * R, g[L] + R))))
    return best, cnt
print("(1) phase chain: |r(lambda)-1| <= (160J+8) eps e^{max(2R,g+R)E}")
for J in (2, 3, 10, 60):
    out = [chain(J, a, nz, sp, 4000) for a in (0, 1e-6, 1e-4, 1e-2 / J) for nz in (0, 1e-9, 1e-6) for sp in (0.0, 0.5, 2.0)]
    print("  J=%3d: admissible instances %6d, largest ratio left/right = %.4f (must be <= 1)" % (J, sum(o[1] for o in out), max(o[0] for o in out)))

print("(2) schedule and final comparison, mu = 5.84, alpha = 0.001")
mu, al, Js = 5.84, 0.001, 3000; H = Js + 3; leta = -math.log(4) * (H + 2) / Js - 1e-9; leta = min(leta, -1.0)
def run(logn, l1q, p):                       # l1q = log(1/q), p = 1-q
    lq = min(l1q, logn); Q = 1 + lq; Y = 1 + logn / Q; X = 1 + logn / (1 + l1q); A0 = Q + math.log(Y)
    h = math.ceil(math.log2(Y) - 1e-15) + H; lD = h * math.log(4)
    lth = leta - lq - al * math.log(Y); mx = 0
    # log(1/S_j) grows like 2^j and leaves the range of doubles, so it is kept as an mpmath number (unbounded exponent)
    lS = mpf(math.log(4)); pw = mpf(A0)
    for j in range(1, h + 1):
        pw *= 2
        new = lth + lS + min(mpf(0), lD + lS)
        assert new <= min(mpf(0), lS + leta) + mpf(10)**-9                  # S_j <= min(1, eta S_{j-1})
        lS = new; mx = max(mx, float(-lS / pw))                               # (4.5): log(1/S_j) <= C 2^j A_0
    assert -lS >= logn * (1 - 1e-12)                                          # (4.4): S_h <= 1/n
    # log of  Y^al A0 mu^(h-H) / (log n X^1.55)  and of  Y^al (4^(h-H) A0 + 4^(h-H)) / (log n X^1.55)
    r1 = al * math.log(Y) + math.log(A0) + (h - H) * math.log(mu) - math.log(logn) - 1.55 * math.log(X)
    r2 = al * math.log(Y) + math.log(A0 + 1) + (h - H) * math.log(4) - math.log(logn) - 1.55 * math.log(X)
    return mx, r1, r2
M = [-9, -9, -9]
grid = [(ln, l1q, p) for ln in [math.log(2), math.log(3), 3, 10, 1e2, 1e3, 1e6, 1e9, 1e15, 1e30, 1e60, 1e100, 1e200, 1e300]
        for (l1q, p) in [(1e-12, 1e-12), (1e-6, 1e-6), (1e-3, 1e-3), (0.1, 0.095), (0.7, 0.5), (3, 0.95), (10, 1), (1e3, 1), (1e6, 1)] + [(ln * f, 1) for f in (0.01, 0.1, 0.5, 0.99, 1, 1.01, 5)]]
for g in grid:
    M = [max(a, b) for a, b in zip(M, run(*g))]
print("  %d cases: S_j <= min(1, eta S_{j-1}) and S_h <= 1/n always; sup_j log(1/S_j)/(2^j A_0) = %.3f (UB2, (4.5))" % (len(grid), M[0]))
print("  sup of the two terms of the final bound (without the constants 5.84^H, 4^H, C_5, 1/p): %.3f and %.3f times (log n) X^1.55" % (math.exp(M[1]), math.exp(M[2])))
br = max(j * (4 / mu)**(j - 1) for j in range(1, 200)), max((4 / mu)**(j - 1) for j in range(1, 200)), max(2.0**j / mu**(j - 1) for j in range(1, 200))
print("  bracket of (3.1) over mu^{j-1}: sup j(4/mu)^{j-1} = %.3f, sup (4/mu)^{j-1} = %.0f, sup 2^j/mu^{j-1} = %.0f" % br)

print("(3) remarks of Section 8 (numerical): threshold with R(lambda) = 2G/c(|lambda|)")
cf = lambda r: 1 - 4 / np.pi * np.arctan(np.exp(-np.pi / np.maximum(r, 1e-9)))
def best_cost(Tp, w0, loss=0.0005):
    lam = np.linspace(0, 12, 24001); dl = lam[1] - lam[0]; dens = (1 / (1 + (lam - w0)**2) + 1 / (1 + (lam + w0)**2)) / np.pi * dl; dens[0] /= 2
    cum = np.cumsum(dens); mn = np.inf
    for G in np.linspace(0, 1.05, 526):
        R = 2 * G / (cf(lam) - loss); gain = np.maximum(Tp - 2 * R, 0)
        out = cum * Tp / 2 > G; mn = min(mn, G + (gain * dens)[out].sum())
    return mn
for w0 in (2.0023, 0.0):
    lo, hi = 3.0, 7.0
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if best_cost(mid, w0) <= 1.002 else (lo, mid)
    print("  centre %.4f: threshold T' = %.3f, exponent log2(T'+0.05) = %.3f" % (w0, lo, math.log2(lo + .05)))
