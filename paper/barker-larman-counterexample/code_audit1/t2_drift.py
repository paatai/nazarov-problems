# Curated by Paata Ivanisvili
# Audit 1, test 2: Lemma 4.1 and Lemma 4.2 for general (N,p).  Evidence only.
from mpmath import mp, mpf, exp, nstr, mpc, pi, expj
from disc import Disc

mp.dps = 40
cases = [(4, 1), (6, 1), (8, 1), (8, 3), (10, 3), (12, 5), (14, 3), (16, 7), (30, 7)]
print('N p delta | residual of (4.1) | c_sigma/(4.2)-1 | max |Y_+-Y_-|/(kappa zeta^2 tan b) | alpha/((1-lam) zeta sigma tan b) at zeta -> 0, and range over |zeta|<=0.2*(4/N) | (4.7)')
for N, p in cases:
    for delta in ('0.1', '0.01', '0.001'):
        D = Disc(N, p, delta, K=50)
        lam, kap, tb = D.lam, D.kap, D.tb
        z0 = mpf('0.2') * 4 / N
        res = 0
        for s in (1, -1):
            for z in (z0, z0 / 3, z0 * expj(1), z0 * expj(2.5)):
                a, b, c = D.cY(s, z), D.cY(s, lam * z), D.cY(s, lam * lam * z)
                res = max(res, abs(D.G(s, c - b) - D.G(s, b - a) - D.phi0(b)))
        cs = tb * (1 - lam) * (1 + lam) / (2 * (1 + lam + lam ** 2))
        dif = max(abs(D.cY(1, z) - D.cY(-1, z)) / (kap * abs(z) ** 2 * tb) for z in (z0, z0 / 2, z0 / 8, z0 * expj(1.3), -z0))
        lo, hi = [], []
        for s in (1, -1):
            for q in (mpf('1e-6'), mpf('0.05'), mpf('0.3'), mpf('0.6'), mpf(1)):
                z = q * z0
                x = -mp.log(z) / kap
                r = D.alpha(s, x) / ((1 - lam) * z * s * tb)
                (lo if q < 1e-5 else hi).append(r)
        # (4.7): W(x+1) = W(x) + phi_0(Y(x)), Y(x+1)-Y(x) = gamma(W(x+1))
        x = -mp.log(z0 / 2) / kap
        w = max(max(abs(D.W(s, x + 1) - D.W(s, x) - D.phi0(D.Y(s, x))), abs(D.Y(s, x + 1) - D.Y(s, x) - D.g(s, D.W(s, x + 1)))) for s in (1, -1))
        print('%2d %d %-6s| %s | %s | %s | %s ; [%s, %s] | %s' % (N, p, delta, nstr(res, 2), nstr(D.cp[2] / cs - 1, 2), nstr(dif, 4), nstr(lo[0], 6), nstr(min(hi), 4), nstr(max(hi), 4), nstr(w, 2)))
