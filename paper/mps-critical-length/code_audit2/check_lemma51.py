# Curated by Paata Ivanisvili
# Independent numerical test of Lemma 5.1 (floating point, evidence only): the functions P_lambda built from Q(xi) are biorthogonal on Lambda_0,
# and sup_y (1+(y-lambda)^2)|P_lambda(y)| does not grow with the number of points, for random sets that satisfy (1.5) with theta = 0.
import numpy as np
rng = np.random.default_rng(4)
def random_set(N, K, eta, tiny):
    """runs of integers (possibly with holes) alternating with blocks outside Z; in a block every K+1 consecutive elements have span >= K+eta"""
    L = []; x = 0
    while len(L) < N:
        for _ in range(rng.integers(0, 7)): L.append(float(x)); x += 1 + rng.integers(0, 3) * (rng.random() < .3)
        base = (L[-1] if L else x) ; b = rng.integers(1, 4 * K + 2); y = base + 1 + rng.choice([tiny, rng.random()]); blk = [y]
        for _ in range(b - 1):
            g = 1 + rng.choice([0, 1e-3, rng.random() * .3])
            if len(blk) >= K: g = max(g, blk[-K] + K + eta - blk[-1])                 # span of K+1 consecutive elements
            blk.append(blk[-1] + g)
        blk = [z if abs(z - round(z)) > 1e-12 else z + tiny for z in blk]
        L += blk; x = int(np.floor(L[-1])) + 2
    L = np.array(L); assert np.diff(L).min() >= 1 - 1e-9; return L
def build(L):
    isint = np.abs(L - np.round(L)) < 1e-12; S = L[~isint]; fl = np.floor(S).astype(int); cl = np.split(np.arange(len(S)), np.nonzero(np.diff(fl) > 1)[0] + 1)
    poles, z = [], []
    for c in cl: phi = fl[c[-1]] + 1; poles += list(fl[c]) + [phi]; z.append(phi - (S[c] - fl[c]).sum() + 1j)
    assert len(set(poles)) == len(poles) and not set(poles) & set(np.round(L[isint]).astype(int)); return S, np.array(poles, float), np.array(z), cl
def logP(y, S, poles, z, k, zk):
    """log|P_lambda(y)| up to the factor 1/Q'(lambda), evaluated away from poles"""
    y = np.asarray(y, float)[:, None]; oth = np.delete(S, k); zz = np.delete(z, zk)
    return np.log(np.abs(np.sin(np.pi * y[:, 0]))) + np.log(np.abs(y - oth)).sum(1) + np.log(np.abs(y - zz)).sum(1) - np.log(np.abs(y - poles)).sum(1)
for K, eta in ((1, 1.0), (1, .5), (2, .5), (3, .34)):
    out = []
    for N in (40, 160, 640):
        w = 0
        for tiny in (1e-6, .02):
            L = random_set(N, K, eta, tiny); S, poles, z, cl = build(L)
            for k in rng.choice(len(S), 12, replace=False):
                zk = next(i for i, c in enumerate(cl) if k in c); lam = S[k]
                y = np.concatenate([lam + np.linspace(-60, 60, 4001) + 1.234567e-4, np.linspace(L[0] - 50, L[-1] + 50, 3000) + 1.234567e-4, [lam + 1e-7]])
                v = logP(y, S, poles, z, k, zk); w = max(w, np.exp((v - v[-1]) + np.log(1 + (y - lam) ** 2)).max())
        out.append((N, round(float(w), 1)))
    print(f"K={K} eta={eta}: largest (1+(y-lambda)^2)|P_lambda(y)| for N points: {out}")
