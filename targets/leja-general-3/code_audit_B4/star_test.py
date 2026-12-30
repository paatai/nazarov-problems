# Curated by Paata Ivanisvili
# Test of the explicit inequality (*)  D(j,N) <= ell + sum_{j<i<N} log^+( C0 r_i/|x_i-x_j| ),  r_i = dist(x_i,{x_{i+1},...,x_N}),  C0 = exp(ell+(1+log 3)/e),
# on subsets of a line and of a circle, where the static condition holds with e = 1.
import numpy as np
rng = np.random.default_rng(7)
def cantor(n):
    x = np.array([0., 1.])
    for _ in range(n): x = np.r_[x/3, 2/3+x/3]
    return np.unique(x)
t = np.unique(np.r_[np.linspace(0, 1, 4001), 2.0**-np.linspace(0, 30, 400), 1-2.0**-np.linspace(0, 30, 400)])
sets = {'segment': t+0j, 'circle': .5*np.exp(2j*np.pi*np.linspace(0, 1, 6000, endpoint=False)), 'Cantor set': cantor(11)+0j, 'two intervals': np.r_[t/5, .6+.4*t]+0j}
N = 260
for name, K in sets.items():
    for mode, tau in (('max', 1.), ('random', .1), ('near x_0', .1), ('near last', .02)):
        logw = np.zeros(len(K)); k = int(rng.integers(len(K))); xs = [k]; M = [0.0]; lg = lambda x: np.log(np.maximum(abs(K-x), 1e-300)); rows = [lg(K[k])]; logw += rows[0]
        for m in range(1, N+1):
            Mm = logw.max(); M.append(Mm); ok = np.flatnonzero(logw >= Mm+np.log(tau)-1e-12)
            k = int(np.argmax(logw)) if mode == 'max' else int(rng.choice(ok)) if mode == 'random' else int(ok[np.argmin(abs(K[ok]-K[xs[0 if mode == 'near x_0' else -1]]))])
            xs.append(k); rows.append(lg(K[k])); logw += rows[-1]
        x = K[xs]; ell = np.log(1/tau); C0 = np.exp(ell+1+np.log(3)); A = np.log(np.maximum(abs(x[:, None]-x[None, :]), 1e-300)); worst = -1e9; Dm = 0
        d = abs(x[:, None]-x[None, :]); r = np.array([d[i, i+1:].min() if i < N else np.inf for i in range(N+1)])
        for j in range(N):
            D = M[N]-M[j]-A[j, j+1:N].sum(); rhs = ell+np.maximum(0, np.log(C0*r[j+1:N]/d[j, j+1:N])).sum(); worst = max(worst, D-rhs); Dm = max(Dm, D)
        print(f'{name:14s} {mode:10s} tau={tau}: max_j D(j,N) = {Dm:6.2f}, max_j (D - right side) = {worst:7.2f}  (must be <= 0)')
