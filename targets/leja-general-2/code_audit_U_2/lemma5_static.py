# Curated by Paata Ivanisvili
# Hostile audit no. 2 of n162_U: static check of Lemma 5(a), (b) for the main clusters, for random and extreme states (lambda,S).
# g is replaced by the true minimal gain log P_0 - 0.5; margin = min over main clusters (not in Lambda_lambda minus S) of Upsilon - (g/2-1+|k|) has to be >= 0.
import numpy as np
rng = np.random.default_rng(5)
def layer(p):
    al = 2 / np.sqrt(p); b = np.cos(al / 2); th = np.pi * (np.arange(p) + .5) / p; t = 2 * np.arccos(b * np.cos(th)); return np.exp(1j * t), np.sin(th) / (p * np.sin(t / 2))
def run(p, P0, M, eps0, G, trials=400, descent=2.0):
    L, d = layer(p); X = 1 + P0 / p; r = X ** (np.arange(M) - M + 0.); D = np.abs(L[:, None] - L[None, :]); np.fill_diagonal(D, 1); logD = np.log(D)
    # logF[i,j] = log|1 - c/c'| for c in layer a, c' in layer b depends on a-b only
    F = {k: np.log(np.abs(1 - X ** k * L[:, None] / L[None, :])) for k in range(-M, M + 1) if k != 0}; g = np.log(P0) - 0.5
    beta = np.array([[-descent * l + sum(F[l - m][i].sum() for m in range(l)) for i in range(p)] for l in range(M)])
    worst = np.inf; ident = 0; ub = 0; lowq = np.inf
    for _ in range(trials):
        lam = rng.integers(M); kind = rng.integers(5)
        if kind == 0: S = np.zeros(p, bool)
        elif kind == 1: S = np.ones(p, bool); S[rng.integers(p)] = False
        elif kind == 2: S = rng.random(p) < rng.random()
        elif kind == 3: S = np.zeros(p, bool); a = rng.integers(p); S[(a + np.arange(rng.integers(1, p))) % p] = True
        else: S = np.zeros(p, bool); S[rng.integers(2)::2] = True
        if S.all(): S[rng.integers(p)] = False
        lu = logD[:, S].sum(1); mx = lu[~S].max(); y = -descent * lam - mx
        for l in range(M):
            Pi = sum(F[l - m].sum(1) for m in range(lam) if m != l); Pi = Pi + (F[l - lam][:, S].sum(1) if l != lam else 0)
            k = l - lam
            if l > lam: U = beta[l] - Pi - y; worst = min(worst, (U - (g / 2 - 1 + abs(k))).min()); lowq = min(lowq, (U - (g - descent) * k).min()); ub = max(ub, (U / (1 + k) ** 2).max())
            elif l == lam: U = beta[l] - Pi - lu - y; ident = max(ident, np.abs(U[~S] - (mx - lu[~S])).max()); V = U + np.log(10 * 8. ** G / (3 * eps0 * d)); worst = min(worst, (V[S] - (g / 2 - 1)).min()) if S.any() else worst
            else: U = beta[l] - Pi - logD.sum(1) - y + np.log(10 * 8. ** G / (3 * eps0 * d)); worst = min(worst, (U - (g / 2 - 1 + abs(k))).min())
    print(f"p={p} P0={P0} M={M} G={G} g={g:.2f}: identity error {ident:.1e}; min of Upsilon-(g/2-1+|k|) over the other main clusters {worst:.3f}; min of Upsilon-(g-2)k for k>=1 {lowq:.3f}; max Upsilon/(1+k)^2 {ub:.2f}")
for p, P0 in [(16, 2000), (32, 2000), (64, 2000), (128, 5000)]: run(p, P0, 6, 1e-3, 1)
for p, P0 in [(128, 60), (256, 60)]: run(p, P0, 6, 1e-3, 1)
