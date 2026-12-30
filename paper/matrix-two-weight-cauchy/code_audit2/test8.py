# Curated by Paata Ivanisvili
# Random test of the algebraic identities (8.6), (8.7) and of Lemmas 5.1(i), 7.1 in a finite dyadic model.
import numpy as np
rng = np.random.default_rng(5)
def cplx(*s): return rng.normal(size=s)+1j*rng.normal(size=s)

def model(d, n, degenerate):
    leaves = 2**n
    arcs = [(j, k) for j in range(n+1) for k in range(2**j)]
    sl = []
    for q in range(leaves):
        rk = rng.integers(0, d+1) if degenerate else d
        g = cplx(d, max(rk, 1))*(rk > 0)*np.exp(rng.normal()*2)
        sl.append(g @ g.conj().T)
    sig = {(j, k): sum(sl[k*2**(n-j):(k+1)*2**(n-j)]) for (j, k) in arcs}
    M = {}
    for (j, k) in arcs:
        M[(j, k)] = sig[(j, k)] + (M[(j-1, k//2)]/4 if j else 0)
    return leaves, arcs, sl, sig, M

def ind(P, n):
    v = np.zeros(2**n); j, k = P; v[k*2**(n-j):(k+1)*2**(n-j)] = 1; return v
def par(Q): return (Q[0]-1, Q[1]//2)
def anc(Q): return [(i, Q[1] >> (Q[0]-i)) for i in range(Q[0], -1, -1)]      # Q first, then ancestors
pinv = lambda A: np.linalg.pinv(A, rcond=1e-11, hermitian=True)

def test(d, n, degenerate):
    leaves, arcs, sl, sig, M = model(d, n, degenerate)
    dimw = 6
    # T: functions f (leaves x d) -> C^dimw per arc Q : D[Q]T is a random linear map acting on dsigma f
    R = {Q: cplx(dimw, leaves, d) for Q in arcs}
    def DT(Q, f): return sum(R[Q][:, q, :] @ (sl[q] @ f[q]) for q in range(leaves))
    const = lambda P, v: np.outer(ind(P, n), v)
    T = (0, 0)
    f = cplx(leaves, d); mu = {Q: sum(sl[q] @ f[q]*ind(Q, n)[q] for q in range(leaves)) for Q in arcs}
    fQ = {Q: pinv(sig[Q]) @ mu[Q] for Q in arcs}
    nf = sum((f[q].conj() @ sl[q] @ f[q]).real for q in range(leaves))
    P_E = pinv(sig[T]) @ sig[T]
    u, z = {}, {}
    for Q in arcs:
        u[Q] = mu[Q]+(u[par(Q)]/4 if Q[0] else 0); z[Q] = pinv(M[Q]) @ u[Q]
    zp = lambda Q: z[par(Q)] if Q[0] else np.zeros(d)
    dl = {Q: z[Q]-zp(Q) for Q in arcs}
    l51 = sum((dl[Q].conj() @ M[Q] @ dl[Q]).real for Q in arcs)/nf
    child = lambda P, Q: (P[0]+1, Q[1] >> (Q[0]-P[0]-1))
    a = lambda P, Q, v: DT(Q, const(P, v)-const(child(P, Q), v))
    b = lambda S, Q, v: DT(Q, np.outer(1-ind(S, n), v))
    e1 = 0
    for Q in arcs:                                                             # (8.7)
        X = DT(Q, const(Q, fQ[Q]))+sum((a(P, Q, fQ[P]) for P in anc(Q)[1:]), np.zeros(dimw))
        rhs = DT(Q, const(Q, fQ[Q]-zp(Q)))+DT(Q, const(T, zp(Q)))
        for P in anc(Q)[1:]: rhs = rhs+a(P, Q, fQ[P]-z[P])
        for Rr in anc(Q)[1:]:
            if Rr != T: rhs = rhs-b(Rr, Q, dl[Rr])
        e1 = max(e1, np.linalg.norm(X-rhs)/(1+np.linalg.norm(X)))
    J = {Q: P_E-pinv(M[Q]) @ sig[Q] for Q in arcs}
    e2 = 0
    for S in arcs:                                                             # (8.6)
        v = P_E @ cplx(d); zt = {}; uu = {}
        below = [Q for Q in arcs if Q[0] >= S[0] and (Q[1] >> (Q[0]-S[0])) == S[1]]
        for Q in below:
            uu[Q] = sig[Q] @ v+(uu[par(Q)]/4 if Q != S else 0); zt[Q] = pinv(M[Q]) @ uu[Q]
        ztp = lambda Q: zt[par(Q)] if Q != S else np.zeros(d)
        for Rr in below:
            w = v.copy()
            for P in reversed(anc(Rr)[1:]):
                if P in zt: w = J[P] @ w
            lhs = DT(Rr, const(Rr, w))
            rhs = DT(Rr, const(S, v))-DT(Rr, const(T, ztp(Rr)))
            for P in anc(Rr)[1:]:
                if P in zt: rhs = rhs-a(P, Rr, v-zt[P])+b(P, Rr, zt[P]-ztp(P))
            e2 = max(e2, np.linalg.norm(lhs-rhs)/(1+np.linalg.norm(lhs)))
    # Lemma 7.1 with random Gamma, normalized by the best constant in (7.2)
    Gm = {Q: cplx(rng.integers(1, d+1), d) @ sig[Q]*np.exp(rng.normal()*2)/(1e-9+np.linalg.norm(sig[Q])**.5) for Q in arcs}
    best = 0; SQ = {}
    for Q in reversed(arcs):
        ch = [c for c in ((Q[0]+1, 2*Q[1]), (Q[0]+1, 2*Q[1]+1)) if c in SQ]
        SQ[Q] = Gm[Q].conj().T @ Gm[Q]+J[Q].conj().T @ sum((SQ[c] for c in ch), np.zeros((d, d))) @ J[Q]
        h = pinv(sig[Q]); ev, U = np.linalg.eigh(h); hh = U @ np.diag(np.sqrt(np.maximum(ev, 0))) @ U.conj().T
        best = max(best, np.linalg.eigvalsh(hh @ SQ[Q] @ hh)[-1])
    l71 = sum(np.linalg.norm(Gm[Q] @ (fQ[Q]-zp(Q)))**2 for Q in arcs)/best/nf
    return e1, e2, l51, l71

for d, n, deg in [(1, 4, False), (2, 4, False), (3, 4, False), (3, 5, True), (4, 4, True)]:
    r = np.array([test(d, n, deg) for _ in range(12)])
    print(d, n, deg, "err(8.7) %.1e err(8.6) %.1e | Lemma 5.1(i) ratio max %.3f (<=1) | Lemma 7.1 ratio max %.3f (<= %d)" % (*r.max(axis=0), 8*d*d))
