"""Hostile audit A, script h3: the chain of Theorem M (constructor_A.md section 2) on explicit functions, p = q = 2.

Test functions (G(zeta) = int conj(f(x)) e^{2 pi i x zeta} dx, all closed form):
 (a) f = exp(-pi x^2):                       G = exp(-pi zeta^2)                      (critical: c = B' = pi)
 (b) f = exp(-pi x^2) + kappa e^{-x} 1_{x>0}:  G = exp(-pi zeta^2) + kappa/(1 - 2 pi i zeta)   (G_+ part nonzero)
 (c) f = g(x)(1 + delta e^{-2 pi i X x}):      G = exp(-pi zeta^2) + delta exp(-pi (zeta+X)^2)  (far bump of fhat at -X;
                                                                           zeros of G inside the sector)
For eps in {0.01, 0.1, 1} and U up to 1e4 we evaluate, with H_eps(w) = G(Z(w) + i eps), Z(w) = i sqrt(w):
  (J)   log|H(i)|  <=  int log|H| k_U du + int log|H(U e^{it})| a_U dt     (equality iff no zeros in D_U^+)
  (2.2) int_{-U}^0 log^-|H| k_U <= -log|H(i)| + ray^+ + arc^+ + neg^+
  Step 4c: neg^+ <= log 2 + pi eps^2 + (q/pi) ||f||_2^2
For (c) the gap in (J) is compared with the Green-function sum over the zeros of H_eps in D_U^+.
Finally the eps -> 0 quantity of (2.3), L(U) = int_{-U}^0 log^-|fhat(-sqrt|u|)| k_U du, and its slope in log U.
"""
import numpy as np
from scipy import integrate

PI = np.pi


def kU(u, U):
    return (1 / PI) * (1 / (1 + u * u) - U * U / (U ** 4 + u * u))


def aU(t, U):
    Y = 0.5 * (U - 1 / U)
    return Y * np.sin(t) / (PI * (np.cos(t) ** 2 + Y * Y))


def logaddexp_c(A, B):
    """log(e^A + e^B) for complex A, B (any branch); only the real part is used."""
    A = np.asarray(A, complex)
    B = np.asarray(B, complex)
    big = np.where(A.real >= B.real, A, B)
    small = np.where(A.real >= B.real, B, A)
    with np.errstate(divide="ignore"):
        return big + np.log1p(np.exp(small - big))


def make_G(case, kappa=0.5, delta=0.3, X=6.0):
    if case == "a":
        return lambda z: (-PI * z * z).real
    if case == "b":
        return lambda z: logaddexp_c(-PI * z * z, np.log(kappa) - np.log(1 - 2j * PI * z)).real
    if case == "c":
        return lambda z: logaddexp_c(-PI * z * z, np.log(delta) - PI * (z + X) ** 2).real
    raise ValueError


def Z(w):
    return 1j * np.sqrt(np.asarray(w, complex))


def Q(f, a, b, pts):
    pts = [p for p in pts if a < p < b]
    return integrate.quad(f, a, b, points=pts or None, limit=5000, epsabs=1e-10, epsrel=1e-11)[0]


def pieces(logG, eps, U):
    logH = lambda w: logG(Z(w) + 1j * eps)
    pts_pos = list(np.geomspace(1e-3, U, 30)[:-1])
    pts_neg = [-p for p in pts_pos]
    lp = lambda x: max(x, 0.0)
    lm = lambda x: max(-x, 0.0)
    neg_full = Q(lambda u: logH(u + 0j) * kU(u, U), -U, 0, pts_neg)
    pos_full = Q(lambda u: logH(u + 0j) * kU(u, U), 0, U, pts_pos)
    arc_full = Q(lambda t: logH(U * np.exp(1j * t)) * aU(t, U), 0, PI, list(np.linspace(0, PI, 25)[1:-1]))
    neg_minus = Q(lambda u: lm(logH(u + 0j)) * kU(u, U), -U, 0, pts_neg)
    neg_plus = Q(lambda u: lp(logH(u + 0j)) * kU(u, U), -U, 0, pts_neg)
    ray_plus = Q(lambda u: lp(logH(u + 0j)) * kU(u, U), 0, U, pts_pos)
    arc_plus = Q(lambda t: lp(logH(U * np.exp(1j * t))) * aU(t, U), 0, PI, list(np.linspace(0, PI, 25)[1:-1]))
    Jl = logH(1j)
    Jr = neg_full + pos_full + arc_full
    return dict(Jl=float(Jl), Jr=Jr, L22=neg_minus, R22=-float(Jl) + ray_plus + arc_plus + neg_plus,
                ray=ray_plus, arc=arc_plus, neg=neg_plus)


