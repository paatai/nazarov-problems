"""Lemma 2: for |E|<=a, E in (-infty,0), a>=2|x|: omega_z((-infty,0) minus E) >= (1/pi) arctan(y/(a+x)).  Random unions of intervals.
Also the Gaussian test of S1: sup of F(a,b)=log(1/(tau(a)+sigma(b)))/(ab) over a,b>=A for f=exp(-pi x^2) tends to 2 pi."""
import numpy as np
from scipy.special import log_ndtr
rng = np.random.default_rng(1)
om = lambda z, p, q: (np.arctan((q-z.real)/z.imag)-np.arctan((p-z.real)/z.imag))/np.pi
worst = np.inf
for _ in range(100000):
    a = 10**rng.uniform(-1, 2); x = rng.uniform(-a/2, a); y = 10**rng.uniform(-3, 2); z = complex(x, y)
    n = rng.integers(1, 6); L = rng.dirichlet(np.ones(n))*a*rng.uniform(0.5, 1); gaps = rng.exponential(a*10**rng.uniform(-3, 0), n)
    t = 0.0; hE = 0.0
    for g, l in zip(gaps, L):
        hE += om(z, t-g-l, t-g); t -= g+l
    left = om(z, -1e300, 0.0)-hE
    worst = min(worst, left-np.arctan(y/(a+x))/np.pi)
print("min of omega_z(R_- minus E) - (1/pi)arctan(y/(a+x)) over 100000 random cases: %.3e (must be >= 0 up to rounding)" % worst)
# tau(a)=int_a^infty e^{-2 pi x^2}dx = 2^{-1/2} * Phi(-2 sqrt(pi) a)
lt = lambda a: log_ndtr(-2*np.sqrt(np.pi)*a)-0.5*np.log(2)
for A in (1, 2, 4, 8, 16, 32):
    g = A*np.linspace(1, 4, 601); T = lt(g)
    F = -np.logaddexp(T[:, None], T[None, :])/(g[:, None]*g[None, :]); i, j = np.unravel_index(F.argmax(), F.shape)
    print("Gaussian: A=%2d  sup F=%.5f at a=%.2f b=%.2f   (2 pi=%.5f)" % (A, F.max(), g[i], g[j], 2*np.pi))
