"""Curated by Paata Ivanisvili
Lemma 3.2 for a small and a much larger sphere, d = 3.  With <omega,omega_*> = 1 - y/d the scalar product of two half-wave packets is
G = 2 pi (r r'/d) int chi(rho)^2 int_0^{2d} e(rho (Delta + y)) h dy d rho,  y = |alpha|^2/2.   Delta = r' - r - d.
Printed: |G|/r (i) for the full packets, (ii) when the amplitude of the small packet is removed for |alpha| <= 2 T0 (smooth cutoff),
(iii) for a tangency from outside, d = r' + r, i.e. Delta = -2r."""
import numpy as np
rho = np.linspace(.5, 1.5, 2001)[1:-1]; dr = rho[1]-rho[0]; chi2 = np.exp(2 - 2/(1 - (2*(rho-1))**2))
def step(x): 
    f = lambda t: np.where(t > 0, np.exp(-1/np.maximum(t, 1e-9)), 0.); return f(x)/(f(x) + f(1-x))
def G(r, rp, Delta, T0=0.):
    d = rp - r - Delta; y = np.linspace(0, 80 + 8*T0**2 + 2*abs(Delta), 40001); dy = y[1]-y[0]; al = np.sqrt(2*y)
    h = np.ones_like(y) if T0 == 0 else step(al/(2*T0) - 1)            # 0 for |alpha| <= 2 T0, 1 for |alpha| >= 4 T0
    h = h*(1 - step((y/y[-1] - .5)/.4)); w = np.full_like(y, dy); w[0] = dy/2
    Psi = np.array([np.sum(chi2*np.exp(2j*np.pi*rho*(Delta + s)))*dr for s in y])
    return abs(2*np.pi*rp/d*np.sum(Psi*h*w))                            # |G|/r
print(" Delta    full     T0=1      T0=2      T0=3")
for D in (0, 1, -1, 3, -3, 10, -10): print(f"{D:5d}  " + "  ".join(f"{G(50., 1e6, D, t):.1e}" for t in (0, 1, 2, 3)))
print("outside tangency (Delta = -2r = -100): |G|/r =", f"{G(50., 1e6, -100.):.1e}")
