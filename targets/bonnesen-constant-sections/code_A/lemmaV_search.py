"""Numerical probe of Lemma V (constructor_A.md, Section 6).

Lemma V (open): if phi is a smooth odd function on S^2 and
    V_phi(u) = int_{C_u} (d_u phi)^2 - (1/2pi) (int_{C_u} d_u phi)^2
is constant, then phi is linear (degree 1).
Theorem 4.1 proves it for finite harmonic expansions, so on every truncation space
    O_L = span of real odd harmonics of degrees 3..L
the scale-invariant functional
    J_s(phi) = sum_{n >= 2 even} (n(n+1))^s ||proj_n V_phi||^2 / ||grad phi||_{L^2}^4
has a positive minimum m_s(L). We compute m_s(L) (L-BFGS, random restarts) for growing L.
 * m_s(L) -> 0 rapidly with converging minimizers would suggest a genuine smooth solution (Lemma V false);
 * m_0(L) -> 0 slowly with minimizers concentrated at the top degree is the expected high-frequency
   near-solution effect (no coercivity in L^2/H^1);
 * m_1(L) bounded below would be evidence for a coercive estimate with derivative weights.
All quadratures are exact for the polynomial degrees involved (Gauss-Legendre x uniform azimuth for u,
uniform nodes on each great circle).
Usage: python3 lemmaV_search.py L s n_starts
"""
import sys, time
import numpy as np
import sympy as sp
from scipy.optimize import minimize

x, y, z, tt = sp.symbols('x y z t', real=True)


