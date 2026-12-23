"""Proposition 2 for bodies of revolution in R^n with a = log rho_L = t (z^4-type profile), z = cos(angle to the axis), several n and sizes, up to the edge of convexity.
Checks D = -log(|L||L^o|/kappa_n^2) against eta = <(Lap a)^2>, and e = <b-a> against eta/n and eta.  Evidence only; own code."""
import numpy as np
from numpy.polynomial import polynomial as Po


def test(n, q, N=20001):
    """a(th) = q(cos th), q even polynomial"""
    th = np.linspace(0, np.pi, N)[1:-1]
    w = np.sin(th) ** (n - 2); w /= w.sum()
    q1, q2 = Po.polyder(q), Po.polyder(q, 2)
    f = lambda x: Po.polyval(np.cos(x), q)
    f1 = lambda x: -np.sin(x) * Po.polyval(np.cos(x), q1)
    f2 = lambda x: np.sin(x) ** 2 * Po.polyval(np.cos(x), q2) - np.cos(x) * Po.polyval(np.cos(x), q1)
    if np.min(1 - f2(th) + f1(th) ** 2) <= 0: return None
    lap = f2(th) + (n - 2) * np.cos(th) / np.sin(th) * f1(th)
    lo, hi = th - np.pi / 2, th + np.pi / 2                 # normal angle x - arctan(a'(x)) is increasing
    for _ in range(50):
        m = (lo + hi) / 2; up = m - np.arctan(f1(m)) < th; lo = np.where(up, m, lo); hi = np.where(up, hi, m)
    b = f(lo) + np.log(np.cos(lo - th)); a = f(th)
    A = w @ a
    D = -np.log(w @ np.exp(n * (a - A))) - np.log(w @ np.exp(-n * (b - A)))
    J = (1 - f2(th) + f1(th) ** 2) * (1 - f1(th) * np.cos(th) / np.sin(th)) ** (n - 2) / (1 + f1(th) ** 2) ** (n / 2)
    return D, w @ (b - a), w @ lap ** 2, w @ J, w @ lap


for n in (5, 20, 80, 300):
    # profile z^4 minus its lower degree part, and z^2-free mixture
    P = [np.array([1.0]), np.array([0, 1.0])]
    for k in range(1, 6): P.append(Po.polysub((2 * k + n - 2) / (k + n - 2) * Po.polymulx(P[k]), k / (k + n - 2) * P[k - 1]))
    for name, base in (("P4", P[4]), ("-P4", -P[4]), ("P6", P[6]), ("P2+P4", Po.polyadd(P[2], P[4]))):
        t = 0.5; r = None
        while t > 1e-6 and (r is None): t *= .8; r = test(n, t * base)
        out = []
        for s in (1, .3, .05):
            D, e, eta, IJ, IL = test(n, s * t * base)
            out.append(f"eta={eta:.1e} D/eta={D/eta:.3f} n*e/eta={n*e/eta:.3f}")
            assert abs(IL) < 1e-6 and abs(IJ - 1) < 1e-4, (IL, IJ)
        print(f"n={n:3d} a=t*{name:5s} t_max~{t:.3f}: " + " | ".join(out))
