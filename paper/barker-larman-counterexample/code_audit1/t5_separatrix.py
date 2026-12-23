# Curated by Paata Ivanisvili
# Audit 1, test 5: Lemma 9.2 for general (N,p): the curve that leaves (per,0) stays O(delta^2)-close to -delta*s(y), s(y) = (4/N) sin(Ny/2),
# the time tau(y) = -1/2 log tan(Ny/4) grows by delta + O(delta^2) per step, and H_0 = Q^2/2 + 4/N^2 cos(Ny) changes by O(delta^2) per step.
from mpmath import mp, mpf, exp, sin, cos, tan, log, nstr
from disc import Disc

mp.dps = 30
print(' N p  s  delta | sup|w_in+delta s|/delta^2 | sup|tau step - delta|/delta^2 | sup|H_0 step|/delta^2 | deviation from w^0 near y = 0.1*4/N')
for (N, p) in [(4, 1), (6, 1), (8, 3), (10, 3), (12, 5), (30, 7)]:
    for s in (1, -1):
        for delta in ('0.04', '0.02', '0.01'):
            D = Disc(N, p, delta, K=45)
            d = D.delta
            v = mpf('0.1') * 4 / N
            z = D.cYinv(s, v)
            a, b = D.cY(s, z), D.cY(s, D.lam * z)
            y, q = D.per - a, D.G(s, b - a)
            S = lambda y: mpf(4) / N * sin(N * y / 2)
            tau = lambda y: -log(tan(N * y / 4)) / 2
            H = lambda y, q: (q / d) ** 2 / 2 + mpf(4) / N ** 2 * cos(N * y)
            m1 = m2 = m3 = mpf(0)
            while y > mpf('0.1') * 4 / N:
                m1 = max(m1, abs(q + d * S(y)) / d ** 2)
                q1 = q + D.phi0(y)
                y1 = y + D.g(s, q1)
                m2 = max(m2, abs(tau(y1) - tau(y) - d) / d ** 2)
                m3 = max(m3, abs(H(y1, q1) - H(y, q)) / d ** 2)
                y, q = y1, q1
            r = q - D.W(s, D.pos(s, y))
            print('%2d %d %2d  %-5s |  %s  |  %s  |  %s  |  %s' % (N, p, s, delta, nstr(m1, 4), nstr(m2, 4), nstr(m3, 4), nstr(r, 2)))
