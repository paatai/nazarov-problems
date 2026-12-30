# Curated by Paata Ivanisvili
# Hostile audit of Theorem H, Corollaries H1, H2: extremal values M = sup{|p(0)| : p in H_Lambda, |p|<=1 on E} for explicit sets E and lists Lambda.
# Lawson iteration: for every probability weight w on E: M <= K_w(0) (upper bound), and M >= 1/max_E|p_w| for the minimiser p_w(0)=1 (lower bound).
# Lists are given by clusters: (w_l, k_l) = frequency w_l with multiplicity k_l (limit of k_l frequencies close together), basis P_k(2t-1)e^{i w_l t}.
import numpy as np, sys
from numpy.polynomial.legendre import legvander
from multiprocessing import Pool
def grid(E, N=1600):
    L = sum(b - a for a, b in E); t = []
    for a, b in E:
        k = max(24, int(N * (b - a) / L)); s = np.cos(np.pi * (np.arange(k) + .5) / k); t.append((a + b) / 2 + (b - a) / 2 * np.concatenate([[1.], s, [-1.]]))
    return np.concatenate(t)
def basis(cl, t):
    t = np.atleast_1d(t); return np.hstack([legvander(2 * t - 1, k - 1) * np.exp(1j * w * (t - .0))[:, None] for w, k in cl])
def M(cl, E, it=250, N=1600):
    t = grid(E, N); A = basis(cl, t); a0 = basis(cl, 0.)[0]; w = np.ones(len(t)) / len(t); best = (0, np.inf)
    for i in range(it):
        Q, R = np.linalg.qr(np.sqrt(w)[:, None] * A); y = np.linalg.solve(R.T, a0)     # p=A c, values: a0 c = y.(R c)
        K2 = np.vdot(y, y).real; c = np.linalg.solve(R, y.conj()) / K2; v = abs(A @ c)
        best = (max(best[0], 1 / v.max()), min(best[1], np.sqrt(K2)))
        if best[1] / best[0] < 1.002: break
        w = w * v; w /= w.sum()
    return best
def comb(r, dens, first_gap=True):
    K = int(round(1 / r)); return [((k + 1 - dens) * r, (k + 1) * r) if first_gap else (k * r, (k + dens) * r) for k in range(K)]
SETS = {"[0.1,1] (d=.9, gap at the end)": ([(.1, 1.)], .9), "comb r=1/10 d=.9": (comb(.1, .9), .9), "comb r=1/10 d=.55": (comb(.1, .55), .55), "comb r=1/24 d=.55": (comb(1 / 24, .55), .55),
        "multi-scale d>=.55": ([(.45 * .1, .1), (.1 + .25 * .15, .25), (.25 + .4 * .25, .5), (.5 + .45 * .5, 1.)], .6)}
def job(a):
    name, seed = a; E, d = SETS[name]; rng = np.random.default_rng(seed); out = []
    m = int(rng.integers(2, 11)); n = m + 1; kind = seed % 5
    def lst(par):
        if kind == 0: return [(0., n)]                                                   # polynomials
        if kind == 1: k = int(np.clip(round(par[0] * n), 1, n - 1)); return [(0., k), (np.exp(par[1]) * m, n - k)]     # two clusters
        if kind == 2: return [(np.exp(par[1]) * j, 1) for j in range(n)]                    # progression
        if kind == 3: x = np.cumsum(np.exp(3 * np.asarray(par[2:2 + n]))); x = (x - x[0]) / (x[-1] - x[0]); return [(np.exp(par[1]) * m * s, 1) for s in x]
        k = max(1, n // 3); return [(0., k), (np.exp(par[1]) * m, k), (np.exp(par[1] + .7 * np.tanh(par[2])) * m * 1.5, n - 2 * k)] if n >= 3 else [(0., n)]
    par = np.concatenate([[rng.random(), rng.uniform(.5, 5)], rng.normal(size=n) * .5]); f = lambda q: M(lst(q), E, 60, 700)
    try: cur = f(par)
    except Exception: return []
    for i in range(0 if kind == 0 else 40):
        q = par + rng.normal(size=len(par)) * rng.choice([.03, .15, .5])
        try: v = f(q)
        except Exception: continue
        if v[0] > cur[0] and v[1] / v[0] < 1.5: cur, par = v, q
    lo, hi = M(lst(par), E, 400, 2400); return [(name, kind, m, lo, hi, hi ** (1 / m), [(round(float(w), 2), k) for w, k in lst(par)])]
if __name__ == "__main__":
    for m in (3, 8): lo, hi = M([(0., m + 1)], [(.1, 1.)], 600); print("control: polynomials, E=[.1,1], m=%d: %.4f <= M <= %.4f, exact T_m(2/.9-1) = %.4f" % (m, lo, hi, np.cosh(m * np.arccosh(2 / .9 - 1))))
    with Pool(8) as P: R = [x for r in P.imap_unordered(job, [(s, k) for s in SETS for k in range(int(sys.argv[1]))]) for x in r]
    kn = ["polynomials", "two clusters", "progression", "general list", "three clusters"]
    for s in SETS:
        d = SETS[s][1]; print("%s: bound of Theorem H e^b, b>max(C0,log2/d): %.3f ; 4|I|/|E| = %.3f" % (s, max(3.5911, 2 ** (1 / d)), 4 / sum(b - a for a, b in SETS[s][0])))
        for k in range(5):
            S = [x for x in R if x[0] == s and x[1] == k]
            if S: x = max(S, key=lambda y: y[5]); print("   %-14s max M^(1/m) = %.4f (m=%d, M in [%.4g,%.4g])" % (kn[k], x[5], x[2], x[3], x[4]), x[6][:4])
