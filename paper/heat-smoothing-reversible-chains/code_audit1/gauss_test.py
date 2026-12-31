# Curated by Paata Ivanisvili
# Theorem 7.4 (Gauss space, one and two variables): both inequalities, the inequality for polynomials in its proof, and the constant (evidence only).
import numpy as np
from numpy.polynomial import hermite_e as He, polynomial as Po
rng = np.random.default_rng(5)
x, wx = He.hermegauss(150); wx = wx/wx.sum()
def lp(c, p): return (wx @ np.abs(He.hermeval(x, c))**p)**(1/p)
def Ip(c, p):
    k = np.arange(len(c)); f = He.hermeval(x, c); g = He.hermeval(x, k*c); return (wx @ (np.abs(f)**(p-2)*np.conj(f)*g)).real/(wx @ np.abs(f)**p)
for p in (2, 2.5, 3, 4, 6, 10):
    m1 = m2 = 9; up = 9
    for t in range(4000):
        n = int(rng.integers(1, 9)); c = rng.normal(size=n+1)+1j*rng.normal(size=n+1)*(t % 2); c = c*np.exp(rng.normal(0, 1.5, n+1)); k = np.arange(n+1)
        if t % 3 == 0: c[:int(rng.integers(0, n+1))] = 0          # tails; the slowest factor e^{-s k0} is taken out below (no underflow)
        s = np.exp(rng.normal(-1, 1.5)); I = Ip(c, p) if np.any(c) else 0; k0 = np.nonzero(c)[0].min(); a = np.log(lp(np.exp(-s*(k-k0))*c, p)/lp(c, p))-s*k0; b = 1+2*(p-1)/p*(np.exp(2*s)-1)
        m1 = min(m1, a+p/4*I*np.log(b)); m2 = min(m2, a+(p-1)*s*I)
        if I*s > 1e-3: up = min(up, (p-1)+a/(s*I))
    print('Theorem 7.4, p = %4.1f: min of log(left/right): first %.2e, second %.2e | smallest slack of the exponent p-1 per s I: %.3f' % (p, m1, m2, up))
# N_tau(K) >= ||e^{u N} K||_{L^r(gamma)} for polynomials; control: u replaced by 1.15 u
xs, ws = He.hermegauss(70); ws = ws/ws.sum()
for p in (2.5, 4, 8):
    r = p/(p-1); m = ct = 9
    for t in range(1500):
        n = int(rng.integers(1, 6)); tau = np.exp(rng.normal(-1, 1)); A = (np.exp(2*tau)+1)/2; B = (np.exp(2*tau)-1)/2; u = .5*np.log(1+r/2*(np.exp(2*tau)-1)); k = np.arange(n+1)
        c = (rng.normal(size=n+1)+1j*rng.normal(size=n+1))*np.exp(rng.normal(0, 1, n+1))*np.exp(-tau*k); mono = He.herme2poly(c)
        Z = np.sqrt(A)*xs[:, None]+1j*np.sqrt(B)*xs[None, :]; Nt = (ws @ np.abs(Po.polyval(Z, mono))**r @ ws)**(1/r)
        for fac, tag in ((1, 0), (1.15, 1)):
            q = Nt/lp(np.exp(fac*u*k)*c, r)
            if tag: ct = min(ct, q)
            else: m = min(m, q)
    print('inequality for polynomials, p = %.1f: smallest quotient %.6f | control 1.15 u: %.4f' % (p, m, ct))
