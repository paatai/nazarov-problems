# Curated by Paata Ivanisvili
"""Paper audit 2: independent numerical tests of Theorem 5 (polar centroid bodies) and Theorem 6(a) (Fourier transforms of indicator functions).
Evidence only, no part of a proof.
Theorem 5: the integral of |x.theta|^p over K is a convolution of rho_K^(n+p) with |u.theta|^p on the sphere; it is computed with the known
multipliers (n = 2: Fourier series; n = 3: bodies of revolution, Legendre series).  Theorem 6(a): n = 3, E = two unit balls at the distance D, or an
ellipsoid of revolution; the inner integral is the Fourier transform of the homogeneous function F(x) = int t^(n-p-1) g_E(tx) dt."""
import numpy as np
from scipy.special import gammaln, gamma, eval_legendre, roots_legendre, digamma
rng = np.random.default_rng(5)
def rgamma(x): return 1/gamma(x) if not (x <= 0 and float(x).is_integer()) else 0.
# ---------- Theorem 5, n = 2 ----------
N = 4096; th = np.arange(N)*2*np.pi/N; d = 2*np.pi/N; m = np.abs(np.fft.fftfreq(N, 1/N)).astype(int)
def mult2(p):   # int_0^{2 pi} |cos t|^p e^{imt} dt for even m, 0 for odd m
    even = np.arange(0, N//2+1, 2); s = np.zeros(N//2+1)
    c = 2*np.pi*gamma(1+p)/2**p
    # 1/Gamma(1+p/2-m/2) = Gamma(m/2-p/2) sin(pi(m/2-p/2))/pi
    v = np.exp(gammaln(even/2-p/2+0j if False else np.abs(even/2-p/2))-gammaln(1+p/2+even/2))*np.sin(np.pi*(even/2-p/2))/np.pi
    if p > 0: v[0] = rgamma(1+p/2)**2
    else: v[0] = np.exp(gammaln(-p/2)-gammaln(1+p/2))*np.sin(-np.pi*p/2)/np.pi if p < 0 else 1.
    s[even] = c*v; return s[m]
def ratio2(rho, p):
    V = np.sum(rho**2)*d/2; VB = np.pi
    if p != 0:
        I = np.fft.ifft(np.fft.fft(rho**(2+p))*mult2(p)).real/(2+p); IB = mult2(p)[0]/(2+p)
        G = np.sum((I/V)**(-2/p))*d/2; GB = np.pi*(IB/VB)**(-2/p)
    else:       # int log|cos(t)| e^{imt} dt = -2 pi log 2 (m = 0), (-1)^{m/2+1} 2 pi/m (m even)
        L = np.zeros(N//2+1); e = np.arange(2, N//2+1, 2); L[0] = -2*np.pi*np.log(2); L[e] = (-1.)**(e/2+1)*2*np.pi/e; L = L[m]
        I = (np.fft.ifft(np.fft.fft(rho**2)*L).real/2+np.sum(rho**2*(np.log(rho)/2-.25))*d); IB = L[0]/2-.25*2*np.pi
        G = np.sum(np.exp(-2*I/V))*d/2; GB = np.pi*np.exp(-2*IB/VB)
    return V*G/(VB*GB)
print('Theorem 5, n = 2: largest quotient |K||Gamma_p K|/(|B||Gamma_p B|) of 400 random star bodies without symmetry; ellipse; shifted disc')
for p in (-.95, -.7, -.4, -.1, 0, .2, .6, .95, 1.5, 1.9):
    r = []
    for i in range(400):
        q = rng.integers(1, 9); u = sum(rng.normal()*np.cos(j*th)+rng.normal()*np.sin(j*th) for j in range(1, q+1)); r.append(ratio2(np.exp(u*rng.uniform(.02, .9)/np.sqrt(q)), p))
    ell = (9*np.cos(th)**2+np.sin(th)**2)**-.5; sh = .5*np.cos(th)+np.sqrt(1-.25*np.sin(th)**2)
    print('  p = %5.2f: %.6f   %.9f   %.6f' % (p, max(r), ratio2(ell, p), ratio2(sh, p)))
# ---------- zonal functions on S^2 ----------
x, w = roots_legendre(400); M = 160; P = np.array([eval_legendre(j, x) for j in range(M)])
def apply(f, lam): c = (P*w)@f*(2*np.arange(M)+1)/2; return (c*lam)@P
def lam_cos(p):  # Funk-Hecke: 2 pi int_{-1}^1 |t|^p P_j(t) dt
    r = np.zeros(M); r[0] = 4*np.pi/(p+1)
    for j in range(0, M-2, 2): r[j+2] = r[j]*(p-j)/(p+j+3)
    return r
def ratio3(rho, p):
    V = np.sum(rho**3*w)*2*np.pi/3; VB = 4*np.pi/3; l = lam_cos(p); I = apply(rho**(3+p), l)/(3+p); IB = l[0]/(3+p)
    return V**(1+3/p)*np.sum(I**(-3/p)*w)/2/(VB**(1+3/p)*IB**(-3/p))
print('Theorem 5, n = 3, bodies of revolution: largest quotient of 200 random bodies; ellipsoid')
for p in (-.9, -.7, -.4, .3, .8, 1.7):
    r = []
    for i in range(200):
        q = rng.integers(1, 9); u = sum(rng.normal()*P[j] for j in range(1, q+1)); r.append(ratio3(np.exp(u*rng.uniform(.02, .6)/np.sqrt(q)), p))
    print('  p = %5.2f: %.6f   %.9f' % (p, max(r), ratio3((4*x**2+(1-x**2))**-.5, p)))
# ---------- Theorem 6(a), n = 3 ----------
def lam_F(k): j = np.arange(M); return np.where(j % 2 == 0, (-1.)**(j//2)*np.exp((1.5-k)*np.log(np.pi)+gammaln((j+k)/2)-gammaln((j+3-k)/2)), 0)
tt, tw = roots_legendre(3000)
gB = lambda r: np.where(r < 2, 4*np.pi/3*(1-.75*r+r**3/16), 0)
def FE(D, p, T): t = (tt+1)*T/2; W = tw*T/2; return np.array([np.sum(W*t**(2-p)*(2*gB(t)+gB(np.sqrt(np.abs(t*t-2*t*D*c+D*D)))+gB(np.sqrt(np.abs(t*t+2*t*D*c+D*D))))) for c in x])
def left(F, p): return np.sum(np.abs(apply(F, lam_F(p)))**(3/p)*w)*2*np.pi
print('Theorem 6(a), n = 3: left side/right side for two unit balls at the distance D = 2, 2.5, 4, 8; ellipsoid of revolution')
for p in (.4, .8, 1.2, 1.4, 1.5):
    R = 2**(1/3); t = (tt+1); FB = np.sum(tw*t**(2-p)*gB(t)); ball = left(np.full_like(x, FB*R**(3+3-p)), p)
    out = [left(FE(D, p, D+2), p)/ball for D in (2, 2.5, 4, 8)]
    ell = left(FB*(4*x**2+(1-x**2)/2)**(-(3-p)/2), p)/left(np.full_like(x, FB), p)   # matrix diag(4,1/2,1/2), determinant 1
    print('  p = %.1f: ' % p+'  '.join('%.4f' % o for o in out)+'   %.8f' % ell)
