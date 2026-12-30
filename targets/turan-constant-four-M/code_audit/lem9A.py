# Curated by Paata Ivanisvili
# Lemma 9A.1: sup over t_1..t_d in [0,1], b in [0,1] of  A*|{a: prod max(1,|b-t_s|/|a-t_s|) > A^d}|/4  (must stay below 1 for A <= 4/delta_0).
# Hill climbing on a fine grid; comparison with the value (A/(A+1))^2 of Chebyshev zeros on an end interval (d -> infinity).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); a = (np.arange(20000)+0.5)/20000

def val(t, b, A):
    s = np.zeros_like(a)
    for u in t: s += np.maximum(0, np.log(abs(b-u)+1e-300)-np.log(abs(a-u)+1e-300))
    return A*np.mean(s > len(t)*np.log(A))/4

for A in (2.0, 4.0, 8.0, 20.0, 80.0):
    for d in (4, 12):
        best = 0
        for st in range(6):
            kind = st % 3
            t = rng.random(d) if kind == 0 else rng.random(d)*4/A if kind == 1 else np.where(rng.random(d) < 0.5, rng.random(d)*2/A, 1-rng.random(d)*2/A)
            t = np.clip(t, 0, 1); b = rng.choice([1.0, rng.random()]); f = val(t, b, A); step = 0.2/A**0.5
            for it in range(2500):
                w = np.clip(t+step*rng.normal(size=d)*(rng.random(d) < 0.4), 0, 1); c = np.clip(b+step*rng.normal()*(rng.random() < 0.3), 0, 1); g = val(w, c, A)
                if g >= f: t, b, f = w, c, g
                else: step = max(step*0.997, 1e-4)
            best = max(best, f)
        l = 4*A/(A+1)**2
        print("A %5.1f d %2d: largest A|X|/4 = %.4f; Polya bound 2^(-1/d) = %.4f; Chebyshev value for d->inf (A/(A+1))^2 = %.4f" % (A, d, best, 2**(-1/d), (A/(A+1))**2), flush=True)
