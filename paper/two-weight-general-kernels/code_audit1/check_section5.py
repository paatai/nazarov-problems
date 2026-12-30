# Curated by Paata Ivanisvili
# Attempt to refute Lemmas 5.1, 5.3, 5.4 and (5.11) for n = 1, r = 1 (affine functions, binary tree of depth M, P_0 = X_0, one atom of mu
# in each leaf or none). Polynomials on a node P are written in the local coordinates 1, (z - c_P)/l(P).
# Printed: the best constants (largest eigenvalues of quadratic forms in phi); they must stay bounded when the depth grows.
import numpy as np
rng = np.random.default_rng(7)
EPS = 1e-10
def root(b):                                     # R with R^T b R = 1 on ran b
    w, U = np.linalg.eigh((b + b.T)/2); k = w > EPS*w.max(); return U[:, k]/np.sqrt(w[k])
def gen(a, b):                                   # largest t with a <= t b on ran b
    R = root(b); return np.linalg.eigvalsh(R.T @ a @ R).max()
def sample(M, spread, singular):
    N = 2**M
    while True:
        z = (np.arange(N) + .1 + .8*rng.random(N))/N; mu = np.exp(spread*rng.normal(size=N))
        if singular: mu *= z**(-spread)          # masses that grow towards one point
        mu[rng.random(N) < .2] = 0
        if (mu > 0).sum() >= 2: return z, mu/mu.sum()
def constants(M, spread, singular):
    z, mu = sample(M, spread, singular); N = len(z); s = np.sqrt(mu)          # psi = s phi has the norm of phi in L^2(mu)
    nodes = [(j, q) for j in range(M + 1) for q in range(2**j)]
    kids = lambda P: [(P[0] + 1, 2*P[1]), (P[0] + 1, 2*P[1] + 1)] if P[0] < M else []
    H, m, A, Y, g, d, y = {}, {}, {}, {}, {}, {}, {}; contraction = 0.
    for P in nodes:
        j, q = P; I = slice(q*N >> j, (q + 1)*N >> j); V = np.stack([np.ones(N >> j), z[I]*2**j - q - .5])
        H[P] = (V*mu[I]) @ V.T; F = np.zeros((2, N)); F[:, I] = V*s[I]
        if j == 0: mp, gp = np.zeros((2, 2)), np.zeros((2, N))
        else:
            Q = (j - 1, q//2); A[P] = np.array([[1, .25 if q % 2 else -.25], [0, .5]])       # coefficients on Q -> coefficients on P
            Ai = np.linalg.inv(A[P]); mp, gp = Ai.T @ m[Q] @ Ai/4, A[P] @ g[Q]
        m[P] = H[P] + mp; g[P] = np.linalg.solve(m[P], F + mp @ gp); Y[P] = np.linalg.solve(m[P], mp); d[P] = g[P] - gp
        if H[P].any():
            R = root(H[P]); y[P] = Y[P] @ (R @ R.T @ F - gp); contraction = max(contraction, gen(Y[P].T @ H[P] @ Y[P], H[P]))
    top = lambda L, x: np.linalg.eigvalsh(sum(x[P].T @ L[P] @ x[P] for P in L)).max()
    def psd(): v = rng.normal(size=(2, rng.integers(1, 3))); v = v @ v.T; return v/np.linalg.eigvalsh(v).max()*rng.random()**3
    c51 = top(m, d)
    b, Lam, L = {}, {}, {}                       # Lemma 5.3: b = right side of (5.9) with B = 1
    for P in nodes:
        b[P] = H[P].copy()
        if P[0]: Ai = np.linalg.inv(A[P]); b[P] += Ai.T @ b[(P[0] - 1, P[1]//2)] @ Ai/8
        w, U = np.linalg.eigh(b[P]); r = U*np.sqrt(np.maximum(w, 0)) @ U.T; Lam[P] = r @ psd() @ r
    for P in reversed(nodes): L[P] = Lam[P] + sum(A[C].T @ L[C] @ A[C] for C in kids(P))
    c53 = top(Lam, g)/max(gen(L[P], b[P]) for P in nodes)
    Lam, L = {}, {}                              # Lemma 5.4: Lambda_P[Y_P c] <= mu^(P)[c]
    for P in nodes[1:]:
        if H[P].any():
            w, U = np.linalg.eigh(H[P]); r = U*np.sqrt(np.where(w > EPS*w.max(), w, 0)) @ U.T; Yi = np.linalg.inv(Y[P]); Lam[P] = Yi.T @ r @ psd() @ r @ Yi
    for P in reversed(nodes):
        L[P] = Y[P].T @ (Lam.get(P, np.zeros((2, 2))) + sum(A[C].T @ L[C] @ A[C] for C in kids(P))) @ Y[P]
    c54 = top(Lam, y)/max(gen(L[P], H[P]) for P in nodes if H[P].any() and P[0])
    return c51, contraction, c53, c54
if __name__ == '__main__':
    print('depth  samples  Lemma 5.1  (5.11)     Lemma 5.3  Lemma 5.4')
    for M in range(2, 9):
        S = np.array([constants(M, sp, k) for _ in range(100 if M < 7 else 20) for sp in (.3, 1., 2.) for k in (0, 1)])
        print('%3d   %5d     %.6f   %.6f   %.4f     %.4f' % (M, len(S), *S.max(0)))
