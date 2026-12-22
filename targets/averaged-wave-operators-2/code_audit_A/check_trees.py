"""Curated by Paata Ivanisvili.  Hostile audit A of averaged-wave-operators-2 (N013): Theorem B (Sections 7-10) and Theorem B_3 (supplement).

Finite trees of depth n (uniform measure on 2^n points x(omega) with omega_j = 0 for j > n).  All quantities are computed relative to the
cell in which two points separate, so there is no cancellation.  Written independently of code_A.
Checked: solvability of the equations for g (B), p and psi (B_3); the sizes |g_m|/gamma_m, |psi|; the vanishing of X1 resp. of the components
(E_n)_m, m<n; norms of the operators for growing n; the rank of the commutator kernel; the logarithmic mean of (D_N(X)1,1), which by the
renewal theorem must be i c with c = (pi/E xi)(1/2+O(delta)) for B and (pi/E xi)(-1/4+O(delta)) for B_3.
Run: OPENBLAS_NUM_THREADS=1 nice -n 10 python3 -u check_trees.py
"""
import numpy as np


class Tree:
    def __init__(s, n, lam, l0, l1):
        s.n, s.lam, M = n, lam, 2 ** n
        i = np.arange(M); s.w = np.array([(i >> (n - l)) & 1 for l in range(1, n + 1)])          # w[l-1] = omega_l
        s.th = s.w - 0.5
        lr = np.zeros((n + 1, M))                                                               # log rho_l, rho_0 = 1/200
        lr[0] = np.log(0.005)
        for l in range(1, n + 1): lr[l] = lr[l - 1] + (np.log(lam) if l % 2 else np.where(s.w[l - 1] == 1, np.log(l1), np.log(l0)))
        s.lr = lr; s.lk = np.array([(l - 1) * np.log(2) + lr[l - 1] for l in range(1, n + 1)])   # log kappa_l
        s.lg = np.array([0.5 * (s.lk[m - 1] if m % 2 else s.lk[m - 2]) for m in range(1, n + 1)])  # log gamma_m
        x = i[:, None] ^ i[None, :]; L = np.zeros((M, M), int)
        for l in range(1, n + 1): L[(x >> (n - l)) == 1] = l
        s.L = L; s.Z = []                                                                      # Z_l = 1_{L=l} 2^(l-1-n) / (tau * sc)
        s.tau = np.zeros((M, M))
        for l in range(1, n + 1):
            X = sum(s.w[j - 1] * np.exp(lr[j - 1] - lr[l - 1]) for j in range(l, n + 1))
            t = X[:, None] - X[None, :]; m = L == l; r = np.exp(lr[l - 1])[:, None]
            D = np.where(m, t, 1.0); sc = np.where(np.abs(r * D) > 1e-6, 2 * np.sin(r * D / 2) / (r * D), 1.0)
            s.Z.append(np.where(m, 2.0 ** (l - 1 - n) / (D * sc), 0.0)); s.tau[m] = t[m]
        s.a = {l: sum(s.th[j - 1] * np.exp(0.5 * (s.lk[j - 1] - s.lk[l - 1])) for j in range(l, n + 1) if j % 2) + np.zeros(M) for l in range(1, n + 1)}
        s.a0 = {l: sum(s.th[j - 1] * np.exp(0.5 * (s.lk[j - 1] - s.lk[l - 1])) for j in range(l, n + 1) if j % 2 == 0) + np.zeros(M) for l in range(1, n + 1)}
        s.nodes = [(m, v) for m in range(1, n + 1) for v in range(2 ** (m - 1))]
        s.B = np.zeros((M, len(s.nodes)))                                                      # basis function 2 theta_m on the cell of v, |v| = m-1
        s.lev = np.array([m for m, _ in s.nodes])
        for c, (m, v) in enumerate(s.nodes):
            on = (i >> (n - m + 1)) == v; s.B[on, c] = 2 * s.th[m - 1][on]
        s.P = (s.B / np.maximum((s.B ** 2).sum(0), 1)).T                                        # leaf values -> node coefficients

    def R(s, l):                                                                               # hat g^(l) = R(l) c,  g_m = gamma_m c_v 2theta_m
        F = np.zeros_like(s.B)
        for m in range(l, s.n + 1):
            c = s.lev == m; F[:, c] = s.B[:, c] * np.exp(s.lg[m - 1] - 0.5 * s.lk[l - 1])[:, None]
        return F


d = lambda f: f[:, None] - f[None, :]
norm = lambda A: np.linalg.svd(A, compute_uv=False)[0]


def logmean(T, khat):                                                                          # (2/n) * int (kernel mean) dN/N
    s = 0.0
    for l in range(1, T.n + 1):
        m = T.L == l; s += (np.abs(T.Z[l - 1][m]) * khat[l][m]).sum() * 2.0 ** (-T.n)
    return np.pi * s / (T.n / 2)


def theoremB(T):
    n = T.n; A = np.zeros((2 ** n, len(T.nodes))); f0 = np.zeros(2 ** n); Rs = {}
    for l in range(1, n + 1):
        Rs[l] = T.R(l); W = 2 * T.Z[l - 1] * d(T.a[l]); A += W.sum(1)[:, None] * Rs[l] - W @ Rs[l]
        f0 += (T.Z[l - 1] * d(T.a0[l]) ** 2).sum(1)
    c = np.linalg.solve(T.P @ A, -T.P @ f0)
    khat = {l: d(T.a0[l]) ** 2 + 2 * d(T.a[l]) * d(Rs[l] @ c) for l in range(1, n + 1)}
    X = sum(T.Z[l - 1] * khat[l] for l in range(1, n + 1))
    size = [np.abs(c[T.lev == m]).max() for m in range(1, n + 1)]
    return np.abs(X.sum(1)).max(), norm(X), size, logmean(T, khat)


