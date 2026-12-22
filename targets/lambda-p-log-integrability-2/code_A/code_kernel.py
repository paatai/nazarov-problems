# Curated by Paata Ivanisvili
# Check of the code-kernel identity and bound in NOTE.md, O2 (random linear code, r=18, k=13).
import numpy as np, math
rng = np.random.default_rng(7)
def random_linear_code(r, k):
    while True:
        G = rng.integers(0, 2, size=(k, r))
        A = G.copy(); rank = 0
        for c in range(r):
            piv = next((i for i in range(rank, k) if A[i, c]), None)
            if piv is None: continue
            A[[rank, piv]] = A[[piv, rank]]
            for i in range(k):
                if i != rank and A[i, c]: A[i] ^= A[rank]
            rank += 1
            if rank == k: break
        if rank == k: return G
def codewords(G):
    k = G.shape[0]
    msgs = ((np.arange(2**k)[:, None] >> np.arange(k)) & 1).astype(np.int64)
    return (msgs @ G) % 2
r, k = 18, 13
G = random_linear_code(r, k)
C = codewords(G)
wt = C.sum(1); dmin = wt[wt > 0].min()
# dual code: all w with C w = 0 mod 2
allw = ((np.arange(2**r)[:, None] >> np.arange(r)) & 1).astype(np.int64)
dual = allw[((G @ allw.T) % 2).sum(0) == 0]
rho = k / r
bound = 2 ** (r * (math.log2(4 / math.pi) - rho / 2))
vals, errs = [], []
for _ in range(200):
    z = np.exp(1j * rng.uniform(0, 2 * math.pi, r))
    f = np.exp(C @ np.log(z)).sum() / math.sqrt(len(C))
    prod = np.where(dual[:, :] == 0, 1 + z, 1 - z).prod(1).sum()
    g = math.sqrt(len(C)) * 2.0 ** (-r) * prod
    vals.append(abs(f)); errs.append(abs(f - g))
print("r,k,rate,dmin,|dual|:", r, k, round(rho, 3), dmin, len(dual), 2 ** (r - k))
print("max Poisson-identity error:", max(errs))
print("mean |f|:", np.mean(vals), " bound E|f| <=", bound, " median |f|:", np.median(vals))
print("L2 norm (Monte Carlo of |f|^2):", np.mean(np.square(vals)))
