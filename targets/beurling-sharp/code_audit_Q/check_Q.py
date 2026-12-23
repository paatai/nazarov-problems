# Curated by Paata Ivanisvili
"""Hostile audit of addition Q (N148): own tests of Q1 (no part of a proof).
T_i(x) = P(Bin(4d_i-1, q_i(x)) >= d_i), q_i = 1-K_i, K_i the Fejer kernel of degree M_i = ceil(5/rho_(i-1)), K_i(0)=1.
Everything is computed in logarithms, on a grid that is logarithmic near 0; so degrees up to 10^15 can be tested.
For every j:  (a) degree of f_j <= n_j,  (b) f_j <= exp(-beta n_j-2) on |x|<=rho_j,  (c) max f_j(1-T_(j+1)) <= exp(-beta n_j-2),  (d) f_j(pi) >= 0.99,
(e) the two recursions for b_j = log(1/rho_j),  (f) measure of {f_j <= 1.2 exp(-beta n_j)} against 2 rho_j: how far is the example from its lower bound?"""
import numpy as np, math, random, sys
from scipy.stats import binom
from scipy.special import gammaln
def logsf(d, y):                       # log P(Bin(4d-1,y)>=d), accurate for tiny y
    y = np.asarray(y, float); r = binom.logsf(d - 1, 4 * d - 1, np.clip(y, 1e-290, 1)); lead = gammaln(4 * d) - gammaln(d + 1) - gammaln(3 * d) + d * np.log(np.clip(y, 1e-300, 1)) + (3 * d - 1) * np.log1p(-np.clip(y, 0, .999))
    return np.where((y < .2) & ~np.isfinite(r), lead, np.where(np.isfinite(r), r, lead))
def logcdf(d, y): return binom.logcdf(d - 1, 4 * d - 1, np.clip(y, 0, 1))
def q(x, M):
    z = (M + 1) * x / 2; s = np.sin(x / 2); small = x * (M + 1) < 1e-3
    with np.errstate(all='ignore'): K = (np.sin(z) / ((M + 1) * np.where(s == 0, 1, s))) ** 2
    return np.where(small, M * (M + 2) / 12 * x * x, 1 - K)
def run(beta, n, verbose=True):
    rho_prev = 1.; act = []; rho = []; T = []; ok = True; out = []; deg = 0; last = None; dl = None; rp = None
    for j, nj in enumerate(n):
        active = j == 0 or nj >= 144 * beta * n[j - 1] / rho[-1]
        if active:
            rp = 1. if j == 0 else rho[-1]; d = int(rp * nj / 48); M = math.ceil(5 / rp); T.append((d, M, rp, j)); deg += (4 * d - 1) * M
        d, M, rp, i = T[-1]; r = rp / 17 * math.exp(-(beta * nj + 2) / (2 * d))
        if r < 1e-140: break
        rho.append(r); act.append(active); a_ok = deg <= nj
        x = np.unique(np.concatenate([np.geomspace(max(r * 1e-3, 1e-250), math.pi, 6000)] + [np.linspace(.2 * t[2], min(6 * t[2], math.pi), 3000) for t in T] + [np.linspace(.2 * r, 6 * r, 3000)]))
        lf = sum(logsf(t[0], q(x, t[1])) for t in T); b_ok = lf[x <= r * (1 + 1e-12)].max() <= -beta * nj - 2 + 1e-6 * beta * nj
        fpi = math.exp(sum(float(logsf(t[0], q(np.array([math.pi]), t[1]))[0]) for t in T)); d_ok = fpi >= .99
        c_ok = True
        if j + 1 < len(n) and n[j + 1] >= 144 * beta * nj / r:                  # next step active
            d2 = int(r * n[j + 1] / 48); M2 = math.ceil(5 / r); c_ok = (lf + logcdf(d2, q(x, M2))).max() <= -beta * nj - 2 + 1e-6 * beta * nj
        if j: R = nj / n[j - 1]; b0, b1 = -math.log(rho[-2]), -math.log(r); e_ok = b1 <= (b0 + 3 + 68 * beta * math.exp(b0) if active else R * b0) * (1 + 1e-12)
        else: e_ok = -math.log(r) <= 3 + 68 * beta
        inside = x[lf <= -beta * nj + math.log(1.2)]; mj = 2 * inside.max() if len(inside) else 0
        out.append((active, r, mj / (2 * r), math.log(1 / mj) / -math.log(r) if 0 < mj < 1 else float('nan'))); ok &= bool(a_ok and b_ok and c_ok and d_ok and e_ok)
        if not (a_ok and b_ok and c_ok and d_ok and e_ok): print('  VIOLATION', beta, n[:j + 2], j, a_ok, b_ok, c_ok, d_ok, e_ok)
    if verbose: print('beta %.3f n %s: ok %s | ' % (beta, ' '.join('%.3g' % v for v in n[:len(out)]), ok) + '; '.join('%s rho %.1e m/2rho %.3g log-ratio %.2f' % ('A' if o[0] else '-', o[1], o[2], o[3]) for o in out))
    return ok, out
if __name__ == '__main__':
    for beta, n in ((.02, [1000, 2000, 5000, 40000, 100000, 10 ** 6]), (.05, [480, 960, 10 ** 5, 3 * 10 ** 5, 10 ** 7]), (.3, [480, 1000, 10 ** 8, 3 * 10 ** 8]), (1., [480, 960, 3000]), (.01, [480, 1500, 4000, 9000, 10 ** 5, 10 ** 6, 10 ** 7]), (2., [480, 1000])):
        if beta * n[0] >= 4.8: run(max(beta, 5 / n[0]), n)
    random.seed(4); allok = True; na = ni = 0; worst = 1; k = 0; lr = 1
    while k < 400:
        beta = 10 ** random.uniform(-2.3, .3); n1 = int(max(480, 5 / beta) * 10 ** random.uniform(0, 1.5)) + 1; n = [n1]
        for _ in range(6): n.append(int(n[-1] * random.choice([2, 2.5, 3, 10 ** random.uniform(.3, 1.5), 10 ** random.uniform(.3, 6)])) + 1)
        o, out = run(beta, n, False); k += 1; allok &= o; na += sum(v[0] for v in out); ni += sum(not v[0] for v in out); lr = min([lr] + [v[3] for v in out if v[3] == v[3]])
    print('400 random sequences (0.005<=beta<=2): all bounds hold:', allok, '; active steps', na, ', inactive', ni, '; smallest log(1/m_j)/log(1/rho_j) of the example: %.2f' % lr)
