# Curated by Paata Ivanisvili
"""Numerical evidence (NOT proof) for B2, B5(iii), B7 with p = 1: F_L = |x| + L cos phi_L(|x|) has spectrum in [-1,1].

v_L is computed from (EQ) alone (solve_limit_equation.py).  If F_L is entire of exponential type 1 and F_L - |x| is bounded,
then for |xi| > 1 the Fourier transform of L cos phi_L(|x|) equals that of -|x|, i.e. 2/xi^2.  We multiply by exp(-(x/tau)^2),
which replaces 2/xi^2 by its convolution with a Gaussian of width ~ 1/tau (relative change ~ 6/(tau xi)^2).
Usage: nice -n 10 python3 check_bandlimit.py
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "2"
import numpy as np
from solve_limit_equation import solve, phi


def spectrum(L, t, v, xis, tau=40.0):
    # graded grid near 0 (phi ~ sqrt(x)), uniform later; composite Simpson in the variable s with x = s^2 near 0
    s = np.linspace(0, np.sqrt(4.0), 4001)
    x1 = s ** 2
    x2 = np.linspace(4.0, 6.5 * tau, 60001)
    out = []
    f1 = L * np.cos(np.concatenate(([0.0], phi(x1[1:], t, v))))
    f2 = np.concatenate([L * np.cos(phi(c, t, v)) for c in np.array_split(x2, 60)])
    w1 = np.ones(len(s)); w1[1:-1:2] = 4; w1[2:-1:2] = 2; w1 *= (s[1] - s[0]) / 3
    w2 = np.ones(len(x2)); w2[1:-1:2] = 4; w2[2:-1:2] = 2; w2 *= (x2[1] - x2[0]) / 3
    for xi in xis:
        a = np.sum(w1 * 2 * s * f1 * np.cos(xi * x1) * np.exp(-(x1 / tau) ** 2))
        b = np.sum(w2 * f2 * np.cos(xi * x2) * np.exp(-(x2 / tau) ** 2))
        out.append(2 * (a + b))
    return np.array(out)


if __name__ == "__main__":
    xis = np.array([1.3, 1.5, 2.0, 3.0, 5.0])
    tau = 40.0
    print("xi              :", xis)
    print("2/xi^2 (1+6/(tau xi)^2):", np.round(2 / xis ** 2 * (1 + 6 / (tau * xis) ** 2), 6))
    t, v, L0, res, it = solve(1.0, "pi", n=900, g=3.0, X=30.0,
                              v0=lambda s: 2 * np.arctan((s / 2.0) ** 0.8) * (s < 28) + np.pi * (s >= 28), L0=0.35)
    print(f"L_0 = {L0:.6f}       :", np.round(spectrum(L0, t, v, xis, tau), 6))
    for r in (1.5, 2.0, 3.0):
        t, v, L, res, it = solve(1.0, "0", L=r * 0.2801695, n=900, g=3.0, X=30.0,
                                 v0=lambda s: 1.0 * np.sqrt(s) * np.exp(-s / 3) / r ** 0.5)
        print(f"L = {r} L_0 (res {res:.0e}):", np.round(spectrum(L, t, v, xis, tau), 6))