def green_sum_case_c(eps, U, delta=0.3, X=6.0):
    """Sum of Green's functions G_D(i, a) over zeros a of H_eps in D_U^+ (case (c))."""
    phi = lambda w: -0.5 * (w / U + U / w)
    s0 = phi(1j)
    tot, n = 0.0, 0
    xr = -X / 2 - np.log(1 / delta) / (2 * PI * X)
    for k in range(-4000, 4000):
        zk = xr + 1j * (2 * k + 1) / (2 * X) - 1j * eps
        if not (zk.real < 0 and zk.imag > 0):
            continue
        w = -zk * zk
        if abs(w) < U and w.imag > 0:
            t = phi(w)
            tot += np.log(abs((s0 - np.conj(t)) / (s0 - t)))
            n += 1
    return tot, n


def norm2(case, kappa=0.5, delta=0.3, X=6.0):
    g = lambda x: np.exp(-PI * x * x)
    if case == "a":
        f2 = lambda x: g(x) ** 2
    elif case == "b":
        f2 = lambda x: (g(x) + (kappa * np.exp(-x) if x > 0 else 0.0)) ** 2
    else:
        f2 = lambda x: g(x) ** 2 * abs(1 + delta * np.exp(-2j * PI * X * x)) ** 2
    return integrate.quad(f2, -12, 60, points=[0.0], limit=2000)[0]


print("Theorem M chain, p = q = 2, gamma = pi/2")
for case in ["a", "b", "c"]:
    logG = make_G(case)
    nf2 = norm2(case)
    print(f"case ({case}): ||f||_2^2 = {nf2:.6f}")
    for eps in [0.01, 0.1, 1.0]:
        for U in [10.0, 100.0, 1e3, 1e4]:
            P = pieces(logG, eps, U)
            line = (f"   eps={eps:<5} U={U:<8.0f} (J): lhs={P['Jl']: .6f} rhs={P['Jr']: .6f} gap={P['Jr']-P['Jl']: .2e} | "
                    f"(2.2): L={P['L22']:.4f} <= R={P['R22']:.4f} [{P['L22'] <= P['R22'] + 1e-8}] | "
                    f"ray={P['ray']:.4f} arc+={P['arc']:.4f} neg+={P['neg']:.4f} "
                    f"[4c: {P['neg'] <= np.log(2) + PI*eps*eps + (2/PI)*nf2}]")
            if case == "c":
                gs, nz = green_sum_case_c(eps, U)
                line += f" | zeros in D_U^+: {nz}, Green sum={gs:.6f}"
            print(line)

print("eps -> 0: L(U) = int_{-U}^0 log^-|fhat(-sqrt|u|)| k_U du, slope in log U (Theorem M needs B'/pi; ray slope c/pi = 1)")
fhat_logabs = {
    "a": lambda x: -PI * x * x,
    "b": lambda x: float(np.log(abs(np.exp(-PI * x * x) + 0.5 / (1 + 2j * PI * x)))),
    "c6": lambda x: float(np.logaddexp(-PI * x * x, np.log(0.3) - PI * (x + 6.0) ** 2)),
    "c20": lambda x: float(np.logaddexp(-PI * x * x, np.log(0.3) - PI * (x + 20.0) ** 2)),
}
for name, la in fhat_logabs.items():
    vals = []
    for U in [1e2, 1e4, 1e6, 1e8]:
        L = Q(lambda u: max(-la(-np.sqrt(-u)), 0.0) * kU(u, U), -U, 0,
              [-p for p in np.geomspace(1e-3, U, 60)[:-1]] + [-36.0, -400.0])
        vals.append(L)
    sl = [float((vals[i + 1] - vals[i]) / np.log(100.0)) for i in range(3)]
    print(f"   f-case {name:4s}: L = {[round(float(v), 4) for v in vals]}  slopes = {[round(s, 4) for s in sl]}")
print("   (c6, c20: the far bump costs only a bounded amount (about 4, for every X); the slope stays 1 although the")
print("    X-uniform distributional constant of Example 3.3 is only pi/9: the proof uses a log-integral, not (H2) itself)")
