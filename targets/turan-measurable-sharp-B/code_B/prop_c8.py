# Curated by Paata Ivanisvili
# Check of Proposition C8: log|l(-X)| <= int log|l| dmu + sum_k [log(X+t_k) - int log|t-t_k| dmu] + (1/2) log m + C,
# mu = uniform measure on [0,1]; equivalently  mean of log|phi| over [0,1] is not much smaller than log|phi(-X)|.
import sys, random
from flint import arb, acb, ctx
from hciz_check_lib import coeffs
ctx.prec = 900
random.seed(7)
def phi(lam, c, zeros, t):
    v = acb(0)
    for j in range(len(lam)):
        v += c[j] * (acb(0, 1) * lam[j] * arb(t)).exp()
    L = float(abs(v).log().mid())
    for z in zeros:
        L -= float(abs(arb(t) - z).log().mid())
    return L
for n in (8, 14):
    m = n - 1
    for kappa in (0.1, 0.3, 1.0):
        for kind in ("random", "two clusters"):
            lam = sorted(random.uniform(-0.5, 0.5) for _ in range(n)) if kind == "random" else [-0.5 + 1e-3 * j for j in range(n // 2)] + [0.5 - 1e-3 * j for j in range(n - n // 2)]
            mean = sum(lam) / n
            lam = [x - mean for x in lam]
            w = max(lam) - min(lam)
            lam = [arb(x) * kappa * m / w for x in lam]
            zeros = [arb(random.random()) for _ in range(m)]
            c = coeffs(lam, zeros)
            P = [phi(lam, c, zeros, (k + 0.5) / 40) for k in range(40)]
            avg = sum(P) / len(P)
            print(n, kappa, kind, " ".join("X=%g: %.3f" % (X, (phi(lam, c, zeros, -X) - avg) / m) for X in (3, 10, 40, 200, 2000)), flush=True)
