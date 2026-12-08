"""Paper audit 2: identity (7.2) and the cross energy X on flat measures, by 1D reductions.

Evidence only. Independent of code/ (no shared code): the double integrals are reduced by hand to
one-dimensional integrals (logarithms for the line, complete elliptic integrals for the plane).

Setting of the paper, Section 9.2(b): rho = 1, rho2 = 10, p at height h = 1/2 above the flat set.
psi(x) = g(|x-p|), g(r) = min(1, max(0, 2 - r)); on the flat set psi = phi(|x'|), phi(r) = g(sqrt(r^2+h^2)).
By symmetry m = foot of p (origin). Omega meets the flat set in the ball of radius L = sqrt((rho2/2)^2 - h^2).

Line (s = 1), with A(t) := t*phi(t)*log((L+t)/(L-t)):
  LHS1 = L * int phi,  LHS2 = int phi(t) * (t*log((L+t)/(L-t)) - L) dt,  LHS = int A,
  RHS  = -2 int u*phi(u)*log(1 - u/L) du   (exact Fubini after subtracting K(x) using int u*phi = 0).
Plane (s = 2): V_L(r) = 4 L E(r/L) is the potential of the unit disk of radius L (kernel 1/|z|),
  LHS1 = pi * int phi V_L r dr,  LHS = -2 pi int phi V_L'(r) r^2 dr,  LHS2 = LHS - LHS1,
  RHS = -8 pi int sigma(r) r^2 J(r/L) dr, sigma = 2 phi + r phi', J(v) = int_0^v (K(u) - pi/2)/u^2 du.
Cross energy for the plane with p on the plane (Remark 7.4, Section 9.2(a)), rho = 1, L = rho2/2:
  X = 2 I(D_L, D_2) - I(D_1, D_1) - I(D_2, D_2),  I(D_R, D_R) = 16 pi R^3 / 3,
  I(D_L, D_2) = int_0^2 4 L E(r/L) 2 pi r dr.
(K, E: complete elliptic integrals with modulus k; scipy uses the parameter k^2.)
"""
import warnings
import numpy as np
from scipy.integrate import quad, IntegrationWarning
from scipy.special import ellipk, ellipe

warnings.filterwarnings("ignore", category=IntegrationWarning)  # nested J-quadrature hits roundoff at ~1e-11

rho, rho2, h = 1.0, 10.0, 0.5
L = np.sqrt((rho2 / 2) ** 2 - h ** 2)
r1 = np.sqrt(rho ** 2 - h ** 2)          # phi = 1 for r <= r1
a = np.sqrt((2 * rho) ** 2 - h ** 2)     # phi = 0 for r >= a


def phi(r):
    return np.clip(2.0 - np.sqrt(r * r + h * h) / rho, 0.0, 1.0)


def dphi(r):
    return -r / (rho * np.sqrt(r * r + h * h)) if r1 < r < a else 0.0


def K(k):
    return ellipk(k * k)


def E(k):
    return ellipe(k * k)


def q(f, lo, hi, pts=()):
    edges = [lo] + [x for x in pts if lo < x < hi] + [hi]
    return sum(quad(f, edges[i], edges[i + 1], epsabs=1e-14, epsrel=1e-13, limit=400)[0]
               for i in range(len(edges) - 1))


# ---- line, s = 1 ----
int_phi = 2 * q(phi, 0, a, [r1])
lhs1 = L * int_phi
lhs2 = 2 * q(lambda t: phi(t) * (t * np.log((L + t) / (L - t)) - L), 0, a, [r1])
rhs = -2 * q(lambda u: u * phi(u) * np.log(1 - u / L), -a, a, [-r1, r1])
print("line  (s=1): LHS1 = %.10f  LHS2 = %.10f  LHS = %.10f  RHS = %.10f  diff = %.2e"
      % (lhs1, lhs2, lhs1 + lhs2, rhs, abs(lhs1 + lhs2 - rhs)))


# ---- plane, s = 2 ----
def VL(r):
    return 4 * L * E(r / L)


def dVL(r):
    k = r / L
    return 4 * (E(k) - K(k)) / k if k > 0 else 0.0


lhs1p = np.pi * q(lambda r: phi(r) * VL(r) * r, 0, a, [r1])
lhsp = -2 * np.pi * q(lambda r: phi(r) * dVL(r) * r * r, 0, a, [r1])


def J(v):
    return q(lambda u: (K(u) - np.pi / 2) / (u * u) if u > 0 else np.pi / 8, 0, v)


rhsp = -8 * np.pi * q(lambda r: (2 * phi(r) + r * dphi(r)) * r * r * J(r / L), 0, a, [r1])
print("plane (s=2): LHS1 = %.10f  LHS2 = %.10f  LHS = %.10f  RHS = %.10f  diff = %.2e"
      % (lhs1p, lhsp - lhs1p, lhsp, rhsp, abs(lhsp - rhsp)))

# ---- cross energy X for the plane, p on the plane, rho = 1 (Section 9.2(a), Remark 7.4) ----
print("plane, p on plane, rho = 1: left side of (7.3) = pi^2/4 = %.6f" % (np.pi ** 2 / 4))
for r2 in [8, 16, 32, 64]:
    LL = r2 / 2.0
    cross = q(lambda r: 4 * LL * E(r / LL) * 2 * np.pi * r, 0, 2)
    X = 2 * cross - 16 * np.pi / 3 * (1 + 8)
    lower = (np.pi ** 2) * r2 if r2 >= 16 else float("nan")   # Remark 7.4 with s = 2: (2/3)*2*pi^2*3/4 = pi^2
    print("  rho2 = %2d: X = %10.4f  X/rho2 = %.4f   Remark 7.4 lower bound pi^2*rho2 = %s"
          % (r2, X, X / r2, "%.4f" % lower if r2 >= 16 else "n/a (needs rho2 >= 16)"))
print("  limit of X/rho2 as rho2 -> infinity: 8 pi^2 = %.4f" % (8 * np.pi ** 2))
