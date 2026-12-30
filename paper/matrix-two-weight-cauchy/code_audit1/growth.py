# Curated by Paata Ivanisvili
# (1) Theorem 1.1 directly: N/(t+t*) for discrete matrix measures with many scales and rotating directions; tests on 1_I e only, all arcs I.
# (2) The example of Section 11 in high precision: tests for all arcs G and many rho, norm of T_1 against the Carleson embedding.
import numpy as np, mpmath as mp
rng = np.random.default_rng(5)
def msqrt(H):
    w, U = np.linalg.eigh(H); return (U*np.sqrt(np.clip(w, 0, None))) @ U.conj().T
def ratio(px, sg, py, w, r):
    # sigma atoms at px (matrices sg), w atoms at py (matrices w); kernel 1/(xi - zeta)
    X = np.exp(2j*np.pi*px); Y = np.exp(2j*np.pi*py); K = 1/(Y[:, None] - X[None, :])
    rs = np.array([msqrt(s) for s in sg]); rw = np.array([msqrt(s) for s in w])
    A = np.einsum('ij,iab,jbc->iajc', K, rw, rs).reshape(len(py)*r, len(px)*r); N = np.linalg.norm(A, 2)
    def tests(K, sg, rw):
        n = len(sg); U = np.einsum('ij,iab,jbc->jiac', K, rw, sg); best = 0
        cu = np.concatenate([np.zeros((1,) + U.shape[1:], complex), np.cumsum(np.concatenate([U, U]), 0)]); cs = np.concatenate([np.zeros((1, r, r), complex), np.cumsum(np.concatenate([sg, sg]), 0)])
        for a in range(n):
            for l in range(1, n + 1):
                V = (cu[a + l] - cu[a]).reshape(-1, r); S = cs[a + l] - cs[a]
                e, Q = np.linalg.eigh(S); k = e > 1e-11*e[-1]; Q = Q[:, k]/np.sqrt(e[k]); best = max(best, np.linalg.norm(V @ Q, 2))
        return best
    o = np.argsort(px); q = np.argsort(py)
    t = tests(K[:, o], np.array(sg)[o], rw); ts = tests(K.T[:, q].conj(), np.array(w)[q], rs)
    return N/(t + ts), N
def cascade(gen, r, seed, th):
    # two interlaced Cantor-like sets; at every split the masses are multiplied by matrices close to projections with rotating directions
    g = np.random.default_rng(seed); atoms = [(0.3, np.eye(r)*1.0, np.eye(r)*1.0)]; L = .2
    for j in range(gen):
        new = []
        for (x, s, w) in atoms:
            v = g.normal(size=r); v /= np.linalg.norm(v); P = np.outer(v, v); al = g.uniform(.02, .5)
            H = np.sqrt(1 - al)*P + np.sqrt(al)*(np.eye(r) - P); H2 = np.sqrt(al)*P + np.sqrt(1 - al)*(np.eye(r) - P)
            rs, rw = msqrt(s).real, msqrt(w).real
            new.append((x - L*g.uniform(.4, 1), rs @ H @ H @ rs, th*rw @ H2 @ H2 @ rw)); new.append((x + L*g.uniform(.4, 1), rs @ H2 @ H2 @ rs, th*rw @ H @ H @ rw))
        atoms = new; L *= g.uniform(.15, .4)
    px = np.array([a[0] for a in atoms]); py = px + L*g.uniform(.2, .8, size=len(px)); return px, [a[1] for a in atoms], py, [a[2] for a in atoms]
for r in (1, 2, 3):
    out = []
    for gen in (1, 2, 3, 4, 5, 6):
        out.append(max(ratio(*cascade(gen, r, sd, th), r)[0] for sd in range(12 if gen < 6 else 4) for th in (.15, .3)))
    print('(1) r=%d: max N/(t+t*) for 2,4,...,64 atoms: ' % r, [round(x, 3) for x in out], flush=True)
