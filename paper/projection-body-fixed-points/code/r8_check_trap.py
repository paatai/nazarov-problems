"""Independent double-precision residual check of the R8 solutions at random points, with the exact trapezoidal formulas
W(s) = (1/2pi) int (1 + cos phi) psi(s (1 - cos phi)/2) dphi, U(s) = (1/2pi) int (1 - cos phi) psi(s (1 - cos phi)/2) dphi
(no Gauss-Jacobi rules, no barycentric interpolation: psi is evaluated from its Chebyshev series)."""
import numpy as np
from numpy.polynomial import chebyshev as C
from r8_solver import lobatto01

rng = np.random.default_rng(3)
files = [("S1 (stated)", "r8_search_N32_seed0_sol2_N256.npy"), ("S2", "r8_search_N32_seed0_sol3_N256.npy"),
         ("S3", "r8_search_N32_seed0_sol1_N256.npy"), ("S4", "r8_search_osc_N96_seed22_sol1_N320.npy")]
for name, fn in files:
    p = np.load(fn)
    N = len(p) - 1
    t, _ = lobatto01(N)
    c = C.chebfit(2 * t - 1, p, N)
    f = lambda y: C.chebval(2 * np.asarray(y) - 1, c)
    M = N + 8
    phi = 2 * np.pi * np.arange(M) / M
    s = np.concatenate([rng.random(500), [0.0, 1.0]])
    arg = np.outer(s, (1 - np.cos(phi)) / 2)
    vals = f(arg)
    W = (vals * (1 + np.cos(phi))).sum(1) / M
    U = (vals * (1 - np.cos(phi))).sum(1) / M
    res = np.max(np.abs(f(1 - s) - U * W))
    scale = np.max(np.abs(f(np.linspace(0, 1, 2001)))) ** 2
    print(f"{name:12s} N={N}: psi(0)={f(0.0):.13f}  max|(E) residual| at 502 points = {res:.1e}  "
          f"(relative to max|psi|^2: {res/scale:.1e})")
