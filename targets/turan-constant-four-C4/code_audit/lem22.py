# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Lemma 2.2: Y |grad (P_Y * log|p|)(X)| / m <= 2.71 ?  Hill climbing over p with frequencies in (1/b)Z.
# p = P(v), v = e^{ix/b}; outer part in the lower half plane: zeros reflected into |v| <= 1.
# P_Y*log|p|(x) = log|P~(v)| - deg(P) Y/b at v = e^{(ix+Y)/b}, P~ = leading coefficient-type constant times prod (v-v~_k).
import sys
import numpy as np
rnd = np.random.default_rng(int(sys.argv[1])); runs = int(sys.argv[2]); steps = int(sys.argv[3])

def grad(ex, c, b, Y):
    d = ex[-1]; P = np.zeros(d+1, complex)
    for e, z in zip(ex, c): P[d-e] = z
    r = np.roots(P)
    r = np.where(np.abs(r) > 1, 1/np.conj(r), r)
    v = np.exp(Y/b)                       # X = 0
    f = np.sum(v/(v-r))                   # v d/dv log P~
    # d/dx log|P~| = Re( i f / b ), d/dY = Re( f / b ) - d/b
    return np.hypot(-f.imag/b, f.real/b-d/b), f.real/b-d/b

best = {}
for t in range(runs):
    n = int(rnd.integers(2, 7)); b = int(rnd.choice([1, 2, 3, 5]))
    ex = [0]+list(np.cumsum(rnd.integers(1, 5, size=n-1))); ex = [int(e) for e in ex]
    lm = rnd.normal(size=n); ph = rnd.uniform(0, 2*np.pi, n); lY = rnd.normal()*1.5
    val = lambda lm, ph, lY: np.exp(lY)*grad(ex, np.exp(lm+1j*ph), b, np.exp(lY))[0]/(n-1)
    f = val(lm, ph, lY); sig = .5; fail = 0
    for _ in range(steps):
        a, p, y = lm+sig*rnd.normal(size=n), ph+sig*rnd.normal(size=n), lY+sig*rnd.normal()
        if abs(y) > 7: continue
        g = val(a, p, y)
        if g > f: lm, ph, lY, f = a, p, y, g; fail = 0; sig = min(1, sig*1.3)
        else:
            fail += 1
            if fail > 20: sig = max(1e-5, sig*.6); fail = 0
    if f > best.get(n, (0,))[0]: best[n] = (f, ex, b, float(np.exp(lY)))
for n in sorted(best): print('n=%d  max Y|grad|/m = %.5f  exponents %s /%d  Y=%.3g' % (n, *best[n]))
