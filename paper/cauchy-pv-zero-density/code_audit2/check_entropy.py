# Curated by Paata Ivanisvili
# Numerical check (evidence only) of
#  (A) the discrete entropy lemma used in the independent derivation (audit report, Section 3):
#      p(z) = prod (z-z_j), U = (1/n) log|p|, disjoint discs B(z_j,r_j), l_j = min of U on the circle |z-z_j| = r_j:
#      (1/n) sum_j log|p'(z_j)| = log n + sum_k U(c_k),   sum_k U(c_k) >= sum_j l_j - min_j l_j   (c_k: zeros of p');
#  (B) Corollary 3.3, (3.9) and the identity of Remark 3.2 for sums of uniform measures on disjoint discs.
import numpy as np
from scipy.optimize import fsolve

np.seterr(all="ignore")

rng = np.random.default_rng(7)
print("(A) discrete lemma")
for n, kind in ((12, "disc"), (40, "disc"), (120, "disc"), (120, "two clusters"), (200, "grid"), (60, "line")):
    if kind == "disc":
        z = np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    elif kind == "two clusters":
        z = 0.3 * np.sqrt(rng.random(n)) * np.exp(2j * np.pi * rng.random(n)) + np.where(np.arange(n) < n // 3, -1, 1)
    elif kind == "grid":
        k = int(np.ceil(np.sqrt(n)))
        g = (np.arange(k) - k / 2) / k
        z = (g[:, None] + 1j * g[None, :]).ravel()[:n] + 0.02 * (rng.random(n) + 1j * rng.random(n)) / k
    else:
        z = np.sort(rng.random(n)) + 0j
    D = z[:, None] - z[None, :]
    np.fill_diagonal(D, 1)
    lp = np.sum(np.log(abs(D)), axis=1)                      # log|p'(z_j)|
    ev = np.linalg.eigvals(np.diag(z - z.mean()) @ (np.eye(n) - np.ones((n, n)) / n))
    ev = np.delete(ev, np.argmin(abs(ev))) + z.mean()        # critical points of p
    U = lambda w: np.mean(np.log(abs(w[..., None] - z)), axis=-1)
    Uc = U(ev)
    A = abs(D) + 1e9 * np.eye(n)
    r = 0.499 * A.min(axis=1)
    th = np.exp(2j * np.pi * np.arange(256) / 256)
    ell = np.array([U(z[j] + r[j] * th).min() for j in range(n)])
    print("  n=%3d %-12s identity: %.15f = %.15f   sum U(c)=%9.4f  >=  sum l - min l=%9.4f   %s"
          % (n, kind, lp.mean(), np.log(n) + Uc.sum(), Uc.sum(), ell.sum() - ell.min(), Uc.sum() >= ell.sum() - ell.min()))

print("(B) sums of uniform measures on disjoint discs")
cases = {
    "one disc": [(0j, 1.0, 1.0)],
    "two equal discs": [(-1 + 0j, 0.6, 1.0), (1 + 0j, 0.6, 1.0)],
    "three discs": [(-1 + 0j, 0.5, 0.7), (1.1 + 0.1j, 0.7, 1.6), (0.1 + 1.4j, 0.4, 0.5)],
    "four discs": [(-1.5 + 0j, 0.5, 0.7), (1.4 + 0.1j, 0.7, 1.6), (0.1 + 1.7j, 0.4, 0.5), (0.2 - 1.1j, 0.6, 1.1)],
}
for name, ds in cases.items():
    def f(z):
        z = np.asarray(z, dtype=complex)
        s = 0
        for a, R, m in ds:
            w = z - a
            s = s + m * np.where(abs(w) > R, 1 / np.where(w == 0, 1, w), np.conj(w) / R ** 2)
        return s

    def U(z):
        z = np.asarray(z, dtype=complex)
        s = 0
        for a, R, m in ds:
            q = abs(z - a)
            s = s + m * np.where(q > R, np.log(np.where(q == 0, 1, q)), np.log(R) + (q * q / R ** 2 - 1) / 2)
        return s

    m = sum(d[2] for d in ds)
    x, w = np.polynomial.legendre.leggauss(400)
    nt = 1200
    th = np.exp(2j * np.pi * (np.arange(nt) + 0.5) / nt)
    I = 0
    for a, R, mm in ds:
        rr = 0.5 * R * (x + 1)
        I += np.sum(np.log(abs(f(a + rr[:, None] * th[None, :]))) * (rr * w * 0.5 * R)[:, None]) * 2 * np.pi / nt * mm / (np.pi * R ** 2)
    cr = []
    g = lambda p: [f(p[0] + 1j * p[1]).real, f(p[0] + 1j * p[1]).imag]
    for _ in range(600):
        p0 = rng.uniform(-3, 3, 2)
        p, info, ok, _ = fsolve(g, p0, full_output=True, xtol=1e-13)
        z = p[0] + 1j * p[1]
        if ok == 1 and abs(z) < 10 and abs(f(z)) < 1e-10 and all(abs(z - c) > 1e-6 for c in cr):
            cr.append(z)
    mins = []
    sad = []
    for c in cr:
        h = 1e-4
        fx, fy = (f(c + h) - f(c - h)) / (2 * h), (f(c + 1j * h) - f(c - 1j * h)) / (2 * h)
        jac = (np.conj(fx) * fy).imag                        # orientation of f; -1 at minima, +1 at saddles
        (sad if jac > 0 else mins).append(c)
    umin = min(U(c) for c in mins)
    rhs = m * np.log(m) - m + sum(U(c) for c in sad) - sum(U(c) for c in mins)
    print("  %-16s minima %d saddles %d  int log|C nu| d nu = %.6f   identity: %.6f   lower bound (3.9): %.6f"
          % (name, len(mins), len(sad), I, rhs, m * np.log(m) - m - umin))
