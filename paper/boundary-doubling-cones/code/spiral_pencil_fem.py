"""P1 finite elements for the Mellin-Floquet pencil of a log-spiral cone (constructor_C.md, sections 2, 5, 6).

Spiral cone  T = {y3 > |y'| psi(theta - beta log|y'|)},  cross-section Sigma = T cap S^2.
Pencil       L(mu) = (mu - beta J)^2 - B,  B = -Delta_S + 1/4 (Dirichlet on Sigma),  J = d/dphi (rotation about e3).
Weak form    l_mu(f,g) = mu^2 <f,g> - 2 beta mu <Jf,g> - beta^2 <Jf,Jg> - <grad f,grad g> - 1/4 <f,g>.

Coordinates: stereographic projection from the south pole, z = w'/(1+w3), metric lam^2 |dz|^2, lam = 2/(1+|z|^2).
Dirichlet energy is conformally invariant; area element lam^2 dz; J = (-z2, z1).grad_z.

Run:  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 spiral_pencil_fem.py > output_pencil.txt
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import brentq
from scipy.spatial import Delaunay

# Dunavant degree-4 rule (6 points), barycentric coordinates and weights (sum = 1).
_a1, _b1, _w1 = 0.445948490915965, 0.108103018168070, 0.223381589678011
_a2, _b2, _w2 = 0.091576213509771, 0.816847572980459, 0.109951743655322
QB = np.array([[_a1, _a1, _b1], [_a1, _b1, _a1], [_b1, _a1, _a1],
               [_a2, _a2, _b2], [_a2, _b2, _a2], [_b2, _a2, _a2]])
QW = np.array([_w1] * 3 + [_w2] * 3)


def boundary_radius(psi, beta, ntheta, rho_scan=4000):
    """For each theta, the unique root rho_b of F(rho) = 1 - rho^2 - 2 rho psi(theta - beta log(2rho/(1+rho^2))).

    Raises if F has more than one sign change (then D is not star-shaped about z = 0 in this chart)."""
    thetas = 2 * np.pi * np.arange(ntheta) / ntheta
    pmax = np.max(np.abs(psi(np.linspace(0, 2 * np.pi, 2001))))
    rmax = pmax + np.sqrt(pmax ** 2 + 1) + 0.5
    rr = np.linspace(1e-6, rmax, rho_scan)

    def F(rho, th):
        return 1 - rho ** 2 - 2 * rho * psi(th - beta * np.log(2 * rho / (1 + rho ** 2)))

    out = np.empty(ntheta)
    for k, th in enumerate(thetas):
        vals = F(rr, th)
        sc = np.nonzero(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]
        if len(sc) != 1:
            raise ValueError(f"theta={th:.4f}: {len(sc)} sign changes; chart not star-shaped")
        i = sc[0]
        out[k] = brentq(F, rr[i], rr[i + 1], args=(th,), xtol=1e-14)
    return thetas, out


def disk_mesh(n):
    """Nodes on concentric rings (6k nodes on ring k), Delaunay triangulation of the unit disk."""
    pts = [(0.0, 0.0)]
    rad = [0.0]
    ang = [0.0]
    for k in range(1, n + 1):
        r = k / n
        m = 6 * k
        off = 0.5 * (k % 2) * 2 * np.pi / m
        for j in range(m):
            a = off + 2 * np.pi * j / m
            pts.append((r * np.cos(a), r * np.sin(a)))
            rad.append(r)
            ang.append(a % (2 * np.pi))
    pts = np.array(pts)
    tri = Delaunay(pts).simplices
    return pts, np.array(rad), np.array(ang), tri


def spiral_mesh(psi, beta, n):
    """Map the disk mesh radially onto D = stereographic image of Sigma; exact boundary nodes."""
    pts, rad, ang, tri = disk_mesh(n)
    nb = 6 * n
    q0, q1, q2 = pts[tri[:, 0]], pts[tri[:, 1]], pts[tri[:, 2]]
    det0 = (q1[:, 0] - q0[:, 0]) * (q2[:, 1] - q0[:, 1]) - (q1[:, 1] - q0[:, 1]) * (q2[:, 0] - q0[:, 0])
    tri[det0 < 0] = tri[det0 < 0][:, [0, 2, 1]]
    # boundary radius at every node angle via interpolation from a fine table, refined exactly on the boundary
    th_tab, rb_tab = boundary_radius(psi, beta, 4096)
    rb_nodes = np.interp(ang, np.append(th_tab, 2 * np.pi), np.append(rb_tab, rb_tab[0]))
    bmask = np.isclose(rad, 1.0)
    # exact roots on boundary nodes
    for idx in np.nonzero(bmask)[0]:
        th = ang[idx]
        f = lambda rho: 1 - rho ** 2 - 2 * rho * psi(th - beta * np.log(2 * rho / (1 + rho ** 2)))
        r0 = rb_nodes[idx]
        lo, hi = 0.9 * r0, 1.1 * r0
        if f(lo) * f(hi) < 0:
            rb_nodes[idx] = brentq(f, lo, hi, xtol=1e-14)
    z = np.column_stack([rad * rb_nodes * np.cos(ang), rad * rb_nodes * np.sin(ang)])
    # the radial map must not invert any triangle (otherwise the mapped mesh folds)
    p0, p1, p2 = z[tri[:, 0]], z[tri[:, 1]], z[tri[:, 2]]
    det = (p1[:, 0] - p0[:, 0]) * (p2[:, 1] - p0[:, 1]) - (p1[:, 1] - p0[:, 1]) * (p2[:, 0] - p0[:, 0])
    if det.min() <= 1e-14:
        raise ValueError(f"{(det <= 1e-14).sum()} inverted or degenerate mapped triangles")
    assert nb == bmask.sum()
    return z, tri, bmask


def assemble(z, tri):
    p = z[tri]  # m x 3 x 2
    d1 = p[:, 1] - p[:, 0]
    d2 = p[:, 2] - p[:, 0]
    det = d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]
    area = 0.5 * det
    # gradients of barycentric functions
    g = np.empty((len(tri), 3, 2))
    g[:, 1, 0] = d2[:, 1] / det
    g[:, 1, 1] = -d2[:, 0] / det
    g[:, 2, 0] = -d1[:, 1] / det
    g[:, 2, 1] = d1[:, 0] / det
    g[:, 0] = -g[:, 1] - g[:, 2]
    Ke = area[:, None, None] * np.einsum("eik,ejk->eij", g, g)
    Me = np.zeros_like(Ke)
    Ge = np.zeros_like(Ke)
    KJe = np.zeros_like(Ke)
    for b, w in zip(QB, QW):
        zq = np.einsum("k,ekd->ed", b, p)
        lam2 = 4.0 / (1.0 + (zq ** 2).sum(1)) ** 2
        X = np.column_stack([-zq[:, 1], zq[:, 0]])
        Xg = np.einsum("ed,eid->ei", X, g)  # X . grad(phi_i)
        c = w * area * lam2
        Me += c[:, None, None] * np.outer(b, b)[None]
        Ge += c[:, None, None] * (b[None, :, None] * Xg[:, None, :])  # [i,j] = phi_i * (X.grad phi_j)
        KJe += c[:, None, None] * (Xg[:, :, None] * Xg[:, None, :])
    n = len(z)
    I = np.repeat(tri, 3, axis=1).ravel()
    Jd = np.tile(tri, (1, 3)).ravel()

    def A(E):
        return sp.coo_matrix((E.ravel(), (I, Jd)), shape=(n, n)).tocsr()

    return A(Ke), A(Me), A(Ge), A(KJe)


def restrict(Mat, inner):
    return Mat[inner][:, inner]


def pencil_eigs(K, M, G, KJ, beta, sigma, k):
    C = -2.0 * beta * G
    A0 = -(K + beta ** 2 * KJ + 0.25 * M)
    P = (sigma ** 2) * M + sigma * C + A0
    lu = spla.splu(P.tocsc())
    N = K.shape[0]
    CsM = C + sigma * M

    def mv(v):
        u, w = v[:N], v[N:]
        rhs = M @ w + CsM @ u
        if np.iscomplexobj(rhs):
            x = -(lu.solve(np.ascontiguousarray(rhs.real)) + 1j * lu.solve(np.ascontiguousarray(rhs.imag)))
        else:
            x = -lu.solve(rhs)
        y = u + sigma * x
        return np.concatenate([x, y])

    op = spla.LinearOperator((2 * N, 2 * N), matvec=mv, dtype=complex if np.iscomplexobj(sigma) else float)
    vals, vecs = spla.eigs(op, k=k, which="LM", tol=1e-11, maxiter=20000)
    mu = sigma + 1.0 / vals
    return mu, vecs[:N]


def first_dirichlet(K, M):
    vals = spla.eigsh(K.tocsc(), k=1, M=M.tocsc(), sigma=0.0, which="LM")[0]
    return vals[0]


def doubling_oscillation(a, nu, c_over_norm, ns=2001):
    """N(e^s) for the exact mode Re(e^{mu t} phi) (Prop. P); returns (min, max) over one period."""
    if abs(nu) < 1e-12:
        v = (2 + 2 * a) * np.log(2)
        return v, v
    A = 1.0 / (2 + 2 * a)
    C = c_over_norm / (2 + 2 * (a + 1j * nu))
    s = np.linspace(0, np.pi / abs(nu), ns)
    N = (2 + 2 * a) * np.log(2) + np.log((A + np.real(C * np.exp(2j * nu * (s + np.log(2))))) /
                                         (A + np.real(C * np.exp(2j * nu * s))))
    return N.min(), N.max()


def run_case(name, psi, beta, n, sigma, k, exact=None, psi_min=None):
    z, tri, bmask = spiral_mesh(psi, beta, n)
    K, M, G, KJ = assemble(z, tri)
    inner = np.nonzero(~bmask)[0]
    K, M, G, KJ = (restrict(X, inner) for X in (K, M, G, KJ))
    lam1 = first_dirichlet(K, M)
    gamma1 = np.sqrt(lam1 + 0.25)
    rho_all = np.sqrt((z ** 2).sum(1))
    mX = np.max(2 * rho_all / (1 + rho_all ** 2))
    if psi_min is not None:
        mX_formula = (1 + max(psi_min, 0.0) ** 2) ** -0.5
    else:
        mX_formula = float("nan")
    antisym = spla.norm(G + G.T) / spla.norm(G)
    mu, X = pencil_eigs(K, M, G, KJ, beta, sigma, k)
    keep = mu.real > 0
    mu, X = mu[keep], X[:, keep]
    order = np.lexsort((mu.imag, np.round(mu.real, 8)))
    mu, X = mu[order], X[:, order]
    print(f"=== {name}: beta={beta}, mesh n={n}, interior dofs={len(inner)}, triangles={len(tri)}")
    print(f"lambda1(Sigma)={lam1:.6f}  gamma1={gamma1:.6f}  m_X(mesh)={mX:.6f}  m_X(formula)={mX_formula:.6f}"
          f"  |beta| m_X={abs(beta) * mX:.4f}  theta*={np.degrees(np.arctan(abs(beta) * mX)):.2f} deg"
          f"  ||G+G^T||/||G||={antisym:.2e}")
    print(" k      Re mu        Im mu    ReMu>=g1  |Im|/(|b|mX Re)   kappa-check  |int phi^2|/||phi||^2   N_min    N_max    N_osc")
    rows = []
    for j in range(len(mu)):
        x = X[:, j]
        nrm = np.real(np.conj(x) @ (M @ x))
        x = x / np.sqrt(nrm)
        cval = x @ (M @ x)  # no conjugation
        jphi = np.conj(x) @ (G @ x)  # <J phi, phi>
        kappa = (-1j * jphi).real
        b = np.real(np.conj(x) @ (K @ x)) + 0.25
        jj = np.real(np.conj(x) @ (KJ @ x))
        rho = np.sqrt(b + beta ** 2 * (jj - kappa ** 2))
        pred = 1j * beta * kappa + rho
        a, nu = mu[j].real, mu[j].imag
        ratio = abs(nu) / (abs(beta) * mX * a) if beta != 0 else 0.0
        nmin, nmax = doubling_oscillation(a, nu, cval)
        rows.append((a, nu, ratio, abs(cval), nmin, nmax))
        print(f"{j:2d} {a:12.6f} {nu:+12.6f}   {str(a >= gamma1 - 1e-6):5s}   {ratio:10.4f}       {abs(pred - mu[j]):9.2e}"
              f"         {abs(cval):10.4e}        {nmin:7.4f}  {nmax:7.4f}  {nmax - nmin:8.2e}")
    if exact is not None:
        ex = np.array(sorted(exact, key=lambda w: (round(w.real, 8), w.imag)))
        m = min(len(ex), len(mu))
        errs = [np.min(np.abs(mu - e)) for e in ex[:m]]
        print("validation vs exact (first %d):" % m, " ".join(f"{e:.2e}" for e in errs))
    args = np.degrees(np.abs(np.angle(mu)))
    j = int(np.argmax(args))
    print(f"max |arg mu| among these = {args[j]:.2f} deg at mu = {mu[j]:.4f}; theta* = "
          f"{np.degrees(np.arctan(abs(beta) * mX)):.2f} deg; pi/4 = 45 deg")
    print()
    return rows, gamma1, mX


def hemisphere_exact(beta, lmax=8):
    out = []
    for l in range(1, lmax + 1):
        for m in range(-l, l + 1):
            if (l - m) % 2 == 1:
                out.append(1j * beta * m + (l + 0.5))
    return out


if __name__ == "__main__":
    np.set_printoptions(linewidth=160)
    print("Mellin-Floquet pencil of log-spiral cones: P1 FEM in the stereographic chart (constructor_C.md, section 6)\n")
    # 1. validation: half-space (psi = 0), exact spectrum i beta m + (l + 1/2), l - m odd
    for n in (24, 48):
        run_case("half-space (validation)", lambda x: 0.0 * x, 0.8, n, sigma=2.0, k=24,
                 exact=[e for e in hemisphere_exact(0.8) if e.real < 4.6], psi_min=0.0)
    cases = [
        ("P1: psi=0.3+0.5cos(2x)", lambda x: 0.3 + 0.5 * np.cos(2 * x), 0.8, -0.2),
        ("P2: psi=0.5cos(x) (rotating tilt)", lambda x: 0.5 * np.cos(x), 0.8, -0.5),
        ("P5: psi=1+0.3cos(2x) (pointed, |beta|>1 but |beta| m_X<1)", lambda x: 1.0 + 0.3 * np.cos(2 * x), 1.15, 0.7),
        ("P3: psi=0.3+0.5cos(2x), large twist", lambda x: 0.3 + 0.5 * np.cos(2 * x), 2.0, -0.2),
    ]
    for name, psi, beta, pmin in cases:
        for n in (32, 64):
            try:
                run_case(name, psi, beta, n, sigma=3.0, k=30, psi_min=pmin)
            except ValueError as err:
                print(f"=== {name}: beta={beta}, n={n}: skipped ({err})\n")
    # higher part of the spectrum along the steepest family (does it leave the 45-degree sector?)
    for name, psi, beta, pmin, sig in [
        ("P1 high", lambda x: 0.3 + 0.5 * np.cos(2 * x), 0.8, -0.2, 10.0 + 6.0j),
        ("P3 high", lambda x: 0.3 + 0.5 * np.cos(2 * x), 2.0, -0.2, 12.0 + 16.0j),
    ]:
        run_case(name, psi, beta, 64, sigma=sig, k=40, psi_min=pmin)
