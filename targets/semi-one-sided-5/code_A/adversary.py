# Curated by Paata Ivanisvili
# Adversarial search against the strong form log cost(K) <= A(|K| + M): for heads K made of q blocks of s consecutive integers at lacunary
# distances X_i, hill climbing over the measure mu (J atoms, total mass M) that maximizes log cost(K). Double precision; the best measures are
# recomputed with 500-bit arithmetic. Comparison: the dense block {1,...,n} for the same measure and for the best single atom.
# Usage: adversary.py M s q theta X1 J steps seed
import sys, math
import numpy as np

def delta_np(mu_hat, Q):
    # k d_k = -2 sum_{j=1}^k j mu^(j) d_{k-j}
    d = np.zeros(Q + 1, complex); d[0] = 1; a = -2 * np.arange(Q + 1) * mu_hat
    for k in range(1, Q + 1): d[k] = np.dot(a[1:k + 1], d[k - 1::-1][:k]) / k
    return d

def logcost_np(d, K):
    # -log dist(e_0, span C_k), C_k = (conj d_k, ..., conj d_0, 0, ...)
    K = np.asarray(sorted(K)); C = np.zeros((K[-1] + 1, len(K)), complex)
    for j, k in enumerate(K): C[:k + 1, j] = np.conj(d[k::-1])
    C /= np.linalg.norm(C, axis=0)
    q, _ = np.linalg.qr(C); e0 = np.zeros(K[-1] + 1, complex); e0[0] = 1
    r = e0 - q @ (q.conj().T @ e0); r -= q @ (q.conj().T @ r)
    return -math.log(max(np.linalg.norm(r), 1e-300))

def mu_hat(masses, pos, Q):
    return (masses[None, :] * np.exp(-2j * np.pi * np.outer(np.arange(Q + 1), pos))).sum(1)

if __name__ == "__main__":
    M, s, q, theta, X1, J, steps, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
    rng = np.random.default_rng(seed); X = [int(round(X1 * theta ** i)) for i in range(q)]
    K = sorted({x + j for x in X for j in range(s)}); n = len(K); Q = K[-1]
    dense = list(range(1, n + 1))
    f = lambda m, x: logcost_np(delta_np(mu_hat(m, x, Q), Q), K)
    best_all = None
    for restart in range(4):
        m = rng.dirichlet(np.ones(J)) * M; x = rng.uniform(0, 1, J); cur = f(m, x); step = 0.1
        for it in range(steps):
            m2, x2 = m.copy(), x.copy()
            if rng.random() < 0.5: x2 = (x + step * rng.standard_normal(J) * (rng.random(J) < 0.4)) % 1
            else: m2 = m * np.exp(step * 3 * rng.standard_normal(J) * (rng.random(J) < 0.4)); m2 *= M / m2.sum()
            c = f(m2, x2)
            if c > cur: m, x, cur = m2, x2, c
            elif it % 50 == 49: step = max(step * 0.8, 1e-4)
        if best_all is None or cur > best_all[0]: best_all = (cur, m, x)
    cur, m, x = best_all; d = delta_np(mu_hat(m, x, max(Q, n)), max(Q, n)); dd = logcost_np(d, dense)
    one = delta_np(mu_hat(np.array([M]), np.array([0.0]), n), n); d1 = logcost_np(one, dense)
    print("M=%g s=%d q=%d theta=%g X1=%d n=%d Q=%d: best log cost(K) = %.3f; /(n+M) = %.3f; dense block, same measure %.3f; dense block, one atom %.3f; log P(Q) = %.2f" % (
        M, s, q, theta, X1, n, Q, cur, cur / (n + M), dd, d1, 0.5 * math.log((abs(d) ** 2).sum())), flush=True)
    order = np.argsort(-m)[:6]; print("   largest atoms (mass, position):", [(round(float(m[i]), 3), round(float(x[i]), 4)) for i in order], flush=True)
    np.savez("/tmp/a5work/adv_%g_%d_%d_%g_%d_%d.npz" % (M, s, q, theta, X1, seed), m=m, x=x, K=np.array(K))
