# Curated by Paata Ivanisvili
"""int_I|u|^2/n and int_I|v| for L = 2^k, b = alpha/k, n = ceil(k/alpha^2), from |h| = |D_n(y)||E(tau)|.
With y = m+s, tau = (y-b/2)/P one has |sin(pi L tau)| = |sin pi(s - b/2 - (r-b)tau)| exactly, so there is no
cancellation for large L.  m <= m0 is summed exactly, the rest is a Gauss-Legendre integral in log m."""
import math
import sys
import numpy as np

gx, gw = np.polynomial.legendre.leggauss(6)
hx, hw = np.polynomial.legendre.leggauss(12)


def panels(edges, x=gx, w=gw):
    e = np.asarray(edges, float)
    a, d = e[:-1, None], np.diff(e)[:, None]
    return (a + d * (x + 1) / 2).ravel(), (d * w / 2).ravel()


def snodes(n):
    near = np.arange(0, 41) / (2 * n)
    near = near[near < .5]
    if near[-1] < .5 and len(near) == 41:
        far = np.geomspace(near[-1], .5, 60)
        x, w = panels(np.concatenate([near, far[1:]]))
        cutoff = near[-1]
    else:
        x, w = panels(np.concatenate([near, [.5]]))
        cutoff = 1
    sn = np.sin(np.pi * n * x) ** 4
    sn[x > cutoff] = 3 / 8                                   # mean value in the far tail
    D = sn / np.sin(np.pi * x) ** 4 / n**3
    return np.concatenate([-x[::-1], x]), np.concatenate([w[::-1], w]), np.concatenate([D[::-1], D])


def mnodes(top, m0=600):
    """nodes and weights for the sum over 1 <= m <= top"""
    if top <= m0:
        return np.arange(1, top + 1, dtype=float), np.ones(int(top))
    lo, hi = m0 + .5, top + .5
    oct_ = max(1, math.ceil(math.log2(hi / lo)))
    x, w = panels(np.linspace(math.log(lo), math.log(hi), oct_ + 1), hx, hw)
    return np.concatenate([np.arange(1., m0 + 1), np.exp(x)]), np.concatenate([np.ones(m0), w * np.exp(x)])


def ints(L, r, n, b):
    """(int_I|u|^2, int_I|v|, part of int_I|v| from the two end pieces of length 1/(2P))"""
    P = L + r - b
    s, w, D = snodes(n)
    cut = r * math.pi / 2
    def both(m, wm):
        tau = (m[:, None] + s - b / 2) / P
        Pt = m[:, None] + s - b / 2
        ok = (Pt >= 0) & (Pt <= P / 2 * (1 + 1e-14))
        t = np.where(ok, tau, .25)
        aE = np.abs(np.sin(np.pi * (s - b / 2 - (r - b) * t))) / np.sin(np.pi * t)
        aE = np.minimum(aE, L)
        U = (D * np.minimum(aE, cut)) ** 2 * ok
        V = D * np.maximum(aE - cut, 0) * ok / P
        return ((U @ w) * (wm / P)).sum(), ((V @ w) * wm).sum()
    # m = 0: y from b/2 to 1/2; own nodes, because the integrand starts at y = b/2 inside the first panels
    u2 = v1 = 0.
    e = np.concatenate([[b / 2], b / 2 + np.arange(1, 400) / (8. * n), [.5]])
    e = e[e <= .5]
    y0, w0 = panels(e)
    D0 = np.sin(np.pi * n * y0) ** 4 / np.sin(np.pi * y0) ** 4 / n**3
    t0 = (y0 - b / 2) / P
    aE0 = np.minimum(np.abs(np.sin(np.pi * (y0 - b / 2 - (r - b) * t0))) / np.sin(np.pi * t0), L)
    u0 = ((D0 * np.minimum(aE0, cut)) ** 2 * w0).sum() / P
    v0 = (D0 * np.maximum(aE0 - cut, 0) * w0).sum() / P
    top = L // 2 + r // 2 + 1
    m, wm = mnodes(top)
    for a in range(0, len(m), 400):
        du, dv = both(m[a:a + 400], wm[a:a + 400])
        u2 += du; v1 += dv
    return 2 * (u2 + u0), 2 * (v1 + v0), 2 * v0


if __name__ == "__main__":
    print("comparison with the direct sums of check_block.py: (64,2,12,1/6) ->", ["%.4f" % x for x in ints(64, 2, 12, 1 / 6)],
          " (32,3,10,1/5) ->", ["%.4f" % x for x in ints(32, 3, 10, .2)])
    for r in (1, 2, 3, 8):
        for al in (.5, .25, .125):
            row = []
            for k in (4, 6, 10, 20, 40, 100, 300, 900):
                L, b, n = 2**k, al / k, math.ceil(k / al**2)
                if L < r:
                    continue
                u2, v, e = ints(L, r, n, b)
                bd = 9 * ((b + 1 / n) * math.log(L + r) + (n * b) ** -3)
                assert u2 <= 4 * r * r * n and v <= bd
                row.append("k=%d: %.3f %.4f (%.2f)" % (k, u2 / n, v, v / al))
            print("r=%d alpha=%-5s int|u|^2/n, int|v| (int|v|/alpha):  " % (r, al) + " | ".join(row))
            sys.stdout.flush()
