# Curated by Paata Ivanisvili
"""Theorems 1, 5, 6(a) and Corollary 7 (evidence only).  Multipliers on spherical harmonics of degree m:
 Fourier transform of degree -n+k: (-i)^m pi^(n/2-k) Gamma((k+m)/2)/Gamma((n-k+m)/2);
 on the circle |cos|^p has the mean value 2^-p Gamma(p+1)/(Gamma(1+p/2+j)Gamma(1+p/2-j)) against cos(2j t).  Quotients must be <= 1."""
import numpy as np, mpmath as mp
from math import pi
from scipy.special import gammaln, rgamma, gamma
rng = np.random.default_rng(11)
N = 4096; t = 2*pi*np.arange(N)/N; fr = np.abs(np.fft.fftfreq(N, 1/N))
def bumps(even):                            # positive functions, also with sharp spikes and dents
    f = np.ones(N)
    for _ in range(rng.integers(1, 6)):
        c, h, w = rng.uniform(0, 2*pi), rng.uniform(-.9, 6), 10**rng.uniform(-1.6, .4)
        b = np.exp(-(np.sin((t-c)/2)/w)**2); f = f*(1+h*b)
        if even: f = f*(1+h*np.roll(b, N//2))
    return f
def fourier(F, k):                          # n = 2
    m = np.exp(gammaln((k+fr)/2)-gammaln((2-k+fr)/2))*pi**(1-k)*(-1j)**(fr % 4)
    return np.fft.ifft(np.fft.fft(F)*m)
mean = lambda f: float(np.mean(f))
print("Theorem 1, n=2 (complex F, no symmetry): largest quotient")
for k in (.2, .5, .8, .95):
    p, q = 2/(2-k), 2/k; A = pi**(1-k)*gamma(k/2)/gamma((2-k)/2); best = 0
    for _ in range(1500):
        F = bumps(False)*np.exp(1j*(rng.integers(-2, 3)*t+rng.normal()*np.cos(t-rng.uniform(0, 6))*rng.integers(0, 2)))
        best = max(best, mean(abs(fourier(F, k))**q)**(1/q)/(A*mean(abs(F)**p)**(1/p)))
    M = np.array([[3, .8], [.8, .5]]); X = np.array([np.cos(t), np.sin(t)]); E = np.einsum('it,ij,jt->t', X, M, X)**(-(2-k)/2)
    print("  k=%.2f  random %.9f   ellipse %.12f" % (k, best, mean(abs(fourier(E, k))**q)**(1/q)/(A*mean(E**p)**(1/p))))
print("Theorem 5, n=2 (star bodies, not symmetric): largest |K||Gamma_p K|/(|B||Gamma_p B|)")
j = fr/2
def integral(rho, p):                       # int_K |x.theta|^p, or int_K log|x.theta| for p=0
    if p == 0:
        # log|cos| = -log 2 - sum_{j>=1} (-1)^j cos(2jt)/j
        c = np.where(fr == 0, -np.log(2), 0.0); ev = (fr % 2 == 0) & (fr > 0); c[ev] = -(-1.)**(j[ev])/(2*j[ev])
        I = 2*pi*np.fft.ifft(np.fft.fft(rho**2)*c).real/2
        return I+2*pi*mean(rho**2*np.log(rho)/2-rho**2/4)
    c = np.zeros(N); small = (fr % 2 == 0) & (j <= 20); big = (fr % 2 == 0) & (j > 20)
    c[small] = 2.0**-p*gamma(p+1)*rgamma(1+p/2+j[small])*rgamma(1+p/2-j[small])
    if True:                                # large j: reflection formula instead of rgamma of large negative numbers
        c[big] = 2.0**-p*gamma(p+1)*(-np.sin(pi*(p/2-j[big]))/pi)*np.exp(gammaln(j[big]-p/2)-gammaln(1+p/2+j[big]))
    return 2*pi*np.fft.ifft(np.fft.fft(rho**(2+p))*c).real/(2+p)
def product(rho, p):
    V = pi*mean(rho**2); I = integral(rho, p)
    g = np.exp(-I/V) if p == 0 else (I/V)**(-1/p)
    return V*pi*mean(g**2)
for p in (-.95, -.7, -.3, 0, .4, 1, 1.6, 1.95):
    b = product(np.ones(N), p); best = 0
    for _ in range(1500): best = max(best, product(bumps(False)**rng.uniform(.2, 1), p)/b)
    print("  p=%5.2f  random %.9f   centred ellipse %.12f   shifted disc %.6f" % (p, best, product(np.einsum('it,ij,jt->t', X, M, X)**-.5, p)/b,
          product(.4*np.cos(t)+np.sqrt(1-.16*np.sin(t)**2), p)/b))
print("Theorem 6(a), n=2: value for E / value for the disc of the same area")
def side(F, p): return mean(abs(fourier(F, p))**(2/p))**(p/2)
th, wh = np.polynomial.legendre.leggauss(400)
def F_poly(cov, p, R):                      # F(theta) = int t^(1-p) g(t theta) dt, g supported in t <= R(theta)
    tt = (th+1)/2; e = 1/(2-p)
    return np.array([sum(wh/2*cov(R[i]*tt**e, i))*R[i]**(2-p)*e for i in range(N)])
cs, sn = abs(np.cos(t)), abs(np.sin(t))
for p in (.15, .5, 2/3, .8, 1.0):
    pp = min(p, 1-1e-9)
    disc = F_poly(lambda s, i: (2*np.arccos(np.minimum(s*pi**.5/2, 1))-s*pi**.5*np.sqrt(np.maximum(1-(s*pi**.5/2)**2, 0)))/pi, p, np.full(N, 2/pi**.5))
    out = []
    for a in (1.0, 3.0):                    # rectangles a x 1/a
        l1, l2 = a, 1/a; R = 1/np.maximum(cs/l1, sn/l2)
        out.append(side(F_poly(lambda s, i: np.maximum(l1-s*cs[i], 0)*np.maximum(l2-s*sn[i], 0), p, R), pp)/side(disc, pp))
    print("  p=%.3f  square %.6f  rectangle 3 x 1/3: %.6f (both must be equal and < 1)" % (p, *out))
print("Corollary 7: R_k g0 for g0=(1+|y|^2)^(-(d+1-k)/2) by the Bessel formula for its transform; quotient of both sides (must be 1)")
mp.mp.dps = 20
for d, k in ((1, .4), (2, .6), (2, 1), (2, 1.3), (3, 1.5), (4, 2.2)):
    a = mp.mpf(d+1-k)/2; Q = mp.mpf(d+1)/k; P = mp.mpf(d+1)/(d+1-k)
    gh = lambda u: 2*mp.pi**a/mp.gamma(a)*u**(a-mp.mpf(d)/2)*mp.besselk(mp.mpf(d)/2-a, 2*mp.pi*u)
    prof = mp.mpf(2)**1*mp.quad(lambda u: (2*mp.pi*u)**(k-1)*gh(u), [0, .01, .1, .5, 1, 3, 8])      # R_k g0 at s = 0
    s1 = mp.mpf('0.7'); v1 = 2*mp.quad(lambda u: (2*mp.pi*u)**(k-1)*gh(u)*mp.cos(2*mp.pi*u*s1), [0, .01, .1, .5, 1, 2, 3, 5, 8])
    Sd = 2 if d == 1 else 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2); n = d+1; Sn = 2*mp.pi**(mp.mpf(n)/2)/mp.gamma(mp.mpf(n)/2)
    lhs = (Sd*prof**Q*mp.quad(lambda s: (1+s*s)**(-k*Q/2), [-mp.inf, 0, mp.inf]))**(1/Q)
    gn = (Sd*mp.quad(lambda r: r**(d-1)*(1+r*r)**(-a*P), [0, 1, mp.inf]))**(1/P)
    A = mp.pi**(mp.mpf(n)/2-k)*mp.gamma(mp.mpf(k)/2)/mp.gamma(mp.mpf(n-k)/2)*Sn**(2*mp.mpf(k)/n-1)
    print("  d=%d k=%.1f  quotient %s   profile (1+s^2)^(-k/2) at s=0.7: %s" % (d, k, mp.nstr(lhs/((2*mp.pi)**(k-1)*2**(1/P)*A*gn), 10), mp.nstr(v1/prof*(1+s1**2)**(mp.mpf(k)/2), 10)))
