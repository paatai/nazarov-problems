"""Paper audit 2: algebraic checks of Lemma 3.1 / Proposition A and of the inequalities in the proofs of
Theorems B, C and Proposition 7.1. Evidence only; written independently of code/.

(1) Remark 3.3(a): for an atomic measure with a gap, the pairing <R(f_k mu), 1>_mu computed from the
    definition (1.1) (pairing with a cut-off psi plus the far integral) equals -E/2 - N, entry by entry.
    Atomic measures are not nice; this checks only signs and factors. Diagonal terms are 0 (H(x,x) = 0).
(2) Kernel facts: sup_{|h|=1} |D^2K(w)[h,h]| = s(s+1)|w|^{-s-2}; tr(P DK(w)) >= (k-s-1)|w|^{-s-1}.
(3) Proof of Theorem C on random far fields (atoms with |x-p| >= rho2): tr(A P) >= (k-s-1)(2/3)^{s+1} I,
    |q(y)| <= s(s+1)2^{s+1}(I/rho2)|y-m|^2, |G(y)| <= s 2^{s+1} I |y-m|, tr(Y A M) = tr(A P).
(4) Proposition 7.1: |psi(x)-psi(y)| * ||x-m|^2-|y-m|^2| <= 9|x-y|^2 whenever |m-p| <= 2 rho.
"""
import numpy as np

rng = np.random.default_rng(20261208)


def Kv(z, s):
    n = np.linalg.norm(z, axis=-1, keepdims=True)
    return z / n ** (s + 1)


def DK(w, s):
    n = np.linalg.norm(w)
    u = w / n
    return n ** (-s - 1) * (np.eye(len(w)) - (s + 1) * np.outer(u, u))


def tent(x, p, r0, r1):
    """1 on |x-p| <= r0, 0 on |x-p| >= r1, linear in between."""
    t = np.linalg.norm(x - p, axis=-1)
    return np.clip((r1 - t) / (r1 - r0), 0.0, 1.0)


