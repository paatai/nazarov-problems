# Curated by Paata Ivanisvili
# Sign rule (Lemma 3.3) beyond 2.19, lists without symmetry: random and clustered configurations in [0,1], h(b-a) = H (run of the merger for Remark 3.4).
# d/ds log|q_s(x)/q_s(x*)| = Re( W ), computed from determinants in 80 digits; reported: number of wrong signs and the smallest value of (right sign)*derivative*distance.
import numpy as np, mpmath as mp, sys, time
mp.mp.dps = 80; rng = np.random.default_rng(int(sys.argv[2])); H = float(sys.argv[1]); end = time.time() + float(sys.argv[3])
def det(L, P, dlast=False):                       # det of (e^{i l p}), last row differentiated in p if dlast
    n = len(L); M = mp.matrix(n, n)
    for i, p in enumerate(P):
        for j, l in enumerate(L): M[i, j] = mp.expj(l*p)*(1j*l if dlast and i == n - 1 else 1)
    return mp.det(M)
bad = tot = 0; low = mp.inf
while time.time() < end:
    n = int(rng.integers(2, 8)); g = H*np.where(rng.random(n - 1) < .7, 1, rng.random(n - 1)**rng.integers(1, 4)); L = np.concatenate([[0], np.cumsum(np.maximum(g, 1e-3))]); L = [mp.mpf(float(v)) for v in L - L[-1]/2]
    k = rng.integers(0, 4); p = rng.random(n + 1) if k == 0 else np.clip(rng.choice([0., 1., .5, rng.random()], n + 1) + rng.normal(size=n + 1)*10.0**rng.uniform(-3, -1), 0, 1) if k < 3 else np.where(rng.random(n + 1) < .5, rng.random(n + 1)*.05, 1 - rng.random(n + 1)*.05)
    if np.min(np.diff(np.sort(p))) < 1e-7: continue
    T = [mp.mpf(float(v)) for v in p[:n - 2]]; xs, x = sorted(p[n - 2:n]); s = p[n]; xs, x, s = (mp.mpf(float(v)) for v in (xs, x, s))
    D = mp.re(det(L, T + [x, s], True)/det(L, T + [x, s]) - det(L, T + [xs, s], True)/det(L, T + [xs, s])); want = -1 if xs < s < x else 1
    v = want*D*min(abs(s - x), abs(s - xs)); bad += v <= 0; tot += 1; low = min(low, v)
print('h(b-a) = %.4f, n <= 7, no symmetry: %d configurations, wrong signs: %d, smallest value %s' % (H, tot, bad, mp.nstr(low, 4)))
