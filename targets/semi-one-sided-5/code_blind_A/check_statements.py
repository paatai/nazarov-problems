# Curated by Paata Ivanisvili
# Checks of Theorem 2, Proposition 3 (a)-(d), Proposition 4 (equality) on random data; numerical evidence only.
import numpy as np, itertools
from lib import *
rng = np.random.default_rng(134)
def rand_mu(r): return rng.uniform(0, 2*np.pi, r), rng.dirichlet(np.ones(r))
wa = wc = w2 = 0; wb = t2 = -9e9; slack = []
for _ in range(300):
    r = rng.integers(1, 6); th, w = rand_mu(r); M = rng.uniform(.05, 2.5); m = rng.integers(2, 12); n = rng.integers(1, m+1)
    K = sorted(rng.choice(np.arange(1, m+1), n, replace=False)); d = expser(M*muhat(th, w, 60), -1); T = Tmat(d); B = T@T.conj().T
    v, c = solve(d, K); K1 = [k-1 for k in K]; det = lambda J: np.linalg.det(B[np.ix_(J, J)]).real
    wa = max(wa, abs(det(K)/det(K1)/c-1)); assert det(K) > 1-1e-9
    s = sum(np.log(solve(d, [k+i for k in K])[1]) for i in range(40)); slack.append(s/(2*M*n)); wb = max(wb, s-2*M*n)
    th2, w2_ = rand_mu(3); nu = np.concatenate([w2_, -w*rng.uniform(0, 1)]); tht = np.concatenate([th2, th]); eps = 1e-4
    cost = lambda e: np.log(solve(expser(M*muhat(th, w, 60)+e*muhat(tht, nu, 60), -1), K)[1])
    num = (cost(eps)-cost(-eps))/(2*eps); ex = 2*(np.sum(nu*abs(val(v, tht))**2)/c-nu.sum()); wc = max(wc, abs(num-ex)/(1+abs(ex)))
    vn, cn = solve(d, list(range(1, n+1))); inv = expser(M*muhat(th, w, 60), 1)[:n+1]
    w2 = max(w2, np.max(abs(vn-inv))/np.max(abs(inv))); t2 = max(t2, cn/D2(M, n)-1, np.max(abs(inv)/E(M, n))-1)
print('(a) relative error of det B[K]/det B[K-1] = cost^2: %.1e' % wa)
print('(b) max of sum_{i<40} log cost(K+i)^2 - 2M|K|: %.3f (must be <= 0); largest quotient %.3f' % (wb, max(slack)))
print('(c) derivative, central difference against the formula: %.1e' % wc)
print('Theorem 2: minimizer for {1..n} against (1/delta)_{<=n}: %.1e; max of cost^2/D^2 - 1 and of |coefficient|/E_q - 1: %.1e' % (w2, t2))
for M, n in ((.3, 1), (1., 3), (4., 5)):
    e = E(M, n); x = np.sum(e**2); h = 1e-5; dy = (D2(M+h, n)-D2(M-h, n))/(2*h); print('   y_n\' = 2(Psi_n(y_n)-y_n): n=%d M=%.1f  %.1e' % (n, M, abs(dy/(2*(np.sum(e)**2-x))-1)))
