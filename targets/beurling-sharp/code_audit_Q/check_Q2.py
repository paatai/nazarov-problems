# Curated by Paata Ivanisvili
"""Q2: comparison of the right-hand sides of the two recursions, and the repaired one-step statement (two degrees).
lower(x,R) = beta*max(min(R,e^(x/2))x, min(R,e^x));  upper(x,R) = R x if R<144 beta e^x, else x+3+68 beta e^x   (x=log 1/M; absolute constants of Theorem 4 and S1 set to 1)"""
import numpy as np, math
from scipy.stats import binom
for beta in (1., .1, .01):
    out = win = 0.
    for x in np.concatenate([np.linspace(max(2 * math.log(1 / beta), 1), 60, 400), np.linspace(60, 600, 100)]):
        for lR in np.linspace(math.log(8), 2.5 * x + 12, 500):
            lE = x; act = lR >= math.log(144 * beta) + lE
            up = np.logaddexp(math.log(68 * beta) + lE, math.log(x + 3)) if act else lR + math.log(x)
            low = math.log(beta) + max(min(lR, x / 2) + math.log(x), min(lR, x)); r = up - low
            if x / 2 < lR < max(0, math.log(144 * beta)) + x: win = max(win, r - math.log(lR))
            else: out = max(out, r)
    print('beta %.2f: log(upper/lower) outside the window <= %.2f; inside the window log(upper/lower/log R) <= %.2f' % (beta, out, win))
x = np.linspace(1e-3, math.pi, 200001); K = (np.sin(3 * x) / (6 * np.sin(x / 2))) ** 2; print('min (1-K_5)/x^2 = %.5f, 1/pi^2 = %.5f' % (((1 - K) / x ** 2).min(), 1 / math.pi ** 2))
# two degrees: f=T1*T2, d any integer in [1,n/48]; measure of {T1 T2<=e^(-beta n)} against rho
w = [9, 0]
for beta, n in ((1., 480), (.5, 960), (.1, 480), (.05, 480), (.02, 2400), (.05, 9600)):
    for d in range(1, n // 48 + 1):
        rho = math.exp(-(beta * n + 2) / (2 * d)) / 17
        if rho < 1e-7: continue
        u = np.exp(np.linspace(math.log(rho) - 1, math.log(400 * rho) if 400 * rho < math.pi else math.log(math.pi), 20001)); q = 1 - (np.sin(3 * u) / (6 * np.sin(u / 2))) ** 2; q = np.where(u < 1e-3, 35 / 12 * u * u, q)
        n2 = 144 * beta * n / rho * 1.001; d2 = int(rho * n2 / 48); M2 = math.ceil(5 / rho); q2 = np.where(u * M2 < 1e-3, 1e-7, 1 - (np.sin((M2 + 1) * u / 2) / ((M2 + 1) * np.sin(u / 2))) ** 2)
        lf = binom.logsf(d - 1, 4 * d - 1, q) + binom.logsf(d2 - 1, 4 * d2 - 1, q2); m = 2 * u[lf <= -beta * n].max(); w = [min(w[0], m / rho), max(w[1], m / rho)]
print('two degrees: measure at level beta*n divided by rho between %.2f and %.2f (claimed: 2 and 300)' % tuple(w))
# start without n_1>=480: T1=sin^(2 n1)(x/2), rho_j=exp(-(beta n_j+2)/(2 n1)), later factors by Lemma T: degree and errors for small n1
ok = True
for beta in (.5, 1., 4., 8.):
    for n1 in range(max(1, math.ceil(5 / beta)), 60, 7):
        n = [n1]; lr = [-(beta * n1 + 2) / (2 * n1)]; deg = n1; dd = n1; lp = None
        for R in (8, 9, 1000, 8, 10 ** 5):
            nn = n[-1] * R
            if math.log(R) >= math.log(144 * beta) - lr[-1]: d = int(math.exp(lr[-1]) * nn / 48); M = math.ceil(5 * math.exp(-lr[-1])); deg += (4 * d - 1) * M; ok &= d >= 2 * beta * n[-1] + 4 and (4 * d - 1) * M <= nn / 2; lp = lr[-1]; l = lp - math.log(17) - (beta * nn + 2) / (2 * d); dd = d
            else: l = -(beta * nn + 2) / (2 * n1) if lp is None else lp - math.log(17) - (beta * nn + 2) / (2 * dd)
            ok &= deg <= nn; n.append(nn); lr.append(l)
            if l < -600: break
print('start with sin^(2n1)(x/2), beta up to 8: degrees and exponents:', ok)
