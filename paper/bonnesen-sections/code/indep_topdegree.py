"""Independent check (hostile audit A) of (B1)-(B5), Thm 5.1 and the mean formula 7(ii) of constructor_A.md.

Harmonics are built as sums of random zonal harmonics P_k(<v,a_j>) (not the solid harmonics of code_A);
projections onto H_n use the addition theorem  proj_n F(w) = (2n+1)/(4pi) int F(v) P_n(<w,v>) dv  with a product
Gauss-Legendre x uniform-azimuth rule that is exact for the degrees involved.
Checks:
  (a) proj_{k+l} B(phi_k, chi_l) = beta_{k,l} proj_{k+l}(phi_k chi_l), beta_{k,l} = 2pi k l [P_{k+l-2}(0) - P_{k-1}(0) P_{l-1}(0)],
      for (k,l) in {(3,3),(3,5),(5,5),(5,7),(2,4),(2,3),(1,5)};  components of B above degree k+l vanish (B2);
  (b) Thm 5.1: phi = phi_1 + phi_3 + phi_5 + phi_7 (random), proj_14 V_phi = beta_7 proj_14(phi_7^2), and V not constant;
  (c) mean formula: int V_phi = pi sum_k k[(k+1) - 2k P_{k-1}(0)^2] ||phi_k||^2;
  (d) rough value of kappa_3 = min osc V_g over g in H_3, ||g||_{L^2}=1 (Thm 6.1 step (5)), by random search + Nelder-Mead.
"""
import numpy as np
from numpy.polynomial import legendre as npleg
from scipy.special import eval_legendre
from scipy.optimize import minimize

rng = np.random.default_rng(777)


def quad(deg):
    n_gl = deg // 2 + 2; n_az = deg + 3
    ct, wt = np.polynomial.legendre.leggauss(n_gl)
    az = 2 * np.pi * np.arange(n_az) / n_az
    st = np.sqrt(1 - ct**2)
    U = np.stack([np.outer(st, np.cos(az)), np.outer(st, np.sin(az)), np.outer(ct, np.ones(n_az))], -1).reshape(-1, 3)
    W = np.outer(wt, np.full(n_az, 2 * np.pi / n_az)).reshape(-1)
    return U, W


class Harm:
    """element of H_k: sum_j c_j P_k(<v,a_j>)."""

    def __init__(self, k, nt=None, c=None, a=None):
        self.k = k
        nt = nt or (2 * k + 3)
        self.a = a if a is not None else rng.normal(size=(nt, 3))
        self.a = self.a / np.linalg.norm(self.a, axis=1, keepdims=True)
        self.c = c if c is not None else rng.normal(size=len(self.a))
        coef = np.zeros(k + 1); coef[k] = 1
        self.coef, self.dcoef = coef, npleg.legder(coef)

    def val(self, v):
        return npleg.legval(v @ self.a.T, self.coef) @ self.c

    def amb_grad(self, v):
        return (npleg.legval(v @ self.a.T, self.dcoef) * self.c) @ self.a


