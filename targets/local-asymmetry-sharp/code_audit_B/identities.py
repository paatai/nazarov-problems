# Curated by Paata Ivanisvili
# Evidence only: algebra behind the reductions of sections 3.1-3.3 of audit_hostile_B.md.
#  (1) dilatation of w = u + iv, grad v = J A grad u, for a nonsymmetric matrix A;
#  (2) symbolic identity for F = phi u:  psi (div(A grad F) + q F) = div(B grad u),  B = phi psi A + theta J,
#      when div(A grad phi) + q phi = 0 and div(A^T grad psi) + q psi = 0 (A not symmetric);
#  (3) the elementary inequality log|w - ic| averaged over c in [-1,1] >= log^+|w| - 2;
#  (4) constants of the lemmas for general K (Mori), checked on the extremal radial maps.
import numpy as np
import sympy as sp

rng = np.random.default_rng(1)

# (1)
worst = 0.0
bad = 0
for _ in range(200000):
    A = rng.normal(size=(2, 2)) * rng.choice([0.3, 1, 3])
    S = (A + A.T) / 2
    lam = np.linalg.eigvalsh(S)[0]
    if lam <= 1e-3:
        continue
    xi = rng.normal(size=2)
    X = A @ xi
    D = np.array([[xi[0], xi[1]], [-X[1], X[0]]])
    s = np.linalg.svd(D, compute_uv=False)
    Kpt = s[0] / s[1]
    T = (xi @ xi + X @ X) / (xi @ X)
    Lam = max(1 / lam, np.linalg.norm(A, 2))
    assert abs(Kpt + 1 / Kpt - T) < 1e-6 * T
    assert np.linalg.det(D) > 0
    if Kpt + 1 / Kpt > (Lam + Lam ** 3) * (1 + 1e-9):
        bad += 1
    worst = max(worst, (Kpt + 1 / Kpt) / (Lam + Lam ** 3))
print("(1) K_w + 1/K_w = (|xi|^2+|A xi|^2)/<A xi,xi>; violations of <= Lam+Lam^3:", bad, " max quotient %.4f" % worst)
# symmetric, eigenvalues in [1/Lam, Lam]: K <= Lam
worst = 0
for _ in range(100000):
    Lam = 1 + 5 * rng.random()
    e = np.exp((2 * rng.random(2) - 1) * np.log(Lam))
    th = rng.random() * np.pi
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    A = R @ np.diag(e) @ R.T
    xi = rng.normal(size=2)
    X = A @ xi
    s = np.linalg.svd(np.array([[xi[0], xi[1]], [-X[1], X[0]]]), compute_uv=False)
    worst = max(worst, s[0] / s[1] / Lam)
print("    symmetric A, eigenvalues in [1/Lam,Lam]: max K_w/Lam = %.6f" % worst)

# (2) phi, psi, u, a_ij arbitrary functions; q is eliminated from the two equations.
x, y = sp.symbols("x y", real=True)
a11, a12, a21, a22, ph, ps, u, th = [sp.Function(n)(x, y) for n in ("a11", "a12", "a21", "a22", "phi", "psi", "u", "theta")]
A = sp.Matrix([[a11, a12], [a21, a22]])
grad = lambda f: sp.Matrix([sp.diff(f, x), sp.diff(f, y)])
div = lambda X: sp.diff(X[0], x) + sp.diff(X[1], y)
F = ph * u
q1 = -div(A * grad(ph)) / ph           # q from the equation of phi
b = ps * A * grad(ph) - ph * A.T * grad(ps)
lhs = ps * (div(A * grad(F)) + q1 * F)
rhs = div(ph * ps * A * grad(u)) + (b.T * grad(u))[0]
print("(2) psi L(phi u) - div(phi psi A grad u) - b.grad u =", sp.simplify(sp.expand(lhs - rhs)))
# div b = psi div(A grad phi) - phi div(A^T grad psi) = -q phi psi + q phi psi
print("    div b - (psi div(A grad phi) - phi div(A^T grad psi)) =",
      sp.simplify(sp.expand(div(b) - (ps * div(A * grad(ph)) - ph * div(A.T * grad(ps))))))
Jm = sp.Matrix([[0, -1], [1, 0]])
bt = sp.Matrix([sp.diff(th, y), -sp.diff(th, x)])
print("    div(theta J grad u) - b.grad u for b = (theta_y,-theta_x):",
      sp.simplify(sp.expand(div(th * Jm * grad(u)) - (bt.T * grad(u))[0])))

# (3)
from numpy.polynomial.legendre import leggauss
c, wc = leggauss(4000)
mn = 1e9
for _ in range(4000):
    w = rng.normal() * 2 + 1j * rng.normal() * 2
    w *= rng.choice([0.01, 0.3, 1, 5, 50])
    Lw = 0.5 * np.sum(wc * np.log(np.abs(w - 1j * c)))
    mn = min(mn, Lw - np.log(max(1, abs(w))) + 2)
print("(3) min over samples of L(w) - log^+|w| + 2 = %.4f (must be >= 0)" % mn)

# (4) h(z) = z|z|^(1/K-1) and its inverse: |h(z)-h(z')| >= (|z-z'|/16)^K, 1-|h(z)| >= ((1-|z|)/16)^K
for K in (1.5, 2, 5, 20):
    m1 = m2 = np.inf
    for q in (1 / K, K):
        z = np.sqrt(rng.random(200000)) * np.exp(2j * np.pi * rng.random(200000))
        zz = np.sqrt(rng.random(200000)) * np.exp(2j * np.pi * rng.random(200000)) * rng.choice([1, 1e-2], 200000)
        h = lambda z: z * np.abs(z) ** (q - 1)
        m1 = min(m1, np.min(np.log(np.abs(h(z) - h(zz))) - K * np.log(np.abs(z - zz) / 16)))
        m2 = min(m2, np.min(np.log1p(-np.abs(h(z))) - K * np.log((1 - np.abs(z)) / 16)))
    print("(4) K=%4.1f: min log-quotients for (0.1), (0.2): %.2f, %.2f (must be >= 0)" % (K, m1, m2))
