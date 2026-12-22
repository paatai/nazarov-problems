# Curated by Paata Ivanisvili
# Theorem 2 numerically: partial sums of the local terms h_n (double precision), averaged over windows [n,1.2n].
# Expected: slope kappa_0/2 in log n for J, slope 0 for J'.
import numpy as np


def Phi_c(A):                                   # A = coefficients, increasing powers; moments of the semicircle
    from math import comb
    mom = lambda k: 2 * comb(k, k // 2) / (k // 2 + 1) if k % 2 == 0 else 0.0
    d = np.zeros(len(A) + 1)
    for i, a in enumerate(A):
        d[i + 1] += a
        for j in range(i):
            d[j] -= a * mom(i - 1 - j)
    return np.concatenate([[0.0], d / np.arange(1, len(d) + 1)]), sum(a * mom(i) for i, a in enumerate(A))


def local_terms(p, q, A):                       # p[n], q[n], n = 0..M-1 (p[0] unused); returns h_n away from the ends
    P, c = Phi_c(A)
    M = len(q)

    def times(B):                               # (J B)_{n,n+o}
        out = {}
        for o, b in B.items():
            for s in (-1, 0, 1):                # row n of J: columns n-1, n, n+1
                r = np.zeros(M)
                if s == 0:
                    r = q * b
                elif s == 1:
                    r[:-1] = p[1:] * b[1:]
                else:
                    r[1:] = p[1:] * b[:-1]
                out[o + s] = out.get(o + s, 0) + r
        return out
    B, F = {0: np.ones(M)}, {0: 1.0}
    h = np.zeros(M)
    for k in range(1, len(P)):
        B = times(B)
        F = {o: F.get(o - 1, 0) + F.get(o + 1, 0) for o in range(-k, k + 1)}
        h += P[k] * (B[0] - F.get(0, 0))
    h[1:-1] -= c / 2 * np.log(p[1:-1] * p[2:])
    return h


def coeffs(x):
    n = len(x) // 2
    return 1 + x[0:2 * n:2] / 2, x[1:2 * n:2]


if __name__ == "__main__":
    M = 2**20
    j = np.arange(2 * M, dtype=float)
    rho = (j + 1)**-0.25
    for x0, tau, extra in ((1.2, 0.0, []), (0.0, np.pi / 4, []), (-0.7, 0.0, [2.0, 2.0])):
        A = np.poly1d([1.0])
        for r in [x0] * 4 + extra:
            A = A * np.poly1d([1.0, -r])
        A = A.c[::-1]
        ev = lambda y: np.polyval(A[::-1], y)
        th = np.arccos(x0 / 2)
        ct, tt = 1 / np.tan(th / 2)**2, np.tan(th / 2)**2
        per = np.arange(200000, dtype=float)
        osc = lambda k: (ct + (-1.0)**k * tt) * (1 - np.cos(2 * th * k + 2 * tau)) / 16
        f = np.array([np.mean(osc(per) * np.exp(-1j * w * per)) for w in (0, np.pi, 2 * th, -2 * th, np.pi + 2 * th, np.pi - 2 * th)])
        fr = np.array([0, np.pi, 2 * th, -2 * th, np.pi + 2 * th, np.pi - 2 * th])
        keep = [i for i in range(6) if all(abs(np.exp(1j * fr[i]) - np.exp(1j * fr[k])) > 1e-9 for k in range(i))]
        kappa0 = sum(ev(2 * np.cos(fr[i])) * abs(f[i])**2 for i in keep)
        x = rho * np.cos(th * j + tau)
        x[0] = 0
        al = rho * np.sin(th * (j + 2) + tau) / (2 * np.sin(th))
        al[:8] = 0
        a = lambda s: np.concatenate([np.zeros(-s), al[:s]]) if s < 0 else (al if s == 0 else None)
        xp = np.zeros(2 * M)
        e, o = np.arange(4, 2 * M, 2), np.arange(5, 2 * M, 2)
        xp[e] = 2 * np.sqrt((1 - al[e - 3]) * (1 - al[e - 2]**2) * (1 + al[e - 1])) - 2
        xp[o] = (1 - al[o - 2]) * al[o - 1] - (1 + al[o - 2]) * al[o - 3]
        res = []
        for y in (x, xp):
            p, q = coeffs(y)
            S = np.cumsum(local_terms(p, q, A)[20:-20])
            mean = [S[n:int(1.2 * n)].mean() for n in (2**12, 2**14, 2**16, 2**18, 2**19)]
            res.append([(b - a_) / np.log(r) for a_, b, r in zip(mean, mean[1:], (4, 4, 4, 2))])
        print("x0=%g, other zeros %s: kappa_0/2 = %.5f; slopes for J: %s; slopes for J': %s" % (
            x0, extra, kappa0 / 2, np.round(res[0], 5), np.round(res[1], 5)))