def circle_frames(U, n_th):
    a = np.where(np.abs(U[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - U * np.sum(a * U, 1, keepdims=True); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    al = 2 * np.pi * np.arange(n_th) / n_th
    return np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]


def Bform(phis, chis, U, n_th):
    """B(phi, chi)(u) for phi = sum(phis), chi = sum(chis), at the nodes U."""
    TH = circle_frames(U, n_th)
    gp = sum(p.amb_grad(TH) for p in phis); gc = sum(c.amb_grad(TH) for c in chis)
    dp = np.einsum('ijk,ik->ij', gp, U); dc = np.einsum('ijk,ik->ij', gc, U)
    w = 2 * np.pi / n_th
    return w * np.sum(dp * dc, 1) - (w * np.sum(dp, 1)) * (w * np.sum(dc, 1)) / (2 * np.pi)


def proj_at(F, U, W, n, Wpts):
    return (2 * n + 1) / (4 * np.pi) * (eval_legendre(n, Wpts @ U.T) * (W * F)) .sum(1)


def beta(k, l):
    return 2 * np.pi * k * l * (eval_legendre(k + l - 2, 0) - eval_legendre(k - 1, 0) * eval_legendre(l - 1, 0))


if __name__ == "__main__":
    Wpts = rng.normal(size=(6, 3)); Wpts /= np.linalg.norm(Wpts, axis=1, keepdims=True)
    print("(a) top-degree constant of B on H_k x H_l, and vanishing above k+l")
    for (k, l) in [(3, 3), (3, 5), (5, 5), (5, 7), (2, 4), (2, 3), (1, 5)]:
        p, c = Harm(k), Harm(l)
        U, W = quad(4 * (k + l) + 8)
        B = Bform([p], [c], U, 2 * (k + l) + 6)
        prod = p.val(U) * c.val(U)
        top = proj_at(B, U, W, k + l, Wpts); topp = proj_at(prod, U, W, k + l, Wpts)
        above = max(np.max(np.abs(proj_at(B, U, W, n, Wpts))) for n in range(k + l + 1, k + l + 5))
        scale = np.max(np.abs(B))
        refB = np.sqrt(np.sum(W * (p.val(U))**2) * np.sum(W * (c.val(U))**2)) * k * l
        if scale > 1e-10 * refB:
            ratio = top / topp
            print(f"  (k,l)=({k},{l}): proj ratio at 6 points = {ratio.min():.10f}..{ratio.max():.10f}; "
                  f"beta_kl = {beta(k, l):.10f}; max|proj_n B|, n>k+l: {above / scale:.1e} (rel)")
        else:
            ref = np.sqrt(np.sum(W * (p.val(U))**2) * np.sum(W * (c.val(U))**2)) * k * l
            print(f"  (k,l)=({k},{l}): B vanishes identically: max|B| = {scale:.1e} vs |phi||chi|kl = {ref:.1e} "
                  f"(even x odd pairs and H_1 pairs give B = 0); beta_kl = {beta(k, l):.1e}")
    print("\n(b) Theorem 5.1 for phi = phi_1+phi_3+phi_5+phi_7")
    comps = [Harm(1), Harm(3), Harm(5), Harm(7)]
    L = 7
    U, W = quad(4 * 2 * L + 8)
    V = Bform(comps, comps, U, 4 * L + 6)
    S = comps[-1].val(U)**2
    t1 = proj_at(V, U, W, 2 * L, Wpts); t2 = beta(L, L) * proj_at(S, U, W, 2 * L, Wpts)
    above = max(np.max(np.abs(proj_at(V, U, W, n, Wpts))) for n in range(2 * L + 1, 2 * L + 5))
    oddc = max(np.max(np.abs(proj_at(V, U, W, n, Wpts))) for n in range(1, 2 * L, 2))
    print(f"  max|proj_14 V - beta_7 proj_14(phi_7^2)| / max|proj_14 V| = {np.max(np.abs(t1 - t2)) / np.max(np.abs(t1)):.2e}")
    print(f"  rel. size of components above 14: {above / np.max(np.abs(V)):.1e}; odd components: {oddc / np.max(np.abs(V)):.1e}")
    print(f"  osc V / mean V = {(V.max() - V.min()) / (np.sum(W * V) / (4 * np.pi)):.4f}")
    norms2 = [np.sum(W * c.val(U)**2) for c in comps]
    meanV = np.sum(W * V)
    pred = np.pi * sum(c.k * ((c.k + 1) - 2 * c.k * eval_legendre(c.k - 1, 0)**2) * n2 for c, n2 in zip(comps, norms2))
    print(f"\n(c) int V = {meanV:.10f}; predicted {pred:.10f}; rel. err {abs(meanV - pred) / abs(pred):.1e}")
    print("\n(d) kappa_3 = min osc V_g over unit sphere of H_3")
    U, W = quad(40)
    A = rng.normal(size=(7, 3)); A /= np.linalg.norm(A, axis=1, keepdims=True)
    G = np.array([[np.sum(W * eval_legendre(3, U @ A[i]) * eval_legendre(3, U @ A[j])) for j in range(7)] for i in range(7)])
    Lc = np.linalg.cholesky(G)
    Uc, Wc = quad(30)
    THc = circle_frames(Uc, 24)

    def osc(x):
        x = x / np.linalg.norm(x)
        c = np.linalg.solve(Lc.T, x)                  # coefficients with ||sum c_j P_3(<v,A_j>)||_{L^2} = |x|
        h = Harm(3, c=c, a=A)
        g = h.amb_grad(THc)
        d = np.einsum('ijk,ik->ij', g, Uc)
        w = 2 * np.pi / 24
        Vv = w * np.sum(d * d, 1) - (w * np.sum(d, 1))**2 / (2 * np.pi)
        return Vv.max() - Vv.min()
    best = np.inf
    for s in range(40):
        x0 = rng.normal(size=7)
        r = minimize(osc, x0, method='Nelder-Mead', options={'xatol': 1e-8, 'fatol': 1e-10, 'maxiter': 4000})
        best = min(best, r.fun)
    print(f"  min osc V_g (grid of {len(Uc)} directions, 40 starts) ~ {best:.4f}  (> 0, consistent with Thm 5.1; "
          f"mean of V_g for ||g||=1 is {3*(4 - 6*0.25)/4:.4f})")
