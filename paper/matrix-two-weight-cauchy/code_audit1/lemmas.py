# Curated by Paata Ivanisvili
# Attempts to refute Lemma 5.1, Lemma 6.1, Lemma 7.1 and the identity (8.6) of matrix-two-weight-cauchy (paper audit 1).
# Dyadic tree of depth n; sigma = random positive semidefinite matrices on the leaves; every bound is tested as an operator norm (sup over all f).
import numpy as np, itertools
rng = np.random.default_rng(13)
def psd(d, kind):
    if kind == 0: return np.zeros((d, d), complex)
    k = rng.integers(1, d + 1); A = rng.normal(size=(d, k)) + 1j*rng.normal(size=(d, k)); return (A @ A.conj().T)*10.0**rng.uniform(-3, 1)
def tree(n): return [(j, k) for j in range(n + 1) for k in range(2**j)]
def anc(Q, S=(0, 0)):                       # arcs P with Q <= P <= S, starting with Q
    out = []; j, k = Q
    while j >= S[0]: out.append((j, k)); j -= 1; k //= 2
    return out
def inside(R, Q): return R[0] >= Q[0] and (R[1] >> (R[0] - Q[0])) == Q[1]
def msqrt(H):
    w, U = np.linalg.eigh(H); return (U*np.sqrt(np.clip(w, 0, None))) @ U.conj().T
