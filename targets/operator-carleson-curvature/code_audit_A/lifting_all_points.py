# Curated by Paata Ivanisvili
"""Check of the short proof of (a) => (b) "at every point" (audit report, Section 3).

K_j = Bergman space of the disc D_j = D_{1/4}(a_j), norm^2 = int_{D_j} ||u||^2 d lambda, Z_j = multiplication by z,
D_* = (1 - Z Z^*)^{1/2}.  If Theta is the lifting of R f = (N_j^{1/2} f|D_j)_j, then for EVERY w in D_j
      N_j^{1/2} = e_w D_{*,j} Theta_j(w),      ||e_w D_{*,j}||^2 = (1-|w|^2) ||e_w||^2 <= 64 (1-|w|^2)   (w in D_{1/8}(a_j)).
Finite truncation: K_j is replaced by span of the first L vectors b_{a_j}^k-type basis, made invariant under Z_j^* (so the
compression of Z_j is a genuine contraction and e_w Z_j = w e_w is replaced by the exact statement for the Z_j^*-invariant span of
reproducing kernels at a finite cluster of points w_{j1..jm}).  Then the lifting is a finite Pick problem, solved exactly:
      e_{w} D_* Theta_j(w) = N_j^{1/2} at all cluster points simultaneously, ||Theta|| <= ||R||.
We verify: (1) solvability with norm ||R|| (Pick matrix >= 0), (2) the lower bound for Psi = (Theta, B Theta) at all cluster points."""
import numpy as np
rng = np.random.default_rng(11)


def phi(a, s):
    return (a + s) / (1 + np.conj(a) * s)


def psd_sqrt(X):
    w, U = np.linalg.eigh((X + X.conj().T) / 2)
    return (U * np.sqrt(np.maximum(w, 0))) @ U.conj().T


def bergman_kernel(a, z, w, R=.25):
    """reproducing kernel at (z,w) of analytic functions on D_R(a) with norm^2 = int |u|^2 (1-|z|^2)^{-2} dA (diagonal in b_a^k)."""
    bz, bw = (z - a) / (1 - np.conj(a) * z), (w - a) / (1 - np.conj(a) * w)
    x, g = np.polynomial.legendre.leggauss(80)
    t = R ** 2 * (x + 1) / 2
    gt = g * R ** 2 / 2
    s = 0
    for k in range(60):
        s = s + (bz * np.conj(bw)) ** k / np.sum(gt * t ** k / (1 - t) ** 2)
    return s


