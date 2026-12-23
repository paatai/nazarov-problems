# Curated by Paata Ivanisvili
# Lemma 4.1.  For a given finite set Y', property (H) and double counting at ONE scale t give, for every admissible G,
#   avg G >= LB := max_t (1+t)/(32 C_t) * K^{-1} sum_{x in X_t} n_t(x)^{1/m},   C_t = max_y sum_{x in B(y,rho_t)} 1/n_t(x),
# with the TRUE multiplicity C_t of the set (no constant from the text).  LB is a proved lower bound for each set.
# The lemma (Steps 2-5) says that LB >= a_0' K^{1/m} max(1, avg l) with a_0' depending only on m.
# We print the smallest quotient over hostile sets, for growing K: it must not decrease to 0 as K grows.
import numpy as np, math
rng = np.random.default_rng(11)

def quotient(Y, m):
    K = len(Y)
    D = np.sqrt(((Y[:, None] - Y[None]) ** 2).sum(-1))
    rho0 = D.max() * 1.0000001
    off = ~np.eye(K, dtype=bool)
    avgl = np.log1p(rho0 / D[off]).mean()
    LB, t = 0.0, 0
    while True:
        B = D < rho0 * 2.0 ** (-t)
        n = B.sum(1)
        X = n >= max(2, math.exp(-t / 2) * K)
        if X.any():
            Ct = (B / n[None, :]).sum(1).max()
            LB = max(LB, (1 + t) / (32 * Ct) * (n[X] ** (1 / m)).sum() / K)
        if n.max() < 2 or t > 200:
            break
        t += 1
    return LB / (K ** (1 / m) * max(1.0, avgl)), avgl

def nested(K, m, e):
    """n(rho) ~ K rho^e : clusters around one point; e = 1/(2 log 2) is the threshold e^{-t/2} K."""
    r = ((np.arange(K) + 1) / K) ** (1 / e)
    v = rng.normal(size=(K, m)); v /= np.linalg.norm(v, axis=1)[:, None]
    return v * r[:, None]

def tree(K, m, ratio, br):
    """self-similar cloud: br children at each level, contraction ratio."""
    Y = np.zeros((K, m)); s = 1.0
    for lev in range(26):
        c = rng.random((br, m))
        Y += s * c[rng.integers(0, br, K)]
        s *= ratio
    return Y

for m in (2, 3, 5):
    row = []
    for K in (30, 100, 300, 1000, 1800):
        w = (1e9, None)
        fam = [("uniform", rng.random((K, m)))]
        for e in (0.1, 0.3, 0.5, 0.65, 0.7213, 0.75, 0.9, 1.5, 3):
            fam.append((f"nested {e}", nested(K, m, e)))
        for q in (0.5, 0.2, 0.05):
            for s in (1e-2, 1e-5, 1e-10):
                k1 = max(2, int(q * K))
                fam.append((f"cluster {q} {s}", np.vstack([rng.random((K - k1, m)), 0.5 + s * rng.random((k1, m))])))
        for ratio in (0.5, 0.2, 0.05):
            for br in (2, 3):
                fam.append((f"tree {ratio} {br}", tree(K, m, ratio, br)))
        for q in (2, 4, 16):
            c = rng.random((q, m))
            fam.append((f"{q} clusters", c[rng.integers(0, q, K)] + 1e-8 * rng.random((K, m))))
        for name, Y in fam:
            Y = np.unique(Y, axis=0)
            val, al = quotient(Y, m)
            if val < w[0]:
                w = (val, name, round(al, 1))
        row.append((K, round(w[0], 5), w[1], w[2]))
    print("m =", m, flush=True)
    for r in row:
        print("   K = %5d  min LB/(K^{1/m} max(1,avg l)) = %.5f   at %-20s avg l = %s" % r, flush=True)
