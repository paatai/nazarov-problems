"""Two-point sanity check of the decoupling inequality T4 (evidence only).

V1, V2 standard circular complex Gaussians with E V1 conj(V2) = c, rho = |c|^2.
(|V1|^2, |V2|^2) has Kibble's bivariate exponential density
   p(x,y) = (1-rho)^{-1} exp(-(x+y)/(1-rho)) I0(2 sqrt(rho x y)/(1-rho)).
Functional: Phi = exp(lam a1 psi_eps(V1) + lam a2 psi_eps(V2)), psi_eps(v) = (1/2)log(|v|^2+eps^2),
i.e. Phi = (X1+eps^2)^{al1} (X2+eps^2)^{al2} with al_k = lam a_k / 2.
Delta = log E Phi - log E (X1+eps^2)^{al1} - log E (X2+eps^2)^{al2}.
Point-mass version of T4 with the constant proved in the reconstruction (1/16):
   |Delta| <= (lam^2/(16 eps^2)) * 2 |a1 a2| |c| = |al1 al2| |c| / (2 eps^2).
Claimed constant (1/4): bound 2 |al1 al2| |c| / eps^2.
Quadrature: trapezoid rule in u = log x on a uniform grid (spectrally accurate here).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.special import i0e

u = np.linspace(-36.0, 4.2, 3001)
du = u[1] - u[0]
x = np.exp(u)
wx = x * du  # dx = e^u du


def joint_E(al1, al2, eps, rho):
    X, Y = np.meshgrid(x, x, indexing="ij")
    z = 2.0 * np.sqrt(rho * X * Y) / (1.0 - rho)
    expo = z - (X + Y) / (1.0 - rho)
    dens = i0e(z) * np.exp(expo) / (1.0 - rho)
    f1 = (x + eps ** 2) ** al1
    f2 = (x + eps ** 2) ** al2
    W = np.outer(wx * f1, wx * f2)
    tot = np.sum(dens * W)
    mass = np.sum(dens * np.outer(wx, wx))
    return tot, mass


def marg_E(al, eps):
    return np.sum(wx * np.exp(-x) * (x + eps ** 2) ** al)


if __name__ == "__main__":
    worst16 = 0.0
    rows = []
    for eps in [0.5, 0.2, 0.05]:
        for rho in [0.01, 0.1, 0.4, 0.8]:
            c = np.sqrt(rho)
            for al1, al2 in [(0.5, 0.5), (-0.5, -0.5), (0.5, -0.5), (2.0, 2.0), (-2.0, -2.0), (-3.0, 1.0), (0.05, 0.05), (-0.05, -0.05)]:
                tot, mass = joint_E(al1, al2, eps, rho)
                d = np.log(tot) - np.log(marg_E(al1, eps)) - np.log(marg_E(al2, eps))
                b16 = abs(al1 * al2) * c / (2 * eps ** 2)
                ratio = abs(d) / b16
                worst16 = max(worst16, ratio)
                rows.append((eps, rho, al1, al2, d, b16, ratio, mass))
    print("eps   rho   al1   al2   Delta        bound(1/16)   |Delta|/bound   mass-1")
    for r in rows:
        print(f"{r[0]:<5} {r[1]:<5} {r[2]:<5} {r[3]:<5} {r[4]: .4e}  {r[5]:.4e}    {r[6]:.4f}        {r[7]-1: .1e}")
    print("max |Delta| / bound_(1/16) =", worst16, " (claimed T4 constant 1/4 gives a bound 4x larger)")
