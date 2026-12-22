# Curated by Paata Ivanisvili
# Independent check of Lemma 3.1 (integer flow) on samples of F (evidence only): the numbers g are integers, antisymmetric,
# and their sums around a square equal (number of zeros) - 1, where the zeros are counted separately as roots of local Taylor polynomials.
import numpy as np
rt = np.sqrt(np.pi)
def sample(seed, N=260):
    r = np.random.default_rng(seed)
    return (r.normal(size=N)+1j*r.normal(size=N))/np.sqrt(2)
def Fstar(zeta, z):                      # F(z) e^{-|z|^2/2}
    z = np.atleast_1d(z); t = np.exp(-abs(z)**2/2).astype(complex); out = zeta[0]*t
    for n in range(1, len(zeta)):
        t = t*z/np.sqrt(n); out = out+zeta[n]*t
    return out
K = np.arange(-12, 13)
def sig(z):                              # sigma(z) e^{-|z|^2/2} up to a positive constant
    z = np.atleast_1d(z); tau = 1j; v = z/rt; out = 0
    for n in range(-14, 15):             # theta_1(pi v), written with Gaussian factors to avoid overflow
        out = out+(-1)**n*np.exp(-np.pi*(n+.5)**2+(2*n+1)*1j*np.pi*v+z*z/2-abs(z)**2/2)
    return -1j*out*-1
def incr(zeta, a, b, m=600):
    while True:                          # refine the grid until all steps of the argument are small
        t = np.linspace(0, 1, m+1); z = a+(b-a)*t
        M = Fstar(zeta, z)/sig(z); d = np.angle(M[1:]/M[:-1])
        if abs(d).max() < 1: break
        m *= 8; assert m < 4e7
    h0, h1 = (np.angle(M[0])/2/np.pi) % 1, (np.angle(M[-1])/2/np.pi) % 1
    return d.sum()/2/np.pi, h0, h1
tot = 0; bad = 0; worst = 0; anti = 0
for seed in range(3):
    ze = sample(seed)
    # the 9 x 9 squares around 0; zeros from local Taylor expansions (T_mu F), one expansion for each square
    n = {}; g = {}
    R = 4
    for a in range(-R, R+1):
        for b in range(-R, R+1):
            mu = rt*(a+1j*b)
            th = np.exp(2j*np.pi*np.arange(256)/256); rad = 3.0
            vals = Fstar(ze, mu+rad*th)*np.exp(abs(mu+rad*th)**2/2-rad*th*np.conj(mu)-abs(mu)**2/2)
            c = np.fft.fft(vals)/256/rad**np.arange(256); c = c[:60]
            rts = np.roots(c[::-1]); w = rts[(rts.real >= -rt/2) & (rts.real < rt/2) & (rts.imag >= -rt/2) & (rts.imag < rt/2)]
            n[a, b] = len(w)
            cor = [mu+rt/2*x for x in (-1-1j, 1-1j, 1+1j, -1+1j)]
            for k, nb in enumerate([(0, -1), (1, 0), (0, 1), (-1, 0)]):
                f, h0, h1 = incr(ze, cor[k], cor[(k+1) % 4])
                x = f-h1+h0; worst = max(worst, abs(x-round(x))); g[(a, b), (a+nb[0], b+nb[1])] = round(x)
    for (p, q_), v in g.items():
        if (q_, p) in g and g[q_, p] != -v: anti += 1
    for p in n:
        tot += 1; bad += (sum(v for (x, y), v in g.items() if x == p) != n[p]-1)
print('squares', tot, 'violations of (3.2):', bad, 'antisymmetry violations:', anti, 'max distance of g to Z: %.1e' % worst)
