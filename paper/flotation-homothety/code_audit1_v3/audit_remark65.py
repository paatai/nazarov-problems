"""Paper audit 1 (version 3): Remark 6.5, linear part, recomputed from the exact multipliers of Lemma 5.4
m_k = cos b0 + (-1)^(k/2) sin(k b0)/(k sin b0), sin b0 = lambda, for h = 1 + s cos(k theta), k even >= 4.
(E3) ratio: k^2 |m_k - 1 - i^k| / (lambda^2 ||cos k.||_{C^m}),
(E4) ratio: 2|m_k - 1 - i^k + lambda^2 (3 + i^k (k^2-1))/6| / (lambda^4 ||cos k.||_{C^m}),  m = 3, 4 (sum norms).
"""
from mpmath import mp, mpf, sin, cos, asin, pi

mp.dps = 30
print(" lambda   supE3/C3 [k]    0.317/lam  1/(pi lam)  supE3/C4   supE4/C3 [k]    0.047/lam  2(pi^2/6-1)/(pi^3 lam)  supE4/C4")
for lam in ('0.2', '0.1', '0.05', '0.025', '0.0125'):
    lam = mpf(lam)
    b0 = asin(lam)
    best = {}
    for k in range(4, int(12 / lam), 2):
        ik = (-1) ** (k // 2)
        mk = cos(b0) + ik * sin(k * b0) / (k * sin(b0))
        n3 = 1 + k + k ** 2 + k ** 3
        n4 = n3 + k ** 4
        e3 = k ** 2 * abs(mk - 1 - ik) / lam ** 2
        e4 = 2 * abs(mk - 1 - ik + lam ** 2 * (3 + ik * (k ** 2 - 1)) / 6) / lam ** 4
        for name, v in (('e3c3', e3 / n3), ('e3c4', e3 / n4), ('e4c3', e4 / n3), ('e4c4', e4 / n4)):
            if name not in best or v > best[name][0]:
                best[name] = (v, k)
    print(" %-7s %7.3f [%4d]   %7.3f    %7.3f     %6.3f     %6.3f [%4d]   %7.3f    %7.4f                 %6.4f"
          % (mp.nstr(lam, 4), best['e3c3'][0], best['e3c3'][1], 0.317 / lam, 1 / (pi * lam), best['e3c4'][0],
             best['e4c3'][0], best['e4c3'][1], 0.047 / lam, 2 * (pi ** 2 / 6 - 1) / (pi ** 3 * lam), best['e4c4'][0]))
