"""Proposition 5 / Sect. 7 check (evidence only): deficit of the martingale inequality (11) for the dual U_k,
   D(a) = 2U(P,s) - U(P+a, sqrt(s^2+a^2)) - U(P-a, sqrt(s^2+a^2)),
compared with the predicted leading term (a^4/6) d^4U/dP^4 = -(a^4/6) c (k+1)k(k-1)(k-2) s^(k-3) H_{k-3}(P/s).
Negative for p<3/2 (k>2), positive for p in (3/2,2)."""
import mpmath as mp
from hermite_M import H, U, Rk, ck

mp.mp.dps = 40
for p in ['1.3', '1.4', '1.6']:
    P_ = mp.mpf(p); k = 1 / (P_ - 1); c = ck(k); R = Rk(k)
    for z in [R + mp.mpf('0.5'), mp.mpf(3), mp.mpf(5)]:
        s = mp.mpf(1); P = z * s
        pred = -(c * (k + 1) * k * (k - 1) * (k - 2) * s ** (k - 3) * H(k - 3, z)) / 6
        for a in ['0.05', '0.02']:
            a = mp.mpf(a)
            sig = mp.sqrt(s * s + a * a)
            D = 2 * U(k, P, s) - U(k, P + a, sig) - U(k, P - a, sig)
            print('p=%s R_k=%s z=%s a=%s  D/a^4=%s  predicted=%s' % (p, mp.nstr(R, 8), mp.nstr(z, 6), mp.nstr(a, 2),
                                                                  mp.nstr(D / a ** 4, 8), mp.nstr(pred, 8)))
