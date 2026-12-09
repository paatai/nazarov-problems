"""Hostile audit: independent checks of the bilinear form B (constructor_A.md, sections 2-3 and 7.1).

Independence: harmonic polynomials are built as real parts of sums of (z.x)^k with random complex NULL vectors z
(z.z = 0, so (z.x)^k is harmonic; z = n(s,t) is exactly the Majorana parametrization); gradients are exact
(grad (z.x)^k = k (z.x)^{k-1} z); harmonic projections use the reproducing kernel (2n+1)/(4 pi) P_n(<u,v>) with a
Gauss-Legendre x trapezoid product rule.  For the saved pair (code_A/pair_L17.txt) only the VALUES of the basis
functions are taken from the constructor's real_sh; normal derivatives on C_u are computed by FFT along the great
circle through theta in direction u (exact for trigonometric polynomials of degree < n_s/2), not by their formula.
Run: nice -n 10 python3 indep_B_checks.py
"""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre

rng = np.random.default_rng(2026)


def null_vec():
    s, t = rng.normal(size=2) + 1j * rng.normal(size=2)
    return np.array([s * s - t * t, 1j * (s * s + t * t), 2 * s * t])


class HarmPoly:
    """real harmonic homogeneous polynomial of degree k: Re sum_j c_j (z_j . x)^k"""
    def __init__(self, k, nterms=4):
        self.k = k
        self.z = [null_vec() / 2 for _ in range(nterms)]
        self.cf = rng.normal(size=nterms) + 1j * rng.normal(size=nterms)

    def val(self, X):
        return np.real(sum(c * (X @ z)**self.k for c, z in zip(self.cf, self.z)))

    def grad(self, X):
        if self.k == 0:
            return np.zeros_like(X)
        return np.real(sum(c * self.k * ((X @ z)**(self.k - 1))[..., None] * z for c, z in zip(self.cf, self.z)))


def frame(U):
    a = np.where(np.abs(U[:, :1]) < 0.9, [[1.0, 0, 0]], [[0, 1.0, 0]])
    e1 = a - U * np.sum(a * U, 1, keepdims=True); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    return e1, np.cross(U, e1)


def B_polys(A, Bp, U, n=96):
    """B(a,b)(u) for sums of HarmPoly objects; d_u f(theta) = <grad F(theta), u> on C_u (homogeneous extension)."""
    e1, e2 = frame(U)
    al = 2 * np.pi * np.arange(n) / n
    TH = np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]
    da = sum(np.einsum('qjc,qc->qj', p.grad(TH), U) for p in A)
    db = sum(np.einsum('qjc,qc->qj', p.grad(TH), U) for p in Bp)
    h = 2 * np.pi / n
    return h * np.sum(da * db, 1) - h * h * np.sum(da, 1) * np.sum(db, 1) / (2 * np.pi)


