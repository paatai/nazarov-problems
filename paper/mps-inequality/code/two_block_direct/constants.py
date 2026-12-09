"""Optimise the explicit constants of blind_reconstruction_B.md (Theorems 2 and 1).

C2(eta, kappa, A) = (E + 2*Lk) / (1 - eps)            (protected run, Theorem 2)
  E    = 1/(1 - exp(-eta))                              sup-norm of the MPS dual
  eps  = (2+sqrt2)*(4*eta + 2*sqrt2*kappa)              relative coefficient error
  Lk   = sqrt(2B)(2+sqrt2)                              left leakage
       + A(2+sqrt2)sqrt(B)                              near right leakage, top blocks
       + (E/pi) log(1+2A^2)                             near right leakage, lower blocks
       + (E Gamma(1+theta)/pi)(1/A^2 + 1/theta)         far right leakage, theta = kappa*A
Theorem 1 (two blocks): c = 1/(Cbot + Ctop) with
  Cbot = C2 without the left-leakage term,
  Ctop = (E + 2 sqrt(2B)(2+sqrt2)) / (1 - 4(2+sqrt2) eta)    (no right side, kappa = 0).
B = 1 + pi (Gallagher); B = 2 (sharp large sieve) is reported for comparison only.
"""
import math
from scipy.optimize import minimize

S2 = math.sqrt(2.0)
C1 = 2.0 + S2


def parts(eta, kappa, A, B):
    E = 1.0 / (1.0 - math.exp(-eta))
    eps = C1 * (4 * eta + 2 * S2 * kappa)
    theta = kappa * A
    left = math.sqrt(2 * B) * C1
    near_top = A * C1 * math.sqrt(B)
    near_rest = E / math.pi * math.log(1 + 2 * A * A)
    far = E * math.gamma(1 + theta) / math.pi * (1 / (A * A) + 1 / theta)
    return E, eps, left, near_top, near_rest, far


def C2(x, B, with_left=True):
    eta, kappa, A = x
    if eta <= 0 or kappa <= 0 or A <= 0:
        return 1e18
    E, eps, left, nt, nr, far = parts(eta, kappa, A, B)
    if eps >= 1:
        return 1e18
    lk = (left if with_left else 0.0) + nt + nr + far
    return (E + 2 * lk) / (1 - eps)


def Ctop(eta, B):
    if eta <= 0:
        return 1e18
    E = 1.0 / (1.0 - math.exp(-eta))
    eps = 4 * C1 * eta
    if eps >= 1:
        return 1e18
    return (E + 2 * math.sqrt(2 * B) * C1) / (1 - eps)


def best(fun, x0):
    r = minimize(fun, x0, method="Nelder-Mead",
                 options=dict(xatol=1e-10, fatol=1e-10, maxiter=20000, maxfev=40000))
    return r.x, r.fun


if __name__ == "__main__":
    for B, name in [(1 + math.pi, "1+pi (Gallagher, used)"), (2.0, "2 (sharp large sieve)")]:
        x, v = best(lambda x: C2(x, B), [0.02, 0.025, 7.0])
        E, eps, left, nt, nr, far = parts(*x, B)
        print(f"B = {name}")
        print(f"  Theorem 2: eta={x[0]:.6f} kappa={x[1]:.6f} A={x[2]:.4f}  C = {v:.2f}")
        print(f"    E={E:.3f} eps={eps:.4f} left={left:.3f} near_top={nt:.3f} "
              f"near_rest={nr:.3f} far={far:.3f}")
        xb, vb = best(lambda x: C2(x, B, with_left=False), [0.02, 0.025, 7.0])
        xt, vt = best(lambda y: Ctop(y[0], B), [0.03])
        print(f"  Theorem 1: Cbot={vb:.2f} (eta={xb[0]:.6f} kappa={xb[1]:.6f} A={xb[2]:.4f}), "
              f"Ctop={vt:.2f} (eta={xt[0]:.6f}),  c = 1/{vb + vt:.2f}")
    # the values quoted in the write-up: rounded parameters, recomputed exactly
    B = 1 + math.pi
    for (eta, kappa, A) in [(0.025, 0.018, 8.4)]:
        E, eps, left, nt, nr, far = parts(eta, kappa, A, B)
        print("rounded parameters", (eta, kappa, A))
        print(f"  E={E:.4f} eps={eps:.4f} left={left:.4f} near_top={nt:.4f} near_rest={nr:.4f} "
              f"far={far:.4f}")
        print(f"  C2 = {C2((eta, kappa, A), B):.4f}   Cbot = {C2((eta, kappa, A), B, with_left=False):.4f}")
    for eta in [0.028]:
        print(f"rounded eta_top {eta}: Ctop = {Ctop(eta, B):.4f}")