def solid_harmonics(k):
    """Real homogeneous harmonic polynomials of degree k (2k+1 of them), unnormalized."""
    out = []
    Pk = sp.legendre(k, tt)
    r2 = x**2 + y**2 + z**2
    for m in range(0, k + 1):
        Q = sp.Poly(sp.diff(Pk, tt, m), tt)
        hom = 0
        for (i,), q in Q.terms():          # term q * t^i  ->  q z^i r^{k-m-i}
            e = k - m - i
            assert e % 2 == 0
            hom += q * z**i * r2**(e // 2)
        w = sp.expand((x + sp.I * y)**m)
        p = sp.expand(w * hom)
        re, im = sp.expand(sp.re(p)), sp.expand(sp.im(p))
        out.append(re)
        if m > 0:
            out.append(im)
    for p in out:
        assert sp.expand(sp.diff(p, x, 2) + sp.diff(p, y, 2) + sp.diff(p, z, 2)) == 0
    return out


def sphere_quadrature(L):
    n_gl = 2 * L + 2                       # even, nodes symmetric
    n_az = 4 * L + 4
    ct, wt = np.polynomial.legendre.leggauss(n_gl)
    keep = ct > 0                          # upper hemisphere only (V and even harmonics are even)
    ct, wt = ct[keep], 2 * wt[keep]
    az = np.arange(n_az) * 2 * np.pi / n_az
    st = np.sqrt(1 - ct**2)
    U = np.stack([np.outer(st, np.cos(az)), np.outer(st, np.sin(az)), np.outer(ct, np.ones(n_az))], -1).reshape(-1, 3)
    W = np.outer(wt, np.full(n_az, 2 * np.pi / n_az)).reshape(-1)
    return U, W


def build(L):
    t0 = time.time()
    degs = list(range(3, L + 1, 2))
    polys, deg_of = [], []
    for k in degs:
        hs = solid_harmonics(k)
        polys += hs; deg_of += [k] * len(hs)
    grads = [sp.lambdify((x, y, z), [sp.diff(p, v) for v in (x, y, z)], 'numpy') for p in polys]
    vals = [sp.lambdify((x, y, z), p, 'numpy') for p in polys]
    U, W = sphere_quadrature(L)
    n_th = 2 * L + 2
    a = np.where(np.abs(U[:, 0:1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - U * np.sum(a * U, 1, keepdims=True); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    al = np.arange(n_th) * 2 * np.pi / n_th
    TH = np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]   # (Nu, Nth, 3)
    # normalization of each basis polynomial in L^2(S^2) using a full-sphere quadrature
    Uf, Wf = sphere_quadrature_full(L)
    D = len(polys)
    G = np.empty((D, U.shape[0], n_th))
    norms = np.empty(D)
    for b in range(D):
        vb = vals[b](Uf[:, 0], Uf[:, 1], Uf[:, 2])
        vb = vb * np.ones(Uf.shape[0])
        norms[b] = np.sqrt(np.sum(Wf * vb**2))
        g = grads[b](TH[..., 0], TH[..., 1], TH[..., 2])
        g = [gi * np.ones(TH.shape[:2]) for gi in g]
        G[b] = (g[0] * U[:, None, 0] + g[1] * U[:, None, 1] + g[2] * U[:, None, 2]) / norms[b]
    lam = np.array([k * (k + 1) for k in deg_of], float)      # ||grad Y||^2 = k(k+1) for unit Y in H_k
    # even real harmonics up to degree 2L (orthonormalized numerically on the hemisphere data, even functions)
    Ymat, ydeg = even_harmonics_matrix(U, W, 2 * L)
    print(f"built L={L}: D={D}, Nu(half)={U.shape[0]}, Nth={n_th}, {time.time() - t0:.1f}s", flush=True)
    return dict(G=G, W=W, lam=lam, deg=np.array(deg_of), Ymat=Ymat, ydeg=ydeg, n_th=n_th)


def sphere_quadrature_full(L):
    n_gl = 2 * L + 4; n_az = 4 * L + 8
    ct, wt = np.polynomial.legendre.leggauss(n_gl)
    az = np.arange(n_az) * 2 * np.pi / n_az
    st = np.sqrt(1 - ct**2)
    U = np.stack([np.outer(st, np.cos(az)), np.outer(st, np.sin(az)), np.outer(ct, np.ones(n_az))], -1).reshape(-1, 3)
    W = np.outer(wt, np.full(n_az, 2 * np.pi / n_az)).reshape(-1)
    return U, W


def even_harmonics_matrix(U, W, nmax):
    from scipy.special import sph_harm_y
    th = np.arccos(np.clip(U[:, 2], -1, 1)); ph = np.arctan2(U[:, 1], U[:, 0])
    cols, degs = [], []
    for n in range(2, nmax + 1, 2):
        for m in range(0, n + 1):
            Y = sph_harm_y(n, m, th, ph)
            if m == 0:
                cols.append(Y.real); degs.append(n)
            else:
                cols.append(np.sqrt(2) * Y.real); degs.append(n)
                cols.append(np.sqrt(2) * Y.imag); degs.append(n)
    return np.array(cols).T, np.array(degs)


def V_and_grad(c, P, want_grad=True):
    G, n_th = P['G'], P['n_th']
    z = np.tensordot(c, G, axes=(0, 0))                       # (Nu, Nth)
    zc = z - z.mean(1, keepdims=True)
    V = (2 * np.pi / n_th) * np.sum(zc**2, 1)                 # (Nu,)
    if not want_grad:
        return V, None
    Gc = G - G.mean(2, keepdims=True)
    dV = (4 * np.pi / n_th) * np.einsum('ja,bja->bj', zc, Gc)  # (D, Nu)
    return V, dV


def J_and_grad(c, P, s):
    V, dV = V_and_grad(c, P)
    W, Y, yd = P['W'], P['Ymat'], P['ydeg']
    coef = Y.T @ (W * V)                                       # even-degree >= 2 components
    wts = (yd * (yd + 1.0))**s
    num = np.sum(wts * coef**2)
    den = np.sum(P['lam'] * c**2)**2
    dnum = 2 * (dV * W[None, :]) @ (Y @ (wts * coef))
    dden = 2 * np.sum(P['lam'] * c**2) * 2 * P['lam'] * c
    J = num / den
    return J, (dnum * den - num * dden) / den**2


def degree_profile(c, P):
    prof = {}
    for k in np.unique(P['deg']):
        prof[int(k)] = float(np.sum(P['lam'][P['deg'] == k] * c[P['deg'] == k]**2))
    tot = sum(prof.values())
    return {k: v / tot for k, v in prof.items()}


def check_consistency(P, L):
    """V for a random phi: the degree-2L component must equal beta_L proj_2L(phi_L^2) (checked via norms)
    and V must have no components beyond degree 2L (the quadrature cannot see them, so we just report sizes)."""
    rng = np.random.default_rng(0)
    c = rng.normal(size=len(P['lam']))
    V, _ = V_and_grad(c, P, want_grad=False)
    coef = P['Ymat'].T @ (P['W'] * V)
    sizes = {int(n): float(np.sqrt(np.sum(coef[P['ydeg'] == n]**2))) for n in np.unique(P['ydeg'])}
    return sizes


if __name__ == "__main__":
    L = int(sys.argv[1]); s = float(sys.argv[2]); n_starts = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    P = build(L)
    rng = np.random.default_rng(12345 + L)
    best = None
    starts = []
    try:                                   # warm start: best minimizer of the previous odd degree, embedded
        cprev = np.load(f"/tmp/lemmaV_best_L{L - 2}_s{s}.npy")
        cw = np.zeros(len(P['lam'])); cw[:len(cprev)] = cprev
        starts.append(cw + 1e-3 * rng.normal(size=len(cw)) / np.sqrt(P['lam']))
    except FileNotFoundError:
        pass
    starts += [rng.normal(size=len(P['lam'])) / np.sqrt(P['lam']) for _ in range(n_starts)]
    for trial, c0 in enumerate(starts):
        res = minimize(J_and_grad, c0, args=(P, s), jac=True, method='L-BFGS-B',
                       options={'maxiter': 4000, 'maxfun': 8000, 'ftol': 1e-15, 'gtol': 1e-12})
        c = res.x / np.sqrt(np.sum(P['lam'] * res.x**2))
        if best is None or res.fun < best[0]:
            best = (res.fun, c)
        print(f"  L={L} s={s} trial {trial}: J={res.fun:.6e} iters={res.nit} profile(top degrees)="
              + ", ".join(f"{k}:{v:.3f}" for k, v in sorted(degree_profile(c, P).items())[-4:]), flush=True)
    J, c = best
    V, _ = V_and_grad(c, P, want_grad=False)
    Vbar = np.sum(P['W'] * V) / np.sum(P['W'])
    osc = (V.max() - V.min()) / Vbar
    print(f"RESULT L={L} s={s}: min J = {J:.6e}; relative oscillation of V at minimizer = {osc:.4e}; "
          f"degree profile = " + ", ".join(f"{k}:{v:.3f}" for k, v in sorted(degree_profile(c, P).items())), flush=True)
    np.save(f"/tmp/lemmaV_best_L{L}_s{s}.npy", c)
