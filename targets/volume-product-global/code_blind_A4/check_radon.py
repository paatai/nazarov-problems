"""Curated by Paata Ivanisvili
Test of the inequalities (3.1)-(3.4) and (4.1) of blind_reconstruction_A4.md on true, non-trivial solutions (evidence only).
Their proofs do not use n >= 3.  For n = 2 Problem 5 has non-elliptic solutions, the Radon curves: h_K(u) rho_K(Ju) = const, J the rotation by 90 degrees.
Example: K = unit ball of l_p in the quadrants 1, 3 and of l_p' in the quadrants 2, 4, 1/p+1/p' = 1.  It is put into the position r_2 = 0 by a map in SL(2).
n = 2: n-1 = 1, E_k = k^2, mu_k = (-1)^{k/2}, G(u) = r(Ju)."""
import numpy as np
from scipy.optimize import fsolve
N = 2**15; th = 2*np.pi*np.arange(N)/N
def rho0(p):
    pp = p/(p-1)
    def f(t):
        c, s = np.cos(t), np.sin(t); e = np.where(c*s >= 0, p, pp); return (np.abs(c)**e+np.abs(s)**e)**(-1/e)
    return f
def transformed(f, a, b):                       # T = [[e^a, b], [0, e^-a]]; rho_{TK}(w) = |T^{-1}w|^{-1} rho_K(T^{-1}w/|T^{-1}w|)
    x, y = np.cos(th), np.sin(th); y2 = np.exp(a)*y; x2 = np.exp(-a)*(x-b*y2); return f(np.arctan2(y2, x2))/np.hypot(x2, y2)
def harm(v): c = np.fft.rfft(v)/N; return c
for p in (2.02, 2.1, 2.3, 2.6, 3.0, 1.7):
    f = rho0(p)
    def F(z): c = np.fft.rfft(transformed(f, *z))/N; return [c[2].real/c[0].real, c[2].imag/c[0].real]
    a, b = fsolve(F, [0, 0], xtol=1e-11); rho = transformed(f, a, b); r = rho/rho.mean(); G = np.roll(r, -N//4)
    # h by the equation (solution): h = const/G, and h directly from rho; the comparison shows that K is a solution
    sub = slice(None, None, 64); hd = np.array([np.max(rho*np.cos(th-t)) for t in th[sub]]); k0 = hd*G[sub]; sol = k0.max()/k0.min()-1
    rho = rho/k0.mean(); h = 1/G; phi, psi = np.log(rho), np.log(h); dl = psi-phi; tau = np.log(rho.max()/rho.min()); R = np.exp(tau); q = R; M, m = r.max(), r.min()
    c = np.fft.rfft(r)/N; k = np.arange(len(c)); ak = 2*np.abs(c)**2; ak[0] = 0; ev = (k % 2 == 0) & (k >= 4); K_ = k[ev]; A = ak[ev]; mu = np.where(K_ % 4 == 0, 1.0, -1.0); E = K_**2.0
    d = lambda v: (np.roll(v, -1)-np.roll(v, 1))*N/(4*np.pi); dps, dph, dr = d(psi), d(phi), d(r); C = R*tau/(1-np.exp(-tau)); EE = -(E*mu*A).sum(); A3 = (R+C)/(1-2*tau)
    i31 = np.min(dps*dph-(1-np.exp(-dl))); lhs32 = (G*r*(1-np.exp(-dl))).mean(); d32 = (dl*r).mean(); ell = np.log(M)/(M-1); X2 = A.sum()
    i33 = ell*X2+(mu*A).sum()-(M-1)*R/2*(mu**2*A).sum()-(q-M)/M*C*EE; g34 = (dr**2).mean(); i3w = ((1-2*tau)*(r*dph**2).mean(), (r*dps*dph).mean()+(dl*r).mean())
    print(f"p={p}: solution up to {sol:.0e}; |r_2|/r_0={abs(c[2]):.0e}; max/min rho={R:.4f}; min delta={dl.min():.1e}; X^2={X2:.3e}")
    print(f"   (3.1) min(<dpsi,dphi>-(1-e^-delta)) = {i31:.1e} (>=0);  (3.2) {lhs32:.3e} <= {EE:.3e}, {d32:.3e} <= {C*EE:.3e};  (3.3) {i33:.3e} <= 0")
    print(f"   (3.4) {g34:.3e} <= {M*A3*EE:.3e}" + ("" if 2*tau < 1 else " (2 tau >= 1: not claimed)") + f"; before the last steps: {i3w[0]:.3e} <= {i3w[1]:.3e};   sum a_k over k=0 mod 4: {A[mu>0].sum():.2e}, over k=2 mod 4: {A[mu<0].sum():.2e}")
