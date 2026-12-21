"""Two-point covariance checks for the Kostlan ensemble on the rescaled sphere S^m(sqrt n).

Numerical evidence only; the proofs are in constructor_A.md, Section 6.
Field: f(x) = sum_{|a|=n} (n!/a!)^{1/2} xi_a (x/sqrt n)^a, K(x,y) = (x.y/n)^n, x,y in S^m(sqrt n).
U(p) = (f(p), d_1 f(p), ..., d_m f(p)) in an orthonormal tangent frame.

(a) The covariance of (U(p), U(q)) computed from ambient derivatives of K, in random adapted
    frames, agrees with the block formulas G_4 + (m-1) x G_2 (k, k', k'', qt of Section 6.1),
    and A = Cov U(p) = I.
(b) The spectrum of S = I - B^T B is the same for random frames (rotation invariance).
(c) sigma_2(S) >= rho^2/6 on (0, rho_*], rho_* = sqrt(2/7);
    sigma_2(S) >= c_* = (1 - (1 + x_*) e^{-x_*})/2, x_* = 16/(21 pi^2), on [rho_*, pi sqrt(n)/2];
    spectrum symmetric under rho -> pi sqrt(n) - rho;   (all n >= 3)
(d) B = 0 at rho = pi sqrt(n)/2 (n >= 3); explicit monomial-basis computation (m = 2) of Cov(U(p),U(q)),
    Var Hess f(e,e) = 3 - 2/n, Var of the off-diagonal Hessian entry, Cov(Hess f(e,e), f) = -1.
(e) Small-rho exponents in high precision: sigma_2 ~ rho^2, det S ~ rho^(2m+6).
Usage: python3 two_point.py
"""
import numpy as np
import mpmath as mp

rng = np.random.default_rng(20261220)
RHO_STAR = np.sqrt(2.0 / 7.0)
X_STAR = 16.0 / (21.0 * np.pi ** 2)
C_STAR = 0.5 * (1.0 - (1.0 + X_STAR) * np.exp(-X_STAR))


def kfun(rho, n):
    th = rho / np.sqrt(n)
    c, s = np.cos(th), np.sin(th)
    k = c ** n
    k1 = -np.sqrt(n) * s * c ** (n - 1)
    k2 = (n - 1) * s ** 2 * c ** (n - 2) - c ** n
    qt = c ** (n - 1)
    return k, k1, k2, qt


def block_B(rho, n, m):
    k, k1, k2, qt = kfun(rho, n)
    B = np.zeros((m + 1, m + 1))
    B[0, 0], B[0, 1], B[1, 0], B[1, 1] = k, k1, -k1, -k2
    for j in range(2, m + 1):
        B[j, j] = qt
    return B


def ambient_cov(p, q, Ep, Eq, n):
    """Covariance of V = (f(p), d_{Ep_i} f(p), f(q), d_{Eq_i} f(q)) from K(x,y) = (x.y/n)^n."""
    pts = [(p, Ep), (q, Eq)]
    m = Ep.shape[0]
    d = 2 * (m + 1)
    C = np.zeros((d, d))

    def entry(x, ex, y, ey):
        s = x @ y / n
        if ex is None and ey is None:
            return s ** n
        if ex is None:
            return s ** (n - 1) * (x @ ey)
        if ey is None:
            return s ** (n - 1) * (y @ ex)
        return (n - 1) / n * s ** (n - 2) * (ex @ y) * (x @ ey) + s ** (n - 1) * (ex @ ey)

    for a, (x, Ex) in enumerate(pts):
        for b, (y, Ey) in enumerate(pts):
            for i in range(m + 1):
                for j in range(m + 1):
                    ex = None if i == 0 else Ex[i - 1]
                    ey = None if j == 0 else Ey[j - 1]
                    C[a * (m + 1) + i, b * (m + 1) + j] = entry(x, ex, y, ey)
    return C


