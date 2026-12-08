"""Check (evidence only): the quadratic remainders are bounded uniformly as lam -> 0.

f = 0.7 cos4t + cos6t + 0.3 cos8t + 0.5 sin10t (both residue classes mod 4), h = 1 + eps f.
R_Phi = |Phi_lam(1+eps f) - Phi_lam(1) - eps L_lam f|_inf / eps^2        (Step A remainder)
R_E   = |E_lam(1+eps f)  - E_lam(1)  - eps DE_lam(1) f|_inf / eps^2      (remainder of E = (Phi_lam-Phi_0)/lam^2)
R_G   = |G_lam(1+eps f)  - eps DG_lam(1) f|_inf / eps^2                  (Step B remainder; G = E o psi - E)
P2N   = |k=2 mod 4 part of the Phi_lam remainder|_inf / eps^2  (naive route: must be divided by m_k ~ lam^2)
"""
import numpy as np
from nb import Body, m_k, ip

modes = {4: (0.7, 0.0), 6: (1.0, 0.0), 8: (0.3, 0.0), 10: (0.0, 0.5)}
th = np.linspace(0, np.pi, 96, endpoint=False)


def apply_mult(mult, eps):
    out = np.zeros_like(th)
    for k, (a, b) in modes.items():
        out += mult(k) * eps * (a * np.cos(k * th) + b * np.sin(k * th))
    return out


def fourier_part(F, cls):
    """part of F (sampled on th, pi-periodic) with frequencies k = cls mod 4, k != 0."""
    c = np.fft.rfft(F) / len(F)
    freqs = 2 * np.arange(len(c))
    mask = (freqs % 4 == cls) & (freqs != 0)
    c2 = np.where(mask, c, 0)
    return np.fft.irfft(c2 * len(F), n=len(F))


print(" lam     eps     R_Phi     R_E      R_G     P2N(naive)  P2N/min m_k(k=2mod4)")
for eps in [2e-3, 1e-3]:
    Bf = Body({k: (eps * a, eps * b) for k, (a, b) in modes.items()})
    B0 = Body({4: (0.0, 0.0)})
    for lam in [0.2, 0.1, 0.05, 0.02, 0.01, 0.005]:
        rPhi = Bf.Phi(lam, th) - B0.Phi(lam, th) - apply_mult(lambda k: m_k(lam, k), eps)
        rE = Bf.E(lam, th) - B0.E(lam, th) - apply_mult(lambda k: (m_k(lam, k) - 1 - ip(k)) / lam ** 2, eps)
        rG = Bf.G(lam, th) - apply_mult(lambda k: (ip(k) - 1) * (m_k(lam, k) - 1 - ip(k)) / lam ** 2, eps)
        p2 = fourier_part(rPhi, 2)
        mmin = min(m_k(lam, 6), m_k(lam, 10))
        print(f"{lam:6.3f} {eps:7.0e} {np.max(np.abs(rPhi))/eps**2:9.3f} {np.max(np.abs(rE))/eps**2:9.3f} "
              f"{np.max(np.abs(rG))/eps**2:9.3f} {np.max(np.abs(p2))/eps**2:9.3f}   {np.max(np.abs(p2))/eps**2/mmin:12.1f}")
