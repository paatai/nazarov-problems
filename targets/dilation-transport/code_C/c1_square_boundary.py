"""Uniform measure on the unit square (kappa = 1/2), supergraph core C = {x2 >= h(x1)}, Knothe map mu_C -> mu.

Boundary rays Phi(x1, lam) = (x1 + lam*D, (1-lam)*h), D = T1 - id; ray density rho = |det DPhi| (affine in lam).
Per-ray maximum of int_E rho over prefix-sparse E (|E cap (0,l)| <= delta*l): far end if rho nondecreasing,
delta*int rho if rho nonincreasing (rho affine).  Compares the sum with chi(1-s) and with mu(R_delta).
Evidence only.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid


def setup(hfun, n=20001):
    x = np.linspace(0.0, 1.0, n)
    h = hfun(x)
    hp = np.gradient(h, x)
    s = np.trapezoid(1.0 - h, x)
    T1 = cumulative_trapezoid((1.0 - h) / s, x, initial=0.0)
    T1p = (1.0 - h) / s
    D = T1 - x
    return x, h, hp, s, T1, T1p, D


def chi_half(u, delta):
    # kappa = 1/2: phi(v) = (delta*sqrt(v) + 1 - delta)^2, chi(u) = 1 - phi(1-u)
    return 1.0 - (delta * np.sqrt(1.0 - u) + 1.0 - delta) ** 2


def run(hfun, delta, label):
    x, h, hp, s, T1, T1p, D = setup(hfun)
    r0 = h + D * hp          # rho at lam = 0
    r1 = T1p * h             # rho at lam = 1
    w = 0.5 * (r0 + r1)      # int_0^1 rho
    far = delta * (r1 + 0.5 * delta * (r0 - r1))  # int_{1-delta}^1 of affine rho: delta*(rho(1) + delta/2*(rho(0)-rho(1)))
    inc = r1 >= r0
    V = np.where(inc, far, delta * w)
    tot_w = np.trapezoid(w, x)
    tot_V = np.trapezoid(V, x)
    tot_far = np.trapezoid(far, x)
    target = chi_half(1.0 - s, delta)
    frac_dec = np.trapezoid((~inc).astype(float), x)
    print(f"{label:28s} delta={delta:.2f} s={s:.5f} mu(U)={tot_w:.5f} (1-s={1-s:.5f}) "
          f"dec-ray frac={frac_dec:.3f} | boundary-only sup/chi={tot_V/target:.5f} "
          f"mu(R_delta)/chi={tot_far/target:.5f} min(r0)={r0.min():.3f} min(r1)={r1.min():.3f}")
    return tot_V / target


if __name__ == "__main__":
    shapes = {
        "h=0.2+0.6x": lambda x: 0.2 + 0.6 * x,
        "h=0.1+0.8x": lambda x: 0.1 + 0.8 * x,
        "h=0.05+0.9x": lambda x: 0.05 + 0.9 * x,
        "h=0.4+0.2x": lambda x: 0.4 + 0.2 * x,
        "h=0.5+0.45x": lambda x: 0.5 + 0.45 * x,
        "h=0.02+0.96x^2": lambda x: 0.02 + 0.96 * x ** 2,
        "h=0.9-0.85x (decr)": lambda x: 0.9 - 0.85 * x,
    }
    worst = 0
    for lab, f in shapes.items():
        for d in (0.1, 0.25, 0.5, 0.8, 0.95):
            worst = max(worst, run(f, d, lab))
    print("worst boundary-only ratio:", worst)