def random_pair(n, m, rho):
    """Random p, q on S^m(sqrt n) at distance rho, adapted frames (e_1 along the geodesic)."""
    Q, _ = np.linalg.qr(rng.standard_normal((m + 1, m + 1)))
    th = rho / np.sqrt(n)
    u0, u1 = Q[:, 0], Q[:, 1]
    p = np.sqrt(n) * u0
    q = np.sqrt(n) * (np.cos(th) * u0 + np.sin(th) * u1)
    e1p = u1
    e1q = -np.sin(th) * u0 + np.cos(th) * u1
    rest = Q[:, 2:].T
    return p, q, np.vstack([e1p, rest]), np.vstack([e1q, rest])


def check_a_b():
    worst_block, worst_A, worst_spec = 0.0, 0.0, 0.0
    for m in (2, 3, 5):
        for n in (3, 4, 7, 20, 100):
            for rho in (0.05, 0.4, 1.3, 2.9, 0.5 * np.pi * np.sqrt(n), np.pi * np.sqrt(n) - 0.3):
                p, q, Ep, Eq = random_pair(n, m, rho)
                C = ambient_cov(p, q, Ep, Eq, n)
                A = C[:m + 1, :m + 1]
                B = C[:m + 1, m + 1:]
                worst_A = max(worst_A, np.abs(A - np.eye(m + 1)).max())
                worst_block = max(worst_block, np.abs(B - block_B(rho, n, m)).max())
                spec0 = np.linalg.eigvalsh(np.eye(m + 1) - B.T @ B)
                Op, _ = np.linalg.qr(rng.standard_normal((m, m)))
                Oq, _ = np.linalg.qr(rng.standard_normal((m, m)))
                C2 = ambient_cov(p, q, Op @ Ep, Oq @ Eq, n)
                B2 = C2[:m + 1, m + 1:]
                spec1 = np.linalg.eigvalsh(np.eye(m + 1) - B2.T @ B2)
                worst_spec = max(worst_spec, np.abs(spec0 - spec1).max())
    print(f"(a) max |A - I| = {worst_A:.2e};  max |B_ambient - B_block| = {worst_block:.2e}")
    print(f"(b) max spectral change of S under random frame rotations = {worst_spec:.2e}")


def sig2_and_det(rho, n, m):
    B = block_B(rho, n, m)
    S = np.eye(m + 1) - B.T @ B
    ev = np.linalg.eigvalsh(S)
    return ev[1], np.prod(ev), ev


def check_c_d():
    print(f"(c) rho_* = {RHO_STAR:.4f}, c_* = {C_STAR:.5f}")
    for m in (2, 3, 5):
        for n in (3, 4, 5, 6, 8, 12, 20, 50, 200, 1000, 10000, 100000):
            near = np.linspace(1e-3, RHO_STAR, 400)
            r_near = min(sig2_and_det(r, n, m)[0] / r ** 2 for r in near)
            far = np.linspace(RHO_STAR, 0.5 * np.pi * np.sqrt(n), 4000)
            r_far = min(sig2_and_det(r, n, m)[0] for r in far)
            sym = max(np.abs(sig2_and_det(r, n, m)[2] - sig2_and_det(np.pi * np.sqrt(n) - r, n, m)[2]).max()
                      for r in np.linspace(0.1, np.pi * np.sqrt(n) - 0.1, 50))
            Bmid = np.abs(block_B(0.5 * np.pi * np.sqrt(n), n, m)).max()
            ok = (r_near >= 1 / 6) and (r_far >= C_STAR)
            print(f"   m={m} n={n:6d}: min sigma2/rho^2 on (0,rho_*] = {r_near:.4f} (>=1/6: {r_near >= 1/6}), "
                  f"min sigma2 on [rho_*, pi sqrt n/2] = {r_far:.4f} (>=c_*: {r_far >= C_STAR}), "
                  f"symmetry err {sym:.1e}, |B(pi sqrt n/2)| = {Bmid:.1e}  {'OK' if ok else 'FAIL'}")
    for n in (3, 5, 9, 14):
        explicit_basis_check(n)


