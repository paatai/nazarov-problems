# Curated by Paata Ivanisvili
# Sanity test (floating point, grid) of fact (4) of part (2): |{u_T >= v}+[-gamma/2,gamma/2]| <= |T| v/(v-gamma/4) for v > gamma/4, random T.
import numpy as np
rng = np.random.default_rng(11); n = 1600; worst = 0; cnt = 0
for trial in range(80):
    N = rng.integers(1, 9); L = 10**rng.uniform(-1, 0, N); G = 10**rng.uniform(-1.2, .5, N); iv = []; x = 0
    for i in range(N): iv.append((x, x+L[i])); x += L[i]+G[i]
    tot = iv[-1][1]; h = tot/n; t = h*(np.arange(n)+.5); In = np.zeros(n, bool)
    for a, b in iv: In |= (t > a) & (t < b)
    k = np.arange(1, n); c = 1/(np.pi*h)*np.concatenate([[0.], 1/k**2.]); A = -c[np.abs(np.subtract.outer(np.arange(n), np.arange(n)))]; np.fill_diagonal(A, np.pi/(3*h)); u = np.zeros(n); u[In] = np.linalg.solve(A[np.ix_(In, In)], np.ones(In.sum())); mT = In.sum()*h
    for v in u.max()*np.array([.02, .05, .1, .2, .3, .5, .7, .9, .98]):
        P = u >= v; e = np.flatnonzero(np.diff(np.concatenate([[0], P.astype(int), [0]])))*h
        for gam in 4*v*np.array([.02, .1, .3, .5, .7, .9]):
            m = 0; right = -9e9
            for a, b in zip(e[::2]-gam/2, e[1::2]+gam/2): m += max(0, b-max(a, right)); right = max(right, b)
            worst = max(worst, m/(mT*v/(v-gam/4))); cnt += 1
print('tests', cnt, 'largest quotient |P thickened|/(|T|v/(v-gamma/4)) = %.4f' % worst)
