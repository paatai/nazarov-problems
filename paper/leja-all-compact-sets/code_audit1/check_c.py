# Curated by Paata Ivanisvili
# Separate test of 0 <= c_s <= 2*lambda (Lemma 2.2) on random separated sets; c_s = minus the multiplier of the bordered system.
import numpy as np
rng = np.random.default_rng(11)
def cs(x):
    D = np.abs(x[:, None]-x[None, :]); n = len(x)-1; d = (D + 9*np.eye(n+1)).min()
    lam = np.log(10/d); k = np.where(D > 0, -np.log(np.where(D > 0, D, 1)), 2*lam); out = []
    for s in range(n):
        S = np.arange(s+1, n+1); m = len(S); A = np.ones((m+1, m+1)); A[m, m] = 0; A[:m, :m] = k[np.ix_(S, S)]
        sol = np.linalg.solve(A, np.append(k[S, s], 1.0)); out.append(sol[m])
    out = -np.array(out); return out/(2*lam), out
lo, hi, lomax = 9, -9, -9
for _ in range(400):
    m = int(rng.integers(3, 45)); x = []
    while len(x) < m:
        z = 0.5*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        if all(abs(z-w) > 0.02 for w in x): x.append(z)
    r, c = cs(np.array(x)); lo = min(lo, c.min()); hi = max(hi, r.max()); lomax = max(lomax, c.min())
print('400 random sets: min c = %.4g, max c/(2 lambda) = %.4f, largest value of (min over s of c_s) = %.3f' % (lo, hi, lomax))
