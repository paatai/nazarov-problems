"""R1 checks: normalising constants, ball and ellipsoid test cases, U = W + 2 s W', (E) <-> (E'),
and an independent check of the principal radii 2*pi*W (parallel) and 2*pi*U (meridian)
from the support function of the body of revolution."""
import numpy as np
from numpy.polynomial import chebyshev as C
from revzon import W_of, U_of, V_of, support, psi_ellipsoid

np.set_printoptions(precision=12)
rng = np.random.default_rng(1)
pi = np.pi
s = np.linspace(0.0, 1.0, 11)
print("== ball psi=1 ==")
one = lambda t: np.ones_like(t)
print("W:", W_of(one, s)[[0, 5, 10]], " U:", U_of(one, s)[[0, 5, 10]], " V:", V_of(one, s)[[0, 5, 10]])
print("h_K(u) for psi=1 (should be 2*pi = %.12f):" % (2 * pi), support(one, [0.0, 0.7, pi / 2]))

print("\n== ellipsoids diag(a,a,b)B ==")
for (a, b) in [(1.0, 1.0), (2 * pi, 2 * pi), (1.0, 2.0), (3.0, 0.5), (2 * pi, 5.0)]:
    psi = psi_ellipsoid(a, b)
    th = np.array([0.0, 0.4, 1.0, pi / 2])
    h_num = support(psi, th)
    h_ex = np.sqrt(a * a * np.sin(th) ** 2 + b * b * np.cos(th) ** 2)
    ss = np.linspace(0, 1, 21)
    f_formula = 4 * pi ** 2 * U_of(psi, ss) * W_of(psi, ss)  # curvature function at n with 1-n_3^2 = s
    n3sq = 1 - ss
    f_exact = a ** 4 * b ** 2 / (a * a * (1 - n3sq) + b * b * n3sq) ** 2
    resE = np.max(np.abs(psi(1 - ss) - U_of(psi, ss) * W_of(psi, ss)))
    print(f"a={a:.4f} b={b:.4f}: max|h_Z - h_E|={np.max(np.abs(h_num - h_ex)):.2e}; "
          f"max rel|4pi^2 UW - f_E|={np.max(np.abs(f_formula / f_exact - 1)):.2e}; (E) residual={resE:.3e}")

print("\n== random test functions: U = W + 2 s W', U+W = 2V, (E) <-> (E') bookkeeping ==")
for trial in range(3):
    c = rng.normal(size=8) / (1 + np.arange(8)) ** 2
    c[0] += 2.0
    psi = lambda t, c=c: C.chebval(2 * t - 1, c)
    ss = np.linspace(0.05, 1, 20)
    h = 1e-5
    Wp = (W_of(psi, ss + h) - W_of(psi, ss - h)) / (2 * h)
    e1 = np.max(np.abs(U_of(psi, ss) - W_of(psi, ss) - 2 * ss * Wp))
    e2 = np.max(np.abs(U_of(psi, ss) + W_of(psi, ss) - 2 * V_of(psi, ss)))
    # d/ds (s W^2) = W U
    G = lambda x: x * W_of(psi, x) ** 2
    dG = (G(ss + h) - G(ss - h)) / (2 * h)
    e3 = np.max(np.abs(dG - W_of(psi, ss) * U_of(psi, ss)))
    print(f"trial {trial}: |U-W-2sW'|={e1:.1e}  |U+W-2V|={e2:.1e}  |(sW^2)'-WU|={e3:.1e}  W(0)-psi(0)={W_of(psi,[0.0])[0]-psi(0.0):.1e}")

print("\n== principal radii from the support function H(theta) (independent of the formula) ==")
for name, psi in [("ellipsoid(1,2)", psi_ellipsoid(1.0, 2.0)),
                  ("random", (lambda t: 1.3 + 0.5 * np.cos(3 * t) + 0.4 * t ** 2))]:
    # Chebyshev interpolation of H on [0.05, pi/2-0.05], spectral derivatives
    lo, hi = 0.05, pi / 2 - 0.05
    nn = 60
    xk = np.cos(np.pi * (np.arange(nn) + 0.5) / nn)
    thk = lo + (hi - lo) * (xk + 1) / 2
    Hk = support(psi, thk)
    cH = C.chebfit(xk, Hk, nn - 1)
    d1 = C.chebder(cH) * (2 / (hi - lo))
    d2 = C.chebder(cH, 2) * (2 / (hi - lo)) ** 2
    th = np.linspace(0.2, 1.3, 7)
    xx = 2 * (th - lo) / (hi - lo) - 1
    H, H1, H2 = C.chebval(xx, cH), C.chebval(xx, d1), C.chebval(xx, d2)
    r_par = H + H1 / np.tan(th)
    r_mer = H + H2
    sv = np.sin(th) ** 2
    print(f"{name}: max|r_par - 2pi W|={np.max(np.abs(r_par - 2*pi*W_of(psi, sv))):.2e}, "
          f"max|r_mer - 2pi U|={np.max(np.abs(r_mer - 2*pi*U_of(psi, sv))):.2e}; "
          f"horizontal radius rho=H sin+H' cos vs 2pi sqrt(s) W: {np.max(np.abs(H*np.sin(th)+H1*np.cos(th) - 2*pi*np.sqrt(sv)*W_of(psi, sv))):.2e}")
