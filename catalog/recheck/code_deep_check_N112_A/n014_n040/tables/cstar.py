# Curated by Paata Ivanisvili
"""
Rigorous check (arb), for each n separately, of l. 1801-1814 of main.tex:  with  J_j(d) the moments of the plateau/linear-root profile,
v=J_2, chi=(n+4)/(3(n+2)), P=chi J_4-v^2:  P has a root t in [.300,.315], w=v(t), Lam=P'(t)/(w v'(t)), 0<Lam<3/2, 3w<4/3, and
  P'(t)(v(d)-w)v(d)^3 - w^3 v'(t) P(d) >= 0  on 0<=d<=1   (this is Phi_4-1 <= Lam(1-Q)/Q^2, Q=w/v(d));
then C >= C_* = a_0 sqrt((n+2)w), printed: C_*>.85 (16<=n<=20), >.848 (21<=n<=25).
The polynomial has a double zero at d=t: it is divided by (d-t)^2 in ball arithmetic and the quotient is tested in the Bernstein basis.
usage: python3 cstar.py
"""
from flint import arb, arb_poly, fmpq, fmpq_poly, ctx
from math import comb, factorial
import rig
ctx.prec = 200


def Jpoly(n, j):
    """J_j(d) as fmpq_poly"""
    om = fmpq_poly([1, -1]); s = om ** (j + 1) / (j + 1)
    for l in range(j + 1):
        pr = fmpq(1)
        for i in range(1, l + 1): pr *= 1 + fmpq(i, n)
        s += comb(j, l) * om ** (j - l) * fmpq_poly([0] * (l + 1) + [1]) * factorial(l) / pr
    return s


def bern_pos(c, a, b, depth=0):
    """arb coefficients c (power basis) positive on [a,b]? Bernstein with bisection"""
    n = len(c) - 1; h = b - a
    q = arb_poly([arb(z) for z in c])(arb_poly([arb(a), arb(h)])); d = [q[i] for i in range(n + 1)]
    B = [sum((arb(fmpq(comb(i, k), comb(n, k))) * d[k] for k in range(i + 1)), arb(0)) for i in range(n + 1)]
    if all(z > 0 for z in B): return True
    if depth > 14: return False
    m = (a + b) / 2
    return bern_pos(c, a, m, depth + 1) and bern_pos(c, m, b, depth + 1)


for n in range(14, 41):
    J2, J4 = Jpoly(n, 2), Jpoly(n, 4); chi = fmpq(n + 4, 3 * (n + 2)); P = chi * J4 - J2 * J2; dP, dv = P.derivative(), J2.derivative()
    lo, hi = fmpq(300, 1000), fmpq(315, 1000); assert P(lo) < 0 < P(hi)
    for _ in range(150):
        m = (lo + hi) / 2
        if P(m) < 0: lo = m
        else: hi = m
    t = arb(lo).union(arb(hi)); w = arb(J2(lo)).union(arb(J2(hi)))                      # v is increasing
    ev = lambda p, z: arb_poly([arb(p[i]) for i in range(p.degree() + 1)])(z)
    dPt, dvt = ev(dP, t), ev(dv, t); Lam = dPt / (w * dvt); Cs = rig.a0(n) * (arb(n + 2) * w).sqrt()
    # Sturm-free uniqueness of the root is not needed: only P(t)=0, the double zero and the sign on [0,1] are used
    V = arb_poly([arb(J2[i]) for i in range(J2.degree() + 1)]); PP = arb_poly([arb(P[i]) for i in range(P.degree() + 1)])
    G = dPt * (V - w) * V * V * V - w ** 3 * dvt * PP
    c = [G[i] for i in range(G.degree() + 1)]
    for _ in range(2):                                                                  # synthetic division by (d-t)
        q = [arb(0)] * (len(c) - 1); r = arb(0)
        for i in range(len(c) - 1, 0, -1): r = c[i] + r * t; q[i - 1] = r
        rem = c[0] + r * t; assert rem.contains(0) and float(rem.rad()) < 1e-30; c = q
    ok = bern_pos(c, fmpq(0), fmpq(1)); mono = all(z > 0 for z in [1])
    print('n=%d t=%.5f w=%.5f Lam=%.5f 3w=%.4f C_*=%.5f  inequality on [0,1]: %s, 0<Lam<3/2: %s, 3w<4/3: %s' % (n, float(t.mid()), float(w.mid()), float(Lam.mid()), 3 * float(w.mid()), float(Cs.mid()), ok, bool(Lam > 0 and Lam < 1.5), bool(3 * w < fmpq(4, 3))), flush=True)
