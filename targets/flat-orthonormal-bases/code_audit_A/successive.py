# Curated by Paata Ivanisvili
# Hostile audit A of N187, Theorem 1: the scheme of Section 5 with a heuristic sampler. Unit vectors e_1,e_2,... are chosen one after
# the other in the remaining space R_i: random start in R_i, then a few steps of p-norm descent of max_y|<e,a_y>|.
# Printed: sum_j max_y|<e_j,a_y>|^2 (Theorem 1 needs O_B(1); a random basis gives ~ 2 log(N #Y)), the last value of max_y|<e_j,a_y>|^2,
# kappa(R)=max_y|P_R a_y|^2 when dim R = N/2, N/4, ..., 1 (in brackets), and sqrt(N)*max after Haar absorption (Lemma 2.2). Evidence only.
import numpy as np, sys, time
from flat_opt import fam, haar

def absorb(s):
    s = np.asarray(s, float); D = len(s); A = np.sqrt((s**2).mean()); O = np.eye(D)
    small = [j for j in range(D) if s[j] <= 2**.5*A]
    for j in [j for j in range(D) if s[j] > 2**.5*A]:
        x = s[j]**2/(4*A*A); q = 1
        while q < x: q *= 2
        W = [np.full(q, q**-0.5)]; l = 1
        while l < q:
            L = q//l
            for a in range(l): c = np.zeros(q); c[a*L:a*L+L//2] = (l/q)**.5; c[a*L+L//2:(a+1)*L] = -(l/q)**.5; W.append(c)
            l *= 2
        idx = [j]+[small.pop() for _ in range(q-1)]; O[np.ix_(idx, idx)] = np.array(W).T
    return O

def scheme(A, rng, iters=40, p=16):
    n, N = A.shape; C = np.eye(N)      # rows of C: orthonormal basis of the remaining space
    V = []; s = []; kap = {}
    for i in range(N):
        r = N-i; AR = A@C.T            # coordinates of P_R a_y
        if r in [N>>k for k in range(1, 20)]: kap[r] = (AR**2).sum(1).max()
        w = rng.normal(size=r); w /= np.linalg.norm(w); t = 0.3
        def f(w):
            a = abs(AR@w); m = a.max(); return np.log(m)+np.log(((a/m)**p).sum())/p if m > 0 else -99.
        v = f(w)
        for _ in range(iters if r > 1 else 0):
            b = AR@w; m = abs(b).max()
            if m < 1e-12: break
            g = AR.T@((abs(b)/m)**(p-2)*b); g -= w*(g@w); ng = np.linalg.norm(g)
            if ng < 1e-12: break
            u = w-t*g/ng; u /= np.linalg.norm(u); fu = f(u)
            if fu < v: w, v = u, fu; t *= 1.3
            else: t /= 2
        s.append(abs(AR@w).max()); V.append(w@C)
        if r > 1:                      # new basis of R minus e: Householder
            h = w.copy(); h[0] += np.sign(h[0]) if h[0] != 0 else 1.0; h /= np.linalg.norm(h); C = (C-2*np.outer(h, h@C))[1:]
    return np.array(V), np.array(s), kap

if __name__ == '__main__':
    t0 = time.time()
    for name in ['I', 'I+Hadamard', 'gauss1', 'gauss4', 'near-repeated x4', 'one unit vector + rank-one spread', 'contraction (random spectrum)']:
        for N in [int(a) for a in sys.argv[1].split(',')]:
            rng = np.random.default_rng(N); A = fam(name, N, False, rng); V, s, kap = scheme(A, rng)
            assert np.allclose(V@V.T, np.eye(N), atol=1e-8)
            R = (abs(A@haar(N, False, rng)).max(0)**2).sum(); W = absorb(s)@V; assert np.allclose(W@W.T, np.eye(N), atol=1e-8)
            print('%-34s N=%4d B=%5.2f sum s^2=%6.2f (random basis %6.2f) last s^2=%.3f kappa[N/2,N/4,..]: %s | absorbed sqrt(N) max %.2f' % (name, N, np.linalg.norm(A, 2)**2, (s**2).sum(), R, s[-1]**2, ' '.join('%.2f' % kap[r] for r in sorted(kap, reverse=True)), np.sqrt(N)*abs(A@W.T).max()), flush=True)
    print('time %.0f s' % (time.time()-t0))
