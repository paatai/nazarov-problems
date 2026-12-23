# Curated by Paata Ivanisvili
# Audit A of constructor_A.md (N151): Theorem C on an explicit u with large atoms of mu, a one-sided majorant of the spike train of the first pass:
#   Omega(x) = sum_j 2^j min(1, j^-2 log_+ 1/|x-2^j|),  u(x) = sum_j a_j log(1+b_j^2/(x-2^j)^2), a_j = 2^{j-1}/j^2, b_j = max(1, 8 a_j), 3 <= j <= 12.
# (hu)' = sum_j a_j (2 pi delta - 2 b_j/((x-x_j)^2+b_j^2)): no upper bound; atoms 2 pi a_j up to 89.
# f = e^{F+ihF}, F = -u_0 - hs: |f| has its zeros where n = [phi/pi] jumps; F is evaluated from these zeros, normalized by int hs dP = 0.
import numpy as np
from math import pi
js = np.arange(3, 13); X = 2.0**js; a = 2.0**(js-1)/js**2; b = np.maximum(1, 8*a); sig = .5; A0 = 3.0; K = 10.0
def u(x):  return sum(ai*np.log1p(bi**2/np.maximum((x-xi)**2, 1e-300)) for ai, bi, xi in zip(a, b, X))
def Pu(x, e): return sum(ai*np.log(((x-xi)**2+(bi+e)**2)/((x-xi)**2+e**2)) for ai, bi, xi in zip(a, b, X))      # P_eps * u, exact
def gam(x, e=0): return A0*np.log(x**2+(K+e)**2)
def Om(x): return sum(2.0**j*np.minimum(1, np.maximum(0, -np.log(np.maximum(abs(x-2.0**j), 1e-300)))/j**2) for j in js)
def phi(x, side=0):                                                                                              # pi sigma x + h u_0
    s = pi*sig*x-2*A0*np.arctan(x/K)
    for ai, bi, xi in zip(a, b, X):
        sg = np.sign(x-xi) if side == 0 else np.where(x == xi, side, np.sign(x-xi)); s = s+ai*(pi*sg-2*np.arctan((x-xi)/bi))
    return s
tt = np.concatenate([np.linspace(-9000, 9000, 200001), *(xi+np.linspace(-3*bi, 3*bi, 4001) for xi, bi in zip(X, b))])
dens = sum(2*ai*bi/((tt-xi)**2+bi**2) for ai, bi, xi in zip(a, b, X)); eta = dens.max()
print(f'pi*sigma = {pi*sig:.3f}, eta = sup of the negative part of (hu)\' = {eta:.3f}, with gamma: {(dens+2*A0*K/(tt**2+K**2)).max():.3f} < pi*sigma; min(u-Omega) = {(u(tt)-Om(tt)).min():.2f}')
# zeros
R = 1.0e5; ends = np.concatenate([[-R], X, [R]]); Z = []; mult = []
for l, r in zip(ends[:-1], ends[1:]):
    lo, hi = phi(np.array([l]), 1)[0]/pi, phi(np.array([r]), -1)[0]/pi; k = np.arange(np.floor(lo)+1, np.ceil(hi)); A, B = np.full(k.size, l), np.full(k.size, r)
    for _ in range(60):
        m = (A+B)/2; up = phi(m) >= pi*k; B = np.where(up, m, B); A = np.where(up, A, m)
    Z.append((A+B)/2)
for xi in X:
    p, q = phi(np.array([xi]), -1)[0]/pi, phi(np.array([xi]), 1)[0]/pi; m = int(np.floor(q)-np.ceil(p)+1) if True else 0
    mult.append(m); Z.append(np.full(m, xi))
Z = np.sort(np.concatenate(Z)); print('zeros:', Z.size, ' multiplicities at 2^j:', mult, ' 2a_j:', np.round(2*a, 2))
Rp, Rm = Z[-1]+.5/sig, -(Z[0]-.5/sig)
def prod(x):
    x = np.atleast_1d(x); out = np.zeros_like(x)
    for p in np.array_split(np.arange(x.size), max(1, x.size*Z.size//20000000)): out[p] = np.sum(np.log(np.maximum(np.abs(x[p][:, None]-Z[None, :]), 1e-300)), axis=1)
    out -= np.sum(np.log(np.abs(Z)))
    tail = -(Rp*np.log(1-x**2/Rp**2)+x*np.log((Rp+x)/(Rp-x)))*sig; mid = sig*(Rp-Rm)*np.log1p(x/((Rp+Rm)/2)); return out+tail+mid
# normalization int hs dP = 0, by a rule in the angle x = tan(v)
v = (np.arange(3000)+.5)/3000*pi-pi/2; xq = np.tan(v); ok = np.abs(xq) < 2e4; mhs = prod(xq[ok])+u(xq[ok])+gam(xq[ok]); c = mhs.mean(); print(f'normalization constant {c:.3f} (part of P left out: {1-ok.mean():.1e})')
F = lambda x: prod(x)-c
rng = np.random.default_rng(1)
xs = np.concatenate([np.linspace(-8000, 8000, 1201), *(xi+np.sign(rng.uniform(-1, 1, 60))*np.exp(rng.uniform(-14, np.log(2*bi), 60)) for xi, bi in zip(X, b))]); Fx = F(xs)
for e in (1.0, .1, .01, .001):
    d = Fx+Pu(xs, e)+gam(xs, e)-pi*sig*e-max(0, np.log(1/e))
    i = d.argmax(); print(f'eps={e:6.3f}: sup [F + P_eps*u_0 - pi sigma eps - log+(1/eps)] = {d.max():7.3f} at x = {xs[i]:.4f};  sup [the same - 2 log(2+|x|)] = {(d-2*np.log(2+abs(xs))).max():7.3f};  sup (F + u_0) = {(Fx+u(xs)+gam(xs)).max():.2f}')
# spectrum: g = (-1)^n |f| is real with spectrum in [-sigma/2, sigma/2]
h = .5; xx = np.arange(-6000, 6000)*h; sgn = np.where((np.searchsorted(Z, xx) % 2) == 0, 1, -1); g = sgn*np.exp(F(xx)); G = np.fft.fft(g); fr = np.fft.fftfreq(xx.size, h)
print('energy of g outside |xi| <= sigma/2 (+0.002):', np.sum(np.abs(G[np.abs(fr) > sig/2+.002])**2)/np.sum(np.abs(G)**2), ' max|g| =', np.abs(g).max(), 'at x =', xx[np.abs(g).argmax()])
