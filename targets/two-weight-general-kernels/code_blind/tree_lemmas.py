# Curated by Paata Ivanisvili
# Numerical test of Lemmas 1, 2, 3 of the blind reconstruction N017 (evidence only, no proof depends on it).
# n = 1, polynomials of degree <= 1 with values in R^r, r x r matrix atoms at 2^L points of [0,1).
# For random and for strongly unbalanced measures the program computes the exact operator norms
#   A1 = sup sum G_{R+}(d_R)/|h|^2 (Lemma 1a: <= 4),  err = error in Lemma 1c and in (1.4),
#   A2 = sup sum beta_Q(g_Q)/|h|^2 with the Carleson constant K = 1 (Lemma 2),
#   A3 = sup sum alpha_R(y_R)/|h|^2 with the test constant K = 1 in (1.5) (Lemma 3).
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
n = 1
def psd(k, spread):
    a = rng.normal(size=(k, k)); q, _ = np.linalg.qr(a)
    return q @ np.diag(np.exp(-spread*rng.random(k))) @ q.T
def geig(a, b):  # largest generalized eigenvalue of a <= t b on range(b)
    w, v = np.linalg.eigh(b); keep = w > 1e-13*max(w.max(), 1e-300)
    p = v[:, keep]/np.sqrt(w[keep]); return np.linalg.eigvalsh(p.T @ a @ p).max()
def test(L, r, kind):
    N = 2**L; x = (np.arange(N)+.5)/N; k = 2*r
    if kind == 0: S = [psd(r, 3) for j in range(N)]
    elif kind == 1: S = [np.exp(-rng.exponential(6))*psd(r, 8) for j in range(N)]
    else:
        m = np.ones(N)
        for l in range(1, L+1):  # multiplicative cascade, very unbalanced
            f = np.exp(rng.normal(size=2**l)*2.0); m *= np.repeat(f, N//2**l)
        S = [m[j]/m.max()*psd(r, 6) for j in range(N)]
    S = [s+1e-10*np.eye(r)*np.trace(s) for s in S]
    V = [np.hstack([np.eye(r), (x[j]-.5)*np.eye(r)]) for j in range(N)]
    root = []
    for s in S:
        w, v = np.linalg.eigh(s); root.append(v @ np.diag(np.sqrt(np.maximum(w, 0))) @ v.T)
    # h_j = S_j^{-1/2} u_j, |h|^2 = |u|^2, V^T S h = V^T S^{1/2} u
    M = np.zeros((k, N*r))
    for j in range(N): M[:, j*r:(j+1)*r] = V[j].T @ root[j]
    cubes = [(l, i) for l in range(L+1) for i in range(2**l)]
    q, X, G, g, f, y, xm = {}, {}, {}, {}, {}, {}, {}
    for (l, i) in cubes:
        a, b = i*N//2**l, (i+1)*N//2**l
        q[l, i] = sum(V[j].T @ S[j] @ V[j] for j in range(a, b))
        z = np.zeros_like(M); z[:, a*r:b*r] = M[:, a*r:b*r]; xm[l, i] = z
        if l == 0: G[l, i] = q[l, i]; X[l, i] = z
        else: G[l, i] = q[l, i]+2.**(-2*n)*G[l-1, i//2]; X[l, i] = z+2.**(-2*n)*X[l-1, i//2]
        g[l, i] = np.linalg.solve(G[l, i], X[l, i])
        f[l, i] = np.linalg.pinv(q[l, i], rcond=1e-12, hermitian=True) @ z; y[l, i] = f[l, i]-g[l, i]
    A1 = np.zeros((N*r, N*r)); err = 0
    for (l, i) in cubes[1:]:
        d = g[l, i]-g[l-1, i//2]; A1 += d.T @ G[l-1, i//2] @ d
        e = xm[l, i]-q[l, i] @ g[l, i]-2.**(-2*n)*G[l-1, i//2] @ d
        err = max(err, np.abs(e).max()/np.abs(xm[l, i]).max())
    A1 = np.linalg.eigvalsh(A1).max()
    # Lemma 2
    beta = {c: psd(k, 10)*np.trace(q[c]) for c in cubes}
    # from the small cubes upwards: rescale the whole branch so that the Carleson condition holds with K = 1 and is often sharp
    B = {}
    for (l, i) in reversed(cubes):
        rhs = sum(2.**(-(2*n+1)*t)*q[l-t, i >> t] for t in range(l+1))
        beta[l, i] = beta[l, i]/geig(beta[l, i], rhs)*rng.random()
        B[l, i] = beta[l, i]+(B[l+1, 2*i]+B[l+1, 2*i+1] if l < L else 0); s = geig(B[l, i], rhs)
        if s > 1:
            B[l, i] = B[l, i]/s
            for (l1, i1) in cubes:
                if l1 >= l and i1 >> (l1-l) == i: beta[l1, i1] = beta[l1, i1]/s; B[l1, i1] = B[l1, i1]/s if (l1, i1) != (l, i) else B[l1, i1]
    K = 1.
    A2 = np.linalg.eigvalsh(sum(g[c].T @ beta[c] @ g[c] for c in cubes)).max()/K
    # Lemma 3: alpha_R = q_R^{1/2} (random psd <= 1) q_R^{1/2}
    alpha = {}
    for c in cubes:
        w, v = np.linalg.eigh(q[c]); h = v @ np.diag(np.sqrt(np.maximum(w, 0))) @ v.T
        t = psd(k, 6); alpha[c] = h @ (t/np.linalg.eigvalsh(t).max()) @ h*rng.choice([1., 1., .01])
    Lm = {c: np.eye(k)-np.linalg.solve(G[c], q[c]) for c in cubes}
    Bh = {}
    for (l, i) in reversed(cubes):
        inner = alpha[l, i]+(Bh[l+1, 2*i]+Bh[l+1, 2*i+1] if l < L else 0); Bh[l, i] = Lm[l, i].T @ inner @ Lm[l, i]
    K3 = max([geig(alpha[c], q[c]) for c in cubes]+[geig(Bh[c], q[c]) for c in cubes])
    A3 = np.linalg.eigvalsh(sum(y[c].T @ alpha[c] @ y[c] for c in cubes)).max()/K3
    return A1, err, A2, K, A3, K3
for r in (1, 2):
    for kind in (0, 1, 2):
        for L in (3, 5, 7):
            print('r=%d kind=%d L=%d  A1=%.3f err=%.1e  A2=%.3f (K=%.2g)  A3=%.3f (K3=%.2g)' % ((r, kind, L)+test(L, r, kind)))