def setup(n, d):
    leaves = [(n, k) for k in range(2**n)]
    while True:
        s = {L: psd(d, rng.integers(0, 4)) for L in leaves}
        for j in range(n - 1, -1, -1):
            for k in range(2**j): s[(j, k)] = s[(j + 1, 2*k)] + s[(j + 1, 2*k + 1)]
        if np.linalg.eigvalsh(s[(0, 0)])[0] > 1e-6: break
    M = {}
    for Q in tree(n): M[Q] = s[Q] + (M[(Q[0] - 1, Q[1]//2)]/4 if Q[0] else 0)
    # f in L^2(sigma): f = sigma(L)^{+1/2} h_L; mu_Q = sum sigma(L)^{1/2} h_L; coordinates h in C^{d 2^n}
    rt = {L: msqrt(s[L]) for L in leaves}
    mu = {}
    for Q in tree(n):
        B = np.zeros((d, d*2**n), complex)
        for L in leaves:
            if inside(L, Q): B[:, d*L[1]:d*L[1] + d] = rt[L]
        mu[Q] = B
    return s, M, mu
def zav(S, M, mu, n):                       # S-averages as matrices acting on h
    z = {}
    for Q in tree(n):
        if inside(Q, S):
            u = sum(4.0**-(Q[0] - P[0])*mu[P] for P in anc(Q, S)); z[Q] = np.linalg.solve(M[Q], u)
    return z
nrm2 = lambda rows: np.linalg.norm(np.vstack(rows), 2)**2
w1 = w2 = w3 = 0; idmax = 0
for trial in range(60):
    n = int(rng.integers(2, 5)); d = int(rng.integers(1, 4)); s, M, mu = setup(n, d); T0 = (0, 0)
    S = T0 if rng.random() < .5 else (1, int(rng.integers(0, 2)))
    z = zav(S, M, mu, n); par = lambda Q: (Q[0] - 1, Q[1]//2)
    dl = {Q: z[Q] - (z[par(Q)] if Q != S else 0) for Q in z}
    w1 = max(w1, nrm2([msqrt(M[Q]) @ dl[Q] for Q in z]))
    # Lemma 5.1 (ii): random sparse L_Q, K computed only over the Q with L_Q != 0
    L = {Q: (rng.normal(size=(1, d)) + 1j*rng.normal(size=(1, d)))*10.0**rng.uniform(-2, 1) for Q in z if rng.random() < .5}
    if L:
        SS = {Q: sum((L[R].conj().T @ L[R] for R in L if inside(R, Q)), np.zeros((d, d), complex)) for Q in z}
        K = max(np.linalg.eigvals(np.linalg.solve(M[Q], sum(4.0**-(Q[0] - P[0])*SS[P] for P in anc(Q, S)))).real.max() for Q in L)
        w2 = max(w2, nrm2([L[Q] @ z[Q] for Q in L])/(8*K*d*d))
    # Lemma 7.1: Gamma_Q vanishing on ker sigma(Q), normalised by the best constant in (7.2)
    z = zav(T0, M, mu, n); G = {}; J = {Q: np.eye(d) - np.linalg.solve(M[Q], s[Q]) for Q in tree(n)}
    for Q in tree(n):
        if rng.random() < .5: G[Q] = ((rng.normal(size=(1, d)) + 1j*rng.normal(size=(1, d)))*10.0**rng.uniform(-2, 1)) @ s[Q]
    fav = {Q: np.linalg.pinv(s[Q], rcond=1e-9, hermitian=True) @ mu[Q] for Q in tree(n)}
    c = 0
    for S1 in tree(n):
        A = np.zeros((d, d), complex)
        for R in G:
            if inside(R, S1):
                JJ = np.eye(d)
                for P in reversed(anc(R, S1)[1:]): JJ = J[P] @ JJ        # largest arc acts first
                A += (G[R] @ JJ).conj().T @ (G[R] @ JJ)
        h = np.linalg.pinv(msqrt(s[S1]), rcond=1e-7, hermitian=True); c = max(c, np.linalg.norm(h @ A @ h, 2))
    if c > 0: w3 = max(w3, nrm2([G[Q] @ (fav[Q] - (z[par(Q)] if Q[0] else 0)) for Q in G])/(8*d*d*c))
    # identity (8.6): D[R]T is replaced by arbitrary linear maps B_R(leaf): C^d -> C^2 (depends on R only)
    B = {R: {Lf: rng.normal(size=(2, d)) @ s[(n, Lf)] for Lf in range(2**n)} for R in tree(n)}
    ap = lambda R, pred, v: sum((B[R][k] @ v for k in range(2**n) if pred((n, k))), np.zeros(2, complex))
    v = rng.normal(size=d) + 1j*rng.normal(size=d); S2 = S
    ze = {}
    for Q in tree(n):
        if inside(Q, S2): ze[Q] = np.linalg.solve(M[Q], sum(4.0**-(Q[0] - P[0])*(s[P] @ v) for P in anc(Q, S2)))
    for R in tree(n):
        if not inside(R, S2) or R == S2: continue
        JJ = np.eye(d)
        for P in reversed(anc(R, S2)[1:]): JJ = J[P] @ JJ
        lhs = ap(R, lambda x: inside(x, R), JJ @ v)
        zz = ze[par(R)]; rhs = ap(R, lambda x: inside(x, S2), v) - ap(R, lambda x: True, zz)
        A = anc(R, S2)
        for i in range(1, len(A)): rhs = rhs - ap(R, lambda x: inside(x, A[i]) and not inside(x, A[i-1]), v - ze[A[i]])
        for i in range(1, len(A)):
            Rp = A[i]; de = ze[Rp] - (ze[par(Rp)] if Rp != S2 else 0)
            rhs = rhs + ap(R, lambda x: not inside(x, Rp), de)
        idmax = max(idmax, np.abs(lhs - rhs).max()/(1 + np.abs(lhs).max()))
print('Lemma 5.1 (i): sup of the ratio =', round(w1, 6), '(claimed <= 1)')
print('Lemma 5.1 (ii), hypothesis only where L_Q != 0: ratio to 8 K d^2 =', round(w2, 4), '(claimed <= 1)')
print('Lemma 7.1: ratio to 8 d^2 =', round(w3, 4), '(claimed <= 1)')
print('identity (8.6): largest relative error =', idmax)
# Lemma 6.1
w4 = 0
for trial in range(3000):
    d = int(rng.integers(1, 5)); m = int(rng.integers(1, 9)); ws = [psd(d, rng.integers(0, 4)) for _ in range(m)]; Z = [psd(d, rng.integers(0, 4)) for _ in range(m)]
    c = max(np.linalg.norm(msqrt(sum(ws[:k+1])) @ msqrt(sum(Z[k:])), 2)**2 for k in range(m))
    if c <= 0: continue
    rows = []
    for k in range(m):
        X = np.zeros((d, d*m), complex)
        for i in range(k, m): X[:, d*i:d*i+d] = msqrt(Z[i])
        rows.append(msqrt(ws[k]) @ X)
    w4 = max(w4, nrm2(rows)/c)
print('Lemma 6.1: largest ratio =', round(w4, 4), '(claimed <= 64 d^4; scalar theorem 4)')
