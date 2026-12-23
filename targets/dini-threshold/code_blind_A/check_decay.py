# Curated by Paata Ivanisvili
# Numerical evidence only (not a proof) for Lemma 1(ii) of blind_reconstruction_A.md:
# for (Az)' = -(I-P0)z on (-1,1), |P0| <= gamma, the ratios
#   r1 = |z'|_{L2(-1/2,1/2)} / min_c |z-c|_{L2(-1,1)},   r2 = sup_{|t|<1/4}|z'| / min_c |z-c|_{L2(-1,1)}
# stay bounded uniformly in the self-adjoint matrix A (eigenvalues +-10^x, x uniform in [-3,3]).
import numpy as np

rng = np.random.default_rng(180)
xg, wg = np.polynomial.legendre.leggauss(400)


def nodes(a, b):
    return 0.5 * (b - a) * xg + 0.5 * (a + b), 0.5 * (b - a) * wg


# composite nodes, refined near the end points +-1 (boundary layers of the small modes)
edges = np.concatenate([-1 + np.array([0, 1e-4, 1e-3, 1e-2, 1e-1]), [-0.5, 0.5], 1 - np.array([1e-1, 1e-2, 1e-3, 1e-4, 0])])
T, W = [], []
for a, b in zip(edges[:-1], edges[1:]):
    t, w = nodes(a, b)
    T.append(t)
    W.append(w)
T, W = np.concatenate(T), np.concatenate(W)
Th, Wh = nodes(-0.5, 0.5)
Tq = np.linspace(-0.25, 0.25, 41)


def ratios(a, P0):
    n = len(a)
    B = (np.eye(n) - P0) / a[:, None]          # z' = -B z
    lam, V = np.linalg.eig(B)
    V = V / np.linalg.norm(V, axis=0)

    def val(t, der):
        s = np.where(lam.real > 0, -1.0, 1.0)  # normalise at the end where the mode enters
        e = np.exp(-lam[None, :] * (t[:, None] - s[None, :]))
        c = (-lam[None, :]) if der else 1.0
        return np.einsum("ij,tj->tij", V, e * c)  # (time, component, mode)

    Z = val(T, False)
    mean = np.einsum("t,tij->ij", W, Z) / 2.0
    Zc = ((Z - mean) * np.sqrt(W)[:, None, None]).reshape(-1, n)
    sc = np.linalg.norm(Zc, axis=0)
    R = np.linalg.qr(Zc / sc, mode="r")
    if np.linalg.cond(R) > 1e9:
        return None
    Rinv = np.linalg.inv(R)
    D = (val(Th, True) * np.sqrt(Wh)[:, None, None]).reshape(-1, n) / sc
    r1 = np.linalg.norm(D @ Rinv, 2)
    Dq = val(Tq, True) / sc
    r2 = max(np.linalg.norm(Dq[k] @ Rinv, 2) for k in range(len(Tq)))
    return r1, r2


for gamma in (0.0, 0.5, 0.9, 0.99):
    best = np.zeros(2)
    used = 0
    for trial in range(1500):
        n = int(rng.integers(1, 7))
        a = rng.choice([-1.0, 1.0], n) * 10 ** rng.uniform(-3, 3, n)
        if trial % 3 == 0:
            a = np.abs(a)
        if trial % 2 == 0:                      # sparse/off-diagonal structure, as in P5(b)
            M = np.triu(rng.normal(size=(n, n)), 1)
            if n == 1:
                M = np.array([[1.0]])
        else:
            M = rng.normal(size=(n, n))
        P0 = gamma * M / np.linalg.norm(M, 2)
        r = ratios(a, P0)
        if r is None:
            continue
        used += 1
        best = np.maximum(best, r)
    print(f"gamma={gamma}: {used} matrices, max r1 = {best[0]:.3f}, max r2 = {best[1]:.3f}")
