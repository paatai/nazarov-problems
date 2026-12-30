# Curated by Paata Ivanisvili
# Integrator's own exact check of the hypotheses of Theorem F2 for the certificate files (rational arithmetic, written from the text of constructor_F.md).
# It does NOT check that G_i is a lower bound of U(t_i,beta_i,Q); that part rests on lowcert.cpp.
# phi = sqrt(Q)*p. Conditions: p(0) = 1, p(c) = 0, int p'^2 = 1/(2Q), slopes positive and nondecreasing.
# If the stored Q is larger than the decimal Qd, the bound is carried over by C(Qd) >= C(Q)(1-sqrt(2(Q-Qd)/Q))^2 (Theorem on the constant, part (c), d = 1).
import sys, json
from fractions import Fraction as F
from math import isqrt
def sqrt_up(v, n=10**20):
    return F(isqrt(v.numerator * n * n // v.denominator) + 1, n)
for fn in sys.argv[1:]:
    d = json.load(open(fn)); Q = F(d['Q']); Qd = F(fn.split('_Q')[-1][:-5])
    N = [tuple(F(v) for v in r) for r in d['nodes']]
    T = [F(0)] + [r[0] for r in N]; q = [r[1] for r in N]
    P = [F(1)]; used = F(0)
    for i, s in enumerate(q):
        L = T[i+1] - T[i]; assert L > 0
        P.append(P[-1] - s * L); used += s * s * L
    rest = F(1) / (2 * Q) - used; assert P[-1] > 0 and rest > 0
    q.append(rest / P[-1]); c = T[-1] + P[-1] / q[-1]
    assert q[0] > 0 and all(x <= y for x, y in zip(q, q[1:]))
    T.append(c); P.append(F(0))
    tail = [F(0)] * len(T)
    for i in range(len(T) - 2, -1, -1): tail[i] = tail[i+1] + q[i]**2 * (T[i+1] - T[i])
    assert tail[0] == F(1) / (2 * Q) and P[-2] == q[-1] * (c - T[-2])
    var = sum(s * s * (T[i+1] - T[i]) for i, s in enumerate(q)) / c - (F(1) / c)**2
    assert c == 2 * Q + 2 * c * c * Q * var
    margin = min(G - Q * (P[i]**2 - (b - t) * tail[i]) for i, (t, _, b, G) in enumerate(N, 1))
    room = min(T[i] + P[i] / q[i] - r[2] for i, r in enumerate(N, 1))
    assert margin >= 0 and room >= 0 and all(r[2] >= 0 for r in N)
    cd = c if Q <= Qd else c * (1 - sqrt_up(2 * (Q - Qd) / Q))**2
    fl = lambda v: "%d.%06d" % divmod(v.numerator * 10**6 // v.denominator, 10**6)
    print("Q=%s stored-minus-decimal=%.1e anchors=%d c=%.9f proved for stored Q: %s, for decimal Q: %s, smallest margin %.1e" % (Qd, float(Q - Qd), len(N), float(c), fl(c), fl(cd), float(margin)))
