# Curated by Paata Ivanisvili
# Example of Section 11 of matrix-two-weight-cauchy for D = 1: tests on 1_G(a_0 + conj(zeta) a_1) for T_rho and 1_G(a_0 + xi a_1) for T_rho^*, all arcs G.
# The A_I are random positive definite matrices (not Goldberg's family): this checks the bounds for the tests and the reduction to the Carleson embedding, not the growth log r.
import numpy as np, mpmath as mp
mp.mp.dps = 600
def msqrt(H):
    w, U = np.linalg.eigh(H); return (U*np.sqrt(np.clip(w, 0, None))) @ U.conj().T
def form(cs, ws, r):                                # quadratic form of (a_0, a_1): sum of <w (a_0 + c a_1), a_0 + c a_1>
    F = mp.zeros(2*r)
    for c, w in zip(cs, ws):
        v = [mp.mpc(1), c]
        for i in range(2):
            for j in range(2):
                for a in range(r):
                    for b in range(r): F[i*r + a, j*r + b] += mp.conj(v[i])*v[j]*w[a, b]
    return F
def example(r, m, seed):
    g = np.random.default_rng(seed); I = [(j, k) for j in range(m + 1) for k in range(2**j)]; A = {}; eps = mp.mpf(2)**(-m - 5)
    ins = lambda R, Q: R[0] >= Q[0] and (R[1] >> (R[0] - Q[0])) == Q[1]; right = lambda R, J: R[0] > J[0] and ins(R, (J[0] + 1, 2*J[1] + 1))
    for Q in I: X = g.normal(size=(r, r)); A[Q] = X @ X.T + 1e-2*np.eye(r)
    c0 = max(np.linalg.norm(sum(A[R] for R in I if ins(R, Q)), 2)*2**Q[0] for Q in I); A = {Q: A[Q]/c0 for Q in I}
    e = lambda x: mp.expjpi(2*x); D = {}; cI = {}; w = {}
    for n, Q in enumerate(I, 1):                     # d_n as in Step 4 with D = 1
        d = mp.mpf('0.1') if n == 1 else eps**2*D[I[n - 2]]
        for a in range(n - 1):
            for b in range(a):
                lam = min(mp.eighe(form([cI[I[a]], cI[I[b]]], [w[I[a]], w[I[b]]], r), eigvals_only=True)); assert lam > 0
                d = min(d, mp.mpf(2)**-n*mp.sqrt(lam/(2*2**Q[0])))
        D[Q] = d; t = eps*sum(D[J] for J in I[:n] if right(Q, J)); cI[Q] = e(t - d); w[Q] = mp.matrix(A[Q].tolist())*d**2*4**Q[0]
    lv = [(m, k) for k in range(2**m)]; tL = {L: eps*sum(D[J] for J in I if right(L, J)) for L in lv}; tau = {L: e(tL[L]) for L in lv}
    tQ = {Q: eps*sum(D[J] for J in I if right(Q, J)) - D[Q] for Q in I}; ordI = sorted(I, key=lambda Q: tQ[Q]); ordL = sorted(lv, key=lambda L: tL[L])
    T1 = np.block([[complex(D[Q]/(cI[Q] - tau[L]))*2**Q[0]*2**(-m/2)*msqrt(A[Q]) for L in lv] for Q in I]); E = np.block([[(2**Q[0]*2**(-m/2) if ins(L, Q) else 0)*msqrt(A[Q]) for L in lv] for Q in I])
    best = bests = 0; mass = mp.mpf(2)**-m
    for p in [mp.mpf(1)/2, mp.mpf(1)/10] + [D[Q]*x for Q in I for x in (mp.mpf(1)/30, 1, 30)] + [mp.mpf(0)]:
        rho = 1 - min(p, mp.mpf(1)/2); K = {(Q, L): 1/(cI[Q] - rho*tau[L]) for Q in I for L in lv}
        for i in range(len(ordL)):
            for j in range(i, len(ordL)):
                G = ordL[i:j + 1]; u = [[1/mp.sqrt(len(G)*mass)]*len(G)]
                if len(G) > 1:
                    mean = sum(mp.conj(tau[L]) for L in G)/len(G); h = [mp.conj(tau[L]) - mean for L in G]; s = mp.sqrt(sum(abs(x)**2 for x in h)*mass); u.append([x/s for x in h])
                V = np.block([[complex(D[Q]*sum(K[(Q, L)]*x for L, x in zip(G, v))*mass)*2**Q[0]*msqrt(A[Q]) for v in u] for Q in I]); best = max(best, np.linalg.norm(V, 2))
        for i in range(len(ordI)):
            for j in range(i, len(ordI)):
                G = ordI[i:j + 1]; full = len(G) > 1
                F = form([cI[Q] for Q in G], [w[Q] for Q in G], r); F = F if full else F[:r, :r]; n = F.rows
                R = mp.cholesky(F); B = mp.zeros(len(lv)*r, n)            # F = R R^H
                for l, L in enumerate(lv):
                    for Q in G:
                        k = mp.conj(K[(Q, L)])*mp.sqrt(mass)
                        for a in range(r):
                            for b in range(n): B[l*r + a, b] += k*(1 if b < r else cI[Q])*w[Q][a, b % r]
                Y = R**-1*B.H; bests = max(bests, np.linalg.norm(np.array([[complex(Y[a, b]) for b in range(Y.cols)] for a in range(Y.rows)]), 2))
    return np.linalg.norm(T1, 2), 2*np.pi*np.linalg.norm(T1, 2)/np.linalg.norm(E, 2), best, bests
for (r, m, sd) in ((2, 1, 1), (3, 1, 2), (2, 2, 3)):
    print('D=1, r=%d m=%d: ||T_1|| = %.4f, 2 pi ||T_1||/||Carleson|| = %.4f, tests for T_rho: %.3f (claimed <= sqrt 6 = 2.449), for T_rho^*: %.3f (claimed <= sqrt 2 + 1 = 2.414)' % ((r, m) + example(r, m, sd)), flush=True)
