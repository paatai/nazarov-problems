"""Numerical checks of the bilinear form B used in R2/R3 (evidence only).

B(Y,Z)(u) = int_{C_u} d_uY d_uZ ds - (1/2pi) int_{C_u} d_uY ds int_{C_u} d_uZ ds,  C_u = S^2 cap u^perp,
d_uY(w) = <grad_S Y(w), u> = <grad Phi_Y(w), u> for w in C_u (Phi_Y the homogeneous harmonic extension).

Checked, for random real Y in H_k, Z in H_l:
  (1) degree bound: B(Y,Z) lies in sum_{j<=k+l, j even} H_j (reconstruction residual at random points);
  (2) top coefficient: proj_{k+l} B(Y,Z) = beta_{k,l} proj_{k+l}(Y Z), beta_{k,l} = 2pi k l [P_{k+l-2}(0) - P_{k-1}(0)P_{l-1}(0)];
  (3) B(even, odd) = 0 and B(H_1, .) = 0;
  (4) no zero divisors on W_o = H_3 (+) ... (+) H_L (odd degrees >= 3): numerical estimate of
      c_L = min_{|a|=|b|=1} ||B(a,b)||_{L^2(S^2)} (alternating minimisation, random restarts).
Quadratures: trapezoid on C_u (exact for the trigonometric polynomials involved), Gauss-Legendre x uniform on S^2.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre

rng = np.random.default_rng(20261209)


def rand_isotropic(n):
    out = []
    for _ in range(n):
        g = rng.standard_normal((3, 2))
        q, _ = np.linalg.qr(g)
        out.append(q[:, 0] + 1j * q[:, 1])
    return np.array(out)                     # a.a = 0, so (a.x)^k is harmonic


class Harm:
    """Real harmonic homogeneous polynomial of degree k: Phi(x) = Re sum_j c_j (a_j.x)^k."""

    def __init__(self, k, a, c):
        self.k, self.a, self.c = k, a, c

    def val(self, x):                         # x: (...,3)
        s = x @ self.a.T                      # (..., J)
        return np.real((s ** self.k) @ self.c)

    def grad(self, x):
        if self.k == 0:
            return np.zeros(x.shape)
        s = x @ self.a.T
        coef = self.k * (s ** (self.k - 1)) * self.c       # (..., J)
        return np.real(coef @ self.a)                     # (...,3)


def rand_harm(k, J=None):
    J = J or (2 * k + 3)
    return Harm(k, rand_isotropic(J), rng.standard_normal(J) + 1j * rng.standard_normal(J))


def sphere_grid(N):
    z, wz = leggauss(N)
    Nphi = 2 * N + 2
    phi = 2 * np.pi * np.arange(Nphi) / Nphi
    Z, PHI = np.meshgrid(z, phi, indexing="ij")
    R = np.sqrt(1 - Z ** 2)
    X = np.stack([R * np.cos(PHI), R * np.sin(PHI), Z], axis=-1).reshape(-1, 3)
    W = (wz[:, None] * np.full(Nphi, 2 * np.pi / Nphi)[None, :]).reshape(-1)
    return X, W


def frame(u):
    t = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - (t @ u) * u
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    return e1, e2


def circle_derivs(fs, u, M):
    """Matrix D[m, i] = d_u f_i at the m-th point of C_u, for a list of Harm (possibly sums)."""
    e1, e2 = frame(u)
    th = 2 * np.pi * np.arange(M) / M
    w = np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2
    return np.stack([sum(h.grad(w) for h in f) @ u for f in fs], axis=1)


def B_values(f, g, U, M):
    out = np.empty(len(U))
    for i, u in enumerate(U):
        D = circle_derivs([f, g], u, M)
        ds = 2 * np.pi / M
        out[i] = ds * np.sum(D[:, 0] * D[:, 1]) - (ds * D[:, 0].sum()) * (ds * D[:, 1].sum()) / (2 * np.pi)
    return out


def proj(Fvals, X, W, n, T):
    """proj_n F evaluated at test points T, using the reproducing kernel (2n+1)/(4pi) P_n(x.y)."""
    K = eval_legendre(n, np.clip(T @ X.T, -1, 1))
    return (2 * n + 1) / (4 * np.pi) * (K * (W * Fvals)[None, :]).sum(axis=1)


def P0(n):
    return eval_legendre(n, 0.0)


def beta(k, l):
    return 2 * np.pi * k * l * (P0(k + l - 2) - P0(k - 1) * P0(l - 1))


def abs_scale(f, g, U, M):
    """max_u int_{C_u} |d_u f| |d_u g| ds : a scale for B(f,g) that does not vanish when B does."""
    out = 0.0
    for u in U:
        D = circle_derivs([f, g], u, M)
        out = max(out, 2 * np.pi / M * np.sum(np.abs(D[:, 0] * D[:, 1])))
    return out


def check_pair(k, l, lines):
    Y, Zh = rand_harm(k), rand_harm(l)
    n = k + l
    N = n + 8
    X, W = sphere_grid(N)
    M = 2 * n + 10
    T = rng.standard_normal((40, 3))
    T /= np.linalg.norm(T, axis=1, keepdims=True)
    BX = B_values([Y], [Zh], X, M)
    BT = B_values([Y], [Zh], T, M)
    YZ = Y.val(X) * Zh.val(X)
    top_B = proj(BX, X, W, n, T)
    top_YZ = proj(YZ, X, W, n, T)
    scale = abs_scale([Y], [Zh], T, M)
    lines.append(f"(k,l)=({k},{l})  max|B(Y,Z)| / scale = {np.max(np.abs(BT)) / scale:.2e}")
    err_top = np.max(np.abs(top_B - beta(k, l) * top_YZ)) / scale
    recon = sum(proj(BX, X, W, j, T) for j in range(0, n + 1))
    err_recon = np.max(np.abs(recon - BT)) / scale
    odd_parts = max(np.max(np.abs(proj(BX, X, W, j, T))) for j in range(1, n + 1, 2)) / scale
    above = max(np.max(np.abs(proj(BX, X, W, j, T))) for j in range(n + 1, n + 7)) / scale
    rel_top = np.max(np.abs(top_B)) / scale
    lines.append(f"      beta={beta(k, l):+.6f}  max|proj_(k+l) B|/scale={rel_top:.3f}  "
                 f"top-identity err={err_top:.1e}  recon(deg<=k+l) err={err_recon:.1e}  "
                 f"odd-degree parts={odd_parts:.1e}  degrees k+l+1..k+l+6={above:.1e}   (all relative to scale)")


def check_cross(lines):
    T = rng.standard_normal((40, 3))
    T /= np.linalg.norm(T, axis=1, keepdims=True)
    M = 40
    for (k, l) in [(2, 3), (4, 5), (2, 7), (0, 3)]:
        Y, Zh = rand_harm(k), rand_harm(l)
        if k == 0:
            Y = Harm(1, rand_isotropic(1), np.array([1.0 + 0j]))   # placeholder, replaced below
            v = np.zeros(len(T))                                   # constants have zero gradient: B(1,.) = 0 trivially
            ref = 1.0
        else:
            v = B_values([Y], [Zh], T, M)
            ref = abs_scale([Y], [Zh], T, M)
        lines.append(f"B(H_{k}, H_{l}) (even x odd): max|B| / scale = {np.max(np.abs(v)) / ref:.1e}")
    for l in [1, 2, 3, 5]:
        Y, Zh = rand_harm(1), rand_harm(l)
        v = B_values([Y], [Zh], T, M)
        ref = abs_scale([Y], [Zh], T, M)
        lines.append(f"B(H_1, H_{l}): max|B| / scale = {np.max(np.abs(v)) / ref:.1e}")


def onb(k, X, W):
    J = 2 * k + 1
    base = Harm(k, rand_isotropic(J), np.ones(J) + 0j)
    # individual basis polys Re (a_j.x)^k
    S = X @ base.a.T
    V = np.real(S ** k)
    G = (V * W[:, None]).T @ V
    L = np.linalg.cholesky(G)
    C = np.linalg.inv(L).T                         # columns: coefficients of orthonormal elements
    return [Harm(k, base.a, C[:, i].astype(complex)) for i in range(J)]


def estimate_cL(L, lines, restarts=12, iters=60):
    degs = list(range(3, L + 1, 2))
    N = 2 * L + 6
    X, W = sphere_grid(N)
    basis = []
    for k in degs:
        basis += onb(k, X, W)
    nb = len(basis)
    M = 4 * L + 8
    Ttens = np.zeros((len(X), nb, nb))
    for p, u in enumerate(X):
        D = circle_derivs([[b] for b in basis], u, M)        # (M, nb)
        ds = 2 * np.pi / M
        S = ds * D.sum(axis=0)
        Ttens[p] = ds * D.T @ D - np.outer(S, S) / (2 * np.pi)
    sw = np.sqrt(W)[:, None, None]
    Tw = Ttens * sw

    def val(a, b):
        return np.sqrt(np.sum((np.einsum("pij,i,j->p", Tw, a, b)) ** 2))

    found = []
    for _ in range(restarts):
        a = rng.standard_normal(nb); a /= np.linalg.norm(a)
        b = rng.standard_normal(nb); b /= np.linalg.norm(b)
        for _ in range(iters):
            Ma = np.einsum("pij,i->pj", Tw, a)
            ev, evec = np.linalg.eigh(Ma.T @ Ma)
            b = evec[:, 0]
            Mb = np.einsum("pij,j->pi", Tw, b)
            ev, evec = np.linalg.eigh(Mb.T @ Mb)
            a = evec[:, 0]
        found.append(val(a, b))
    found = np.sort(found)
    typical = np.median([val(x / np.linalg.norm(x), y / np.linalg.norm(y))
                         for x, y in (rng.standard_normal((2, nb)) for _ in range(50))])
    lines.append(f"L={L}: dim W_o={nb}; local minima of ||B(a,b)||_L2 over |a|=|b|=1 from {restarts} restarts: "
                 + ", ".join(f"{x:.4f}" for x in found[:6]) + f" ... ; median over random unit pairs {typical:.4f}")


def main():
    lines = ["Checks of B (relative errors; double precision quadrature)"]
    for (k, l) in [(1, 3), (2, 2), (2, 3), (3, 3), (3, 5), (5, 3), (3, 7), (5, 5), (4, 6), (5, 7), (3, 9)]:
        check_pair(k, l, lines)
    check_cross(lines)
    for L in (3, 5):
        estimate_cL(L, lines)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
