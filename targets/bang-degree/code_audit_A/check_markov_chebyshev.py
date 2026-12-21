"""Hostile audit A, target bang-degree: Prop. 5.1 and Cor. 5.2 (evidence only, not a proof).

(1) exact identity T_d^{(j)}(1) = prod_{i<j} (d^2 - i^2)/(2i+1)                     (sympy, d <= 16)
(2) Markov equality for T_d at every order at once: max_{[-1,1]} |T_d^{(j)}| = T_d^{(j)}(1)   (grid, d <= 16)
(3) V. A. Markov inequality on [0,1], ||P^{(j)}|| <= 2^j T_d^{(j)}(1) ||P||: random and locally optimized P (d <= 6)
(4) Cor. 5.2(a): Lambda(d) for A = j/r vs 2 arcsinh(sqrt r) d and vs log T_d(1+2r) (|difference| <= log(d+1));
    maximal Bang degree N_{j/r}(e^{-Lambda(d)}) / (e^{e/r} 2 arcsinh(sqrt r) d) -> 1.
(5) Cor. 5.2(a), G_r normalization: max of the Green function of C minus [0,1] on the boundary of the stadium G_r equals
    arccosh(1+2r) = 2 arcsinh(sqrt r) (attained at -r and 1+r); log|T_d(-2r-1)| >= 2 d arcsinh(sqrt r) - log 2;
    Bernstein-Walsh log(||P||_{dG_r} / ||P||_{[0,1]}) <= 2 d arcsinh(sqrt r) for random P.
(6) Cor. 5.2(b): A = j log(j+e): log Lambda(d)/log d -> 1 and log N_A(e^{-Lambda(d)})/log d -> e^e (slowly).
"""
import math
import sys

import numpy as np
import sympy as sp
from numpy.polynomial import chebyshev as C
from numpy.polynomial import polynomial as Pn
from scipy.optimize import minimize

from check_bang_sums import Weight

E = math.e
rng = np.random.default_rng(20261221)
out = []


def p(s=""):
    print(s)
    out.append(s)
    sys.stdout.flush()


def markov_const(d, j):
    v = 1.0
    for i in range(j):
        v *= (d * d - i * i) / (2 * i + 1)
    return v


def check_identity():
    x = sp.symbols("x")
    bad = 0
    for d in range(0, 17):
        T = sp.chebyshevt(d, x)
        for j in range(0, d + 2):
            lhs = sp.diff(T, x, j).subs(x, 1)
            rhs = sp.prod([sp.Rational(d * d - i * i, 2 * i + 1) for i in range(j)]) if j > 0 else sp.Integer(1)
            bad += (sp.simplify(lhs - rhs) != 0)
    p(f"(1) T_d^(j)(1) = prod (d^2-i^2)/(2i+1) for 0<=d<=16, 0<=j<=d+1: mismatches = {bad}")


def check_markov_equality():
    t = np.cos(np.linspace(0, np.pi, 20001))
    worst = 0.0
    for d in range(1, 17):
        c = np.zeros(d + 1)
        c[d] = 1
        for j in range(0, d + 1):
            cj = C.chebder(c, j) if j else c
            vals = np.abs(C.chebval(t, cj))
            m = markov_const(d, j)
            worst = max(worst, abs(vals.max() - m) / m)
    p(f"(2) max_[-1,1] |T_d^(j)| vs T_d^(j)(1), 1<=d<=16, 0<=j<=d: max relative gap = {worst:.2e}")


def sup01(coef, x):
    return np.max(np.abs(Pn.polyval(x, coef)))


def check_markov_inequality():
    x = np.linspace(0, 1, 801)
    worst = 0.0
    trials = 0
    for d in range(1, 7):
        for j in range(1, d + 1):
            bound = 2 ** j * markov_const(d, j)

            def neg_ratio(c):
                n = sup01(c, x)
                return -sup01(Pn.polyder(c, j), x) / n if n > 0 else 0.0

            for _ in range(6):
                c0 = rng.standard_normal(d + 1)
                trials += 1
                worst = max(worst, -neg_ratio(c0) / bound)
                res = minimize(neg_ratio, c0, method="Nelder-Mead",
                               options={"maxiter": 800, "xatol": 1e-10, "fatol": 1e-12})
                worst = max(worst, -res.fun / bound)
    p(f"(3) Markov on [0,1]: {trials} random starts + Nelder-Mead, 1<=j<=d<=6: max ||P^(j)||/(2^j T_d^(j)(1)||P||) = {worst:.6f}"
      f"  (must be <= 1, up to grid error)")


