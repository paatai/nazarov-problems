# Curated by Paata Ivanisvili
"""Hostile audit A of N148: the optional refinement S(Lambda) <= C + C*beta*loglog(C/|E|), beta = sup_n min(lambda_n,Lambda,n)/n (Section 7 of the audit).
1. The growth rules (G1)-(G3), iterated in logarithms with qb_k<=beta: the sum of qb_k until the arc covers the circle against 17000+14*beta*loglog(12/kappa).
2. The example lambda_n=beta*n, f=cos^{2 n_0}(x/2): S(Lambda)>=beta*loglog(1/delta).
Evidence only; the proof is in the audit."""
import random
from math import log, pi, exp, ceil

random.seed(5)
l66, lc1 = log(66), log(1 / 5400)


def total(qs, lk):
    """lk = log(1/kappa); qs is a generator of qb_k from the top level down; returns the sum until G >= 2 pi"""
    lc2 = -2 * lk - log(400) - log(log(12) + lk)
    lG, s, big = None, 0.0, log(2 * pi)
    for q in qs:
        lq = log(q)
        if lG is not None:
            if lG <= lc1 + lq:
                lG = 0.25 * (lq - l66) + 0.75 * lG
            else:
                lG = log(exp(lG) + 2 * q / 5400)
        lG = lc2 + lq if lG is None else max(lG, lc2 + lq)
        s += q
        if lG >= big:
            return s
    return None


worst = 0
for beta in (1.0, 0.1, 0.01, 0.001):
    row = []
    for lk in (1.0, 50.0, 1e4, 1e8, 1e40, 1e200):
        ll = log(log(12) + lk)
        for kind in ("const", "random"):
            gen = (beta if kind == "const" else beta * 10 ** random.uniform(-2, 0) for _ in range(40_000_000))
            if kind == "random" and beta < 0.01:
                continue
            s = total(gen, lk)
            worst = max(worst, s / (17000 + 14 * beta * ll))
            if kind == "const":
                row.append(round(s, 2))
    print("beta=%g: sums for log(1/kappa)=1,50,1e4,1e8,1e40,1e200:" % beta, row)
print("max of sum/(17000+14 beta loglog) =", round(worst, 4), "(must be <=1)")

for beta in (1.0, 0.3, 0.05):
    n0 = ceil(5 / beta)
    for lid in (log(13), 10.0, 1e3, 1e5):
        Lam = 2 * n0 * (log(2) + lid)
        top = 1_000_000
        S = sum(min(beta * n, Lam) / n**2 for n in range(n0, top))
        S += beta * log(Lam / (beta * top)) if Lam > beta * top else Lam / top      # lower bounds for the sum over n >= top
        assert S >= beta * log(lid), (beta, lid, S)
print("example lambda_n=beta n: S(Lambda)>=beta loglog(1/delta): ok")