def explicit_basis_check(n):
    """m = 2: coefficient vectors of f(p), d_e f(p), Hess f(p)(e,e') in the monomial basis
    g_a(x) = (n!/a!)^{1/2} n^{-n/2} x^a; Riemannian Hessian = D^2 f(e,e') - f(p) (e.e') (Euler)."""
    from math import lgamma, exp
    al = [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]
    c = np.array([exp(0.5 * (lgamma(n + 1) - sum(lgamma(t + 1) for t in a)) - 0.5 * n * np.log(n)) for a in al])

    def mono(x, a, d=()):
        """derivative of x^a along coordinate indices d (tuple)."""
        a = list(a)
        coef = 1.0
        for i in d:
            coef *= a[i]
            a[i] -= 1
            if a[i] < 0:
                return 0.0
        return coef * np.prod([x[i] ** a[i] for i in range(3)])

    def vecs(p, E):
        val = np.array([mono(p, a) for a in al]) * c
        grad = [np.array([sum(e[i] * mono(p, a, (i,)) for i in range(3)) for a in al]) * c for e in E]
        hess = {}
        for u in range(2):
            for v in range(2):
                d2 = np.array([sum(E[u][i] * E[v][j] * mono(p, a, (i, j)) for i in range(3) for j in range(3))
                               for a in al]) * c
                hess[(u, v)] = d2 - val * (E[u] @ E[v])
        return val, grad, hess

    p, q, Ep, Eq = random_pair(n, 2, 1.1)
    vp, gp, hp = vecs(p, Ep)
    vq, gq, hq = vecs(q, Eq)
    Mp, Mq = np.vstack([vp] + gp), np.vstack([vq] + gq)
    Cb = np.block([[Mp @ Mp.T, Mp @ Mq.T], [Mq @ Mp.T, Mq @ Mq.T]])
    Ca = ambient_cov(p, q, Ep, Eq, n)
    print(f"(d) n={n:2d} (m=2, explicit basis, D={len(al)}): max |Cov_basis - Cov_ambient| = {np.abs(Cb - Ca).max():.1e}; "
          f"Var H11 = {hp[(0, 0)] @ hp[(0, 0)]:.6f} (3-2/n = {3 - 2 / n:.6f}), Var H12 = {hp[(0, 1)] @ hp[(0, 1)]:.6f}, "
          f"Cov(H11, f) = {hp[(0, 0)] @ vp:.6f}, Cov(H11, d_1 f) = {hp[(0, 0)] @ gp[0]:.1e}")


def check_e():
    mp.mp.dps = 60
    print("(e) high-precision small-rho behaviour (block formulas, mpmath)")
    for m in (2, 3, 4):
        for n in (3, 10, 1000):
            rows = []
            for e in (-1, -2, -3, -4):
                rho = mp.mpf(10) ** e
                th = rho / mp.sqrt(n)
                c, s = mp.cos(th), mp.sin(th)
                k, k1, k2, qt = c ** n, -mp.sqrt(n) * s * c ** (n - 1), (n - 1) * s ** 2 * c ** (n - 2) - c ** n, c ** (n - 1)
                B2 = mp.matrix([[k, k1], [-k1, -k2]])
                S2 = mp.eye(2) - B2.T * B2
                tr, det2 = S2[0, 0] + S2[1, 1], mp.det(S2)
                sp = (tr + mp.sqrt(tr ** 2 - 4 * det2)) / 2
                tau = 1 - qt ** 2
                sig2 = min(sp, tau)
                detS = det2 * tau ** (m - 1)
                rows.append((rho, sig2, detS))
            sl_sig = [float(mp.log(rows[i + 1][1] / rows[i][1]) / mp.log(rows[i + 1][0] / rows[i][0])) for i in range(3)]
            sl_det = [float(mp.log(rows[i + 1][2] / rows[i][2]) / mp.log(rows[i + 1][0] / rows[i][0])) for i in range(3)]
            print(f"   m={m} n={n:5d}: log-slope sigma_2 = {np.round(sl_sig, 3)} (expect 2); "
                  f"log-slope det S = {np.round(sl_det, 3)} (expect {2 * m + 6})")


if __name__ == "__main__":
    check_a_b()
    check_c_d()
    check_e()
