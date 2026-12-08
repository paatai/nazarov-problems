"""Independent numerical spot checks for paper audit 2 (evidence only).

d = 3, phi = 1_{B(0,1/2)}, rho = 1, R = phi * phi, ||R||_1 = (pi/6)^2.

(a) Large-t limit of t^{1/2} * (beta^2-coefficient of <tilde delta^2>) by the scaling k = kappa/sqrt(t),
    r = s t, in which Rhat(k) -> Rhat(0) = ||R||_1:
        lim = (2 pi)^{-3} 4 pi ||R||_1 * C0,
        C0 = int_0^inf kappa^2 [ int_0^1 (e^{-s(1-s)kappa^2/2} - e^{-s kappa^2/2} - e^{-(1-s)kappa^2/2})^2 ds
                                 + 2 e^{-kappa^2} / kappa^2 ] dkappa.
    Compare with the value 0.035 quoted in Problem 7.4.
(b) Drift Green's function in d = 3 (Remark 5.3):
        int_0^inf p_{2u}(z - u a) du = exp((a.z - |a||z|)/2) / (4 pi |z|).
(c) Remark 5.3 coefficient: (e_1 - e_1^a)/|a| -> ||R||_1/(8 pi) as a -> 0, with the radial formula
        e_1 - e_1^a = int_0^1 s R(s) (1 - (1 - e^{-a s})/(a s)) ds.
(d) K = sup_x int g(x-z) R(z) dz = int_0^1 s R(s) ds = pi/60 <= R(0) rho^2/(2(d-2)) = pi/12 (Lemma 2.2(i)).
"""
import numpy as np
from scipy import integrate

PI = np.pi
R1 = (PI / 6) ** 2


def R_rad(s):
    return PI / 12 * (2 + s) * (1 - s) ** 2 if s < 1 else 0.0


def check_a():
    def inner(kap):
        f = lambda s: (np.exp(-s * (1 - s) * kap**2 / 2) - np.exp(-s * kap**2 / 2)
                       - np.exp(-(1 - s) * kap**2 / 2)) ** 2
        return integrate.quad(f, 0, 1, limit=200)[0]

    g = lambda kap: kap**2 * inner(kap) + 2 * np.exp(-kap**2)
    C0 = integrate.quad(g, 0, 12, limit=400)[0]
    lim = (2 * PI) ** -3 * 4 * PI * R1 * C0
    print(f"(a) C0 = {C0:.6f}; limit of t^(1/2) * Q_tilt = {lim:.5f} (paper: 0.035; script at t=1e5: 0.03513)")


def check_b():
    rng = np.random.default_rng(1)
    worst = 0.0
    for _ in range(6):
        z = rng.normal(size=3)
        a = rng.normal(size=3) * rng.uniform(0.1, 2)
        p = lambda u: (4 * PI * u) ** -1.5 * np.exp(-np.sum((z - u * a) ** 2) / (4 * u))
        num = integrate.quad(p, 0, np.inf, limit=400)[0]
        nz, na = np.linalg.norm(z), np.linalg.norm(a)
        exact = np.exp((a @ z - na * nz) / 2) / (4 * PI * nz)
        worst = max(worst, abs(num / exact - 1))
    print(f"(b) drift Green's function: max relative error over 6 random (z, a) = {worst:.2e}")


def check_c():
    for a in [0.1, 0.01, 0.001]:
        f = lambda s: s * R_rad(s) * (1 - (1 - np.exp(-a * s)) / (a * s))
        d1 = integrate.quad(f, 0, 1, limit=200)[0]
        print(f"(c) a={a}: (e_1 - e_1^a)/a = {d1 / a:.6f}   ||R||_1/(8 pi) = {R1 / (8 * PI):.6f}")


def check_d():
    K = integrate.quad(lambda s: s * R_rad(s), 0, 1)[0]
    print(f"(d) K = {K:.8f}, pi/60 = {PI / 60:.8f}, bound R(0) rho^2/2 = pi/12 = {PI / 12:.6f}")


def check_e():
    import importlib.util
    import os
    import sys
    sys.dont_write_bytecode = True
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code", "first_order.py")
    spec = importlib.util.spec_from_file_location("first_order", path)
    fo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fo)
    t = 1e5
    for nr in (500, 2000):
        print(f"(e) paper script Q_tilt * sqrt(t) at t=1e5 with nr={nr}: {fo.Q(t, 0.0, True, nr=nr) * np.sqrt(t):.5f}")


if __name__ == "__main__":
    check_a()
    check_b()
    check_c()
    check_d()
    check_e()
