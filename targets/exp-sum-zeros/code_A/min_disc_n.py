"""rho_n = inf radius of a disc containing n zeros of some p in E_n (|lambda| <= 1)  (case l = 1 of (P); Hayman: >= 0.025).
For a spectrum Lambda (normalised to minimal enclosing radius 1) and a shape s in C^n, t -> Phi_Lambda(t s) is entire and its
smallest zero t_0 gives n zeros t_0 s of one p; the objective is |t_0| * MEC(s).  Taylor coefficients of
det[e^{i lam_k t s_j}] / t^{n(n-1)/2} via Cauchy-Binet over strictly decreasing exponent tuples.  Nelder-Mead, random starts.
Upper bounds only (best configuration found)."""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(7)


def tuples(n, M):
    out = []
    for a in itertools.combinations(range(M + 1), n):
        if sum(a) <= M + n * (n - 1) // 2:
            out.append(sorted(a, reverse=True))
    return np.array(out)


def mec(z):
    z = np.asarray(z)
    best = np.inf
    pts = list(z)
    for i, j in itertools.combinations(range(len(pts)), 2):
        c = (pts[i] + pts[j]) / 2
        r = np.abs(z - c).max()
        best = min(best, r)
    for i, j, k in itertools.combinations(range(len(pts)), 3):
        a, b, c = pts[i], pts[j], pts[k]
        d = 2 * (a.real * (b.imag - c.imag) + b.real * (c.imag - a.imag) + c.real * (a.imag - b.imag))
        if abs(d) < 1e-14:
            continue
        ux = ((abs(a) ** 2) * (b.imag - c.imag) + (abs(b) ** 2) * (c.imag - a.imag) + (abs(c) ** 2) * (a.imag - b.imag)) / d
        uy = ((abs(a) ** 2) * (c.real - b.real) + (abs(b) ** 2) * (a.real - c.real) + (abs(c) ** 2) * (b.real - a.real)) / d
        cc = complex(ux, uy)
        best = min(best, np.abs(z - cc).max() * (1 + 1e-12))
    return best


class Phi:
    def __init__(self, n, M):
        self.n = n
        self.A = tuples(n, M)
        self.N0 = n * (n - 1) // 2
        self.deg = self.A.sum(1) - self.N0
        self.D = self.deg.max()
        self.logfac = np.array([sum(math.lgamma(x + 1) for x in a) for a in self.A])

    def coeffs(self, lam, s):
        S = s[None, :, None] ** self.A[:, None, :]
        L = lam[None, :, None] ** self.A[:, None, :]
        w = np.linalg.det(S) * np.linalg.det(L) * (1j) ** self.A.sum(1) * np.exp(-self.logfac)
        G = np.zeros(self.D + 1, complex)
        np.add.at(G, self.deg, w)
        return G

    def t0(self, lam, s):
        G = self.coeffs(lam, s)
        G = G / G[0]
        r = np.roots(G[::-1])
        return np.abs(r).min() if len(r) else np.inf


def mindist(z):
    return min(abs(a - b) for a, b in itertools.combinations(z, 2))


def objective(v, ph, n, ph_check=None):
    lam = v[:n] + 1j * v[n:2 * n]
    s = v[2 * n:3 * n] + 1j * v[3 * n:]
    lam = lam - lam.mean(); s = s - s.mean()
    ml, ms = mec(lam), mec(s)
    if ml < 1e-6 or ms < 1e-6:
        return 1e6
    lam = lam / ml; s = s / ms
    if mindist(lam) < 0.05 or mindist(s) < 0.05:
        return 10.0
    t = ph.t0(lam, s)
    if ph_check is not None:
        t2 = ph_check.t0(lam, s)
        if abs(t - t2) > 1e-6 * max(1.0, t2):
            return 10.0
    return t


if __name__ == "__main__":
    for n in [int(x) for x in sys.argv[1:]] or [2, 3, 4]:
        ph = Phi(n, 36 if n <= 3 else 32)
        ph1 = Phi(n, 44 if n <= 3 else 38)
        ph2 = Phi(n, 56 if n <= 3 else 48)
        best = (np.inf, None)
        for start in range(10 if n <= 3 else 6):
            v0 = rng.normal(size=4 * n)
            res = minimize(objective, v0, args=(ph, n, ph1), method="Nelder-Mead",
                           options={"maxiter": 1500, "xatol": 1e-6, "fatol": 1e-8})
            if res.fun < best[0]:
                best = (res.fun, res.x)
        v = best[1]
        chk = objective(v, ph2, n)
        lam = v[:n] + 1j * v[n:2 * n]; lam = lam - lam.mean(); lam = lam / mec(lam)
        s = v[2 * n:3 * n] + 1j * v[3 * n:]; s = s - s.mean(); s = s / mec(s)
        print("n=%d rho_n <= %.5f (check with more terms %.5f; min distances %.3f %.3f)"
              % (n, best[0], chk, mindist(lam), mindist(s)))
        print("   spectrum", np.round(lam, 4))
        print("   shape   ", np.round(s, 4), flush=True)
