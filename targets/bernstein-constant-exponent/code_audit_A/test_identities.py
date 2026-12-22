# Curated by Paata Ivanisvili
"""EVIDENCE ONLY.  From the numerically computed best approximant G_p (bessel_remez.py: only alternation, no structure theorem) the function
psi = u + iv is recovered on the boundary by cosh psi(x) = (F_p - G_p)(-ix)/d(p), and then tested:
 (S1) v increases from 0 to pi;  (S2) L sin v sinh u = x^p, u > x;  (S3) the Hilbert-transform formula and the logarithmic formula for u - x;
 (5.1) h(x) = pi A(-x), int tau = pi;  (5.2);  (5.3) R/lambda - 1 = Q(p) with the true h, u and the eigenfunction h_0.
Usage: python3 test_identities.py N p1 p2 ..."""
import sys
import numpy as np
from flint import arb, acb, ctx
from bessel_remez import Approx, lam

def ibess(x, M):
    """modified spherical Bessel i_0..i_M (i_n(x) = i^{-n} j_n(ix)), backward recurrence i_{n-1} = i_{n+1} + (2n+1)/x i_n"""
    start = M + int(1.6 * float(x)) + 120
    a, b = arb(0), arb(10) ** (-60)
    out = [None] * (M + 1)
    for n in range(start, -1, -1):
        if n <= M:
            out[n] = b
        a, b = b, (a + (2 * n + 1) / x * b).mid()
    f = (x.sinh() / x) / out[0]
    return [(f * v).mid() for v in out]

def boundary(A, x):
    """cosh psi(x)/1 = D(-ix)/d, D(-ix) = 1 - kappa x^p e^{-i pi p/2} - p sum_{k>=1} x^{2k}/((2k)!(2k-p)) - d cosh x - sum c_n (-1)^n i_{2n}(x)"""
    p, d = A.p, A.E
    kap = arb.pi() / (2 * p.gamma() * (arb.pi() * p / 2).sin())
    s, t, k = arb(1), arb(1), 0
    while True:
        k += 1
        t = t * x * x / ((2 * k - 1) * (2 * k))
        q = p * t / (2 * k - p)
        s -= q
        if k > float(x) and abs(float(t)) < 1e-60:
            break
    i = ibess(x, 2 * A.N)
    s -= d * x.cosh() + sum(((-1) ** n * A.c[n] * i[2 * n] for n in range(A.N + 1)), arb(0))
    W = acb(s, 0) - acb(kap * x ** p) * acb(0, -arb.pi() * p / 2).exp()
    W = W / d
    # psi = arccosh W with Re > 0, 0 < Im < pi
    w = (W + (W - 1).sqrt() * (W + 1).sqrt()).log()
    return float((w.real - x)), float(w.imag), float(arb.pi() - w.imag)

for a in sys.argv[2:]:
    p = arb(a).mid(); pf = float(p)
    A = Approx(p, int(sys.argv[1])); R = A.run(); l = lam(p, 60)
    L = float(R * p.gamma() / arb.pi())
    X = pf + 14 * np.sqrt(pf) + 45
    # composite Gauss-Legendre grid, graded towards 0
    ed = np.concatenate([[0], X * 2.0 ** np.arange(-34, -4), np.linspace(X / 16, X, 46)[1:]])
    g, wg = np.polynomial.legendre.leggauss(16)
    x = np.concatenate([(b + c) / 2 + (c - b) / 2 * g for b, c in zip(ed[:-1], ed[1:])])
    w = np.concatenate([(c - b) / 2 * wg for b, c in zip(ed[:-1], ed[1:])])
    ux, v, rho = np.array([boundary(A, arb(float(y))) for y in x]).T
    lw = pf * np.log(x) - x
    print(f"p={a}: R/lambda-1 = {float(R / l - 1):.12e}")
    print(f"   (S1) v(0+)={v[0]:.2e}, v increasing: {bool(np.all(np.diff(v) > -1e-14))}, pi-v(X)={rho[-1]:.2e};  (S2) u>x: {bool(np.all(ux > 0))}, "
          f"max rel. error of L sin v sinh u = x^p: {np.max(np.abs(L * np.sin(np.minimum(v, rho)) * np.exp(ux) * (-np.expm1(-2 * (x + ux))) / 2 / np.exp(lw) - 1)):.1e}")
    # (S3): u - x = -(1/pi) pv int_R rho/(t-x) = (1/pi) int_0^inf log|(t+x)/(t-x)| dv ; test at a few off-grid points through h: h = pi A(-x)
    h = np.pi / x * np.exp(-np.array([np.sum(w * rho / (x + y)) for y in x]) / np.pi)
    tau = np.exp(ux) * h / np.pi * np.sin(np.minimum(v, rho))
    h2 = np.array([np.sum(w * tau / (x + y)) for y in x])
    print(f"   (5.1) int tau/pi - 1 = {np.sum(w * tau) / np.pi - 1:.1e}; max |h/int tau/(t+x) - 1| (x > 0.01) = {np.max(np.abs(h2 / h - 1)[x > 0.01]):.1e}")
    lhs = tau * (-np.expm1(-2 * (x + ux))); rhs = 2 / (np.pi * L) * np.exp(lw) * h
    print(f"   (5.2) max rel. error {np.max(np.abs(lhs / rhs - 1)):.1e}")
    errs = []                                               # last formula of (S3): u - x = (1/pi) int log|(t+x)/(t-x)| dv, by parts, at off-grid points
    for y in (0.3 * pf, pf / 3, 0.9 * pf, 1.7 * pf + 1):
        uy, vy, ry = boundary(A, arb(y))
        I = np.sum(w * (rho - ry) * 2 * y / (x * x - y * y)) + ry * np.log((X - y) / (X + y))
        errs.append(abs(-I / np.pi - uy))
    print(f"   (S3) u - x against the integral over dv at four points: max error {max(errs):.1e};  u - x at x = p/3: {boundary(A, arb(pf / 3))[0]:.5f} (log 2 = 0.69315)")
    # eigenfunction h_0 by power iteration on the grid
    K = np.exp(lw); t0 = K / (x + pf)
    C = 1 / (x[:, None] + x[None, :])
    for _ in range(300):
        h0 = C @ (w * t0); t0 = K * h0; t0 /= np.sum(w * t0)
    Q = np.sum(w * K * h * h0 / np.expm1(2 * (x + ux))) / np.sum(w * K * h * h0)
    lg = 2 * np.sum(w * K * h0) / float(p.gamma())          # eigenvalue on this grid (the Laguerre matrix converges slowly for small p)
    print(f"   lambda from the grid: {lg:.14f}, R/lambda-1 with it: {float(R) / lg - 1:.12e}")
    print(f"   (5.3) Q = {Q:.12e},  3^p lambda Q = {3 ** pf * float(l) * Q:.10f},  3^p (R - lambda) = {float((R - l) * arb(3) ** p):.10f}", flush=True)
