"""Curated by Paata Ivanisvili.  Hostile audit A of averaged-wave-operators-2 (N013): convergence along ALL N (Sections 10.2 and S5).

By locality the contribution of the levels 2i+1, 2i+2 to (D_N(X)1,1) resp. (Sigma_N(X_a)1,1) is, up to C delta^(L/4), E Phi_L(log N - S_q) with a fixed
profile Phi_L.  Phi_L is computed here from a finite tree (levels L+1, L+2, L = 4) and the renewal sum sum_q E Phi_L(y - S_q) is evaluated exactly
(binomial weights) for windows of y = log N.  It must converge to (1/E xi) int Phi_L; for equal contraction ratios it must oscillate for ever.
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_all_N.py   (needs check_trees.py in the same folder)
"""
import contextlib, io
import numpy as np
from scipy.stats import binom
with contextlib.redirect_stdout(io.StringIO()):
    import check_trees as ct


def b3_parts(T):
    """psi, F_l, k_s, k_a of the supplement (same equations as in check_trees.theoremB3)."""
    n, lam, M = T.n, T.lam, 2 ** T.n; Rs = {l: T.R(l) for l in range(1, n + 1)}; d = ct.d
    c = np.where(T.lev % 2 == 0, -0.5, 0.0)
    for _ in range(20):
        r = np.zeros(M); J = np.zeros((M, len(T.nodes)))
        for l in range(1, n + 1):
            G = d(Rs[l] @ c); r += (T.Z[l - 1] * (2 * lam * G ** 2 + 2 * d(T.a[l]) * G)).sum(1)
            W = T.Z[l - 1] * (4 * lam * G + 2 * d(T.a[l])); J += W.sum(1)[:, None] * Rs[l] - W @ Rs[l]
        c += np.linalg.solve(T.P @ J, -T.P @ r)
    s0 = 2 / np.sqrt(2 * lam); F, C = {}, {}
    for l in range(1, n + 1):
        pj = {j: -np.sqrt(2 * lam) * (Rs[l][:, T.lev == j] @ c[T.lev == j]) for j in range(l, n + 1)}
        qj = {j: pj[j] - (s0 * T.th[j - 1] * np.exp(0.5 * (T.lk[j - 1] - T.lk[l - 1])) if j % 2 else 0) for j in pj}
        ph, qh = sum(pj.values()), sum(qj.values()); acc = pj[l].copy(); corr = np.zeros(M)
        for j in range(l + 1, n + 1): corr += acc * qj[j]; acc += pj[j]
        F[l] = 0.5 * (ph[:, None] + ph[None, :]) * d(qh) - d(corr)
        C[l] = np.where(T.lev[None, :] >= l, T.B, 0.0)
        for j in range(l, n + 1): C[l][:, T.lev == j] *= np.exp(T.lk[j - 1] - T.lk[l - 1])[:, None]
    eF = {l: (T.Z[l - 1] * F[l]).sum(1) for l in F}; eC = {l: T.Z[l - 1].sum(1)[:, None] * C[l] - T.Z[l - 1] @ C[l] for l in F}
    E = lambda m, f: f.reshape(2 ** m, -1, *f.shape[1:]).mean(1)
    rows, rhs = [], []
    for m in range(n):
        a, b = E(m, eC[m + 1]), E(m, eF[m + 1])
        if m:
            Sc, Sf = sum(eC[l] for l in range(1, m + 1)), sum(eF[l] for l in range(1, m + 1))
            a = a + E(m, Sc) - np.repeat(E(m - 1, Sc), 2, axis=0); b = b + E(m, Sf) - np.repeat(E(m - 1, Sf), 2, axis=0)
        rows.append(a); rhs.append(b)
    psi = np.linalg.solve(np.vstack(rows), -np.concatenate(rhs))
    ks = {l: -0.5 * (2 * lam * d(Rs[l] @ c) ** 2 + 2 * d(T.a[l]) * d(Rs[l] @ c)) for l in F}
    ka = {l: -(F[l] + d(C[l] @ psi)) for l in F}
    e = {l: eF[l] + eC[l] @ psi for l in F}
    return ks, ka, e, E


def profile(T, khat, L, kind, e=None, E=None):
    """list of (log shift, weight function data) -> Phi_L(y) as a python function; y = log N - S_q, u = d exp(y) * rho_v/rho_u."""
    parts = []
    for l in (L + 1, L + 2):
        m = T.L == l; w = 2.0 * np.abs(T.Z[l - 1][m]) * 2.0 ** (-T.n) * khat[l][m] * 0.5
        sg = np.sign(T.tau[m]); lr = np.broadcast_to(T.lr[l - 1][:, None], m.shape)[m]
        parts.append((lr, np.abs(T.tau[m]), w, sg))

    def Phi(y):
        s = 0.0
        for lr, tau, w, sg in parts:
            r = np.exp(y + lr); x = r * tau
            if kind == "D": s += (w * 4 * np.sin(x / 2) ** 2 / x).sum()                         # kernel k * 4 sin^2(Nt/2)/(N t^2), |t| D^-1 normalised
            else: s += (w * sg * (2 * np.sinc(x / np.pi) - 2 + 2 * (r > 1))).sum()
        if kind == "S":
            for n in (L, L + 1):                                                               # - 2 E[1{n_N = n} E_n e_(n+1)]
                g = E(n, e[n + 1]); a = np.exp(y + E(n, T.lr[n - 1])); b = np.exp(y + E(n, T.lr[n])); s -= 2 * (g * ((a > 1) & (b <= 1))).mean()
        return s
    return Phi


def renewal(Phi, x0, x1, ys, grid):
    vals = np.array([Phi(y) for y in grid]); h = grid[1] - grid[0]; lo, hi = grid[0], grid[-1]; out = []
    for y in ys:
        q = np.arange(0, int(y / min(x0, x1)) + 3); s = 0.0
        for Q in q[int(max(0, (y - 145) / max(x0, x1) - 2)):]:
            B = np.arange(Q + 1); a = y - (Q * x0 + B * (x1 - x0)); k = (a > lo) & (a < hi)
            if k.any(): s += (binom.pmf(B[k], Q, 0.5) * np.interp(a[k], grid, vals)).sum()
        out.append(s)
    return np.array(out), vals.sum() * h / (0.5 * (x0 + x1))


delta, L, n = 0.1, 2, 6
lam, l0 = delta ** 2 / 4, delta ** 4 / 16; golden = np.exp(-np.log(lam * l0) * (np.sqrt(5) - 1) / 2)      # xi_1/xi_0 = golden ratio
for ratio in (7.3, golden, 1.0):
    l1 = l0 / ratio
    T = ct.Tree(n, lam, l0, l1); T.lr = T.lr - np.log(0.005)                                   # S_q is measured from rho_0
    x0, x1 = -np.log(lam * l0), -np.log(lam * l1)
    ks, ka, e, E = b3_parts(T); grid = np.arange(-40, 140, 0.05)
    for name, khat, kind in (("D_N(X_s)/i ", ks, "D"), ("Sigma_N(X_a)", ka, "S")):
        Phi = profile(T, khat, L, kind, e, E)
        for Y in (300, 1000, 3000):
            v, c = renewal(Phi, x0, x1, np.linspace(Y, Y + 40, 41), grid)
            print(f"lambda_0/lambda_1={ratio:8.1f} {name}: limit c={c:+.4f}; window log N in [{Y},{Y + 40}]: min={v.min():+.4f} max={v.max():+.4f}")
