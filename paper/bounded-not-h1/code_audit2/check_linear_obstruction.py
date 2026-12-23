"""Audit 2: the obstruction of Theorem 4(b) is already present for LINEAR equations (A x)' = -x + L x.

A = diag(2^-k ; -2^-n), L x = eps * sum_n sum_{k != n} <x,e_k>/(n-k) f_n  (|L| <= pi*eps, L^2 = 0).
Trace h = sum eta_k e_k, eta_k = 1/(sqrt k log(k+1)).  A bounded solution has x_+(t) = e^{-t/a} h and
<x(0+),f_n> = eps*c_n + (exponentially small),  c_n = sum_{k != n} eta_k q_nk/(n-k),  q_nk = 2^n/(2^n+2^k).
Same bounds as in Step 3 (q_nk >= 1/2 for k<n, q_nk <= 2^{-(k-n)} for k>n), so (c_n) is not square summable.
Also checked: the general choice (8.6) with spread spectral measures, where q_nk = int w_n E_k dt.
"""
import numpy as np
def c(N):
    k = np.arange(1, 2*N+1); eta = 1/(np.sqrt(k)*np.log(k+1.0)); out = np.zeros(N)
    for n in range(1, N+1):
        q = 1/(1+2.0**np.clip(k-n, -1000, 1000)); kk = k != n
        assert np.all(q[k < n] >= .5) and np.all(q[k > n] <= 2.0**-(np.clip(k[k > n]-n, 0, 1000))*(1+1e-12)+1e-300)
        out[n-1] = np.sum(eta[kk]*q[kk]/(n-k[kk]))
    return out
C = c(3000); n = np.arange(1, 3001)
print("min_{n>=16} 8 sqrt(n) c_n = %.3f (must be >= 1)" % np.min(8*np.sqrt(n[15:])*C[15:]))
print("sum_{n<=N} c_n^2 for N=10,100,1000,3000:", np.round(np.cumsum(C**2)[[9, 99, 999, 2999]], 3))
rng = np.random.default_rng(5); bad = 0
for tr in range(20):
    K = 9; m = [1.0]
    for i in range(2*K): m.append(m[-1]*rng.uniform(.2, 1)/16)
    a = [None]+[m[2*i-1] for i in range(1, K+1)]; b = [None]+[m[2*i] for i in range(1, K+1)]
    meas = lambda c: (lambda p: (c*rng.uniform(.501, 1.999, 5), p/p.sum()))(rng.random(5))
    e = [None]+[meas(x) for x in a[1:]]; f = [None]+[meas(x) for x in b[1:]]
    for nn in range(1, K+1):
        for kk in range(1, K+1):
            if kk == nn: continue
            q = sum(pf*pk*(1/bf)/(1/bf+1/ak) for bf, pf in zip(*f[nn]) for ak, pk in zip(*e[kk]))
            bad += (kk < nn and q < .5) or (kk > nn and q > 2.0**-(kk-nn))
print("general choice (8.6): violations of (8.8) for q_nk = int w_n E_k dt:", bad); assert bad == 0
