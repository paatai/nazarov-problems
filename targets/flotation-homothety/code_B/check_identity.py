"""Check (evidence only) of Lemma B4(b) (constructor_B.md): for every body h = 1 + eps f in the class (not only solutions),
  int_0^pi G psi' = int_0^pi E (1 - psi'),   G = E o psi - E,   E = E_lam(h),
and both sides are O(eps^2) uniformly in lam (the linear part of G is -2 m_k/lam^2 f_k, but it integrates to zero against psi').
"""
import numpy as np
from nb import Body

modes = {4: (0.7, 0.0), 6: (1.0, 0.3), 8: (0.3, 0.0), 10: (0.0, 0.5)}
n = 256
th = np.linspace(0, np.pi, n, endpoint=False)
print(" eps     lam    int G psi'      int E(1-psi')   |diff|      int|G| (sign-indefinite: not a solution)   /eps^2")
for eps in [2e-3, 1e-3]:
    B = Body({k: (eps * a, eps * b) for k, (a, b) in modes.items()})
    psi = B.psi(th)
    psip = B.bfun(th, 0 * th) / (B.r(psi) * np.sin(psi - th))
    for lam in [0.2, 0.05, 0.01]:
        E = B.E(lam, th)
        G = B.E(lam, psi) - E
        lhs = np.mean(G * psip) * np.pi
        rhs = np.mean(E * (1 - psip)) * np.pi
        print(f"{eps:6.0e} {lam:6.3f} {lhs: .6e} {rhs: .6e} {abs(lhs-rhs):.1e}   {np.mean(np.abs(G))*np.pi:.3e}"
              f"   lhs/eps^2 = {lhs/eps**2: .4f}")
