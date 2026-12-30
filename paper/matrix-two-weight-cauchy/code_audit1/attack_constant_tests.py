# Curated by Paata Ivanisvili
# Attack on Theorem 1.1 of matrix-two-weight-cauchy: maximise N/(t + t*) by a random hill climb over the positions (logarithms of the gaps) and the matrix weights.
# N = norm of T_1 from L^2(sigma) to L^2(w); t, t* = best constants in the tests on 1_I e, CONSTANT vectors e, all arcs I. n atoms for sigma, n for w, disjoint supports.
# Each best configuration is evaluated again: tests in 60 digits (no floor for small eigenvalues), N in double precision. Only this second value is reported as the result.
import numpy as np, mpmath as mp, sys, time
np.seterr(all='ignore'); mp.mp.dps = 60
r, n, seed, budget = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
g = np.random.default_rng(1000*r + 10*n + seed)
def tests(K, S, B):                                   # K[j,i] = 1/(xi_j - zeta_i), S[i] = sigma_i, B[j] with w_j = B_j B_j^*
    U = np.einsum('ji,jba,ibc->ijac', K, B.conj(), S)                       # B_j^* sigma_i / (xi_j - zeta_i)
    U2 = np.concatenate([U, U]).reshape(2*n, n*r, r); S2 = np.concatenate([S, S]); z = np.zeros
    cu = np.concatenate([z((1, n*r, r), complex), np.cumsum(U2, 0)]); cs = np.concatenate([z((1, r, r), complex), np.cumsum(S2, 0)])
    a, l = np.meshgrid(np.arange(n), np.arange(1, n + 1), indexing='ij'); a = a.ravel(); b = a + l.ravel()
    V = cu[b] - cu[a]; M = cs[b] - cs[a]; e, Q = np.linalg.eigh(M); e = np.maximum(e, 1e-10*e[:, -1:])
    W = np.einsum('kab,kbc->kac', V, Q/np.sqrt(e)[:, None, :]); G = np.einsum('kab,kac->kbc', W.conj(), W); return np.sqrt(np.linalg.eigvalsh(G)[:, -1].max())
def value(p):
    gaps, A, B = p; h = np.exp(gaps - gaps.max()); x = np.cumsum(h)/h.sum(); z = np.exp(2j*np.pi*x); s, w = z[pat], z[~pat]
    K = 1/(w[:, None] - s[None, :]); T = np.einsum('ji,jba,ibc->jaic', K, B.conj(), A).reshape(n*r, n*r)
    S = np.einsum('iab,icb->iac', A, A.conj()); W = np.einsum('iab,icb->iac', B, B.conj())
    v = np.linalg.norm(T, 2)/(tests(K, S, B) + tests(K.T.conj(), W, A)); return v if np.isfinite(v) else 0
def exact(p, pat):
    gaps, A, B = p; h = np.exp(gaps - gaps.max()); h = [mp.mpf(float(x)) for x in h]; tot = sum(h); x = []; a = mp.mpf(0)
    for y in h: a += y; x.append(mp.expjpi(2*a/tot))
    s = [x[i] for i in range(2*n) if pat[i]]; w = [x[i] for i in range(2*n) if not pat[i]]; M = lambda X: mp.matrix([[mp.mpc(complex(v)) for v in row] for row in X])
    A = [M(X) for X in A]; B = [M(X) for X in B]
    def t(s, A, w, B, conj):
        k = lambda j, i: 1/(w[j] - s[i]) if not conj else mp.conj(1/(s[i] - w[j]))
        S = [X*X.H for X in A]; W = [X*X.H for X in B]; best = mp.mpf(0); P = [[k(j, i)*S[i] for i in range(n)] for j in range(n)]
        for a in range(n):
            U = [mp.zeros(r) for _ in range(n)]; R = mp.zeros(r)
            for l in range(n):
                i = (a + l) % n; R += S[i]
                for j in range(n): U[j] += P[j][i]
                G = mp.zeros(r)
                for j in range(n): G += U[j].H*W[j]*U[j]
                L = mp.cholesky(R)**-1; H = L*G*L.H; H = (H + H.H)/2; e = mp.eighe(H, eigvals_only=True); best = max(best, max(e[q] for q in range(r)))
        return mp.sqrt(best)
    T = np.array([[complex((B[j].H*A[i])[u, v]/(w[j] - s[i])) for i in range(n) for v in range(r)] for j in range(n) for u in range(r)])
    return float(np.linalg.norm(T, 2)/(t(s, A, w, B, False) + t(w, B, s, A, True)))
def climb(p, pat_, end):
    global pat, steps
    pat = pat_; v = value(p); st = .5; fail = 0; c = lambda *s: g.normal(size=s) + 1j*g.normal(size=s)
    while st > 1e-3 and time.time() < end:
        q = [x.copy() for x in p]; k = g.integers(0, 4); m = g.random(n) < max(.15, 1.5/n)
        if k in (0, 3): mm = g.random(2*n) < max(.15, 1.5/n); q[0] = np.clip(q[0] + 2*st*g.normal(size=2*n)*mm, -9, 9)
        for t in (1, 2):
            if k in (t, 3): sc = np.linalg.norm(q[t], axis=(1, 2))[:, None, None]; q[t] = (q[t] + st*sc*c(n, r, r)/np.sqrt(2)/r*m[:, None, None])*np.exp(st*g.normal(size=(n, 1, 1))*m[:, None, None])
        u = value(q); steps += 1
        if u > v: p, v = q, u; st = min(1, st*1.3); fail = 0
        else:
            fail += 1
            if fail > 40: st *= .7; fail = 0
    return v, p
def start():
    pt = np.zeros(2*n, bool); pt[(np.arange(0, 2*n, 2) if g.random() < .5 else g.permutation(2*n)[:n])] = True; c = lambda *s: g.normal(size=s) + 1j*g.normal(size=s)
    return [g.normal(size=2*n)*g.uniform(0, 3)] + [c(n, r, r)*np.exp(g.normal(size=(n, 1, 1))*g.uniform(0, 2)) for _ in range(2)], pt
def search(end):
    best = 0; keep = None; k = 0
    while time.time() < end:
        p, pt = start(); v, p = climb(p, pt, end); k += 1
        if v > best: best, keep = v, (p, pt)
    return best, keep, k
R = r; steps = 0; t0 = time.time()
if len(sys.argv) < 6:                                # random starts
    best, keep, k = search(t0 + budget); print('r=%d n=%2d seed=%d: max N/(t+t*) = %.4f, evaluated again in 60 digits: %.4f  (%d starts, %d steps)' % (r, n, seed, best, exact(*keep), k, steps), flush=True)
else:                                                # start at the best scalar configuration, then let the matrices move
    r = 1; b1, k1, k = search(t0 + budget/3); e1 = exact(*k1); r = R; best = 0; j = 0; steps = 0; t1 = time.time()
    while time.time() < t1 + 2*budget/3:
        eta = [.05, .3, 1][j % 3]; j += 1; emb = lambda X: X*np.eye(r)*np.array([1] + [eta]*(r - 1)) + eta*np.abs(X)*(g.normal(size=(n, r, r)) + 1j*g.normal(size=(n, r, r)))/2
        v, p = climb([k1[0][0].copy(), emb(k1[0][1]), emb(k1[0][2])], k1[1], t1 + 2*budget/3)
        if v > best: best, keep = v, (p, k1[1])
    print('from the best scalar configuration, r=%d n=%2d seed=%d: scalar %.4f -> matrix %.4f, both in 60 digits  (%d starts, %d steps)' % (r, n, seed, e1, exact(*keep), j, steps), flush=True)