def run(n, J, m, rmax):
    a = np.sqrt(rng.uniform(0, rmax ** 2, J)) * np.exp(2j * np.pi * rng.uniform(size=J))
    W = [phi(a[j], .125 * np.sqrt(rng.uniform(size=m)) * np.exp(2j * np.pi * rng.uniform(size=m))) for j in range(J)]
    N = []
    for j in range(J):
        v = rng.normal(size=n) + 1j * rng.normal(size=n)
        N.append(np.outer(v, v.conj()))
    S = [psd_sqrt(x) for x in N]
    # E_{jp} : K_j -> C^n evaluation at w_{jp}; on the span of kernels, E_{jp} E_{jq}^* = k_j(w_jp,w_jq) I_n
    idx = [(j, p) for j in range(J) for p in range(m)]
    M = len(idx)
    z = np.array([W[j][p] for j, p in idx])
    k = np.zeros((M, M), complex)
    for i, (j, p) in enumerate(idx):
        for l, (jj, q) in enumerate(idx):
            if j == jj:
                k[i, l] = bergman_kernel(a[j], z[i], z[l])
    # tangential data: e_w D_* Theta_j(w) = c S_j.  (e_w D_*)(e_w' D_*)^* = (1 - w conj w') k(w,w')
    # Pick matrix: [ (1-w conj w')k(w,w') I - c^2 S_j S_j' ] / (1 - w conj w') = k(w,w') I - c^2 S_j S_j'/(1-w conj w')
    G = np.zeros((M * n, M * n), complex)
    Sz = np.zeros((M * n, M * n), complex)
    for i, (j, p) in enumerate(idx):
        for l, (jj, q) in enumerate(idx):
            G[i * n:(i + 1) * n, l * n:(l + 1) * n] = k[i, l] * np.eye(n)
            Sz[i * n:(i + 1) * n, l * n:(l + 1) * n] = S[j] @ S[jj] / (1 - z[i] * np.conj(z[l]))
    # largest c with G - c^2 Sz >= 0: c^2 = 1/lambda_max(G^{-1/2} Sz G^{-1/2}); this is 1/||R restricted||^2
    w, U = np.linalg.eigh(G)
    keep = w > 1e-10 * w[-1]
    T = U[:, keep] / np.sqrt(w[keep])
    normR2 = np.linalg.eigvalsh(T.conj().T @ Sz @ T)[-1]
    c = 1 / np.sqrt(normR2)
    # lurking isometry: rows [z_i R_i, F_i] V = [R_i, c S_i],  F_i F_l^* = (1 - z_i conj z_l) k(z_i,z_l)
    P = T_ = None
    Pm = G - c ** 2 * Sz
    wp, Up = np.linalg.eigh((Pm + Pm.conj().T) / 2)
    kp = wp > 1e-11 * w[-1]
    Rr = Up[:, kp] * np.sqrt(wp[kp])
    F2 = np.zeros((M, M), complex)
    for i in range(M):
        for l in range(M):
            F2[i, l] = (1 - z[i] * np.conj(z[l])) * k[i, l]
    wf, Uf = np.linalg.eigh((F2 + F2.conj().T) / 2)
    kf = wf > 1e-12 * wf[-1]
    Fs = np.kron(Uf[:, kf] * np.sqrt(wf[kf]), np.eye(n))          # rows F_i on the space D_* K (block by j)
    r, d = Rr.shape[1], Fs.shape[1]
    Zb = np.kron(np.diag(z), np.eye(n))
    X, Y = np.hstack([Zb @ Rr, Fs]), np.hstack([Rr, c * np.vstack([S[j] for j, p in idx])])
    V = np.linalg.lstsq(X, Y, rcond=1e-9)[0]
    A_, B_, C_, D_ = V[:r, :r], V[:r, r:], V[r:, :r], V[r:, r:]
    Theta = lambda s: D_ + s * C_ @ np.linalg.solve(np.eye(r) - s * A_, B_)
    err = max(np.abs(Fs[i * n:(i + 1) * n] @ Theta(z[i]) - c * S[idx[i][0]]).max() for i in range(M))
    sup = max(np.linalg.norm(Theta(np.exp(2j * np.pi * t / 360)), 2) for t in range(360))
    # lower bound for Theta_j(w)^*Theta_j(w) (all components together is what Psi uses here) and for Psi'
    h = 1e-5
    worst = np.inf
    for i, (j, p) in enumerate(idx):
        # Theta_j = projection of Theta to the block of K_j
        rows = np.array([idx[l][0] == j for l in range(M)])
        block = np.kron((Uf[:, kf] * np.sqrt(wf[kf])).conj().T[:, rows], np.eye(n))
        qb, _ = np.linalg.qr(block)
        Pj = qb @ qb.conj().T
        b = lambda s: (s - a[j]) / (1 - np.conj(a[j]) * s)
        dT = (Theta(z[i] + h) - Theta(z[i] - h)) / (2 * h)
        dbT = (b(z[i] + h) * Theta(z[i] + h) - b(z[i] - h) * Theta(z[i] - h)) / (2 * h)
        Mx = (Pj @ dT).conj().T @ (Pj @ dT) + (Pj @ dbT).conj().T @ (Pj @ dbT)
        lhs = c ** 2 * N[j]
        s2 = (1 - abs(z[i]) ** 2)
        v = np.linalg.eigh(lhs)[1][:, -1]
        worst = min(worst, (v.conj() @ Mx @ v).real * s2 ** 3 / (v.conj() @ lhs @ v).real)
    return normR2, err, sup, worst


print("n  J  cluster   ||R||^2     data error   sup||Theta||   min over all cluster points of (1-|w|^2)^3 <Psi'*Psi' v,v>/<N_j v,v>   (proof gives >= 1/132)")
for (n, J, m, rmax) in [(1, 3, 4, .6), (2, 4, 5, .7), (3, 5, 6, .8), (2, 6, 8, .85)]:
    a, b, s, w = run(n, J, m, rmax)
    print(f"{n}  {J}  {m:<3d}     {a:10.3e}   {b:.1e}      {s:.6f}       {w:.4f}")
