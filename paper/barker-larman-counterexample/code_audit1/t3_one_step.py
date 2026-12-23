# Curated by Paata Ivanisvili
# Audit 1, test 3: one correction (Proposition 7.1) with the exact map for general (N,p).
# Start: E(x) = eps*P(x), P of period 1, eps = 1e-30, so all quadratic errors are invisible.
# Printed: e'/e and e'/(e*zeta*tan b*N/4) for several kappa and zeta (it must not depend on kappa), and the mean value of the new E'.
from mpmath import mp, mpf, exp, log, pi, sin, cos, nstr
from disc import Disc
from correction import Side

mp.dps = 64
eps = mpf(10) ** -30


def run(N, p, delta, zs, s):
    D = Disc(N, p, delta, K=60)
    X = -log(zs) / D.kap
    P = lambda x: sin(2 * pi * x) + mpf('0.4') * cos(2 * pi * x + 1) + mpf('0.1') * sin(4 * pi * x)
    dP = lambda x: 2 * pi * (cos(2 * pi * x) - mpf('0.4') * sin(2 * pi * x + 1) + mpf('0.2') * cos(4 * pi * x))
    E, dE = (lambda x: eps * P(x)), (lambda x: eps * dP(x))
    S = Side(D, s)
    S.add_correction(X, E)
    e = max(abs(dE(X + mpf(i) / 40)) for i in range(40))
    out, shift = [], []
    n = 24
    for i in range(n):
        x = X + mpf('0.7') + mpf(i) / n
        y, q = D.Y(s, x), D.W(s, x) + dE(x) / D.dY(s, x)
        for k in range(10):
            y, q = S.step(y, q)
        xn, rn = S.coords(y, q)
        out.append(rn * D.dY(s, xn))
        shift.append(abs(xn - x - 10))
    e1 = max(abs(v) for v in out)
    return e1 / e, abs(sum(out)) / n / e1, max(shift), D


print(' N p  s  delta  zeta*N/4 |  e\'/e      e\'/(e zeta tan b * N/4)  | |mean of new E\'|/e\'  | max |x_10-x-10|')
for (N, p) in [(4, 1), (6, 1), (8, 3), (10, 3)]:
    for s in (1, -1):
        for delta in ('0.05', '0.02', '0.01'):
            for z in ('0.1', '0.025'):
                zs = mpf(z) * 4 / N
                a, m, sh, D = run(N, p, delta, zs, s)
                print('%2d %d %2d  %-5s  %-6s   |  %s   %s  |  %s  | %s' % (N, p, s, delta, z, nstr(a, 4), nstr(a / (zs * N / 4 * D.tb), 4), nstr(m, 2), nstr(sh, 2)))
