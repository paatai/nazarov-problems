# Explicit finite-r versions of the two bounds proved in the report.
#   ub_tail(r,N) >= log P{n(r)>=N} (N>r^2)  or  log P{n(r)<=N} (N<r^2)   [Propositions 1-3]
#   lb_point(r,N) <= log P{n(r)=N}                                          [Rouche, Proposition 4]
# Both hold for every r and N (no limit), so they squeeze the truth; the normalized
# values must converge to -(2/3)d^3 for N = r^2 +- d r^a, every 1<a<2.
import sys
import numpy as np
from scipy.special import gammaln
from scipy.optimize import brentq, minimize_scalar


def logb2(r, kmax):
    k = np.arange(0, kmax + 1, dtype=np.float64)
    return k * 2 * np.log(r) - gammaln(k + 1)


def kmax_for(r, N):
    R = r * r
    return int(max(R, N) + 40 * np.sqrt(max(R, N)) + 60)


def log_lams(lb, m):
    """log eigenvalues of the circulant covariance: lam_s = m * sum_{k=s mod m} b_k^2 (log-sum-exp)."""
    A = np.concatenate([lb, np.full((-len(lb)) % m, -np.inf)]).reshape(-1, m)
    top = A.max(axis=0)
    return top + np.log(np.exp(A - top).sum(axis=0)) + np.log(m)


def ub_low_U(r, u, lb, m):
    """log of the bound for P{U(r)<=u} with m points, optimized over eta in (0,2)."""
    ll = log_lams(lb, m)
    s, M = ll.sum(), ll.max()
    f = lambda t: (2 - np.exp(t)) * m * u - s + m * (np.exp(t) / 2 * M + gammaln(np.exp(t) / 2))
    o = minimize_scalar(f, bounds=(-14, np.log(2.0)), method="bounded")
    return o.fun


def ub_tail(r, N, B=None):
    R = r * r
    lb = logb2(r, kmax_for(r, N))
    base = N / 2 + (N / 2 * np.log(R / N) if N > 0 else 0.0)
    X = abs(N - R)
    best = (np.inf, None)
    Bs = [B] if B is not None else np.arange(0.9, 3.6 + np.log(max(r, 1)), 0.15)
    for Bv in Bs:
        u = base + Bv
        g = lambda m: ub_low_U(r, u, lb, max(1, int(round(m))))
        lo, hi = 1, max(4, 3 * X + 4)
        ms = np.unique(np.round(np.geomspace(1, hi, 14)).astype(int))
        vals = [g(m) for m in ms]
        i = int(np.argmin(vals))
        a, b = ms[max(0, i - 1)], ms[min(len(ms) - 1, i + 1)]
        while b - a > 2:  # integer ternary search
            m1, m2 = a + (b - a) // 3, b - (b - a) // 3
            if g(m1) < g(m2):
                b = m2
            else:
                a = m1
        v, m = min((g(m), m) for m in range(a, b + 1))
        w = 1 - np.exp(2 * Bv) / 2
        tot = np.logaddexp(v, w)
        if tot < best[0]:
            best = (tot, (m, Bv))
    return best


def lb_point(r, N):
    """max of -t + sum log(1-exp(-y_k^2)) subject to sum_{k!=N} (b_k/b_N) y_k <= sqrt(t)."""
    lb = logb2(r, kmax_for(r, N))
    c = np.exp(0.5 * (lb - lb[N]))
    c = np.delete(c, N)

    def y_of(mu):  # solve y/(exp(y^2)-1) = mu*c , decreasing in y
        a = mu * c
        lo, hi = np.zeros_like(a), np.full_like(a, 30.0)
        for _ in range(70):
            mid = (lo + hi) / 2
            val = np.where(mid**2 > 700, 0.0, mid / np.expm1(np.minimum(mid**2, 700)))
            big = val > a
            lo, hi = np.where(big, mid, lo), np.where(big, hi, mid)
        return (lo + hi) / 2

    def value(t):
        f = lambda lm: np.log(np.sum(c * y_of(np.exp(lm)))) - 0.5 * np.log(t)
        lm = brentq(f, -40, 60, xtol=1e-9)
        y = y_of(np.exp(lm)) * (1 - 1e-7)
        return -t + np.sum(np.log(-np.expm1(-(y**2))))

    ts = np.geomspace(0.05, 40 + 4 * abs(N - r * r), 18)
    v = [value(t) for t in ts]
    i = int(np.argmax(v))
    o = minimize_scalar(lambda lt: -value(np.exp(lt)), bounds=(np.log(ts[max(0, i - 1)]), np.log(ts[min(len(ts) - 1, i + 1)])), method="bounded", options=dict(xatol=1e-3))
    return max(v[i], -o.fun)


def S(r, N):
    lb = logb2(r, kmax_for(r, N))
    d = lb - lb[N]
    return d[d > 0].sum()


if __name__ == "__main__":
    print("small r: explicit bounds (natural log); S_r(N)=sum_k (log b_k^2-log b_N^2)_+")
    for r, Ns in [(2.0, [0, 1, 8, 10, 14]), (3.0, [0, 3, 15, 18, 22]), (4.0, [4, 8, 24, 28, 32]), (6.0, [18, 24, 48, 54, 60])]:
        for N in Ns:
            u, (m, B) = ub_tail(r, N)
            print("  r=%g N=%3d  X=%+4d   LB(point)=%9.3f   UB(tail)=%9.3f (m=%d,B=%.2f)   -S=%9.3f" % (r, N, N - r * r, lb_point(r, N), u, m, B, -S(r, N)))
        sys.stdout.flush()
