#!/usr/bin/env python3
"""Hostile audit A, check of Lemma 4.2 (hypothesis of Gass-Stecconi Thm 1.1 for F = f' - conj(z) f).

[exact/symbolic + high-precision numerics; independent of code_A]
(1) sympy: with f(z) = sum_k xi_k z^k / sqrt(k!) truncated at degree 6, F(x,y) = f'(x+iy) - (x-iy) f(x+iy),
    compute J_0 = (F, F_x, F_y)(0) as a linear map of (xi_0, xi_1, xi_2) and its determinant.
(2) sympy: the translation identity F_f(x0+z) = exp(z conj(x0) + |x0|^2/2) F_{T_{x0} f}(z) for a generic polynomial f,
    where (T_w f)(z) = f(z+w) exp(-z conj(w) - |w|^2/2).
(3) mpmath: covariance of J_x computed from the kernel E f(z) conj(f(w)) = exp(z conj(w)), NOT from the coefficient
    computation of (1).  J_x is a complex-linear image of (f, f', f'')(x), hence circularly symmetric, and it is
    non-degenerate in R^6 iff its 3x3 Hermitian covariance is positive definite.  Prediction from (1)-(2):
    det Cov(J_x) = |det B_x|^2 det(A A^*) = e^{3|x|^2} * 8.
Run:  nice -n 10 python3 jet_check.py > jet_check.txt
"""
import random

import mpmath as mp
import sympy as sp

# ---------- (1) symbolic 1-jet at 0 ----------
x, y = sp.symbols("x y", real=True)
xi = sp.symbols("xi0:7")
z = x + sp.I * y
f = sum(xi[k] * z**k / sp.sqrt(sp.factorial(k)) for k in range(7))
fp = sum(xi[k] * k * z ** (k - 1) / sp.sqrt(sp.factorial(k)) for k in range(1, 7))
F = fp - (x - sp.I * y) * f
J = [F, sp.diff(F, x), sp.diff(F, y)]
J0 = [sp.expand(e.subs({x: 0, y: 0})) for e in J]
A = sp.Matrix([[sp.diff(e, xi[j]) for j in range(3)] for e in J0])
others = [sp.simplify(sp.diff(e, xi[j])) for e in J0 for j in range(3, 7)]
print("(1) J_0 = A (xi0, xi1, xi2)^T with A =", A.tolist())
print("    dependence of J_0 on xi_3..xi_6 (must be all 0):", others)
print("    det A =", sp.simplify(A.det()), " (constructor: 2*sqrt(2)*i)")
print("    real determinant of A as a map of R^6 = |det A|^2 =", sp.simplify(sp.Abs(A.det()) ** 2))

# ---------- (2) translation identity, symbolic in the coefficients ----------
a = sp.symbols("a0:6")
w0r, w0i = sp.symbols("w0r w0i", real=True)
zr, zi = sp.symbols("zr zi", real=True)
w0 = w0r + sp.I * w0i
zz = zr + sp.I * zi


def poly(t):
    return sum(a[k] * t**k for k in range(6))


def dpoly(t):
    return sum(k * a[k] * t ** (k - 1) for k in range(1, 6))


def Ff(t, tbar):
    return dpoly(t) - tbar * poly(t)


Tf = lambda t: poly(t + w0) * sp.exp(-t * sp.conjugate(w0) - (w0r**2 + w0i**2) / 2)
dTf = lambda t: sp.diff(Tf(sp.Symbol("s")), sp.Symbol("s")).subs(sp.Symbol("s"), t)
s = sp.Symbol("s")
Tf_s = Tf(s)
dTf_s = sp.diff(Tf_s, s)
FT = (dTf_s - sp.conjugate(s) * Tf_s).subs(s, zz)
lhs = Ff(w0 + zz, sp.conjugate(w0 + zz))
rhs = sp.exp(zz * sp.conjugate(w0) + (w0r**2 + w0i**2) / 2) * FT
diff = sp.simplify(sp.expand(lhs - rhs))
print("(2) F_f(x0+z) - e^{z conj(x0)+|x0|^2/2} F_{T_x0 f}(z) simplifies to:", diff)

# ---------- (3) covariance of J_x from the kernel ----------
mp.mp.dps = 40


def kernel_derivs(xv):
    """C[a][b] = E f^{(a)}(x) conj(f^{(b)}(x)) = d_z^a d_wbar^b exp(z wbar) at z = w = x."""
    zs, wb = sp.symbols("zs wb")
    K = sp.exp(zs * wb)
    C = [[None] * 3 for _ in range(3)]
    for p in range(3):
        for q in range(3):
            expr = sp.diff(K, zs, p, wb, q)
            C[p][q] = mp.mpc(complex(sp.N(expr.subs({zs: xv, wb: sp.conjugate(xv)}), 50)))
    return C


random.seed(20261221)
print("(3) kernel covariance of J_x = (F, F_x, F_y)(x):  det vs 8 e^{3|x|^2}, min eigenvalue / max eigenvalue")
pts = [0, 0.5 + 0.5j, 1, 1j, -0.7 + 0.2j, 1.3 - 1.1j] + [complex(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(6)]
for xv in pts:
    xs = sp.nsimplify(complex(xv).real, rational=True) + sp.I * sp.nsimplify(complex(xv).imag, rational=True)
    C = kernel_derivs(xs)
    xb = mp.mpc(complex(xv)).conjugate()
    # J = M (f, f', f'')^T, rows: F = -xbar f + f'; F_x = -f - xbar f' + f''; F_y = i f - i xbar f' + i f''
    M = mp.matrix([[-xb, 1, 0], [-1, -xb, 1], [1j, -1j * xb, 1j]])
    Cf = mp.matrix(C)
    S = M * Cf * M.transpose_conj()
    ev = mp.eighe(S)[0]
    det = mp.det(S)
    pred = 8 * mp.e ** (3 * abs(complex(xv)) ** 2)
    print("    x = %-22s det/pred = %s   min ev = %.3e  max ev = %.3e" % (
        complex(xv), mp.nstr(mp.re(det) / pred, 12), float(min(ev)), float(max(ev))))
