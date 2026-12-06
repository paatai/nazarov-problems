"""Check of Lemma 6.2 / Proposition 6.1: the dual function U_k and inequality (6.1).

U_k(P,s) = -c s^{k+1} H_{k+1}(P/s),  c = k^k/(k+1)^{k+1},  on {P > R_k s}.
Delta(a) = 2U(P,s) - U(P+a, sqrt(s^2+a^2)) - U(P-a, sqrt(s^2+a^2))
Prediction: Delta(a) = (a^4/6) d_P^4 U(P,s) + O(a^6),
            d_P^4 U = -c(k+1)k(k-1)(k-2) s^{k-3} H_{k-3}(P/s).
(6.1) requires Delta >= 0; for p < 3/2 (k > 2) the prediction is negative.
Also: at p = 3/2, U_2 = -(4/27)(P^3 - 3Ps^2) and Delta == 0 identically.
"""
import mpmath as mp
from bc_lib import Mp, H

mp.mp.dps = 40
print("Delta(a)/a^4 for a = 1e-1, 1e-2, 1e-3 versus (1/6) d_P^4 U at (P,s) = (z s, 1)")
print("%6s %6s %14s %14s %14s %14s" % ('p', 'z', 'a=1e-1', 'a=1e-2', 'a=1e-3', 'prediction'))
for p in ['1.1', '1.2', '1.3', '1.4', '1.45', '1.5', '1.55', '1.6', '1.8']:
    m = Mp(mp.mpf(p))
    k, c = m.k, m.c
    for dz in ['0.5', '2', '6']:
        s = mp.mpf(1)
        z = m.R + mp.mpf(dz)
        P = z * s
        row = []
        for a in ['1e-1', '1e-2', '1e-3']:
            a = mp.mpf(a)
            sa = mp.sqrt(s * s + a * a)
            D = 2 * m.U(P, s) - m.U(P + a, sa) - m.U(P - a, sa)
            row.append(D / a ** 4)
        pred = -c * (k + 1) * k * (k - 1) * (k - 2) * mp.power(s, k - 3) * H(k - 3, z) / 6
        print("%6s %6s %14s %14s %14s %14s" % (p, mp.nstr(z, 4), *[mp.nstr(v, 7) for v in row],
                                              mp.nstr(pred, 7)))

print("\np = 3/2: max |Delta(a)| over a in [1e-3, 0.5], (P,s) in a grid  (U_2 is a harmonic-type cubic)")
m = Mp(mp.mpf(3) / 2)
worst = mp.mpf(0)
for P in ['1.5', '3', '10']:
    for s in ['0.2', '1']:
        for a in ['1e-3', '0.1', '0.5']:
            P_, s_, a_ = mp.mpf(P), mp.mpf(s), mp.mpf(a)
            if (P_ - a_) / mp.sqrt(s_ ** 2 + a_ ** 2) <= m.R:
                continue
            sa = mp.sqrt(s_ * s_ + a_ * a_)
            D = 2 * m.U(P_, s_) - m.U(P_ + a_, sa) - m.U(P_ - a_, sa)
            worst = max(worst, abs(D))
print("   %s" % mp.nstr(worst, 3))
