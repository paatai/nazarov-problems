# Curated by Paata Ivanisvili
# Theorem E(a) when int |w|^-1 dnu diverges.  nu = delta_0 + sum_{k>=0} mu_k sigma_k, sigma_k on the circle |w| = 2^-k with the density
# (1+al cos 2th+be cos 3th)/2pi, mu_k = kap 2^-k.  Every truncation C_r(0) over |w| > r is exactly 0 (first Fourier coefficient of the density is 0),
# so 0 is balanced.  The right side of (0.1), int_{C\D_u} dnu(w)/(0-w), D_u = component of {U < u} at 0, is computed directly.
import numpy as np
al, be, kap = .5, .5, .2; K = 45; th = 2*np.pi*(np.arange(4096)+.5)/4096; rho = 1+al*np.cos(2*th)+be*np.cos(3*th)
def U(r, t):                                              # potential of nu at r e^{it} (up to a constant)
    v = np.log(r)*np.ones_like(t)
    for k in range(K):
        R = 2.0**-k; mu = kap*R; q = min(r, R)/max(r, R); v = v+mu*(np.log(max(r, R))-al/4*q**2*np.cos(2*t)-be/6*q**3*np.cos(3*t))
    return v
print("sum over |w| > r of dnu/(-w): first Fourier coefficient of the density:", abs(np.mean(rho*np.exp(-1j*th))))
for k in (3, 6, 10, 15, 20, 30):
    R = 2.0**-k; u = U(R, th); best = (0, 0)
    for s in np.linspace(u.min(), u.max(), 401):          # levels u at which D_u contains a part of the circle k
        out = u >= s; val = -kap*np.mean(out*rho*np.exp(-1j*th)); best = max(best, (abs(val), s))
    print(f"circle k={k:2d}: levels between {u.min():.6f} and {u.max():.6f};  max |int_(C minus D_u) dnu/(-w)| = {best[0]:.5f}   (|w|^-1-mass of one circle = {kap})")
