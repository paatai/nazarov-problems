# Curated by Paata Ivanisvili
# Test of Proposition 5.2 and of the conventions: prediction error from the covariances
# against cost(K; lambda) from H^2, for a complex (non symmetric) weight.
import numpy as np
from numpy.linalg import solve
rng = np.random.default_rng(5)
n = 4096; x = 2*np.pi*np.arange(n)/n
def test(K, amp, L=400):
    d = 5
    c = amp*(rng.normal(size=d)+1j*rng.normal(size=d))/np.arange(1, d+1)
    lam = 2*np.real(sum(c[j-1]*np.exp(1j*j*x) for j in range(1, d+1)))   # mean 0, \hat\lambda(q)=c_q
    shift = rng.normal()
    w = np.exp(lam+shift)
    ft = lambda g: np.fft.fft(g)/n                 # \hat g(j)=int g e^{-ijx}
    R = ft(w)                                      # E X_k conj X_l = R[k-l]
    past = [k for k in range(1, L+1) if k not in K]
    # minimise E|X_0 - sum a_k X_{-k}|^2 ; normal equations sum_k a_k E X_{-k} conj X_{-l} = E X_0 conj X_{-l}
    G = np.array([[R[(-k+l) % n] for k in past] for l in past]); r = np.array([R[l % n] for l in past])
    a = solve(G, r); err2 = (R[0] - sum(np.conj(r)*a)).real
    # check: error^2 = E X_0 conj X_0 - sum a_k E X_{-k} conj X_0
    err2b = (R[0]-sum(a[i]*R[(-past[i]) % n] for i in range(len(past)))).real
    sigma = np.exp(0.5*np.mean(np.log(w)))
    # cost: delta = exp(-sum_{q>=1} \hat\lambda(q) z^q)
    z = np.exp(1j*x); delta = np.exp(-sum(c[q-1]*z**q for q in range(1, d+1)))
    dh = ft(delta)
    N = max(K) if K else 0
    p = np.zeros((len(K)+1, N+1), complex)
    for i, k in enumerate([0]+sorted(K)):
        for s in range(k+1): p[i, k-s] = np.conj(dh[s])
    # component of 1 orthogonal to span p_k
    one = p[0].copy(); P = p[1:]
    if len(K):
        Gm = P.conj() @ P.T
        coef = solve(Gm, P.conj() @ one); wv = one - coef @ P
    else: wv = one
    cost = 1/np.linalg.norm(wv)
    # function f = conj(A) - (1+u)/delta = -conj(w)/delta, inequality of Theorem A with index 0
    wx = sum(wv[j]*z**j for j in range(N+1)); f = -np.conj(wx)/delta
    fh = ft(f); bad = max([abs(fh[-k]) for k in range(1, 60) if k not in K] + [0])
    J = np.mean(np.maximum(np.log(np.abs(f)/np.linalg.norm(wv)), 0))
    return np.sqrt(err2), np.sqrt(err2b), sigma*cost, abs(fh[0]+1), bad, np.log(cost), len(K)+1+0.5*np.mean(np.maximum(lam, 0)), np.log(cost)/(len(K)+J)
for K in [{1}, {2}, {1, 2, 3}, {2, 5, 7}, {1, 4, 9, 16}, {3, 30}, set(range(1, 11))]:
    for amp in (0.3, 0.8):
        t = test(K, amp)
        print(sorted(K), amp, 'err=%.8f %.8f sigma*cost=%.8f |f^(0)+1|=%.1e other neg coeff=%.1e log cost=%.3f bound(C_A=1)=%.3f ratio Thm A=%.3f' % t)
