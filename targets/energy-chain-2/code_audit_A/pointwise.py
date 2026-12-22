# Curated by Paata Ivanisvili
"""Lemma 8.1 of constructor_A.md, tested directly from the definition (8.2) in 500-bit ball arithmetic
(no use of the decomposition (8.4)). For each (kappa, Lambda) we print
  r1 = max Lambda*(F_1   - 91 Lambda K b 1{b>=B})      (claim: <= 200)
  r2 = max (F_{-9} - 91 Lambda K b 1{b>=B})/Lambda     (claim: <= C_5)
over structured samples followed by a local search."""
import random
from flint import arb, ctx
ctx.prec = 500
random.seed(7)
TWO = arb(2)


def SS(v):
    return v if v <= 2 else 2 + 2*(v/2).log()


def Sp(v):
    return arb(1) if v <= 2 else 2/v


def q(v):
    return v*v/2 if v <= 2 else 4*v - 6


def g(v):
    return 2*v**3/3 - 3*v*v + arb(7)/3 if v <= 2 else -arb(13)/3


def F(a, b, kap, Lam, xi):
    e = (-(b*b - xi)/kap).exp()
    K = kap*(1 - e)
    val = Lam*((2*a*a*b - 2)*(1 - SS(a)) + kap*(Sp(a)*a*b - e*Sp(b)*a*a) + kap*(q(a) - arb(3)/2) - kap*e*(q(b) - arb(3)/2)) \
        + (2*a*a*b - 2 - 3*K + g(a) - e*g(b))
    return val, K


def lu(lo, hi):
    return arb(10)**arb(random.uniform(lo, hi))


def sample(lk, lL):
    """lk = log10 kappa, lL = log10 Lambda"""
    w = random.random()
    if w < .25:                                   # near a = b = 1
        a = 1 + arb(random.gauss(0, 1))*arb(10)**(-lL/2)
        b = a + arb(random.gauss(0, 1))*arb(10)**arb(random.uniform(-lk, 0))
    elif w < .45:                                 # near the diagonal, all sizes
        b = lu(-3, lk*.55)
        a = b*(1 + arb(random.gauss(0, 1))*arb(10)**arb(random.uniform(-lk*.6, 0)))
    elif w < .6:                                  # near a or b = 2
        a = 2 + arb(random.gauss(0, 1))*arb(10)**arb(random.uniform(-6, 0))
        b = random.choice([a + arb(random.gauss(0, 1))*arb(10)**arb(random.uniform(-lk*.6, 0)), lu(-3, lk*.6), 4*arb(random.random())])
        if random.random() < .5:
            a, b = b, a
    elif w < .75:                                 # b near B
        b = arb(10)**(arb(lk)*9/20)*(1 + arb(random.uniform(-.5, 2)))
        a = random.choice([lu(-3, lk), b*lu(-2, 3)])
    elif w < .85:                                 # b near sqrt(kappa)
        b = arb(10)**(arb(lk)/2)*lu(-2, 3)
        a = random.choice([lu(-3, lk), b*lu(-2, 3)])
    else:
        a, b = lu(-6, lk*1.2), lu(-6, lk*.8)
    return abs(a), abs(b)


def run(lk, lL, n):
    kap, Lam = arb(10)**arb(lk), arb(10)**arb(lL)
    B = kap**(arb(9)/20)

    def obj(a, b, xi):
        val, K = F(a, b, kap, Lam, xi)
        if b >= B:
            val = val - 91*Lam*K*b
        return val*Lam if xi == 1 else val/Lam

    best = {1: (arb(-10)**9, None), -9: (arb(-10)**9, None)}
    for _ in range(n):
        a, b = sample(lk, lL)
        for xi in (1, -9):
            o = obj(a, b, xi)
            if o > best[xi][0]:
                best[xi] = (o, (a, b))
    for xi in (1, -9):                             # local search
        o, (a, b) = best[xi]
        step = arb(1)/10
        fails = 0
        for _ in range(6000):
            s = step*lu(-3, 0)
            if random.random() < .5:
                a2, b2 = a + s*arb(random.gauss(0, 1)), b
                b2 = b + (a2 - a)
            else:
                a2, b2 = a, b + s*arb(random.gauss(0, 1))*arb(10)**arb(random.uniform(-lk, 0))
            if a2 < 0 or b2 < 0:
                continue
            o2 = obj(a2, b2, xi)
            if o2 > o:
                o, a, b, fails = o2, a2, b2, 0
            else:
                fails += 1
                if fails > 300:
                    step, fails = step/3, 0
        best[xi] = (o, (a, b))
    f = lambda t: float(t.mid())
    print('kappa=1e%-4g Lambda=1e%-4g r1 = %10.4f at (%.5g, %.5g)   r2 = %9.3f at (%.5g, %.5g)' % (
        lk, lL, f(best[1][0]), f(best[1][1][0]), f(best[1][1][1]), f(best[-9][0]), f(best[-9][1][0]), f(best[-9][1][1])), flush=True)


print('Small kappa (outside the range of the lemma, for information):')
for lk, lL in ((3, 1), (4, 1.5), (5, 2), (6, 2.5), (8, 3), (10, 3.4)):
    run(lk, lL, 30000)
print('Large kappa:')
for lk, lL in ((14, 3.4), (20, 3.4), (30, 5), (30, 15), (60, 3.4), (60, 20), (100, 4), (100, 50), (120, 6)):
    run(lk, lL, 30000)