def Lambda(d, A):
    i = np.arange(0, d, dtype=np.float64)
    ell = np.log(2 * (d * d - i * i)) - np.log(2 * i + 1) - np.log(A(i + 1))
    if not np.all(np.diff(ell) <= 1e-12):
        raise RuntimeError("terms not decreasing")
    return float(np.sum(np.clip(ell, 0, None)))


def log_Td(d, x):
    return d * math.acosh(x) + math.log1p(math.exp(-2 * d * math.acosh(x))) - math.log(2)


def check_cauchy():
    for r in [0.25, 1.0, 4.0]:
        A = lambda j: j / r
        W = Weight("an", r)
        c = 2 * math.asinh(math.sqrt(r))
        p(f"(4) A(j)=j/r, r={r}: 2 arcsinh(sqrt r) = {c:.6f} = arccosh(1+2r) = {math.acosh(1 + 2 * r):.6f}")
        for d in [10, 100, 1000, 10 ** 4, 10 ** 5]:
            lam = Lambda(d, A)
            lt = log_Td(d, 1 + 2 * r)
            N, logN = W.N_theta(lam, E)
            N = N if N is not None else math.exp(logN)
            ratio = N / (math.exp(E / r) * c * d)
            p(f"    d={d:6d}: Lambda={lam:13.4f}  Lambda-c*d={lam - c * d:9.4f}  (log d={math.log(d):6.3f})  "
              f"log T_d(1+2r)-Lambda={lt - lam:7.4f} in [0, log(d+1)={math.log(d + 1):.3f}]: "
              f"{0 <= lt - lam + 1e-9 <= math.log(d + 1)}  maxBang/(e^(e/r) c d)={ratio:.5f}")


def green(z):
    w = 2 * z - 1
    s = np.sqrt(w * w - 1 + 0j)
    a = np.abs(w + s)
    b = np.abs(w - s)
    return np.log(np.maximum(a, b))


def check_green():
    for r in [0.25, 1.0, 4.0]:
        th = np.linspace(-np.pi / 2, np.pi / 2, 20001)
        right = 1 + r * np.exp(1j * th)
        left = -r * np.exp(1j * th)
        top = np.linspace(0, 1, 2001) + 1j * r
        bot = np.linspace(0, 1, 2001) - 1j * r
        bd = np.concatenate([right, left, top, bot])
        g = green(bd)
        k = int(np.argmax(g))
        target = 2 * math.asinh(math.sqrt(r))
        p(f"(5) r={r}: max_dG_r g = {g.max():.8f} at z = {bd[k]:.4f}; 2 arcsinh(sqrt r) = {target:.8f}")
        worst = -1e9
        for d in [3, 8, 15]:
            lo = log_Td(d, 1 + 2 * r)
            p(f"    d={d}: log|T_d(-2r-1)| = {lo:.6f} >= 2d arcsinh(sqrt r) - log 2 = {d * target - math.log(2):.6f}: "
              f"{lo >= d * target - math.log(2) - 1e-12}")
            x01 = np.linspace(0, 1, 4001)
            for _ in range(200):
                roots = rng.uniform(-0.3, 1.3, d) + 1j * rng.normal(0, 0.3, d) * (rng.random(d) < 0.5)
                coef = np.real_if_close(np.poly(roots))
                coef = np.real(coef)
                v01 = np.max(np.abs(np.polyval(coef, x01)))
                vbd = np.max(np.abs(np.polyval(coef, bd)))
                worst = max(worst, math.log(vbd / v01) - d * target)
        p(f"    Bernstein-Walsh, 600 random real polynomials: max [log(||P||_dG/||P||_[0,1]) - d max g] = {worst:.4f} (<= ~0)")


def check_jlogj():
    A = lambda j: j * np.log(j + E)
    W = Weight("jlogj")
    for d in [10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6]:
        lam = Lambda(d, A)
        N, logN = W.N_theta(lam, E)
        p(f"(6) A=j log(j+e), d={d:8d}: Lambda={lam:14.2f}  log Lambda/log d={math.log(lam) / math.log(d):.4f}  "
          f"log N_A(e^-Lambda)/log Lambda={logN / math.log(lam):.4f}  log N/log d={logN / math.log(d):.4f}  (e^e={math.exp(E):.4f})")


if __name__ == "__main__":
    check_identity()
    check_markov_equality()
    check_markov_inequality()
    check_cauchy()
    check_green()
    check_jlogj()
    with open(__file__.replace(".py", "_out.txt"), "w") as fh:
        fh.write("\n".join(out) + "\n")
