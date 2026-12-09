"""Gauge-optimized spectral sector for log-spiral pencils (constructor_C.md, section 4, Theorem U').

Slicing s = t + g(omega) with g Lipschitz on Sigma.  In the variables (s, omega) the pencil is
    l^g_mu(f,h) = mu^2 int a_g f h - mu int [(V.grad f) h - f (V.grad h)] - int [grad f.grad h + beta^2 (Xf)(Xh) + f h/4],
    a = 1 - beta X.grad g,  a_g = a^2 + |grad g|^2,  V = a beta X - grad g,
with the same spectrum as for g = 0, and numerical range in the double sector |Im mu| <= T_g |Re mu|, where
    T_g^2 = ess sup_Sigma tau^2,   tau^2 = (1 + beta^2 |X|^2) (|q|^2 + beta^2 (X.q)^2),   q = grad g - beta X / (1 + beta^2 |X|^2)
(round metric of S^2; X = rotation field about e3).  g = 0 gives T_0 = |beta| m_X (Theorem S).
Every full latitude circle {sin(vartheta) = x} inside Sigma forces T_g >= |beta| x (circulation of beta X/(1+beta^2|X|^2)).

This script
  (1) minimizes max tau over P1 functions g on the mesh of spiral_pencil_fem.py (a convex problem; L^{2k} continuation
      with L-BFGS); the reported T_opt is max tau over 10 sample points per triangle for the computed g;
  (2) checks the s-pencil formula: its FEM eigenvalues must agree with those of the t-pencil (g = 0) up to discretization error;
  (3) compares T_opt with |beta| m_X, with the full-circle bound |beta| x_full, and with max |Im mu|/Re mu over computed eigenvalues.

Run:  OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 nice -n 10 python3 -B gauge_sector.py > output_gauge.txt
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")

import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import minimize

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spiral_pencil_fem as spf  # noqa: E402

# sample points per triangle: the 6 Dunavant points, the centroid and the 3 vertices
EB = np.vstack([spf.QB, [[1 / 3, 1 / 3, 1 / 3]], np.eye(3)])
EW = np.concatenate([spf.QW, [0.0, 0.0, 0.0, 0.0]])  # weights of the L^{2k} objective (the others enter the max only)


def geometry(z, tri, B=EB):
    p = z[tri]
    d1 = p[:, 1] - p[:, 0]
    d2 = p[:, 2] - p[:, 0]
    det = d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]
    area = 0.5 * det
    gr = np.empty((len(tri), 3, 2))
    gr[:, 1, 0] = d2[:, 1] / det
    gr[:, 1, 1] = -d2[:, 0] / det
    gr[:, 2, 0] = -d1[:, 1] / det
    gr[:, 2, 1] = d1[:, 0] / det
    gr[:, 0] = -gr[:, 1] - gr[:, 2]
    zq = np.einsum("qk,ekd->eqd", B, p)
    r2 = (zq ** 2).sum(2)
    lam2 = 4.0 / (1.0 + r2) ** 2
    Xe = np.stack([-zq[..., 1], zq[..., 0]], axis=2)  # chart components of X
    x2 = lam2 * r2  # |X|^2, round metric
    return area, gr, lam2, Xe, x2


def tau2(gvec, beta, lam2, Xe, x2):
    """tau^2 at the sample points; gvec = chart components of dg per triangle (e x 2)."""
    u2 = beta ** 2 * x2
    Yb = beta * lam2[..., None] * Xe / (1.0 + u2)[..., None]  # the 1-form beta X^flat / (1 + u^2)
    q = gvec[:, None, :] - Yb
    qX = (q * Xe).sum(2)
    t2 = (1.0 + u2) * ((q ** 2).sum(2) / lam2 + beta ** 2 * qX ** 2)
    return t2, q, qX, u2


def optimize_gauge(z, tri, beta, ks=(2, 8, 32, 128), maxiter=2500):
    """minimize the convex functional F_k(g) = (sum_j w_j tau_j^(2k))^(1/k) (weights summing to 1), computed in log form."""
    area, gr, lam2, Xe, x2 = geometry(z, tri)
    n = len(z)
    w = area[:, None] * EW[None, :]
    w = w / w.sum()
    logw = np.log(np.where(w > 0, w, 1.0))
    pos = w > 0
    g = np.zeros(n)
    t0 = np.sqrt(tau2(np.zeros((len(tri), 2)), beta, lam2, Xe, x2)[0].max())
    hist = [(0, t0, 0)]
    flat = tri.ravel()
    for k in ks:

        def F(gfree):
            gg = np.concatenate([[0.0], gfree])
            gv = np.einsum("ei,eid->ed", gg[tri], gr)
            t2, q, qX, u2 = tau2(gv, beta, lam2, Xe, x2)
            lr = np.log(np.maximum(t2, 1e-300))
            e = np.where(pos, logw + k * lr, -np.inf)
            L = e.max()
            logS = L + np.log(np.exp(e - L).sum())
            logF = logS / k
            val = np.exp(logF)
            # dF/dt2_j = w_j (t2_j / F)^(k-1)
            coef = np.where(pos, np.exp(np.where(pos, logw + (k - 1) * (lr - logF), -np.inf)), 0.0)
            dq = (1.0 + u2)[..., None] * (2 * q / lam2[..., None] + 2 * beta ** 2 * qX[..., None] * Xe)
            dgv = (coef[..., None] * dq).sum(1)
            de = np.einsum("ed,eid->ei", dgv, gr)
            grad = np.bincount(flat, weights=de.ravel(), minlength=n)
            return val, grad[1:]

        res = minimize(F, g[1:], jac=True, method="L-BFGS-B",
                       options={"maxiter": maxiter, "gtol": 1e-14, "ftol": 1e-15, "maxcor": 20})
        g = np.concatenate([[0.0], res.x])
        gv = np.einsum("ei,eid->ed", g[tri], gr)
        tmax = np.sqrt(tau2(gv, beta, lam2, Xe, x2)[0].max())
        hist.append((k, tmax, res.nit))
    return g, hist


def chart_bounds(psi, beta):
    th, rb = spf.boundary_radius(psi, beta, 4096)
    rmin, rmax = rb.min(), rb.max()
    x_full = 2 * rmin / (1 + rmin ** 2)
    m_X = 1.0 if rmax >= 1.0 else 2 * rmax / (1 + rmax ** 2)
    return x_full, m_X


def assemble_gauge(z, tri, g, beta):
    """FEM matrices of the s-pencil: weighted mass M_a and the first-order matrix Bm[i,j] = b(phi_j, phi_i)."""
    area, gr, lam2, Xe, x2 = geometry(z, tri, B=spf.QB)
    gv = np.einsum("ei,eid->ed", g[tri], gr)  # e x 2
    gX = (gv[:, None, :] * Xe).sum(2)  # dg(X), e x q
    a = 1.0 - beta * gX
    ag = a ** 2 + (gv ** 2).sum(1)[:, None] / lam2
    Ve = a[..., None] * beta * Xe - gv[:, None, :] / lam2[..., None]  # chart components of V = a beta X - grad g
    Vg = np.einsum("eqd,eid->eqi", Ve, gr)  # V.grad(phi_i) at quadrature points
    Me = np.zeros((len(tri), 3, 3))
    Be = np.zeros((len(tri), 3, 3))
    for qi, (b, wq) in enumerate(zip(spf.QB, spf.QW)):
        c = wq * area * lam2[:, qi]
        Me += (c * ag[:, qi])[:, None, None] * np.outer(b, b)[None]
        # Bm[i,j] = int (V.grad phi_j) phi_i - phi_j (V.grad phi_i)
        Be += c[:, None, None] * (b[None, :, None] * Vg[:, qi, None, :] - Vg[:, qi, :, None] * b[None, None, :])
    n = len(z)
    I = np.repeat(tri, 3, axis=1).ravel()
    Jd = np.tile(tri, (1, 3)).ravel()

    def A(E):
        return sp.coo_matrix((E.ravel(), (I, Jd)), shape=(n, n)).tocsr()

    return A(Me), A(Be)


def pencil_eigs_general(Mq, C1, A0, sigma, k):
    """eigenvalues of mu^2 Mq + mu C1 + A0 near sigma (shift-invert Arnoldi on the companion form)."""
    P = (sigma ** 2) * Mq + sigma * C1 + A0
    lu = spla.splu(P.tocsc())
    N = Mq.shape[0]
    CsM = C1 + sigma * Mq

    def mv(v):
        u, w = v[:N], v[N:]
        rhs = Mq @ w + CsM @ u
        if np.iscomplexobj(rhs):
            x = -(lu.solve(np.ascontiguousarray(rhs.real)) + 1j * lu.solve(np.ascontiguousarray(rhs.imag)))
        else:
            x = -lu.solve(rhs)
        return np.concatenate([x, u + sigma * x])

    op = spla.LinearOperator((2 * N, 2 * N), matvec=mv, dtype=complex if np.iscomplexobj(sigma) else float)
    vals = spla.eigs(op, k=k, which="LM", tol=1e-11, maxiter=20000, return_eigenvectors=False)
    return sigma + 1.0 / vals


def report(name, psi, beta, n=32, eig=None, check_s_pencil=False):
    z, tri, bmask = spf.spiral_mesh(psi, beta, n)
    x_full, m_X = chart_bounds(psi, beta)
    g, hist = optimize_gauge(z, tri, beta)
    T_opt = hist[-1][1]
    print(f"=== {name}: beta={beta}, mesh n={n}, nodes={len(z)}, triangles={len(tri)}")
    print(f"  |beta| m_X = {abs(beta) * m_X:.4f} (g = 0, Theorem S)   full-circle lower bound |beta| x_full = "
          f"{abs(beta) * x_full:.4f}   (x_full = {x_full:.4f}, m_X = {m_X:.4f})")
    print("  continuation (k: max tau, L-BFGS iterations):", "  ".join(f"{k}: {t:.4f} ({it})" for k, t, it in hist))
    print(f"  T_opt (numerical) = {T_opt:.4f}, sector half-angle {np.degrees(np.arctan(T_opt)):.2f} deg;"
          f"  T_opt < 1 (Theorem U' applies): {T_opt < 1}")
    print(f"  optimal gauge: max |g| = {np.abs(g - g.mean()).max():.4f}")
    if eig is not None or check_s_pencil:
        K, M, G, KJ = spf.assemble(z, tri)
        inner = np.nonzero(~bmask)[0]
        K, M, G, KJ = (spf.restrict(X, inner) for X in (K, M, G, KJ))
        A0 = -(K + beta ** 2 * KJ + 0.25 * M)
    if eig is not None:
        out = []
        for sig, k in eig:
            mu = pencil_eigs_general(M, -2.0 * beta * G, A0, sig, k)
            out.append(mu[mu.real > 0])
        mu = np.concatenate(out)
        ratio = np.abs(mu.imag) / mu.real
        j = int(np.argmax(ratio))
        print(f"  eigenvalues computed: {len(mu)}; max |Im mu|/Re mu = {ratio[j]:.4f} at mu = {mu[j]:.4f}"
              f" ({np.degrees(np.arctan(ratio[j])):.2f} deg); <= T_opt: {ratio[j] <= T_opt}")
    if check_s_pencil:
        Ma, Bm = assemble_gauge(z, tri, g, beta)
        Ma, Bm = spf.restrict(Ma, inner), spf.restrict(Bm, inner)
        mu_t = pencil_eigs_general(M, -2.0 * beta * G, A0, 3.0, 12)
        mu_s = pencil_eigs_general(Ma, -Bm, A0, 3.0, 12)
        mu_t = mu_t[np.argsort(np.abs(mu_t - 3.0))]
        d = [np.min(np.abs(mu_s - m)) for m in mu_t]
        print("  s-pencil check: t-pencil eigenvalues near 3 and distance to the nearest s-pencil eigenvalue:")
        print("   ", "  ".join(f"{m.real:.4f}{m.imag:+.4f}i:{dd:.1e}" for m, dd in zip(mu_t, d)))
    print()
    return T_opt


def threshold(name, psi, lo, hi, n=24, iters=6):
    """bisection for the beta at which T_opt(beta) = 1."""
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        z, tri, _ = spf.spiral_mesh(psi, mid, n)
        T = optimize_gauge(z, tri, mid)[1][-1][1]
        if T < 1:
            lo = mid
        else:
            hi = mid
    print(f"=== {name}: T_opt(beta) crosses 1 for beta in [{lo:.4f}, {hi:.4f}] (mesh n={n}); "
          f"Theorem U needs |beta| < 1/m_X, the full-circle bound allows at most |beta| < 1/x_full\n")
    return lo, hi


if __name__ == "__main__":
    print("Gauge-optimized sectors for log-spiral pencils (constructor_C.md, Theorem U')\n")
    P1 = lambda x: 0.3 + 0.5 * np.cos(2 * x)
    P5 = lambda x: 1.0 + 0.3 * np.cos(2 * x)
    report("circular psi=0.4 (sanity check: T_opt = |beta| m_X)", lambda x: 0.4 + 0.0 * x, 1.0, n=24)
    report("P1: psi=0.3+0.5cos(2x)", P1, 0.8, n=32, check_s_pencil=True)
    report("P1: psi=0.3+0.5cos(2x)", P1, 1.1, n=32, eig=[(3.0, 30), (8.0 + 6.0j, 30)], check_s_pencil=True)
    report("P1: psi=0.3+0.5cos(2x)", P1, 1.1, n=48)
    report("P3: psi=0.3+0.5cos(2x)", P1, 2.0, n=32, eig=[(3.0, 30), (12.0 + 16.0j, 40)])
    report("P5: psi=1+0.3cos(2x)", P5, 1.15, n=32)
    threshold("P1: psi=0.3+0.5cos(2x)", P1, 1.0, 1.0 / 0.7808689 + 1e-3)
    threshold("P5: psi=1+0.3cos(2x)", P5, np.sqrt(1 + 0.7 ** 2), np.sqrt(1 + 1.3 ** 2) + 1e-3)
