# Curated by Paata Ivanisvili
# Hostile audit of Theorem H: lists resonant with a comb E of period rho and density d, base point 0 in the middle of a gap (large gaps in the list, spread S >> m/|I|).
import numpy as np, sys
from multiprocessing import Pool
from test_H_extremal import M
def halfcomb(K, d): r = 1 / K; g = (1 - d) / 2; return [((k + g) * r, (k + 1 - g) * r) for k in range(K)]
def job(a):
    K, d, seed = a; rng = np.random.default_rng(seed); E = halfcomb(K, d); h = 2 * np.pi * K; m = int(rng.integers(2, 11)); n = m + 1
    if seed < 9: m = seed + 2; n = m + 1; cl = [(h * j, 1) for j in range(n)]
    else:
        T = int(rng.integers(2, min(n, 6) + 1)); mult = np.ones(T, int); 
        for _ in range(n - T): mult[rng.integers(0, T)] += 1
        cl = [(h * j * (1 + (rng.random() < .5) * .1 * rng.normal()), int(k)) for j, k in enumerate(mult)]
    f = lambda c: M(c, E, 60, 1400)
    try: cur = f(cl)
    except Exception: return None
    for i in range(30 if seed >= 9 else 0):
        c = [(w * (1 + rng.choice([.003, .03, .2]) * rng.normal()), k) for w, k in cl]
        try: v = f(c)
        except Exception: continue
        if v[0] > cur[0] and v[1] / v[0] < 1.3: cur, cl = v, c
    lo, hi = M(cl, E, 400, 3000); return (K, d, m, lo, hi, hi ** (1 / m), [(round(w / h, 3), k) for w, k in cl])
if __name__ == "__main__":
    with Pool(8) as P: R = [x for x in P.imap_unordered(job, [(K, d, s) for K in (8, 16) for d in (.9, .55, .3) for s in range(int(sys.argv[1]))]) if x]
    for K in (8, 16):
        for d in (.9, .55, .3):
            S = [x for x in R if x[0] == K and x[1] == d]; x = max(S, key=lambda y: y[5]); s = 1 / np.sin(np.pi * d / 2)
            print("comb with %d teeth, d=%.2f: max M^(1/m) = %.4f (m=%d) frequencies/h, multiplicity: %s ; progression limit %.4f ; e^b: %.3f ; 4/d = %.3f" % (K, d, x[5], x[2], x[6][:5], s + np.sqrt(s * s - 1), max(3.5911, 2 ** (1 / d)), 4 / d))
