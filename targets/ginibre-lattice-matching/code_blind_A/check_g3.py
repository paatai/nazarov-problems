# Sanity check (evidence only) for Section 2 of blind_reconstruction_A.md.
# Radial test function psi(z) = (1-|z|^2/l^2)^3/12 on D(0,l): C^2, l^2|Lap psi| <= 1.
# For radial psi the tilted process has orthogonal monomials, so
#   Phi''(t) = sum_k Var_{k,t}(psi),  density of |z|^2=x:  x^k exp(-x+t psi),
#   P_t(z,z) = exp(-x+t psi)/pi * sum_k x^k/h_k(t).
# We compare Phi''(t) with the bound  int P_t |grad psi|^2/Lap Q dm  and with e^{3/2}/2.
import numpy as np
from scipy.special import gammaln

def run(l, t, n=4000):
    xmax = l * l
    kmax = int(xmax + 12 * l + 40)
    # Gauss-Legendre in x on [0,l^2]; outside psi=0 (tail mass handled by incomplete gamma)
    from scipy.special import gammaincc
    u, wt = np.polynomial.legendre.leggauss(400)
    x = 0.5 * xmax * (u + 1)
    wt = 0.5 * xmax * wt
    rho2 = x / xmax
    psi = (1 - rho2) ** 3 / 12
    dpsi_dr = -6 * np.sqrt(rho2) * (1 - rho2) ** 2 / 12 / l
    lap = 12 / 12 * (1 - rho2) * (3 * rho2 - 1) / l**2
    dens_sum = np.zeros_like(x)
    phi2 = 0.0
    for k in range(kmax):
        logd = k * np.log(x) - x - gammaln(k + 1)
        d = np.exp(logd + t * psi) * wt
        tail = gammaincc(k + 1, xmax)
        h = d.sum() + tail
        m1 = (d * psi).sum() / h
        m2 = (d * psi**2).sum() / h
        phi2 += m2 - m1 * m1
        dens_sum += np.exp(logd + t * psi) / h
    lapQ = 4 - t * lap
    # dm = pi dx for radial functions; P_t = dens_sum/pi
    bound = (dens_sum * dpsi_dr**2 / lapQ * wt).sum()
    return phi2, bound, dens_sum.max(), lapQ.min(), lapQ.max()

if __name__ == "__main__":
    print("  l      t      Phi''(t)   bound int P|grad|^2/LapQ   max pi*P_t   min,max LapQ")
    for l in (0.5, 1.0, 2.0, 4.0, 8.0, 16.0):
        for f in (-2, -1, 0, 1, 2):
            t = f * l * l
            p, b, mx, a1, a2 = run(l, t)
            assert p <= b * (1 + 1e-9)
            print(f"{l:5.1f} {t:8.2f}  {p:.6f}   {b:.6f}   {mx:.4f}   {a1:.2f} {a2:.2f}")
    print("general bound e^{1.5}/2 =", np.exp(1.5) / 2, "  e^{1.5} =", np.exp(1.5))
