"""Hostile audit of constructor_A.md: numerical check of Lemma P (P1)-(P5) and the time-change integral.

P is computed from the DEFINITION Gamma = E - A(E - dE)/<AE,E> (2x2 block A = diag(1,q)),
with dE obtained by automatic-free central differences at high precision (mpmath),
and dP/dell by mpmath.diff of that definition (not the document's hand formulas).
"""
import mpmath as mp
import numpy as np

mp.mp.dps = 30


def make(k):
    k = mp.mpf(k)
    q = 1 - k
    L = mp.pi**2 / (4 * k)

    def phi(l):
        return mp.pi / 4 * (1 - mp.cos(mp.pi * l / L))

    def E(l):
        return mp.matrix([mp.cos(phi(l)), mp.sin(phi(l))])

    def dE(l):
        return mp.matrix([mp.diff(lambda s: mp.cos(phi(s)), l), mp.diff(lambda s: mp.sin(phi(s)), l)])

    Ad = mp.matrix([[1, 0], [0, q]])

    def P(l):
        e, de = E(l), dE(l)
        AEE = (e.T * Ad * e)[0]
        return e - Ad * (e - de) / AEE

    def dP(l):
        return mp.matrix([mp.diff(lambda s: P(s)[0], l), mp.diff(lambda s: P(s)[1], l)])

    def eta(l):
        return mp.diff(phi, l)

    return k, q, L, phi, P, dP, eta


def nrm(v):
    return mp.sqrt(v[0]**2 + v[1]**2)


def sup_on(f, a, b, n=400):
    xs = [a + (b - a) * mp.mpf(i) / n for i in range(n + 1)]
    vals = [f(x) for x in xs]
    i = int(np.argmax([float(v) for v in vals]))
    lo, hi = xs[max(i - 1, 0)], xs[min(i + 1, n)]
    # golden-section refine
    gr = (mp.sqrt(5) - 1) / 2
    c, d = hi - gr * (hi - lo), lo + gr * (hi - lo)
    for _ in range(60):
        if f(c) > f(d):
            hi = d
        else:
            lo = c
        c, d = hi - gr * (hi - lo), lo + gr * (hi - lo)
    return max(max(vals), f((lo + hi) / 2))


print("k        sup|P|/k  (<=12/7=1.714)  sup|P'|/k^2 (<=6.542)  sup|P'|/k (<=0.818)  "
      "sup|P-P'|/k (<=3)  sup|P-P'|/(k sqrt(1+eta^2))  |P(L/2)|/k (>=0.5)  int sin^2/(L/2)")
rows = []
for kv in [mp.mpf(1) / 8, mp.mpf(1) / 10, mp.mpf(1) / 16, mp.mpf(1) / 40, mp.mpf(1) / 200, mp.mpf(1) / 2000, mp.mpf(10)**-5]:
    k, q, L, phi, P, dP, eta = make(kv)
    sP = sup_on(lambda l: nrm(P(l)), 0, L, 200) / k
    sdP = sup_on(lambda l: nrm(dP(l)), 0, L, 200) / k**2
    sPmdP = sup_on(lambda l: nrm(P(l) - dP(l)), 0, L, 200) / k
    sratio = sup_on(lambda l: nrm(P(l) - dP(l)) / mp.sqrt(1 + eta(l)**2), 0, L, 200) / k
    mid = nrm(P(L / 2)) / k
    I = mp.quad(lambda l: mp.sin(phi(l))**2, [0, L / 2, L]) / (L / 2)
    print(f"{float(k):.2e}  {float(sP):.5f}          {float(sdP):.5f}              {float(sdP*k):.5f}            "
          f"{float(sPmdP):.5f}          {float(sratio):.5f}                       {float(mid):.5f}            {float(I):.15f}")
    rows.append((float(k), float(sP), float(sdP), float(sPmdP), float(sratio), float(mid)))

# endpoint values (P1) and the (P3) inequality chain pieces at the worst k = 1/8
k, q, L, phi, P, dP, eta = make(mp.mpf(1) / 8)
print("\n(P1) P(0) =", [mp.nstr(v, 5) for v in P(mp.mpf(0))], " P(L) =", [mp.nstr(v, 5) for v in P(L)])
print("node one-sided derivatives (k=1/8): P'(0+) =", [mp.nstr(v, 8) for v in dP(mp.mpf('1e-25'))],
      " P'(L-) =", [mp.nstr(v, 8) for v in dP(L - mp.mpf('1e-25'))])
print("   doc: P'(0)=(0, q pi^3/(4L^2)) =", mp.nstr(q * mp.pi**3 / (4 * L**2), 8),
      "; P'(L)=(pi^3/(4qL^2),0) =", mp.nstr(mp.pi**3 / (4 * q * L**2), 8))

# finer scan in k for the worst ratio sup|P-P'|/k
ks = np.linspace(0.005, 0.125, 25)
worst = 0
for kv in ks:
    k, q, L, phi, P, dP, eta = make(mp.mpf(kv))
    s = sup_on(lambda l: nrm(P(l) - dP(l)), 0, L, 120) / k
    worst = max(worst, float(s))
print(f"\nmax over k in [0.005,0.125] of sup|P-P'|/k = {worst:.5f}  (bound used: 3)")