def sphere_rule(N):
    ct, wt = leggauss(N // 2 + 2)
    naz = N + 2
    az = 2 * np.pi * np.arange(naz) / naz
    st = np.sqrt(1 - ct**2)
    U = np.stack([np.outer(st, np.cos(az)), np.outer(st, np.sin(az)), np.outer(ct, np.ones(naz))], -1).reshape(-1, 3)
    W = np.outer(wt, np.full(naz, 2 * np.pi / naz)).reshape(-1)
    return U, W


def proj(F, U, W, n, X):
    """degree-n harmonic component of the function with samples F at U, evaluated at points X."""
    return (2 * n + 1) / (4 * np.pi) * (eval_legendre(n, X @ U.T) * (W * F)[None, :]).sum(1)


def beta(k, l):
    return 2 * np.pi * k * l * (eval_legendre(k + l - 2, 0) - eval_legendre(k - 1, 0) * eval_legendre(l - 1, 0))


def check_top():
    print("(1) top component proj_{k+l} B(a,b) = beta_{k,l} proj_{k+l}(a_k b_l), and proj_n B = 0 for n > k+l")
    X = rng.normal(size=(6, 3)); X /= np.linalg.norm(X, axis=1, keepdims=True)
    for da, db in [((3, 5, 7), (3, 5)), ((5, 9), (3, 7)), ((3,), (3, 5, 7, 9)), ((7, 11), (9,)), ((2, 4), (2,)), ((3, 5), (2, 4))]:
        A = [HarmPoly(k) for k in da]; Bp = [HarmPoly(l) for l in db]
        k, l = max(da), max(db)
        U, W = sphere_rule(2 * (k + l) + 8)
        F = B_polys(A, Bp, U)
        ak, bl = [p for p in A if p.k == k][0], [p for p in Bp if p.k == l][0]
        G = ak.val(U) * bl.val(U)
        top = proj(F, U, W, k + l, X)
        pred = beta(k, l) * proj(G, U, W, k + l, X)
        above = max(np.max(np.abs(proj(F, U, W, n, X))) for n in range(k + l + 1, k + l + 4))
        rel = np.max(np.abs(top - pred)) / max(np.max(np.abs(top)), 1e-300)
        print(f"    a degrees {da}, b degrees {db}: beta_({k},{l}) = {beta(k, l):+.6f}; max|top - beta*proj(a_k b_l)|/max|top| = "
              f"{rel:.1e}; max|top| = {np.max(np.abs(top)):.3e}; max|proj_n B|, n>k+l: {above:.1e}")


def check_pair(path):
    sys.dont_write_bytecode = True            # do not write into code_A/
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_A"))
    from bilinear_checks import real_sh       # values only
    dat = np.loadtxt(path)
    deg, ca, cb = dat[:, 0].astype(int), dat[:, 1], dat[:, 2]
    degs = sorted(set(deg))

    def values(P):
        sh = P.shape[:-1]
        Pf = P.reshape(-1, 3)
        V = np.concatenate([real_sh(k, Pf) for k in degs], 0)
        return (ca @ V).reshape(sh), (cb @ V).reshape(sh)

    grad2 = lambda cf: np.sum(deg * (deg + 1.0) * cf**2)
    print(f"(2) saved pair {os.path.basename(path)}: ||grad a||^2 = {grad2(ca):.12f}, ||grad b||^2 = {grad2(cb):.12f}, "
          f"||a|| = {np.linalg.norm(ca):.4f}, ||b|| = {np.linalg.norm(cb):.4f}")
    U = rng.normal(size=(200, 3)); U /= np.linalg.norm(U, axis=1, keepdims=True)
    e1, e2 = frame(U)
    n, ns = 72, 64
    al = 2 * np.pi * np.arange(n) / n
    TH = np.cos(al)[None, :, None] * e1[:, None, :] + np.sin(al)[None, :, None] * e2[:, None, :]   # (Q, n, 3)
    sgrid = 2 * np.pi * np.arange(ns) / ns
    P = np.cos(sgrid)[None, None, :, None] * TH[:, :, None, :] + np.sin(sgrid)[None, None, :, None] * U[:, None, None, :]
    fa, fb = values(P)                                   # (Q, n, ns): f along the great circle through theta toward u
    kk = np.fft.fftfreq(ns, 1.0 / ns)
    dfa = np.real(np.fft.ifft(1j * kk * np.fft.fft(fa, axis=-1), axis=-1))[..., 0]
    dfb = np.real(np.fft.ifft(1j * kk * np.fft.fft(fb, axis=-1), axis=-1))[..., 0]
    h = 2 * np.pi / n
    T1 = h * np.sum(dfa * dfb, 1)
    Da, Db = h * np.sum(dfa, 1), h * np.sum(dfb, 1)
    Bab = T1 - Da * Db / (2 * np.pi)
    Va = h * np.sum(dfa**2, 1) - Da**2 / (2 * np.pi)
    Vb = h * np.sum(dfb**2, 1) - Db**2 / (2 * np.pi)
    mu = {k: 2 * np.pi * k * eval_legendre(k - 1, 0) for k in degs}
    Va_val = np.concatenate([real_sh(k, U) for k in degs], 0)
    Da_mult = (ca * np.array([mu[k] for k in deg])) @ Va_val
    print(f"    200 random u, FFT normal derivatives: max|B(a,b)| = {np.max(np.abs(Bab)):.3e}; rms = {np.sqrt(np.mean(Bab**2)):.3e}; "
          f"max|T1| = {np.max(np.abs(T1)):.3e}; mean V_a = {np.mean(Va):.4f}, mean V_b = {np.mean(Vb):.4f}; "
          f"max|Da(circle) - sum mu_k a_k(u)| = {np.max(np.abs(Da - Da_mult)):.1e}")
    print(f"    L2-normalized: max|B(a,b)|/(||a|| ||b||) = {np.max(np.abs(Bab)) / (np.linalg.norm(ca) * np.linalg.norm(cb)):.3e} "
          f"(Theorem B's kappa_17 is at most about this, if the max over 200 points approximates the sup)")
    # correlation along circles: are a and b trivially related?
    cosang = abs(ca @ cb) / (np.linalg.norm(ca) * np.linalg.norm(cb))
    print(f"    |<a,b>|/(||a|| ||b||) = {cosang:.3f} (a, b far from parallel)")


if __name__ == "__main__":
    check_top()
    here = os.path.dirname(os.path.abspath(__file__))
    for L in (13, 15, 17):
        check_pair(os.path.join(here, "..", "code_A", f"pair_L{L}.txt"))
