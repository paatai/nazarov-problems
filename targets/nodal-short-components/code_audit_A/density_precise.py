# Hostile audit A, supplement to test 4 (made after the verdict was saved): the density nu_eta(0) with small errors. Usage: python3 -u density_precise.py 300
# nu_eta(0) = E D by  E D^0_t (quadrature, hypoexponential law) times the mean weight of the true event under the law (6.1) (Gibbs + exact loops)
import sys, numpy as np
from exact_loops import loop
from law_of_modes import gibbs, mu, j
from scipy.integrate import quad
ks = np.arange(2, 13); m = np.array([mu(k) for k in ks])
def cdf(mm):   # P(sum mm_k R_k <= y) by partial fractions
    c = np.array([np.prod([a/(a-b) for b in mm if b != a]) for a in mm])
    return lambda y: np.sum(c*(-np.expm1(-y/mm)))
def ED0(t):
    F3 = cdf(m[1:]); m2 = m[0]
    x, w = np.polynomial.legendre.leggauss(60)
    def inner(a):  # E[(a^2-R_2) 1{S<=t a^2}] given a_0=a
        y = t*a*a; top = min(y/m2, 60.); r = (x+1)/2*top; ww = w/2*top
        return np.sum(ww*(a*a-r)*np.exp(-r)*np.array([F3(y-m2*q) for q in r]))
    aa, wa = np.polynomial.legendre.leggauss(200); a = (aa+1)/2*9.; wa = wa/2*9.
    return 2*np.sum(wa*np.exp(-a*a/2)/np.sqrt(2*np.pi)*np.array([inner(q) for q in a]))/(4*np.pi)
rng = np.random.default_rng(21); sw = int(sys.argv[1])
for eta, c in ((.5, 1.25), (.6, 1.25), (1., 1.3), (1.5, 1.35), (2., 1.4)):
    kk, mm, a, R = gibbs(c*eta, 12, sw, rng); S, Ch = a.shape; a = a.ravel()*rng.choice([-1., 1.], S*Ch); R = R.reshape(S*Ch, -1)
    s = np.sqrt(R)*np.exp(2j*np.pi*rng.random(R.shape))/a[:, None]; Q = (R@mm)/a**2
    ex = np.concatenate([loop(q, kk) for q in np.array_split(s, max(1, len(s)//4000))])-2*np.pi*j
    w = np.clip((eta-ex)/(eta/2), 0, 1); w[~np.isfinite(ex)] = 0
    W = w.reshape(S, Ch).mean(0); e = ED0(c*eta); q = np.sort(Q[w > 0]/(c*eta))[-3:]
    print(f'eta={eta}: E D^0_t={e:.5e}, mean weight {W.mean():.4f}+-{W.std(ddof=1)/np.sqrt(Ch):.4f}, nu(0) = {e*W.mean():.4e}+-{e*W.std(ddof=1)/np.sqrt(Ch):.1e}; largest Q/t on the event {q}', flush=True)
