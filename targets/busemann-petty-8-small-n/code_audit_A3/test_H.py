# Curated by Paata Ivanisvili
"""Hostile audit A3: independent test of the hypothesis (H) of Proposition 3 for single cells.  usage: test_H.py certificates.json entry entry ...
(H)  a^7 (1-x+P(x)) + (1-x^{-6})/6 <= M(a) - gamma(x)   is needed for every pair (a, x) that can occur for an isotropic body of the cell, i.e. for
     Y_6/s <= a <= M_6/s and x >= h_min(a) := (lambda/8)^{1/2} N^{-1/6} chi(a s), with every lambda, N of the cell, s = lambda^{1/2}/N;
here chi(y) is the exact inverse function (phi(tau) = y phi_B solved by bisection, chi = chi(tau)), not a table.
Only delta, beta, C'' are read from the certificate.  gamma and P are the tables of the constructor's second program (verify_n6.py, class Cell).
Three tests: (a) 4 million random pairs for random (lambda, N) of the cell; (b) pairs on the curve x = h_min(a), at the steps of gamma and at the steps of P, where (H) is most critical;
(c) every step value of gamma and P is replaced by a slightly larger one: then (H) must fail somewhere (the tables are close to the best possible ones)."""
import sys, json, math, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../code_A3')); sys.dont_write_bytecode = True
import verify_n6 as Vn
rng = np.random.default_rng(66); n, m = 6, 5
kap = lambda k: math.pi ** (k / 2) / math.gamma(k / 2 + 1); PHB = kap(5) / (kap(6) * math.sqrt(8)); MN, YN = 6 / math.sqrt(112) / PHB, 1 / math.sqrt(12) / PHB
gx, gw = np.polynomial.legendre.leggauss(12); gx, gw = (gx + 1) / 2, gw / 2                                                       # exact for the polynomials x^j (1 - tau x)^5
def pc(tau): k = (1 - np.multiply.outer(tau, gx)) ** 5; i0, i2 = k @ gw, k @ (gw * gx * gx); return np.sqrt(i2 / i0) / (2 * i0) / PHB, np.sqrt(i0 / i2)
def chi(y):
    lo, hi = np.zeros_like(y), np.ones_like(y)
    for _ in range(46): c = (lo + hi) / 2; ph = pc(c)[0]; lo, hi = np.where(ph <= y, c, lo), np.where(ph <= y, hi, c)
    return np.where(y >= pc(np.zeros(1))[0][0], pc(lo)[1], math.sqrt(3))
print('# Curated by Paata Ivanisvili'); D = json.load(open(sys.argv[1]))
for e in map(int, sys.argv[2:]):
    c = D[e]; la, lb, Na, Nb, rr, tf = c['cell']; q = Vn.Cell(la, lb, Na, Nb, rr); N1 = min(q.upper(c['N1'], {6: Vn.mp.mpf(1)}), q.Nb); assert q.tables(c['maj'], N1); d, b, C = c['maj']; M = lambda a: d + b * (a - 1) + C * (a - 1) ** 2
    st = 1 + .02 * np.arange(61); gam = lambda x: q.gam[np.maximum(np.searchsorted(st, x, side='right') - 1, 0)]; P = lambda x: np.where(x >= 1, 0., q.P[np.clip(np.searchsorted(q.xs, x, side='left') - 1, 0, len(q.P) - 1)]); assert np.all(np.diff(q.P) <= 0) and np.all(np.diff(q.gam) >= 0) and q.P.min() >= 0
    slack = lambda a, x, g=0., p=0.: M(a) - gam(x) - g - (1 - x ** -6.) / 6 - a ** 7 * (1 - x + P(x) + p * (x < 1))
    def law(k):                                                                               # random (lambda, N) of the cell with 1 <= N <= sqrt(lambda), random a, the least possible x
        l = rng.uniform(la, lb, k); N = rng.uniform(Na, np.minimum(N1, np.sqrt(l))); s = np.sqrt(l) / N; a = np.where(rng.random(k) < .5, rng.uniform(YN / s, MN / s), np.clip(1 + rng.normal(size=k) * .03, YN / s, MN / s)); return a, np.sqrt(l / 8) / N ** (1 / 6) * chi(a * s)
    a, h = law(1000000); w1 = min(slack(a, h + np.abs(rng.normal(size=a.size)) * sc).min() for sc in (.01, .05, .2, .8))
    a, h = law(300000); a = np.r_[a, np.linspace(a.min(), a.max(), 100000)]; h = np.r_[h, np.sqrt(la / 8) / q.shi * chi(a[300000:] * max(1, math.sqrt(la) / q.Nb))]; w2 = [slack(a, h).min()]
    for y in st[1:]: i = h <= y; w2.append(slack(a[i], np.full(i.sum(), y)).min())
    i = h < 1; x = h[i]; w3 = slack(a[i], np.nextafter(q.xs[np.minimum(np.searchsorted(q.xs, x, side='left'), len(q.xs) - 1)], 0)).min()
    ag = np.linspace(a.min(), a.max(), 4001); hg = np.sqrt(la / 8) / q.shi * chi(ag * max(1, math.sqrt(la) / q.Nb)); w4 = min(slack(ag[hg <= z], np.full((hg <= z).sum(), z)).min() for z in q.xs[1:-1:3] if (hg <= z).any())
    dg, dp = 2e-3 * max(q.gam[-1], 1e-3), 2e-3; bad = [min(slack(a[h <= y], np.full((h <= y).sum(), y), g=dg).min() for y in st[1:]), min(slack(ag[hg <= z], np.full((hg <= z).sum(), z), p=dp).min() for z in q.xs[1:-1:3] if (hg <= z).any())]
    print('entry %d, lambda [%.5f,%.5f], N [%.5f,%.5f]: M(a) = %.3g %+.3g t %+.4g t^2, gamma_0 = %.2g, gamma_60 = %.3g, P(r_0/s_b) = %.4f' % (e, la, lb, Na, Nb, d, b, C, q.gam[0], q.gam[60], q.P[1]))
    print('   smallest slack in (H): random pairs %.2e; on x = h_min(a) %.2e, at the steps of gamma %.2e; at the steps of P %.2e and %.2e;   gamma + %.1e: %.1e, P + %.0e: %.1e' % (w1, w2[0], min(w2[1:]), w3, w4, dg, bad[0], dp, bad[1]), flush=True)
