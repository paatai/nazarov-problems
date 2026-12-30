# Curated by Paata Ivanisvili
# Lemma E1prime (s = 128 T eta^2, no factor N+1): exact mean over all sign sequences, adversarial errors (own code, not taken from the audit under test).
import numpy as np
rng = np.random.default_rng(7)
def errors(kind, pi, beta, U, fin, x, B, T, eta):
    n = len(pi); bud = eta*np.sqrt(np.sum(pi*beta**2)); d = np.zeros(n)
    if kind == 'less': d = -beta.copy()
    elif kind == 'more': d = beta.copy()
    elif kind == 'outer': d[~U] = 1.0
    elif kind == 'nearT': d[~U] = np.exp(-20*np.abs(x[~U]-T))
    elif kind == 'one':
        k = rng.integers(n); d[k] = 1.0
    elif kind == 'badU': d[U] = 1.0                 # pushes the unfinished rows further down
    elif kind == 'rand': d = rng.normal(size=n)
    if not np.any(d): d[~U] = 1.0
    if not np.any(d): d = -beta.copy()
    r = np.sqrt(np.sum(pi*d**2)); d = d*bud/r if r > 0 else d
    return np.maximum(d, -beta)                     # |v_j| >= 0; this only decreases the norm of d
def attack(w, pi, T, s, eta, kind):
    N = int(np.ceil(np.log2(T/(2*s))-1e-12)); S = np.abs(w) < T-s; Bst = np.where(S, T-np.abs(w), 0.0)
    res = {'Q': 0.0, 'D': 0.0, 'R': 0.0, 'Y': np.zeros(N+1), 'leaves': 0.0}
    def rec(p, w, U, B, prob, cost):
        if p <= N: res['Y'][p] += prob*np.sum(pi[U]*B[U])
        if p == N+1 or not U.any():
            assert not U.any()
            res['D'] += prob*np.sum(pi*np.maximum(T-np.abs(w), 0)**2); res['R'] += prob*cost; res['leaves'] += prob; return
        x = np.abs(w); half = U & (B <= T/2) & (p < N); over = U & ~half
        beta = np.where(half, B, 0.0)+np.where(over, T+x, 0.0)
        res['Q'] += prob*np.sum(pi*beta**2)
        d = errors(kind, pi, beta, U, ~U, x, B, T, eta)
        sg = np.where(rng.random(len(w)) < 0.5, -1.0, 1.0)   # arbitrary signs of v_j
        for th in (-1, 1):
            w2 = w+th*sg*(beta+d); x2 = np.abs(w2)
            good = th*sg*np.where(w >= 0, 1, -1) > 0
            U2 = half & ~good & (x2 < T); B2 = np.where(U2, 2*B+np.abs(d), 0.0)
            assert np.all(x2[U2] >= T-B2[U2]-1e-12) and np.all(B2[U2] >= 2**(p+1)*s-1e-12)
            assert np.all(x2[U & ~U2] >= T-np.abs(d[U & ~U2])-1e-12)
            rec(p+1, w2, U2, B2, prob/2, cost+np.sqrt(np.sum(pi*beta**2)))
    rec(0, w.copy(), S.copy(), Bst.copy(), 1.0, 0.0)
    return res, N
worst = {}
for trial in range(1500):
    T = 1.0; s = rng.choice([0.5, 0.3, 0.12, 0.05, 0.02]); N = int(np.ceil(np.log2(T/(2*s))-1e-12)); eta = np.sqrt(s/(128*T))
    n = rng.integers(2, 25); pi = rng.dirichlet(np.ones(n)*rng.choice([0.2, 1, 5]))
    q = rng.random(); w = np.where(rng.random(n) < q, (T-s)*rng.random(n)**rng.choice([0.2, 1, 3]), T-s+rng.random(n)*1.5*s)
    w *= np.where(rng.random(n) < 0.5, -1, 1)
    S = np.abs(w) < T-s
    if not S.any(): continue
    Y = np.sum(pi[S]*(T-np.abs(w[S]))); D = np.sum(pi*np.maximum(T-np.abs(w), 0)**2)
    kind = rng.choice(['less', 'more', 'outer', 'nearT', 'one', 'badU', 'rand'])
    r, N = attack(w, pi, T, s, eta, kind); assert abs(r['leaves']-1) < 1e-9
    a = (r['D']-D)/(s*Y); b = r['Y'].max()/Y; c = r['Q']/(16*T*Y)
    assert a <= -0.875+1e-9 and b <= 1.54 and c <= 1
    o = worst.get(kind, (-9, 0, 0)); worst[kind] = (max(o[0], a), max(o[1], b), max(o[2], c))
print('kind: max (E D(w\')-D(w))/(sY) [claim <= -0.875], max E Y_p/Y [claim <= 1.54], max sum E|beta|^2 /(16TY) [claim <= 1]')
for k, v in sorted(worst.items()): print(f'{k:6s} {v[0]:8.3f} {v[1]:7.3f} {v[2]:7.3f}')
