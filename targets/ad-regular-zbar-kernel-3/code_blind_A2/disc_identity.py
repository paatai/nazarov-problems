# Curated by Paata Ivanisvili
# Evidence only.  nu = area measure of the unit disc: C = pi conj(z), u = 0 inside, C = pi/z, u = pi(|z|^2-1)/z^3 outside, gamma = 0.
# sigma = circle with centre a and radius r0 around the disc, D = its interior.
# (1)  oint e^{tC}(t u dz - dconj z) = 0  for all complex t;
# (2)  int_D e^{sC - tau conj C}(1 + s tau |u|^2) dA = (1/2i) oint F_s e^{-tau conj C}(dz + tau conj(u) dconj z),  F_s = int e^{sC}(dconj z - s u dz) along sigma;
# (3)  int_D (R - |u|^2 d dbar R)(C) dA = 0 for R supported off the disc |zeta - c| <= max_sigma |C - c|;
# (4)  |u| <= B |C'| at the points of D outside the support with |C - c| > max_sigma |C - c| + 1,  B^2 = (1/pi) int_D |u|^2 dA.
import numpy as np
C = lambda z: np.where(abs(z) < 1, np.pi*np.conj(z), np.pi/np.where(z == 0, 1, z))
U = lambda z: np.where(abs(z) < 1, 0, np.pi*(abs(z)**2 - 1)/np.where(z == 0, 1, z)**3)
gx, gw = np.polynomial.legendre.leggauss(60)
def panel(a, b): return (a + b)/2 + (b - a)/2*gx, (b - a)/2*gw
def area_nodes(a, r0, nth=720):
    th = 2*np.pi*(np.arange(nth) + .5)/nth; e = np.exp(1j*th); Z, W = [], []
    x, w = panel(0, 1); Z.append(np.outer(x, e)); W.append(np.outer(w*x, np.full(nth, 2*np.pi/nth)))
    b = (np.conj(a)*e).real; rho = b + np.sqrt(b*b + r0*r0 - abs(a)**2)          # ray from 0 to the circle sigma
    x = (1 + rho)/2 + (rho - 1)/2*gx[:, None]; w = (rho - 1)/2*gw[:, None]
    Z.append(x*e); W.append(w*x*2*np.pi/nth); return np.concatenate([q.ravel() for q in Z]), np.concatenate([q.ravel() for q in W])
def boundary(a, r0, s, tau, n=4096):
    th = 2*np.pi*np.arange(n)/n; z = a + r0*np.exp(1j*th); dz = 1j*r0*np.exp(1j*th); g = np.exp(s*C(z))*(np.conj(dz) - s*U(z)*dz)
    c = np.fft.fft(g)/n; k = np.fft.fftfreq(n, 1/n); period = 2*np.pi*c[0]; k[0] = 1; F = np.fft.ifft(np.where(np.arange(n) == 0, 0, c/(1j*k))*n)
    return period, np.sum(F*np.exp(-tau*np.conj(C(z)))*(dz + tau*np.conj(U(z))*np.conj(dz)))*2*np.pi/n/2j
for a, r0 in ((0, 2), (0.4 + 0.3j, 1.9)):
    z, w = area_nodes(a, r0); c, u = C(z), U(z); print("sigma: centre", a, "radius", r0, " area check %.10f %.10f" % (w.sum(), np.pi*r0**2))
    for s, tau in ((.7 - .4j, .3 + .5j), (1.1 + .6j, 1.1 - .6j), (-.8 + 1.5j, .2 - .9j), (2 + 2j, 2 - 2j)):
        L = np.sum(w*np.exp(s*c - tau*np.conj(c))*(1 + s*tau*abs(u)**2)); per, R = boundary(a, r0, s, tau)
        print("  s=%s tau=%s  (1) |period| %.1e   (2) left %.8f%+.8fi  right %.8f%+.8fi" % (s, tau, abs(per), L.real, L.imag, R.real, R.imag))
    th = np.linspace(0, 2*np.pi, 20001); cs = C(a + r0*np.exp(1j*th)); c0 = cs[0]; M = abs(cs - c0).max(); B = np.sqrt(np.sum(w*abs(u)**2)/np.pi)
    # bump R = (1 - |zeta-q|^2/h^2)_+^6 with |q - c0| > M + h
    q = c0 + (M + 0.65)*(-c0)/abs(c0) if abs(c0) > 0 else 0; h = 0.6
    for q in [c0 + (M + .62)*np.exp(1j*t) for t in (2.2, 2.8, 3.1, 3.6, 4.1)]:
        x = abs(c - q)**2/h**2; p = np.maximum(1 - x, 0); RR = p**6; LR = (30*x*p**4 - 6*p**5)/h**2
        a1, a2 = np.sum(w*RR), np.sum(w*abs(u)**2*LR); print("  (3) bump at %.2f%+.2fi : int R(C) = %.6f   int |u|^2 (d dbar R)(C) = %.6f" % (q.real, q.imag, a1, a2))
    out = (abs(z) > 1) & (abs(c - c0) > M + 1e-9); 
    if out.any(): print("  (4) points of D off the support with |C-c| > M: max |u/C'| = %.4f, B = %.4f" % ((abs(u)/(np.pi/abs(z)**2))[out].max(), B))