mp.mp.dps = 400
def example(r, m, seed, eps):
    g = np.random.default_rng(seed); I = [(j, k) for j in range(m + 1) for k in range(2**j)]; A = {}
    for Q in I: X = g.normal(size=(r, r)); A[Q] = X @ X.T + 1e-3*np.eye(r)
    ins = lambda R, Q: R[0] >= Q[0] and (R[1] >> (R[0] - Q[0])) == Q[1]
    c = max(np.linalg.norm(sum(A[R] for R in I if ins(R, Q)), 2)*2**Q[0] for Q in I); A = {Q: A[Q]/c for Q in I}
    d = []; low = []
    for n, Q in enumerate(I):                      # x_n <= 2^{-n} x_k for k < n: w_n <= 4^{-n-1} min lambda_min(w_k)
        dn = mp.mpf('0.1') if n == 0 else mp.mpf(eps)**2*d[-1]
        if low: dn = min(dn, mp.sqrt(min(low))*mp.mpf(2)**(-n - 1)/2**Q[0]/mp.sqrt(np.linalg.norm(A[Q], 2)))
        d.append(dn); low.append(dn**2*4**Q[0]*mp.mpf(np.linalg.eigvalsh(A[Q])[0]))
    D = dict(zip(I, d)); right = lambda R, J: R[0] > J[0] and ins(R, (J[0] + 1, 2*J[1] + 1))
    t = {Q: eps*sum(D[J] for J in I if right(Q, J)) for Q in I}; lv = [(m, k) for k in range(2**m)]
    e = lambda x: mp.expjpi(2*x); tau = {L: e(t[L]) for L in lv}; cI = {Q: e(t[Q] - D[Q]) for Q in I}
    nr = {}; T1 = np.zeros((len(I)*r, len(lv)*r), complex); E = np.zeros_like(T1.real)
    for a, Q in enumerate(I):
        for b, L in enumerate(lv):
            T1[a*r:a*r + r, b*r:b*r + r] = complex(D[Q]/(cI[Q] - tau[L]))*2**Q[0]*2**(-m/2)*msqrt(A[Q]).real
            if ins(L, Q): E[a*r:a*r + r, b*r:b*r + r] = 2**Q[0]*2**(-m/2)*msqrt(A[Q])
    order = sorted(I, key=lambda Q: t[Q] - D[Q]); ordL = sorted(lv, key=lambda L: t[L]); best = bests = 0
    for p in [mp.mpf(1)/2, mp.mpf(1)/10] + [d_*x for d_ in d for x in (mp.mpf(1)/30, 1, 30)] + [mp.mpf(0)]:
        rho = 1 - min(p, mp.mpf(1)/2); sc = {Q: 2**Q[0]*msqrt(A[Q]) for Q in I}
        kk = {(Q, L): D[Q]/(cI[Q] - rho*tau[L]) for Q in I for L in lv}
        for i in range(len(ordL)):                 # tests for T_rho: G contains consecutive tau_L
            for j in range(i, len(ordL)):
                V = np.vstack([complex(sum(kk[(Q, L)] for L in ordL[i:j + 1]))*2.0**-m*sc[Q] for Q in I]); best = max(best, np.linalg.norm(V, 2)/np.sqrt((j - i + 1)*2.0**-m))
        for i in range(len(order)):                # tests for T_rho^*: normalise by the largest weight in G
            for j in range(i, len(order)):
                GQ = order[i:j + 1]; dm = max(D[Q] for Q in GQ)
                W = sum(float((D[Q]/dm)**2)*4.0**Q[0]*A[Q] for Q in GQ); h = np.linalg.inv(msqrt(W)).real
                V = np.vstack([2**(-m/2)*sum(complex(mp.conj(kk[(Q, L)])*D[Q]/dm)/float(1)*4.0**Q[0]*A[Q] for Q in GQ) @ h for L in lv]); bests = max(bests, np.linalg.norm(V, 2))
    return np.linalg.norm(T1, 2), np.linalg.norm(E, 2), best, bests
for (r, m, sd) in ((2, 1, 1), (2, 2, 2), (3, 2, 3), (2, 3, 4)):
    N, C, a, b = example(r, m, sd, mp.mpf(2)**(-m - 5))
    print('(2) r=%d m=%d: ||T_1||=%.4f, 2 pi ||T_1||/||Carleson|| = %.4f, sup of tests T_rho: %.3f (claimed <= sqrt 3), T_rho^*: %.3f (claimed <= 2)' % (r, m, N, 2*np.pi*N/C, a, b), flush=True)
