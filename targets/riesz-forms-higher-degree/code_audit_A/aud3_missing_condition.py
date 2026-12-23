# Curated by Paata Ivanisvili
# A valid three-point inequality that Definition 2 does not contain: for a measure with growth Lambda, every q, r > 0,
#     int_{R^d} ( int q(y-a) dmu(y) )^2 ( Lambda r^s - mu(B(a,r)) ) da >= 0.
# For correlation functions it says:  int_{B(0,1)} rho_3(x,y,z) dx <= C rho_2(y,z) as quadratic forms in (y,z), for some C.
# Test for the functions of Theorem 2, k = 3: rho_2 = |y-z|^-dl, rho_3 = V_3^-dl, dl = d-s.
# (1) direct, d = 2, s = 1.5: ratio of the two forms for q = exp(-((y1-L)^2+4 y2^2)/2) cos(N y2), N = 6 L: grows like L^(1-dl).
# (2) limit N -> infinity (symbol): m(L) = Reg int_S H(L|w_perp|) |w.e2|^-s dw / Reg int_S |w.e2|^-s dw, H(t) = mass of B(0,1) for the "s-plane"
#     through a line at distance t; for several d and dl. Claim: bounded for dl >= 1, growth L^(1-dl) for dl < 1.
import numpy as np
from scipy.special import gamma
g, w = np.polynomial.legendre.leggauss(64)
def direct(L, dl, N):                          # d = 2
    s = 2-dl; s1, s2 = 1.0, .5; M = 2**15; half = 7*s2/L; ph = np.linspace(-half, half, M, endpoint=False); h = ph[1]-ph[0]
    k = np.fft.fftfreq(M, h)*2*np.pi; ck = np.where(k != 0, np.abs(np.where(k == 0, 1, k))**(dl-1), 0)*2*np.sin(np.pi*dl/2)*gamma(1-dl)        # transform of |phi|^-dl
    tot = 0; rad, wr = (g[::4]+1)/2, None; gr, wrr = np.polynomial.legendre.leggauss(8); r = (gr+1)/2; wr = wrr/2; na = 12
    gt, wt = np.polynomial.legendre.leggauss(48)
    for ri, wi in zip(r, wr):
        for a in 2*np.pi*(np.arange(na)+.5)/na:
            x1, x2 = ri*np.cos(a), ri*np.sin(a); R = 0; c0 = np.arctan2(-x2, L-x1)
            for tg, tw in zip(gt, wt):
                t = max(L-x1+6*s1*tg, 1e-12); y1 = x1+t*np.cos(ph+c0); y2 = x2+t*np.sin(ph+c0)
                R = R+tw*6*s1*t**(s-1)*np.exp(-((y1-L)**2/s1**2+y2**2/s2**2)/2)*np.cos(N*y2)
            f = np.abs(np.fft.fft(R)*h)**2; tot += wi*ri*2*np.pi/na*np.sum(ck*f)/(M*h)
    x, wx = np.polynomial.legendre.leggauss(400); k1 = 8*x/s1; k2 = N+8*x/s2; q2 = (np.pi*s1*s2)**2*np.exp(-(k1[:, None]**2*s1**2+(k2-N)[None]**2*s2**2))
    c2 = np.pi*2**(2-dl)*gamma((2-dl)/2)/gamma(dl/2); return tot/(2*np.einsum('i,j,ij->', wx, wx, q2*(k1[:, None]**2+k2[None]**2)**(-s/2))*64/(s1*s2)*c2/(2*np.pi)**2)
print('(1) d=2, s=1.5 (dl=0.5): L, ratio of the forms, ratio/L^0.5')
lamb = 2*np.pi/1.5; c3 = 4*gamma(.25)*gamma(1.5)/gamma(1.75)/2      # masses of B(0,1): int |y|^-.5 dy ; int dist(y,line)^-.5 dy
for L in (8, 16, 32, 64): q = direct(L, .5, 6*L); print('     %4d  %.4f  %.4f   expectation of the inequality with Lambda = r = 1, relative to the square alone: %.3f' % (L, q, q/L**.5, 1-q/c3), flush=True)
def H(t, d, dl):                               # int_{B(0,1)} |x_perp - t e|^-dl dx, x_perp in R^(d-1); Fourier-free: radial average over shells around t e
    n = d-1
    if n == 1:                                 # substitution v = t +- (interval)*y^5 at the singular point
        y = (g+1)/2; tot = 0
        for a, b in ((-1, t), (t, 1)) if t < 1 else ((-1, 1),):
            v, jac, dist = (t-(t-a)*y**5, (t-a)*5*y**4, (t-a)*y**5) if b == t else ((t+(b-t)*y**5, (b-t)*5*y**4, (b-t)*y**5) if a == t else (1-2*y**5, 10*y**4, t-1+2*y**5))
            tot += np.sum(w/2*jac*2*np.sqrt(np.maximum(1-v*v, 0))*np.maximum(dist, 1e-300)**-dl)
        return tot
    lo, hi = max(0, t-1), t+1; r = lo+(hi-lo)*((g+1)/2)**2; wr = w/2*(hi-lo)*2*((g+1)/2); th = (g+1)*np.pi/2; wt = w*np.pi/2
    v2 = r[:, None]**2+t*t-2*r[:, None]*t*np.cos(th)[None]; den = 2*np.sqrt(np.maximum(1-v2, 0)); sn = np.sin(th)**(n-2) if n > 2 else np.ones_like(th)
    ar = 2*np.pi**((n-1)/2)/gamma((n-1)/2); return np.einsum('i,j,ij->', wr*r**(n-1-dl), wt*sn, den)*ar
def symbol(L, d, dl):                          # y = L e1, xi = e2 ; w = cos(al) e1 + sin(al) nu, nu in S^(d-2), nu.e2 = c ; w.e2 = sin(al) c
    s = d-dl; ts = np.concatenate([[0], np.logspace(-3, np.log10(L), 400)]); Hs = np.array([H(t, d, dl) for t in ts]); H0 = Hs[0]; a = np.arcsin(np.minimum(ts/L, 1))
    I = lambda f, x: np.sum((f[1:]+f[:-1])/2*np.diff(x))
    f = np.zeros_like(a); f[1:] = (Hs[1:]-H0)*np.sin(a[1:])**(d-2-s); num = 2*I(f[1:], a[1:])    # al in (0,pi/2), doubled; converges if s-(d-2) < 2
    reg = 2*0.5*gamma((d-1-s)/2)*gamma(.5)/gamma((d-s)/2)                                      # Reg int_0^pi sin^(d-2-s)
    return 1+num/(H0*reg)
print('(2) m(L)/m(0) for L = 1, 4, 16, 64, 256, 1024')
for d, dl in ((2, .5), (2, .2), (3, .5), (3, .9), (3, 1.3), (3, 1.7), (4, 1.5), (5, 1.5)):
    v = [symbol(L, d, dl) for L in (1, 4, 16, 64, 256, 1024)]; sl = np.log(abs(v[-1]/v[-2]))/np.log(4)
    print('     d=%d d-s=%.1f: ' % (d, dl), '  '.join('%.3f' % x for x in v), '  local exponent %.2f (1-dl = %.1f)' % (sl, 1-dl), flush=True)
