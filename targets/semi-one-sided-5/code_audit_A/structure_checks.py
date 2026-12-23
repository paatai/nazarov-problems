# Curated by Paata Ivanisvili
"""Checks of Proposition 3, Theorem 1 and Theorem 2 with own code (double precision or exact), and of the further equality cases of Conjecture X."""
import numpy as np
from fractions import Fraction as Q
from math import factorial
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
# (a) determinant formula against direct minimization; (b) sum over translates; det B >= 1
e1 = e2 = 0; mn = 9
for _ in range(300):
    at = rnd(); K = sorted(rng.choice(np.arange(1, 13), rng.integers(1, 5), replace=False).tolist()); v, d = lsq(at, K); c = (abs(v)**2).sum()
    a, b = np.linalg.det(B(d, K)).real, np.linalg.det(B(d, [k-1 for k in K])).real; e1 = max(e1, abs(a/b/c-1)); mn = min(mn, a, b)
    M = sum(w for w, t in at); m = max(K)+60; dd = delta(muhat(at, m), m); s = np.log(np.linalg.det(B(dd, [k+55 for k in K])).real)-np.log(np.linalg.det(B(dd, [k-1 for k in K])).real); e2 = max(e2, s/(2*M*len(K)))
print('(a) largest relative error of cost^2 = det B[K]/det B[K-1]: %.1e; smallest determinant %.6f | (b) largest sum of log cost^2 over 56 translates / (2 M |K|): %.4f (<= 1)' % (e1, mn, e2))
# (c) first variation, also for signed nu that keeps mu + eps nu >= 0
er = 0
for _ in range(200):
    at = rnd(4); K = sorted(rng.choice(np.arange(1, 11), rng.integers(1, 5), replace=False).tolist()); v, d = lsq(at, K); nu = [(rng.normal()*w, t) for w, t in at]+[(rng.uniform(), rng.uniform(0, 6.28))]
    f = lambda h: np.log((abs(lsq(at+[(h*w, t) for w, t in nu], K)[0])**2).sum()); h = 1e-5; num = (-3*f(0)+4*f(h)-f(2*h))/2/h; V = lambda t: abs(np.polyval(v[::-1], np.exp(1j*t)))**2
    ex = 2*(sum(w*V(t) for w, t in nu)/(abs(v)**2).sum()-sum(w for w, t in nu)); er = max(er, abs(num-ex)/(1+abs(ex)))
print('(c) largest error of the right derivative: %.1e' % er)
# Theorem 1: h in H^2 with a sparse head, small on F = complement of an arc E; |h^(N)| <= sqrt2 rho^{1-beta} cost_mu(K)
wr = 0
for _ in range(60):
    beta = rng.uniform(.1, .5); l = rng.uniform(.3, 5); rho = np.exp(-l); N = int(rng.integers(3, 14)); K = sorted(rng.choice(np.arange(1, N+1), rng.integers(1, 4), replace=False).tolist()); m = 220
    q = np.arange(1, m+1); mu = np.concatenate([[l*beta], l*np.sin(np.pi*q*beta)/(np.pi*q)]); L = N; dd = delta(mu, L); A = np.array([[dd[k-i] if i <= k else 0 for i in range(1, L+1)] for k in K]); b = -np.array([dd[k] for k in K]); u = np.linalg.pinv(A)@b; c = np.sqrt(1+(abs(u)**2).sum())
    # extremal h: maximize h_N subject to int |h|^2 (rho^-2 on F, 1 on E) <= 2, head positions free, other coefficients below N zero, frequencies up to 60
    fr = [N-k for k in K if N-k >= 0]+list(range(N, 60)); G = np.array([[(rho**-2 if r == s else 0)+(1-rho**-2)*(beta if r == s else np.sin(np.pi*(r-s)*beta)/(np.pi*(r-s))) for s in fr] for r in fr]); i = fr.index(N); hN = np.sqrt(2*np.linalg.inv(G)[i, i]); wr = max(wr, hN/(np.sqrt(2)*rho**(1-beta)*c))
print('Theorem 1: largest |h^(N)| / (sqrt2 rho^(1-beta) cost) over 60 cases (E an arc, best h with 60 frequencies): %.6f (<= 1)' % wr)
# further equality cases of Conjecture X: K = d{1,...,n}, mass M spread uniformly over the d-th roots of a point
for d_, n, M in ((2, 1, 3.), (3, 2, 1.5), (4, 3, 2.), (5, 2, .7)):
    at = [(M/d_, 2*np.pi*j/d_+.3) for j in range(d_)]; v, d = lsq(at, [d_*i for i in range(1, n+1)]); print('K = %d{1..%d}, uniform measure on %d points, M = %g: cost/D(M,n) = %.12f' % (d_, n, d_, M, np.sqrt((abs(v)**2).sum())/D(n, M)))
