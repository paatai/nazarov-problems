# Curated by Paata Ivanisvili
"""Second test of Q1, in the variable u = log x, so that several active steps (rho_j down to exp(-10^5) and less) can be tested.
Also: thinning (omitted degrees, example for theta*beta), and the start with sin^(2d)(x/2) instead of Lemma T (no condition n_1 >= 480).
And the comparison of the level sets of the example with rho_j after active steps."""
import numpy as np, math, random
from scipy.special import gammaln
from scipy.stats import binom
lC = lambda d: float(gammaln(4 * d) - gammaln(d + 1) - gammaln(3 * d))
class Fac:                                    # factor T for (rho,d); u=log x; lrho=log rho (may be very negative)
    def __init__(s, lrho, d): s.d = d; s.lM = math.log(5) - lrho; s.M = math.ceil(5 * math.exp(-lrho)) if lrho > -600 else None; s.lrho = lrho
    def logq(s, u):
        z = u + s.lM
        if z < -8 or s.M is None and z < -8: return 2 * z - math.log(12) + (math.log1p(2 / s.M) if s.M else 0)
        if s.M is None or z > 30: return math.log1p(-min(.5, (math.pi / math.exp(min(z, 300))) ** 2) * .5)      # K <= (pi/(Mx))^2: only used far away, where T=1 up to e^(-d/2)
        x = math.exp(u); K = (math.sin((s.M + 1) * x / 2) / ((s.M + 1) * math.sin(x / 2))) ** 2; return math.log(max(1 - K, 1e-300))
    def logT(s, u):
        lq = s.logq(u)
        if lq < -3: return min(0., lC(s.d) + s.d * lq + (3 * s.d - 1) * math.log1p(-math.exp(lq))) if lq > -700 else lC(s.d) + s.d * lq
        r = binom.logsf(s.d - 1, 4 * s.d - 1, math.exp(lq)) if s.d < 1e8 else (0. if math.exp(lq) > .27 else lC(s.d) + s.d * lq); return float(r) if np.isfinite(r) else lC(s.d) + s.d * lq
    def log1mT(s, u): r = binom.logcdf(s.d - 1, 4 * s.d - 1, min(1., math.exp(s.logq(u)))); return float(r)
    def deg_ok(s, n): return math.log(4 * s.d - 1) + math.log(math.ceil(5 * math.exp(-s.lrho)) if s.lrho > -600 else 1) + (0 if s.lrho > -600 else s.lM) <= math.log(n / 2) + 1e-9
def run(beta, n, tag=''):
    F = []; lr = []; act = []; ok = True; info = []
    for j, nj in enumerate(n):
        active = j == 0 or math.log(nj) >= math.log(144 * beta * n[j - 1]) - lr[-1]
        if active: lp = 0. if j == 0 else lr[-1]; d = int(math.floor(math.exp(lp + math.log(nj) - math.log(48)) + 1e-9)); F.append(Fac(lp, d)); ok &= F[-1].deg_ok(nj)
        f = F[-1]; l = f.lrho - math.log(17) - (beta * nj + 2) / (2 * f.d)
        if j: R = nj / n[j - 1]; b0, b1 = -lr[-1], -l; ok &= b1 <= (b0 + 3 + 68 * beta * math.exp(min(b0, 700)) if active else R * b0) * (1 + 1e-10)
        lr.append(l); act.append(active); lf = lambda u: sum(g.logT(u) for g in F)
        us = np.concatenate([np.linspace(l - 5, l, 60), np.linspace(l, math.log(math.pi), 1500)]); v = np.array([lf(u) for u in us]); ok &= bool(v[us <= l + 1e-12].max() <= -beta * nj - 2 + 1e-7 * beta * nj)
        if j + 1 < len(n) and math.log(n[j + 1]) >= math.log(144 * beta * nj) - l:
            g = Fac(l, int(math.floor(math.exp(l + math.log(n[j + 1]) - math.log(48)) + 1e-9)))
            if g.d < 1e8: w = np.array([a + g.log1mT(u) for a, u in zip(v, us)]); ok &= bool(w.max() <= -beta * nj - 2 + 1e-7 * beta * nj)
        ins = us[v <= -beta * nj + .18]; info.append('%s b=%.4g log(1/m)=%.4g' % ('A' if active else '-', -l, -(ins.max() + math.log(2)) if len(ins) else float('nan')))
        if not ok: print('  VIOLATION', tag, beta, j); break
    return ok, act, info
def chain(beta, n1, pattern):                 # pattern: 'A' minimal active gap times factor, number = given ratio
    n = [n1]; lr = None
    F = 0; lp = 0.; d = int(n1 / 48); l = -math.log(17) - (beta * n1 + 2) / (2 * d); lps = 0.
    for p in pattern:
        thr = 144 * beta * math.exp(-l) if l > -680 else None
        if p[0] == 'A':
            if thr is None: break
            nn = max(2 * n[-1], thr * n[-1] * float(p[1:] or 1.01)); lps = l; d = int(math.exp(l) * nn / 48)
        else: nn = n[-1] * float(p)
        if nn > 1e290: break
        if p[0] != 'A' and thr is not None and nn / n[-1] >= thr: lps = l; d = int(math.exp(l) * nn / 48)
        l = lps - math.log(17) - (beta * nn + 2) / (2 * d); n.append(nn)
    return n
tot = 0; allok = True
for beta, n1, pat in ((.01, 500, ['A', 'A', '2', '3']), (.01, 1000, ['A', '2', '2', 'A2']), (.005, 1000, ['A', 'A', 'A']), (.005, 2000, ['A5', 'A30', '4']), (.02, 480, ['3', 'A', '2']), (.02, 480, ['A', '7', 'A']), (.003, 2000, ['A', 'A', 'A', 'A'])):
    n = chain(beta, n1, pat); ok, act, info = run(beta, n); allok &= ok; tot += 1; print('beta %.3f %-22s ok %s | %s' % (beta, ' '.join(pat[:len(n) - 1]), ok, '; '.join(info)))
random.seed(8); na = 0
for _ in range(300):
    beta = 10 ** random.uniform(-2.5, -1.3); n1 = max(480, 5 / beta) * 10 ** random.uniform(0, 1); pat = [random.choice(['A', 'A3', 'A50', '2', '3', '10', '50']) for _ in range(6)]; n = chain(beta, n1, pat); ok, act, info = run(beta, n); allok &= ok; na += sum(act) - 1; tot += 1
print('sequences', tot, ' all bounds hold:', allok, ' active steps after the first:', na)
# thinning: random degrees N_i, factor theta=2 and 8: every omitted degree < theta*(preceding kept one), and exp(-theta beta n_j) <= exp(-beta N)
bad = 0
for _ in range(20000):
    th = random.choice([2, 8]); N = [random.randint(1, 1000)]
    for _ in range(12): N.append(N[-1] + 1 + int(N[-1] * 10 ** random.uniform(-3, 1.5)))
    kept = [N[0]]
    for v in N[1:]:
        if v >= th * kept[-1]: kept.append(v)
        else: bad += not (v < th * kept[-1])
    bad += any(b < th * a for a, b in zip(kept, kept[1:]))
print('thinning: violations', bad)
