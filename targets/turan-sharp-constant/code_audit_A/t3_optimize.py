# Curated by Paata Ivanisvili
# Audit test 3: search for frequencies in the closed upper half-plane that beat the polynomials.
# Maximise log K(lam,R) - log Kpoly(n,R) over lam_1,...,lam_n (one real, the others alpha_j + i|b_j|) by Nelder-Mead
# from random starts on many scales.  Every accepted value is recomputed with a certified enclosure.
# Two searches: (A) free search;  (B) search restricted to sets whose diameter is >= dmin (penalised), to see whether
# there is any competitor away from the confluent limit.
import sys
import math
import random
import numpy as np
from scipy.optimize import minimize
from flint import ctx, arb
from extremal import K_certified, Kpoly

print("Curated by Paata Ivanisvili")
print("Audit test 3: optimisation over the frequencies (closed upper half-plane)")
rng = np.random.default_rng(2026)

NS = [int(a) for a in sys.argv[1:]] or [2, 3, 4, 5, 6]


def lam_of(x, n, cplx):
    if cplx:
        a = np.concatenate(([0.0], x[:n - 1]))
        b = np.concatenate(([0.0], np.abs(x[n - 1:])))
        return [complex(a[j], b[j]) for j in range(n)]
    return [0.0] + [float(t) for t in x]


def diameter(lam):
    return max(abs(complex(p) - complex(q)) for p in lam for q in lam)


for n in NS:
    for Rs in ("1", "1+1/n^2", "1.05", "2", "50"):
        ctx.prec = 512
        R = arb((1 + arb(1) / n ** 2).mid()) if "n^2" in Rs else arb(arb(Rs).mid())
        Rf = float(R)
        ctx.prec = 512 + 100 * n
        base = Kpoly(n, R)

        def value(lam):
            gap = min(abs(complex(lam[i]) - complex(lam[j])) for i in range(n) for j in range(i))
            if gap < 1e-7 / Rf:
                return None
            v = K_certified(lam, R, tol='1e-13')
            ctx.prec = 512
            return float((v / base).log()) / 2      # log q

        res = {}
        for cplx in (False, True):
            for mode in ("free", "away"):
                best = (-1e9, None)
                starts = 6 if n <= 4 else 4
                for tr in range(starts):
                    sc = 10 ** rng.uniform(-0.5, 1.2) / (Rf if rng.random() < .5 else 1)
                    x0 = rng.uniform(-1, 1, size=(n - 1) * (2 if cplx else 1)) * sc * (1 if n < 5 else n / 4)
                    dmin = 2.0 / Rf

                    def f(x):
                        lam = lam_of(x, n, cplx)
                        if max(abs(complex(z)) for z in lam) > 400:
                            return 1e3
                        pen = 0.0
                        if mode == "away":
                            d = diameter(lam)
                            if d < dmin:
                                pen = 10 * (dmin / max(d, 1e-9) - 1) ** 2 + 1e-3 * (dmin / max(d, 1e-9) - 1)
                        q = value(lam)
                        if q is None:
                            return 1e3
                        return -q + pen
                    r = minimize(f, x0, method='Nelder-Mead',
                                 options=dict(maxiter=100 + 60 * len(x0), xatol=1e-5 * sc, fatol=1e-11))
                    lam = lam_of(r.x, n, cplx)
                    q = value(lam)
                    if q is not None and (mode == "free" or diameter(lam) >= 0.98 * dmin) and q > best[0]:
                        best = (q, lam)
                res[(cplx, mode)] = best
        out = "n=%d R=%-8s" % (n, Rs)
        for cplx in (False, True):
            for mode in ("free", "away"):
                q, lam = res[(cplx, mode)]
                out += " | %s,%s: q-1=%+.2e diam*R=%.3g" % ("complex" if cplx else "real", mode, math.expm1(q) if q > -1e8 else float('nan'),
                                                          diameter(lam) * Rf if lam else float('nan'))
        print(out)
        sys.stdout.flush()
print("done")
