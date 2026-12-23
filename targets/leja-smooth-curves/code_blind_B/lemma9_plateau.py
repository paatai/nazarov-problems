"""Curated by Paata Ivanisvili
Lemma 9 for the non-convex curve (evidence only): |e_m| and |e_m'| over r^2 lambda for small r on a fine grid, and the limit r -> 0,
which by Taylor's formula is (1/2) int t^2 phi(t) dt * | int (d_y^2-d_x^2) k(x,y) d sigma_m(y) |, computed independently by finite differences."""
import numpy as np
from leja_smooth import SETS, Param
from energy import leja, smooth_kernel

P = Param(SETS['non-convex curve']); n = 60; g = 4096; h = 2*np.pi/g; pos, nodes, M = leja(P, 200); lam = M.max(); K = smooth_kernel(P, g)
x = 2*np.pi*np.arange(g)/g; x0 = np.minimum(x, 2*np.pi-x); k = np.fft.fftfreq(g, 1/g); hs = np.exp(1j*k*np.pi/g); hs[g//2] = 0; dl = .37*h
u = np.log(np.abs(P.z(0, x+dl)[:, None]-nodes[None, :n])).sum(1)-n*P.logc-sum(np.log(np.abs(np.exp(1j*(x+dl))-np.exp(1j*t))) for _, t in pos[:n])
ku = np.fft.fft(u)*np.exp(-1j*k*dl); sig = sum(np.exp(-1j*k*t) for _, t in pos[:n])/(2*np.pi); sig[0] = 0
for r in (.12, .06, .03, .015, .0075):
    ker = np.where(x0 < r, np.exp(-1/np.maximum(1-(x0/r)**2, 1e-12)), 0); kh = np.fft.fft(ker).real/ker.sum()
    e = K@(np.fft.ifft(sig*kh*hs).real*g)*h-np.fft.ifft(ku*kh).real; de = np.fft.ifft(1j*k*np.fft.fft(e)*(np.abs(k) < 500)).real
    print('r=%.4f: |e_m|/(r^2 lambda)=%.3f, |e_m\'|/(r^2 lambda)=%.1f' % (r, np.abs(e).max()/(r*r*lam), np.abs(de).max()/(r*r*lam)))
t = np.linspace(-1, 1, 200001)[1:-1]; w = np.exp(-1/(1-t*t)); m2 = (t*t*w).sum()/w.sum(); s = 1e-3
def ksig(dx, dy):                                              # int k(x+dx, y+dy) d(sum of nu_j)(y); mu gives no contribution
    return sum(np.log(np.abs(P.z(0, x+dl+dx)-P.z(0, np.array([t+dy]))[0]))-np.log(np.abs(np.exp(1j*(x+dl+dx))-np.exp(1j*(t+dy)))) for _, t in pos[:n])
c = ksig(0, 0); lim = m2/2*((ksig(0, s)+ksig(0, -s)-2*c)-(ksig(s, 0)+ksig(-s, 0)-2*c))/s**2
print('limit r -> 0 from the Taylor formula: %.3f' % (np.abs(lim).max()/lam))