# ---------- (1) pairing from the definition versus -E/2 - N ----------
def check_pairing(d, s, ncl=30, nfar=50, rho1=1.0, rho2=3.0):
    p = rng.normal(size=d)
    dirs = rng.normal(size=(ncl, d)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    C = p + dirs * (rho1 * rng.random(ncl) ** (1 / d))[:, None]
    dirs = rng.normal(size=(nfar, d)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    F = p + dirs * (rho2 * (1 + 4 * rng.random(nfar)))[:, None]
    X = np.vstack([C, F]); w = np.concatenate([rng.random(ncl) + 0.5, rng.random(nfar) + 0.5])
    inC = np.arange(len(X)) < ncl
    m = (w[inC, None] * X[inC]).sum(0) / w[inC].sum()
    eps = (rho2 - rho1) / 3
    th1 = tent(X, p, rho1, rho1 + eps)                       # test cut-off theta_1
    results = []
    for (r0, r1) in [(rho1 + 2 * eps, rho2), (rho1 + 1.5 * eps, rho1 + 2.5 * eps)]:   # two admissible psi
        psi = tent(X, p, r0, r1)
        P = np.zeros((d, d))                                 # P[j,k] = j-th comp. of <R(f_k mu),1>
        diff = X[:, None, :] - X[None, :, :]
        nrm = np.linalg.norm(diff, axis=-1); np.fill_diagonal(nrm, 1.0)
        Kxy = diff / nrm[..., None] ** (s + 1)
        for k in range(d):
            f = (X[:, k] - m[k]) * th1
            H = 0.5 * (f[None, :] * psi[:, None] - psi[None, :] * f[:, None])   # H(x_i, y_j)
            np.fill_diagonal(H, 0.0)
            pair = np.einsum('ijc,ij,i,j->c', Kxy, H, w, w)
            Rf = np.einsum('ijc,j,j->ic', Kxy * (1 - np.eye(len(X)))[..., None], f, w)   # R(f mu)(x_i)
            far = np.einsum('ic,i,i->c', Rf, 1 - psi, w)
            P[:, k] = pair + far
    # -E/2 - N directly
        Cw = w[inC]
        dC = C[:, None, :] - C[None, :, :]
        nC = np.linalg.norm(dC, axis=-1); np.fill_diagonal(nC, np.inf)
        Emat = np.einsum('ija,ijb,ij,i,j->ab', dC, dC, nC ** (-s - 1), Cw, Cw)
        G = (Kv(C[:, None, :] - F[None, :, :], s) - Kv(m[None, None, :] - F[None, :, :], s))
        G = np.einsum('ijc,j->ic', G, w[~inC])
        N = np.einsum('ia,ib,i->ab', G, C - m, Cw)
        results.append(np.abs(P - (-0.5 * Emat - N)).max() / np.abs(Emat).max())
    return max(results), np.abs(N - N.T).max() / np.abs(N).max()


print("(1) pairing from definition (1.1), two cut-offs psi, versus -E/2 - N (relative max error):")
for (d, s) in [(3, 1.0), (3, 1.5), (4, 2.0), (5, 2.7), (7, 4.2)]:
    err, asym = check_pairing(d, s)
    print("    d=%d s=%.1f: %.2e   (N is not symmetric for a non-reflectionless measure: %.2e)" % (d, s, err, asym))

# ---------- (2) kernel facts ----------
worst2, worst3 = 0.0, np.inf
for _ in range(3000):
    d = rng.integers(2, 8); s = 1 + (d - 1) * rng.random() if d > 1 else 1.0
    w = rng.normal(size=d) * np.exp(rng.normal())
    h = rng.normal(size=d); h /= np.linalg.norm(h)
    nw = np.linalg.norm(w)
    wh = w @ h
    D2 = -(s + 1) * nw ** (-s - 3) * (2 * wh * h + w - (s + 3) * wh ** 2 / nw ** 2 * w)
    worst2 = max(worst2, np.linalg.norm(D2) / (s * (s + 1) * nw ** (-s - 2)))
    k = rng.integers(1, d + 1)
    Q, _ = np.linalg.qr(rng.normal(size=(d, k)))
    Pk = Q @ Q.T
    worst3 = min(worst3, (np.trace(Pk @ DK(w, s)) - (k - s - 1) * nw ** (-s - 1)) * nw ** (s + 1))
# the supremum in (K2) is attained at h parallel to w (value s(s+1)) for s >= 1
print("(2) max |D2K[h,h]|/(s(s+1)|w|^(-s-2)) over random samples = %.6f (<= 1); "
      "min slack in (K3) = %.2e (>= 0 up to rounding)" % (worst2, worst3))

# ---------- (3) proof of Theorem C on random far fields ----------
worst_tr, worst_q, worst_G, worst_cyc = np.inf, 0.0, 0.0, 0.0
for _ in range(400):
    d = int(rng.integers(3, 8)); s = 1 + (d - 2) * rng.random()   # s in [1, d-1)
    rho1 = 1.0; rho2 = 2 + 30 * rng.random(); p = np.zeros(d)
    nfar = 40
    dirs = rng.normal(size=(nfar, d)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    F = dirs * (rho2 * np.exp(2 * rng.random(nfar)))[:, None]
    wf = rng.random(nfar)
    ncl = 25
    dirs = rng.normal(size=(ncl, d)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    C = dirs * rng.random(ncl)[:, None] ** 0.3 * rho1
    wc = rng.random(ncl) + 0.1
    m = (wc[:, None] * C).sum(0) / wc.sum()
    I = (wf * np.linalg.norm(F - p, axis=1) ** (-s - 1)).sum()
    A = sum(wf[j] * DK(m - F[j], s) for j in range(nfar))
    M = np.einsum('ia,ib,i->ab', C - m, C - m, wc)
    lam, V = np.linalg.eigh(M); lam, V = lam[::-1], V[:, ::-1]
    for k in range(int(np.floor(s + 1)) + 1, d + 1):
        if k <= s + 1:
            continue
        Pk = V[:, :k] @ V[:, :k].T
        worst_tr = min(worst_tr, np.trace(A @ Pk) / ((k - s - 1) * (2 / 3) ** (s + 1) * I))
        Y = V[:, :k] @ np.diag(1 / lam[:k]) @ V[:, :k].T
        worst_cyc = max(worst_cyc, abs(np.trace(Y @ A @ M) - np.trace(A @ Pk)) / abs(np.trace(A @ Pk)))
    for i in range(ncl):
        y = C[i]
        G = (wf[:, None] * (Kv(y - F, s) - Kv(m - F, s))).sum(0)
        qy = G - A @ (y - m)
        r = np.linalg.norm(y - m)
        if r > 1e-9:
            worst_q = max(worst_q, np.linalg.norm(qy) / (s * (s + 1) * 2 ** (s + 1) * I / rho2 * r ** 2))
            worst_G = max(worst_G, np.linalg.norm(G) / (s * 2 ** (s + 1) * I * r))
print("(3) Theorem C on random far fields: min tr(AP)/((k-s-1)(2/3)^(s+1) I) = %.3f (>= 1); "
      "max |q|/bound = %.3f (<= 1); max |G|/bound = %.3f (<= 1); tr(YAM) vs tr(AP) rel. err %.1e"
      % (worst_tr, worst_q, worst_G, worst_cyc))

# ---------- (4) the bound 9|x-y|^2 in the proof of Proposition 7.1 ----------
def ratio(x, y, m, p, rho=1.0):
    px = np.clip(2 - np.linalg.norm(x - p) / rho, 0, 1); py = np.clip(2 - np.linalg.norm(y - p) / rho, 0, 1)
    a2 = np.sum((x - m) ** 2); b2 = np.sum((y - m) ** 2); dxy = np.sum((x - y) ** 2)
    return abs(px - py) * abs(a2 - b2) / dxy if dxy > 0 else 0.0


best = 0.0
for _ in range(200000):
    d = 3; p = np.zeros(d)
    m = rng.normal(size=d); m *= 2 * rng.random() ** (1 / 3) / np.linalg.norm(m)
    x = rng.normal(size=d) * 2.5; y = x + rng.normal(size=d) * np.exp(rng.normal())
    best = max(best, ratio(x, y, m, p))
x0 = None
for _ in range(20000):   # simple hill climbing from random starts
    m = rng.normal(size=3); m *= 2 / np.linalg.norm(m)
    x = rng.normal(size=3) * 2; y = rng.normal(size=3) * 2
    cur = ratio(x, y, m, np.zeros(3))
    for it in range(60):
        x2, y2 = x + 0.05 * rng.normal(size=3), y + 0.05 * rng.normal(size=3)
        m2 = m + 0.05 * rng.normal(size=3)
        if np.linalg.norm(m2) > 2:
            m2 *= 2 / np.linalg.norm(m2)
        r = ratio(x2, y2, m2, np.zeros(3))
        if r > cur:
            x, y, m, cur = x2, y2, m2, r
    best = max(best, cur)
print("(4) largest ratio |psi(x)-psi(y)| ||x-m|^2-|y-m|^2| / |x-y|^2 found: %.3f (<= 9)" % best)
