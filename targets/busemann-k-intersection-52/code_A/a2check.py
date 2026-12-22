# Curated by Paata Ivanisvili
# Quick independent checks of the statements in constructor_A2.md (evidence only).
import numpy as np
from scipy.special import roots_legendre
rng = np.random.default_rng(5)
# (1) L^p Blaschke-Santalo in R^2 for -1 < p < 2, non-symmetric star bodies: |K||Gamma_p K| / (|B||Gamma_p B|) <= 1
M = 4000; th = 2*np.pi*(np.arange(M)+.5)/M; dt = 2*np.pi/M
def gam(rho, p):                                   # radial function of Gamma_p K to the power n = 2 , normalized by |K|
    vol = (rho**2).sum()*dt/2
    # integral over K of |x.theta|^p = (1/(2+p)) int rho^{2+p} |cos|^p ; singular kernel: exact cell averages by FFT of a primitive
    x = np.linspace(-dt/2, dt/2, 41)
    if p != 0:
        g = lambda t: abs(np.cos(t))**p
    else:
        g = lambda t: np.log(abs(np.cos(t)))
    ker = np.array([np.mean(g(t+x)) for t in 2*np.pi*np.arange(M)/M])
    k0 = np.argmin(abs(2*np.pi*np.arange(M)/M-np.pi/2)); 
    for j in range(M):                             # cells near the zeros of cos: exact mean of |s|^p or log|s|
        t = 2*np.pi*j/M; d = min(abs((t-np.pi/2+np.pi) % (2*np.pi)-np.pi), abs((t-3*np.pi/2+np.pi) % (2*np.pi)-np.pi))
        if d < 20*dt:
            a, b = d-dt/2, d+dt/2
            P = (lambda s: np.sign(s)*abs(s)**(p+1)/(p+1)) if p != 0 else (lambda s: s*np.log(abs(s))-s if s != 0 else 0.)
            ker[j] = (P(b)-P(a))/dt
    conv = lambda F: np.real(np.fft.ifft(np.fft.fft(F)*np.fft.fft(ker)))*dt
    if p != 0:
        I = conv(rho**(2+p))/(2+p); return vol, (I/vol)**(-1/p)
    I = conv(rho**2)/2+((rho**2*(np.log(rho)/2-.25)).sum()*dt); return vol, np.exp(-I/vol)
for p in [-.9, -.7, -.37, 0, .3, .8, 1.3, 1.9]:
    v, r = gam(np.ones(M), p); ball = v*(r**2).sum()*dt/2; w = []
    for _ in range(12):
        rho = np.exp(sum(rng.normal()*.5/k**.5*np.cos(k*th+rng.uniform(0, 6.3)) for k in range(1, 6)))
        v, r = gam(rho, p); w.append(v*(r**2).sum()*dt/2/ball)
    e = 1/np.sqrt(np.cos(th)**2*3+np.sin(th)**2/3+.8*np.sin(th)*np.cos(th)); v, r = gam(e, p)
    print(f"L^{p} Blaschke-Santalo, n=2: max quotient {max(w):.6f}, ellipse {v*(r**2).sum()*dt/2/ball:.6f}")
# (2) Fourier mean bodies: product of cubes in R^4, p = 1.3 and 2 (= n/2), and p = 1.7, against the ball of the same volume.
# H(theta) = int_0^inf t^{a-1} g(t theta) dt and its transform; use int r^{p-1}|1_E^|^2 dr = c * T_p[H], computed on R^3 radial functions of (|x'|, x_n) is heavy:
# here the cube in R^n directly with r-quadrature and random directions
from scipy.special import jv, gamma
def Fcube(theta, p, n):
    r = np.concatenate([np.linspace(1e-6, 60, 120001)]); dr = r[1]-r[0]
    s = np.ones_like(r)
    for t in theta: s = s*np.sinc(r*t)**2
    return (r**(p-1)*s).sum()*dr
def Fball(p, n):
    R = (gamma(n/2+1)/np.pi**(n/2))**(1/n); r = np.linspace(1e-6, 60, 600001); dr = r[1]-r[0]
    f = (R/r)**(n/2)*jv(n/2, 2*np.pi*R*r)
    return (r**(p-1)*f*f).sum()*dr
for n, p in [(4, 1.3), (4, 1.7), (4, 2.0), (6, 2.5)]:
    b = Fball(p, n); vals = []
    for _ in range(1500):
        th_ = rng.normal(size=n); th_ /= np.linalg.norm(th_); vals.append(Fcube(th_, p, n)**(n/p))
    vals = np.array(vals); print(f"Fourier mean body, n={n}, p={p}: cube/ball = {vals.mean()/b**(n/p):.4f} +- {vals.std()/len(vals)**.5/b**(n/p):.4f}")
