"""Gradient ascent over perfect dyadic operators (evidence only, no proof uses it).

T on 2^D leaves: at every inner node nu a 2x2 matrix M_nu with |entries| <= 1 (kernel constant 1);
(T f)(x) = sum_{nu contains x} [M_nu (avg_L f, avg_R f)]_{child of x}. T* has the transposed matrices.
V_nu(T) = min over f on nu with mean 1 of (E|f|^s)^{1/s} + (E|T_nu f|^s)^{1/s}  (T_nu: the part of T inside nu).
Maximised: log||T||_{2->2} - log max_nu max(V_nu(T), V_nu(T*)). For s = 2 bounded in D by the theorem of
Auscher-Hofmann-Muscalu-Tao-Thiele type; growth in D for s < 2 only would indicate a counterexample for (s,s)-systems.
usage: design_ascent.py s D steps restarts seed
"""
import sys, time
import numpy as np

s, D, steps, rest, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = np.random.default_rng(seed)
n = 2 ** D
nodes = [(j, i) for j in range(D) for i in range(2 ** j)]      # level j, index i
idx = {v: a for a, v in enumerate(nodes)}


def build(M):
    T = np.zeros((n, n))
    for a, (j, i) in enumerate(nodes):
        m = n >> j; h = m // 2; o = i * m
        L = slice(o, o + h); R = slice(o + h, o + m)
        w = 1.0 / h                                            # average over a child as a row of a matrix
        T[L, L] += M[a, 0, 0] * w; T[L, R] += M[a, 0, 1] * w
        T[R, L] += M[a, 1, 0] * w; T[R, R] += M[a, 1, 1] * w
    return T


def solve(Tn, s, it=40):
    # min (mean|f|^s)^{1/s} + (mean|Tn f|^s)^{1/s}, mean f = 1, by reweighted least squares with damping
    m = Tn.shape[0]
    f = np.ones(m)
    best = None
    for k in range(it):
        g = Tn @ f
        A = np.mean(np.abs(f) ** s) ** (1 / s); B = np.mean(np.abs(g) ** s) ** (1 / s)
        val = A + B
        if best is None or val < best[0] - 1e-9:
            best = (val, f.copy(), g.copy(), A, B)
        eps = 1e-6
        wf = np.maximum(np.abs(f), eps) ** (s - 2) * A ** (1 - s) / m
        wg = np.maximum(np.abs(g), eps) ** (s - 2) * max(B, 1e-9) ** (1 - s) / m
        H = np.diag(wf) + Tn.T @ (wg[:, None] * Tn) + 1e-12 * np.eye(m)
        x = np.linalg.solve(H, np.ones(m))
        fn = x / np.mean(x)
        t = 1.0 if s >= 2 else 1.0
        cand = f + t * (fn - f)
        for _ in range(12):
            g2 = Tn @ cand
            v2 = np.mean(np.abs(cand) ** s) ** (1 / s) + np.mean(np.abs(g2) ** s) ** (1 / s)
            if v2 < val - 1e-10:
                break
            t *= 0.5; cand = f + t * (fn - f)
        if val - v2 < 1e-9:
            break
        f = cand
    val, f, g, A, B = best
    # gradient of val with respect to Tn: u v^T with u = dB/dg, v = f
    u = np.abs(g) ** (s - 1) * np.sign(g) * max(B, 1e-12) ** (1 - s) / m
    return val, u, f


def objective(M, beta=8.0):
    T = build(M)
    U, S, Vt = np.linalg.svd(T)
    nT = S[0]
    vals = []; info = []
    for (j, i) in nodes:
        m = n >> j; o = i * m; sl = slice(o, o + m)
        info.append((j, i, sl)); vals.append(None)
    # inner parts: T_nu = T restricted to nu x nu minus the ancestor blocks, computed top-down
    inner = {}
    for a, (j, i) in enumerate(nodes):
        m = n >> j; o = i * m; sl = slice(o, o + m)
        if j == 0:
            inner[(j, i)] = T.copy()
        else:
            p = inner[(j - 1, i // 2)]; pm = n >> (j - 1); po = (i // 2) * pm
            sub = p[o - po:o - po + m, o - po:o - po + m].copy()
            a0 = idx[(j - 1, i // 2)]
            c = i % 2
            sub -= M[a0, c, c] * (1.0 / m)
            inner[(j, i)] = sub
    allv = []; grads = []
    for a, (j, i) in enumerate(nodes):
        for tr in (0, 1):
            Tn = inner[(j, i)] if tr == 0 else inner[(j, i)].T
            v, u, f = solve(Tn, s)
            allv.append(v); grads.append((j, i, tr, u, f))
    allv = np.array(allv); vmax = allv.max()
    w = np.exp(beta * (np.log(allv) - np.log(vmax))); w /= w.sum()
    soft = np.log(vmax) + np.log(np.exp(beta * (np.log(allv) - np.log(vmax))).sum()) / beta
    G = np.outer(U[:, 0], Vt[0]) / nT                          # d log||T|| / dT
    for wt, v, (j, i, tr, u, f) in zip(w, allv, grads):
        m = n >> j; o = i * m; sl = slice(o, o + m)
        g = np.outer(u, f) if tr == 0 else np.outer(f, u)
        G[sl, sl] -= wt / v * g
    # chain rule T -> M (inner parts depend only on nodes inside nu: handled because T_nu gets no gradient from ancestors)
    dM = np.zeros_like(M)
    for a, (j, i) in enumerate(nodes):
        m = n >> j; h = m // 2; o = i * m
        L = slice(o, o + h); R = slice(o + h, o + m); w1 = 1.0 / h
        # gradient contributions of nu' (descendants excluded): G already sums only the nodes nu' containing (x,y) as inner
        dM[a, 0, 0] = G[L, L].sum() * w1; dM[a, 0, 1] = G[L, R].sum() * w1
        dM[a, 1, 0] = G[R, L].sum() * w1; dM[a, 1, 1] = G[R, R].sum() * w1
    # correct for diagonal blocks: nodes nu' strictly below nu contribute to G[L,L] but do not see M_nu
    for a, (j, i) in enumerate(nodes):
        m = n >> j; h = m // 2; o = i * m
        for c in (0, 1):
            ch = (j + 1, 2 * i + c)
            blk = slice(o + c * h, o + (c + 1) * h)
            below = sum(wt / v * ((np.outer(u, f) if tr == 0 else np.outer(f, u)).sum())
                        for wt, v, (jj, ii, tr, u, f) in zip(w, allv, grads)
                        if jj >= j + 1 and (ii >> (jj - (j + 1))) == ch[1])
            dM[a, c, c] += below / h
    return np.log(nT) - soft, np.log(nT) - np.log(vmax), nT, vmax, dM


best_all = -9
t0 = time.time()
for r in range(rest):
    M = rng.uniform(-1, 1, size=(len(nodes), 2, 2))
    lr = 0.3; best = -9; Mb = None
    for k in range(steps):
        J, Jh, nT, vm, dM = objective(M)
        if Jh > best:
            best = Jh; Mb = (nT, vm)
        M = np.clip(M + lr * dM / (np.abs(dM).max() + 1e-12) * (0.3 if k > steps // 2 else 1), -1, 1)
    best_all = max(best_all, best)
    print(f's={s} D={D} restart {r}: best log-ratio {best:.4f} (||T||={Mb[0]:.2f}, maxV={Mb[1]:.2f}) t={time.time()-t0:.0f}s', flush=True)
print(f's={s} D={D} BEST {best_all:.4f}', flush=True)
