"""Curated by Paata Ivanisvili

Audit A2, Lemma 7 and Lemma 9 (evidence only): the global solution without power series. g(z) = A log z + h(z^2), h a polynomial in Chebyshev form on
[0, X], X = S_max^2; the equation Var_t g(St) = 1/(1-S^2) is solved by collocation in S^2 and Newton's method.
 1. d = 3,...,6 (and 7, 8, 10, 13 for information): residual at points that are not collocation points, min of W, of W^2 - q_2 (d = 4, 5, 6), of G = theta g (d = 3).
 2. Why the series of Lemma 6 diverges before |z| = 1 for d = 5, 6: W(z) has a zero for real z^2 = -x_0, x_0 < 1; there the square root has a branch point.
"""
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.special import roots_jacobi, psi, polygamma


def solve(d, Smax=0.95, n=60, nq=400):
    m = (d - 4) / 2
    u, wq = roots_jacobi(nq, m, -0.5); r = (1 + u) / 2; wq = wq / wq.sum()          # r = t^2 ~ Beta(1/2, m+1)
    A = 1 / np.sqrt((polygamma(1, 0.5) - polygamma(1, (d - 1) / 2)) / 4); L = (psi(0.5) - psi((d - 1) / 2)) / 2
    X = Smax ** 2; x = X * (1 - np.cos(np.pi * (np.arange(n) + 0.5) / n)) / 2
    Tm = np.array([Ch.chebvander(2 * xi * r / X - 1, n - 1) for xi in x])            # (S, t, j)
    # log t has a singularity at t = 0: Cov(log t, T_j(S^2 t^2)) from moments by a finer rule: substitute t^2 = r, use integration by parts free rule
    mean = np.einsum("t,stj->sj", wq, Tm); C2 = np.einsum("t,stj,stk->sjk", wq, Tm, Tm) - mean[:, :, None] * mean[:, None, :]
    # exact covariances with log t through moments: T_j(2 x r / X - 1) as power series is unstable; use a graded rule in t
    g, wg = np.polynomial.legendre.leggauss(30); ed = np.concatenate([[0], 2.0 ** np.arange(-40, 1)]) * (np.pi / 2); a = np.concatenate([(p + q) / 2 + (q - p) / 2 * g for p, q in zip(ed, ed[1:])]); wa = np.concatenate([(q - p) / 2 * wg for p, q in zip(ed, ed[1:])])
    w2 = wa * np.cos(a) ** (d - 3); w2 /= w2.sum(); t = np.sin(a); lt = np.log(t)
    cl = np.array([np.einsum("t,tj->j", w2 * (lt - w2 @ lt), Ch.chebvander(2 * xi * t ** 2 / X - 1, n - 1)) for xi in x])
    q = 1 / (1 - x); c = np.zeros(n)
    rho = lambda c: 1 + 2 * A * cl @ c + np.einsum("j,sjk,k->s", c, C2, c) - q
    # continuation in the right side; the constant in h is irrelevant: pin h(0) = 0
    for lam in np.concatenate([np.linspace(0.02, 1, 50), [1, 1, 1]]):
        for _ in range(4 if lam == 1 else 2):
            R = rho(c) + (1 - lam) * (q - 1); J = 2 * A * cl + 2 * np.einsum("sjk,k->sj", C2, c)
            J2 = np.vstack([J, Ch.chebvander(np.array([-1.0]), n - 1)]); c = c - np.linalg.lstsq(J2, np.append(R, Ch.chebval(-1, c)), rcond=1e-14)[0]
    def var(S):
        v = A * lt + Ch.chebval(2 * S * S * t ** 2 / X - 1, c); mu = w2 @ v; return w2 @ (v - mu) ** 2
    Sg = np.linspace(0.03, Smax * 0.999, 80)
    res = max(abs(var(S) * (1 - S * S) - 1) for S in Sg)
    h = lambda S: Ch.chebval(2 * S * S / X - 1, c); dh = Ch.chebder(c)
    W = np.array([h(S) - w2 @ Ch.chebval(2 * S * S * t ** 2 / X - 1, c) - A * L for S in Sg])
    G = np.array([A + 2 * S * S * (2 / X) * Ch.chebval(2 * S * S / X - 1, dh) for S in Sg]); v = np.array([w2 @ (A + 2 * (S * t) ** 2 * (2 / X) * Ch.chebval(2 * (S * t) ** 2 / X - 1, dh)) for S in Sg])
    mu = np.cumprod(np.concatenate([[1.0], (2 * np.arange(1, 4000) - 1) / (2 * np.arange(1, 4000) + d - 3)])); q2 = np.array([np.sum(S ** (2 * np.arange(4000)) / mu) for S in Sg])
    return dict(A=A, res=res, W=W, G=G, v=v, q2=q2, S=Sg, c=c, X=X)


if __name__ == "__main__":
    for d in (3, 4, 5, 6, 7, 8, 10, 13):
        s = solve(d); q = 1 / (1 - s["S"] ** 2)
        line = f"d={d:2d}: 0.03 <= S <= 0.949: residual {s['res']:.1e}, min W = {s['W'].min():.4f}, min G = {s['G'].min():.4f}, min (W^2 - q_2) = {(s['W'] ** 2 - s['q2']).min():.4f}"
        if d == 5: line += f", min (4(q + theta q/2) - v^2) = {(4 * (q + s['S'] ** 2 * q * q) - s['v'] ** 2).min():.3f}"
        if d == 6: line += f", max |W^2 - q_2 - 2v^2/3| / W^2 = {abs((s['W'] ** 2 - s['q2'] - 2 * s['v'] ** 2 / 3) / s['W'] ** 2).max():.1e}"
        print(line)
    from limit_equation import series
    from mpmath import mp, mpf, findroot
    for d in (3, 4, 5, 6):
        A, a, mu, L0 = series(d, 420); mp.dps = 60
        Wf = lambda x: -A * L0 + sum((1 - mu[k]) * a[k] * (-x) ** k for k in range(1, 421))
        vals = [(float(x), float(Wf(mpf(x)))) for x in ("0.3", "0.5", "0.58", "0.61")]
        r = float(a[420] / a[419]); print(f"d={d}: W at z^2 = -x: {[(x, round(w, 4)) for x, w in vals]}; ratio of the last coefficients {r:.4f}, 1/|ratio| = {1 / abs(r):.4f}")
