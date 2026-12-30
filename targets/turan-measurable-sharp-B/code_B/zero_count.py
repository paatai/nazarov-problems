# Curated by Paata Ivanisvili
# Check of Proposition C5: number of zeros in |z - 1/2| <= r of p in H_Lambda (spread kappa*m) vanishing at m points of [0,1].
import sys, random, math
from flint import arb, acb, acb_mat, ctx
from hciz_check_lib import coeffs
ctx.prec = 700
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 5)

def winding(lam, c, r, N):
    tot = 0.0
    prev = None
    for k in range(N + 1):
        th = 2 * math.pi * k / N
        z = acb(0.5 + r * math.cos(th), r * math.sin(th))
        v = acb(0)
        for j in range(len(lam)):
            v += c[j] * (acb(0, 1) * lam[j] * z).exp()
        a = float(v.arg().mid())
        if prev is not None:
            d = a - prev
            while d > math.pi: d -= 2 * math.pi
            while d < -math.pi: d += 2 * math.pi
            tot += d
        prev = a
    return tot / (2 * math.pi)

for n in (8, 14):
    m = n - 1
    for kappa in (0.5, 1.0, 2.0, 4.0):
        for kind in ("random", "two clusters", "progression"):
            if kind == "random":
                lam = sorted(random.uniform(-0.5, 0.5) for _ in range(n))
            elif kind == "two clusters":
                lam = [-0.5 + 1e-3 * j for j in range(n // 2)] + [0.5 - 1e-3 * j for j in range(n - n // 2)]
            else:
                lam = [j / m - 0.5 for j in range(n)]
            mean = sum(lam) / n
            lam = [x - mean for x in lam]
            w = max(lam) - min(lam)
            lam = [arb(x) * kappa * m / w for x in lam]
            zeros = [arb(random.random()) for _ in range(m)]
            c = coeffs(lam, zeros)
            out = [round(winding(lam, c, r, 60 * n), 2) for r in (1.0, 1.0 / kappa + 0.6, 2.0 / kappa + 0.6)]
            print(n, "kappa", kappa, kind, "m =", m, "zeros in radius 1, 1/k+.6, 2/k+.6:", out, flush=True)
