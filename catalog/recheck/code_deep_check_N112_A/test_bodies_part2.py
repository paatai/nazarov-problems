# Curated by Paata Ivanisvili
# Deep check N112 (reader A): floating-point test of Propositions "ent", "support", "fourth" and of the deficits a, p on explicit bodies.
# Bodies: cube, cross-polytope, l_p balls, cylinders B^k x [-L,L]^(n-k) (all dilations of the second factor), direct sums.  Usage: python3 test_bodies_part2.py
import numpy as np
from scipy.special import gammaln
rng = np.random.default_rng(1)
lk = lambda n: n/2*np.log(np.pi)-gammaln(n/2+1)
Psi = lambda p, n, c: p+n/2*np.log(1+c*p/(3*n))
def report(name, n, a, p):
    print('%-34s n=%3d  a/n=%.5f  p/a=%.4f  a/Psi_2.92(p)=%.4f  a/Psi_2.895(p)=%.4f  h_ent-(1/2)logdet per n=%.5f' % (name, n, a/n, p/a, a/Psi(p, n, 2.92), a/Psi(p, n, 2.895), (lk(n)+n/2*np.log(n+2)-a)/n))
    assert a <= Psi(p, n, 2.895)*(1+1e-3), name
for n in (3, 4, 14, 30, 90, 250):
    G = rng.standard_normal((40000 if n < 100 else 8000, n)); U = G/np.linalg.norm(G, axis=1)[:, None]
    # l_p balls
    for q in (1, 1.2, 1.5, 3, 6, np.inf):
        if q == np.inf: lv = n*np.log(2); m2 = 1/3
        else:
            lv = n*np.log(2*np.exp(gammaln(1+1/q)))-gammaln(1+n/q)
            # E x_1^2 uniform on l_q ball: Gamma(3/q)Gamma(1+n/q)/(Gamma(1/q)Gamma(1+(n+2)/q))
            m2 = np.exp(gammaln(3/q)+gammaln(1+n/q)-gammaln(1/q)-gammaln(1+(n+2)/q))
        a = n/2*np.log((n+2)*m2)-(lv-lk(n)); qs = 1 if q == np.inf else (np.inf if q == 1 else q/(q-1))
        h = np.max(np.abs(U), 1) if qs == np.inf else np.sum(np.abs(U)**qs, 1)**(1/qs)
        p = n/2*np.log(np.mean(h**2))-(lv-lk(n)); report('l_%s ball' % q, n, a, p)
    # cylinder B^k x L*cube
    for k in sorted({1, n//2, n-1}):
        best = None
        for L in np.geomspace(.05, 20, 60):
            lv = lk(k)+(n-k)*np.log(2*L); C = np.r_[np.full(k, (n+2)/(k+2)), np.full(n-k, (n+2)*L*L/3)]
            a = .5*np.sum(np.log(C))-(lv-lk(n)); h = np.linalg.norm(U[:, :k], axis=1)+L*np.sum(np.abs(U[:, k:]), 1)
            p = n/2*np.log(np.mean(h**2))-(lv-lk(n)); r = a/Psi(p, n, 2.92)
            if best is None or r > best[0]: best = (r, a, p, L)
        report('B^%d x %.2f cube^%d (worst L)' % (k, best[3], n-k), n, best[1], best[2])
print('fourth cumulant per n: cube 1.44, product of Laplace 9, exponential of the Euclidean norm %.2f (n=100), bound 28.223' % (4/(101)**2*(3*100**2+600)/100))
