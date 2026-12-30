# Curated by Paata Ivanisvili
# Numerical test of Lemma 1 (random signs from the dual condition) and of Lemma 2 (witness + walk, also with shifts z_j)
# K = conv{+-v^i} in the Euclidean unit ball of R^m, h_K(x) = max_i |<x,v^i>|.
import itertools, sys
import numpy as np
from scipy.optimize import linprog, minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def d_of_K(V):
    # d(K) = min_{b>=0,|b|=1} max_i <b,|v^i|>;  1/d^2 = max{|b|^2 : b>=0, <b,|v^i|> <= 1}, attained at a vertex
    A = np.abs(V); N, m = A.shape
    G = np.vstack([A, -np.eye(m)]); h = np.concatenate([np.ones(N), np.zeros(m)])
    best = 0; arg = None
    for S in itertools.combinations(range(N + m), m):
        M = G[list(S)]
        if abs(np.linalg.det(M)) < 1e-12: continue
        b = np.linalg.solve(M, h[list(S)])
        if np.all(G @ b <= h + 1e-9) and b @ b > best: best, arg = b @ b, b
    return 1 / np.sqrt(best), arg / np.linalg.norm(arg)

def rand_sign_norm(V, y, E):
    return np.max(np.abs((E * y) @ V.T), axis=1).mean()

def min_R(V, E, starts):
    m = V.shape[1]; best = 9; arg = None
    for y0 in starts:
        f = lambda y: rand_sign_norm(V, y / np.linalg.norm(y), E)
        r = minimize(f, y0, method='Nelder-Mead', options=dict(maxiter=1500, xatol=1e-7, fatol=1e-9))
        if r.fun < best: best, arg = r.fun, np.abs(r.x) / np.linalg.norm(r.x)
    return best, arg

def witness(V, a, z, tau):
    # maximise sum b_j(a_j - tau_j z_j) subject to b>=0, h_K(tau b) <= 1 : value = min{||v||_K : tau_j(z_j+v_j) >= a_j}
    A = V * tau; A = np.vstack([A, -A]); m = V.shape[1]
    r = linprog(-(a - tau * z), A_ub=A, b_ub=np.ones(len(A)), bounds=[(0, None)] * m, method='highs')
    return -r.fun if r.status == 0 else np.inf, (r.x if r.status == 0 else None)

def Lz(V, a, z):
    return min(witness(V, a, z, np.array(t))[0] for t in itertools.product([1., -1.], repeat=len(a)))

worst1 = 9
for m, N in [(3, 4), (3, 6), (4, 5), (4, 7), (5, 6)]:
    E = np.array(list(itertools.product([1., -1.], repeat=m)))
    for trial in range(6):
        V = rng.normal(size=(N, m)) * np.exp(rng.normal(size=(N, m)) * rng.choice([0, 1, 2])); V /= np.linalg.norm(V, axis=1).max()
        d, bd = d_of_K(V)
        R, y = min_R(V, E, [np.abs(rng.normal(size=m)) for _ in range(4)] + [bd + 1e-3])
        worst1 = min(worst1, R / d ** 2)
        # search a with large L
        bestL, abest = 0, None
        for _ in range(25):
            a = np.abs(rng.normal(size=m)); a /= np.linalg.norm(a); l = Lz(V, a, 0 * a)
            if l > bestL: bestL, abest = l, a
        for zflag in (0, 1):
            z = zflag * rng.normal(size=m) * rng.choice([0.3, 1.0, 3.0], size=m)
            a = abest; L = Lz(V, a, z); Lam = 0.98 * L
            if Lam < 1: continue
            tab = {}
            for t in itertools.product([1., -1.], repeat=m):
                t = np.array(t); val, b = witness(V, a, z, t)
                if b is None or val == np.inf:   # unbounded: find any b with h_K(tau b)=0 is impossible in general position
                    b = None
                b = b / (a @ b); q = 1 - (t * b) @ z
                assert Lam * np.max(np.abs(V @ (t * b))) < q + 1e-9, 'A1 fails'
                tab[tuple(t)] = (b, q)
            P = 1500; W2 = np.zeros((P, m)); nn = np.zeros((P, m)); mx = 0; sig = np.zeros(P)
            for p in range(P):
                t = np.where(z >= 0, 1., -1.); S0 = t * a; D = np.zeros(m); time = 0; r = 0; n = np.zeros(m)
                while True:
                    b, q = tab[tuple(t)]; rate = b / a; tot = rate.sum()
                    w = rng.exponential(1 / tot); tmax = min(Lam - time, (4 * Lam - r) / q)
                    if w >= tmax:
                        D += 2 * t * b * tmax; time += tmax; break
                    D += 2 * t * b * w; time += w; r += q * w
                    mx = max(mx, np.max(np.abs(V @ (t * a - S0 + D))))
                    j = rng.choice(m, p=rate / tot); t = t.copy(); t[j] *= -1; n[j] += 1
                    mx = max(mx, np.max(np.abs(V @ (t * a - S0 + D))))
                W2[p] = t * a - S0 + D; nn[p] = n; sig[p] = time
                mx = max(mx, np.max(np.abs(V @ W2[p])))
            lhs = (W2 ** 2).mean(0); rhs = 4 * a ** 2 * nn.mean(0); Q = (nn * a ** 2).sum(1)
            se = (W2 ** 2).std(0) / P ** .5 + 4 * a ** 2 * nn.std(0) / P ** .5
            ok = np.all(np.abs(lhs - rhs) <= 5 * se) and mx <= 11 and 0.75 * Lam - 5 * Q.std() / P ** .5 <= Q.mean() <= Lam + 5 * Q.std() / P ** .5
            print(f'm={m} N={N} d={d:.3f} minR/d^2={R/d**2:.3f} minR/d={R/d:.3f} L={bestL:.2f} shifts={zflag} Lam={Lam:.2f} max||W||={mx:.2f} E Q/Lam={Q.mean()/Lam:.3f} E sigma/Lam={sig.mean()/Lam:.3f} E W^2/(4a^2 E n)={np.round(lhs/rhs,2)} ok={ok}', flush=True)
print('smallest minR/d^2 =', worst1, ' (Lemma 1 claims >= 1/32 =', 1 / 32, ')')