def theoremB3(T):
    n, lam = T.n, T.lam; M = 2 ** n; Rs = {l: T.R(l) for l in range(1, n + 1)}
    c = np.where(T.lev % 2 == 0, -0.5, 0.0)
    for it in range(30):                                                                        # Newton for L g + B(g,g) = 0
        r = np.zeros(M); J = np.zeros((M, len(T.nodes)))
        for l in range(1, n + 1):
            G = d(Rs[l] @ c); r += (T.Z[l - 1] * (2 * lam * G ** 2 + 2 * d(T.a[l]) * G)).sum(1)
            W = T.Z[l - 1] * (4 * lam * G + 2 * d(T.a[l])); J += W.sum(1)[:, None] * Rs[l] - W @ Rs[l]
        dc = np.linalg.solve(T.P @ J, -T.P @ r); c += dc
        if np.abs(dc).max() < 1e-13: break
    s0 = 2 / np.sqrt(2 * lam); F = {}
    for l in range(1, n + 1):                                                                  # F_l of (S.4)
        pj = {j: -np.sqrt(2 * lam) * (Rs[l][:, T.lev == j] @ c[T.lev == j]) for j in range(l, n + 1)}
        qj = {j: pj[j] - (s0 * T.th[j - 1] * np.exp(0.5 * (T.lk[j - 1] - T.lk[l - 1])) if j % 2 else 0) for j in pj}
        ph, qh = sum(pj.values()), sum(qj.values()); acc = pj[l].copy(); corr = np.zeros(M)
        for j in range(l + 1, n + 1): corr += acc * qj[j]; acc += pj[j]
        F[l] = 0.5 * (ph[:, None] + ph[None, :]) * d(qh) - d(corr)
    # unknown psi(v), |v| = m = 0..n-1, attached to the node (m+1, v); hat c^(l) = C_l psi
    C = {}
    for l in range(1, n + 1):
        Cl = np.zeros((M, len(T.nodes)))
        for j in range(l, n + 1):
            k = T.lev == j; Cl[:, k] = T.B[:, k] * np.exp(T.lk[j - 1] - T.lk[l - 1])[:, None]
        C[l] = Cl
    eF = {l: (T.Z[l - 1] * F[l]).sum(1) for l in F}
    eC = {l: T.Z[l - 1].sum(1)[:, None] * C[l] - T.Z[l - 1] @ C[l] for l in F}

    def E(m, f):                                                                               # conditional expectation on the first m digits
        g = f.reshape(2 ** m, -1, *f.shape[1:]).mean(1); return g

    rows, rhs = [], []
    for m in range(n):
        a, b = E(m, eC[m + 1]), E(m, eF[m + 1])
        if m:
            Sc, Sf = sum(eC[l] for l in range(1, m + 1)), sum(eF[l] for l in range(1, m + 1))
            a = a + E(m, Sc) - np.repeat(E(m - 1, Sc), 2, axis=0); b = b + E(m, Sf) - np.repeat(E(m - 1, Sf), 2, axis=0)
        rows.append(a); rhs.append(b)
    psi = np.linalg.solve(np.vstack(rows), -np.concatenate(rhs))
    En = sum(eF[l] + eC[l] @ psi for l in F)
    low = max(np.abs(E(n - 1, En)).max(), 0)                                                    # all components below n
    top = np.abs(En).max()
    ks = {l: -0.5 * (2 * lam * d(Rs[l] @ c) ** 2 + 2 * d(T.a[l]) * d(Rs[l] @ c)) for l in F}
    ka = {l: -(F[l] + d(C[l] @ psi)) for l in F}
    Xs, Xa = sum(T.Z[l - 1] * ks[l] for l in F), sum(T.Z[l - 1] * ka[l] for l in F)
    k3 = np.zeros((M, M))
    for l in F:
        m = T.L == l; k3[m] = ((ks[l] + ka[l]) * np.exp(T.lk[l - 1])[:, None])[m]
    sv = np.linalg.svd(k3, compute_uv=False)
    return dict(newton=it, resid=np.abs(Xs.sum(1)).max(), nXs=norm(Xs), nXa=norm(Xa), nX=norm(Xs + Xa), low=low, top=top, psi=np.abs(psi).max(),
                sv=sv[:5] / sv[0], mean=logmean(T, ks), size=[np.abs(c[T.lev == m]).max() for m in range(1, n + 1)])


for delta in (0.3, 0.1, 0.03):
    lam, l0 = delta ** 2 / 4, delta ** 4 / 16; l1 = l0 / 7.3
    Exi = -0.5 * (np.log(lam * l0) + np.log(lam * l1))
    print(f"delta={delta}: lambda={lam:.2e}, lambda_0={l0:.2e}, lambda_1={l1:.2e}, E xi={Exi:.2f}")
    for n in (2, 4, 6, 8):
        T = Tree(n, lam, l0, l1); r, nx, size, me = theoremB(T)
        print(f"  B : n={n} max|X1|={r:.1e} ||X||={nx:.3f} |g_m|/gamma_m={np.round(size, 3)} mean/(pi)={me / np.pi:.4f} (1/2)")
        q = theoremB3(T)
        print(f"  B3: n={n} newton={q['newton']} max|X_s 1|={q['resid']:.1e} ||X_s||={q['nXs']:.3f} ||X_a||={q['nXa']:.3f} ||X_0||={q['nX']:.3f} E_(n-1)E_n={q['low']:.1e} "
              f"max|E_n|={q['top']:.3f} max|psi|={q['psi']:.3f} sv(k3)={np.array2string(q['sv'], precision=1)} mean/(pi)={q['mean'] / np.pi:.4f} (-1/4)")
