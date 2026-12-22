# Curated by Paata Ivanisvili
# Check of the triangular construction: for r-separated heads, the explicit v (polynomial with v(0)=1 and (vD)^(k)=0 on K)
# has norm <= 2^n (E_0(k_n)/|d_0|)^r; compare with the exact cost (Gram formula).
import sys, math
sys.path.insert(0, '.')
import numpy as np
from cost import psi_minus_nu, delta_series, cost, threshold_intervals
from flint import acb

def construct(delta, K):
    # delta = coefficients of D/D(0) (arb); returns (S_n bound, ||v||_2, max constraint residual)
    K = sorted(K)
    absd = [abs(z) for z in delta]
    E0 = []
    run = absd[0]; best = [0]
    for q in range(len(delta)):
        if absd[q] > run:
            run = absd[q]
        E0.append(run)
    m = []; c = []
    prev = 0
    for i, k in enumerate(K):
        P = k - prev - 1                               # allowed positions p in [0, P]
        p = max(range(P + 1), key=lambda q: float(absd[q].mid()))
        R = delta[k]
        for mi, ci in zip(m, c):
            if k - mi >= 0:
                R += ci * delta[k - mi]
        ci = -R / delta[p]
        m.append(k - p); c.append(ci); prev = k
    # verify constraints
    res = 0.0
    for k in K:
        t = delta[k]
        for mi, ci in zip(m, c):
            if k - mi >= 0:
                t += ci * delta[k - mi]
        res = max(res, float(abs(t).mid()))
    S = 1 + sum(float(abs(x).mid()) for x in c)
    nv = math.sqrt(1 + sum(float(abs(x).mid()) ** 2 for x in c))
    return S, nv, res, float(E0[K[-1]].mid())

def rsep(K):
    K = sorted(K); r = 1
    while True:
        ok = all(K[i] - (K[i - 1] if i >= 1 else 0) - 1 >= (K[i - r] if i - r >= 0 else 0) for i in range(len(K)))
        if ok:
            return r
        r += 1

rng = np.random.default_rng(7)
for name, K in [('ratio2.5', [int(2.5 ** j) + 1 for j in range(1, 9)]),
                ('(3/2)^j', [int(1.5 ** j) for j in range(4, 16)]),
                ('2^j-1', [2 ** j - 1 for j in range(1, 9)]),
                ('fib', [3, 5, 8, 13, 21, 34, 55, 89, 144, 233])]:
    r = rsep(K); n = len(K)
    for trial in range(3):
        if trial == 0:
            comp = [(0.40, 0.60)]
        elif trial == 1:
            comp = threshold_intervals(K, rng.uniform(0, 6.3, n), 0.2)
        else:
            cen = np.sort(rng.uniform(0, 1, 30)); w = rng.dirichlet(np.ones(30)) * 0.2
            comp = [(a, a + l) for a, l in zip(cen, w)]
        for L in (10.0, 30.0):
            beta, s = psi_minus_nu(comp, max(K))
            d = delta_series(s, L, max(K))
            S, nv, res, E = construct(d, K)
            ex = cost(d, K)
            bound = 2 ** n * E ** r
            print("%-8s r=%d n=%d F#%d beta=%.2f L=%g: exact log cost %.3f <= log||v|| %.3f <= log S %.3f <= log 2^n E^r %.3f (resid %.1e)" % (
                name, r, n, trial, beta, L, math.log(ex), math.log(nv), math.log(S), math.log(bound), res), flush=True)
