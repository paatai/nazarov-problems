# Curated by Paata Ivanisvili
import numpy as np
rng = np.random.default_rng(3)
def delta(mu, m, s=-2):                              # coefficients of exp(s sum_{q>=1} mu_q z^q)
    d = np.zeros(m+1, complex); d[0] = 1
    for q in range(1, m+1): d[q] = s/q*sum(j*mu[j]*d[q-j] for j in range(1, q+1))
    return d
def muhat(at, m): return np.array([sum(w*np.exp(-1j*q*t) for w, t in at) for q in range(m+1)])
def lsq(at, K):                                      # direct minimization over v_1..v_m: the constraints (delta v)^(k) = 0, v_0 = 1; least-norm solution
    m = max(K); d = delta(muhat(at, m), m); A = np.array([[d[k-i] if i <= k else 0 for i in range(1, m+1)] for k in K]); b = -np.array([d[k] for k in K]); u = np.linalg.pinv(A)@b
    return np.concatenate([[1], u]), d
def B(d, J): return np.array([[sum(d[j-i]*np.conj(d[k-i]) for i in range(min(j, k)+1)) for k in J] for j in J])
def E(n, M):
    e = [1.0]
    for q in range(1, n+1): e.append(2*M/q*sum(j*e[q-j] for j in range(1, q+1)))
    return np.array(e)
D = lambda n, M: np.sqrt((E(n, M)**2).sum())
def rnd(J=None, Mx=3): J = J or rng.integers(1, 6); w = rng.exponential(size=J); return list(zip(w/w.sum()*rng.uniform(.2, Mx), rng.uniform(0, 2*np.pi, J)))
