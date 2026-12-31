# Curated by Paata Ivanisvili
# Audit test 6: exponential growth rate for large n, in the regime where only the classical bound 2e was known before:
# spread*|I| = kappa*(n-1) with kappa ~ 1 and ratio r = |I|/|J| > 2  (J=[-1,1], I=[-1,R], r=(R+1)/2).
# Printed: rate = (1/(2N)) log K(lam,R) - arcosh R, N=n-1, for frequencies N/(R+1)*kappa*nu_j with several fixed distributions nu.
# Theorem: rate <= C log(n)/n.  Certified ball arithmetic.
import math
import random
import sys
from flint import ctx, arb
from extremal import K_certified, Kpoly, E

print("Curated by Paata Ivanisvili")
print("Audit test 6: growth rates (1/2N) log K - arcosh R for large n")
random.seed(6)

KAPPA = (0.03, 0.3, 1, 3, 10)


def dists(n):
    N = n - 1
    d = [
        ("equally spaced", [j / N for j in range(n)]),
        ("arcsine", [0.5 - 0.5 * math.cos(math.pi * (j + .5) / n) for j in range(n)]),
        ("two clusters 1/2+1/2", [(j % 2) + 1e-4 * j / N for j in range(n)]),
        ("two clusters 9/10+1/10", [(1.0 if j % 10 == 9 else 0.0) + 1e-4 * j / N for j in range(n)]),
        ("upper half disc", [0.0] + [complex(.5 + .5 * math.sqrt(random.random()) * math.cos(t), .5 * math.sqrt(random.random()) * math.sin(t))
                                     for t in [math.pi * random.random() for _ in range(n - 1)]]),
        ("vertical segment", [complex(0, j / N) for j in range(n)]),
    ]
    return d


for R in (3.0, 9.0, 99.0):
    for n in ((10, 20, 40, 70) if R == 9.0 else (10, 20, 40)):
        N = n - 1
        ctx.prec = 4000
        base = Kpoly(n, arb(R))
        ctx.prec = 300
        Ev = E(arb(R))
        print("R=%g (r=%g) n=%d: classical upper rates: log(2e r)-arcosh R = %+.4f;  polynomials: %+.5f" %
              (R, (R + 1) / 2, n, math.log(math.e * (R + 1)) - float(Ev), float(base.log() / (2 * N) - Ev)))
        for name, nu in (dists(n) if n < 70 else dists(n)[:3]):
            row = []
            for kap in KAPPA:
                lam = [complex(z) * kap * N / (R + 1) for z in nu]
                val = K_certified(lam, arb(R), start=1024 if n > 30 else 384, tol='1e-6')
                ctx.prec = 300
                row.append(float(val.log() / (2 * N) - Ev))
            print("    %-24s " % name + " ".join("k=%g:%+.4f" % (k, x) for k, x in zip(KAPPA, row)))
            sys.stdout.flush()
print("done")
