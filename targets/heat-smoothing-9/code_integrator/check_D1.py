# Curated by Paata Ivanisvili
# N213, text D1: independent check by the integrator (no proof uses it). q = p/2, kappa = 1-2/p, R = |f|^{q} sgn f, N = number operator on {-1,1}^n, E_j = mean over x_j.
# (1) for real f with mean 0:  sum_j(|f|_p^p - |E_j f|_p^p)  >=  E R N R + kappa E|R| N|R|  >=  E R^2      (the second inequality is (SC) of the sheet for d = 1)
# (2) (KEY_3) with kappa^2 fails for e_3 on 5 variables at p = 2.5, while (SC) with d = 3 holds there; (3) biased bits; (4) known rate for d = 1 against the bound that follows from (1).
import numpy as np
from fractions import Fraction as Fr
from scipy.optimize import minimize
rng = np.random.default_rng(11)
def pts(n): return np.array([[1 - 2 * ((k >> i) & 1) for i in range(n)] for k in range(2**n)])
def flips(n): k = np.arange(2**n); return [k ^ (1 << i) for i in range(n)]
def three(f, p, n):
    q = p / 2; ka = 1 - 2 / p; fl = flips(n); R = np.sign(f) * abs(f)**q; T = abs(R)
    en = lambda h: sum(((h - h[i])**2).mean() for i in fl) / 4
    return sum((abs(f)**p).mean() - (abs((f + f[i]) / 2)**p).mean() for i in fl), en(R) + ka * en(T), (R**2).mean()
for p in (2.2, 3., 4., 6., 12.):
    m1 = m2 = 9.
    for n in (1, 2, 3, 4):
        for tr in range(12):
            def obj(u, k):
                f = u - u.mean(); s = three(f, p, n); return (s[0] / s[1], s[1] / s[2])[k] if s[2] > 0 else 9.
            for k in (0, 1):
                r = minimize(obj, rng.normal(size=2**n), args=(k,), method="L-BFGS-B", options=dict(maxiter=300)); m1, m2 = (min(m1, r.fun), m2) if k == 0 else (m1, min(m2, r.fun))
    print(f"p={p:4.1f}: smallest quotient (left / middle) = {m1:.6f}, (middle / right) = {m2:.6f}   (both should be >= 1)")
n = 5; X = pts(n); from itertools import combinations
f = sum(X[:, list(c)].prod(1) for c in combinations(range(n), 3)).astype(float); p = 2.5; q = p / 2; ka = 1 - 2 / p; R = np.sign(f) * abs(f)**q; T = abs(R)
co = lambda h: {len(S): 0 for S in ()} or [sum((h * X[:, list(S)].prod(1)).mean()**2 for S in combinations(range(n), k)) if k else h.mean()**2 for k in range(n + 1)]
a, b = co(R), co(T); print("e_3 on 5 variables, p=2.5: <(3-N)_+R,R> / (kappa^2 <min(N,3)|R|,|R|>) =", round(sum((3 - k) * a[k] for k in range(3)) / (ka**2 * sum(min(k, 3) * b[k] for k in range(6))), 6), "(> 1: the condition (KEY_3) fails);  (E RNR + kappa E|R|N|R|)/(3 E R^2) =", round((sum(k * a[k] for k in range(6)) + ka * sum(k * b[k] for k in range(6))) / (3 * (R**2).mean()), 6), "(>= 1: (SC) holds)")
P = [Fr(7, 8), Fr(1, 8)]; F = {(0, 0): 5, (0, 1): -16, (1, 0): -16, (1, 1): -21}; pr = lambda x: P[x[0]] * P[x[1]]
E1 = lambda x: sum(P[i] * F[(i, x[1])] for i in (0, 1)); E2 = lambda x: sum(P[i] * F[(x[0], i)] for i in (0, 1))
print("biased bits, p=4: E f =", sum(pr(x) * F[x] for x in F), " sum_j |E_j f|_4^4 =", float(sum(pr(x) * (E1(x)**4 + E2(x)**4) for x in F)), " (n-1)|f|_4^4 =", float(sum(pr(x) * Fr(F[x])**4 for x in F)), "(the inequality is false for biased bits)")
for p in (2.5, 4., 6., 10.): print(f"d=1, p={p}: rate from the theorem 1/p = {1/p:.4f}, rate from (SC) with the comparison of forms 2/p = {2/p:.4f}, rate of Heilman-Mossel-Oleszkiewicz = {(2*p-2)/(p*p-2*p+2):.4f}")
