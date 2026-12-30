# Curated by Paata Ivanisvili
# N013, hostile audit 2, part (C4): self-similar configurations (the structure that the gradient search finds).
# Atoms at t = +- c q^{-k} around t = 0 (sigma and w alternate), masses with free exponents, directions rotating by a fixed angle per scale.
# Parameters are optimized for n = 10 scales; then n = 5, 10, 20, 40 scales are compared: does N/(calA+T+T*) keep growing?
import numpy as np, sys, time
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)

def config(par, n, r, sides):
    """sides: number of sigma-sequences and w-sequences (each on the left or on the right of 0)."""
    q = 1.15+np.exp(par[0]); al = 2/(1+np.exp(-par[1])); i = 2; S = []
    for s in range(sum(sides)):
        off, amp, th0, dth, ph, side = par[i:i+6]; i += 6
        k = np.arange(n); t = .2*q**(-k-1/(1+np.exp(-off)))*(1 if side > 0 else -1)
        e = al if s < sides[0] else 2-al                                   # sigma ~ |t|^al, w ~ |t|^(2-al): scale invariance of A2 and N
        m = np.exp(amp/2)*np.abs(t)**(e/2)
        if r == 1: V = np.ones((n, 1, 1), complex)
        else: a = th0+dth*k; V = np.stack([np.cos(a)+0j, np.sin(a)*np.exp(1j*ph)], axis=1)[:, :, None]
        S.append((t, m[:, None, None]*V))
    j = lambda L: (np.concatenate([a for a, _ in L]), np.concatenate([b for _, b in L]))
    out = []
    for L in (S[:sides[0]], S[sides[0]:]):
        t, A = j(L); o = np.argsort(t); out += [t[o], A[o]]
    return out

def value(par, n, r, sides, full=False):
    ts, A, tw, B = config(par, n, r, sides)
    D = ts[None]-tw[:, None]
    if np.abs(D).min() < 1e-9*np.abs(ts).min(): return 0
    ker = 1/(np.exp(2j*np.pi*tw)[:, None]*(-np.expm1(2j*np.pi*D)))
    M = np.einsum('lji,kjq,lk->likq', B.conj(), A, ker).reshape(len(tw), len(ts)); N = np.linalg.norm(M, 2)
    def test(M, C, z1):                                                     # z1 = zeta^* - 1 (accurate near 0); rank-one masses
        K = len(z1); X0 = C[:, :, 0].conj(); best = 0
        for L in range(1, K+1):
            for s in range(K-L+1):
                k = np.arange(s, s+L); d = z1[k]-z1[k[0]]; sc = np.abs(d).max() if L > 1 else 1.0
                X = np.concatenate([X0[k], (d/sc)[:, None]*X0[k]], axis=1); X = X/np.linalg.norm(X, axis=0).clip(1e-300)
                u, sv, _ = np.linalg.svd(X, full_matrices=False); best = max(best, np.linalg.norm(M[:, k] @ u[:, sv > 1e-8*sv[0]], 2))
        return best
    T1 = test(M, A, np.expm1(-2j*np.pi*ts)); T2 = test(M.conj().T, B, np.expm1(2j*np.pi*tw))
    Sk, Wk = A @ np.swapaxes(A.conj(), 1, 2), B @ np.swapaxes(B.conj(), 1, 2)
    al = np.sort(np.concatenate([ts, tw])); cen = np.concatenate([al, (al[1:]+al[:-1])/2, .75*al[1:]+.25*al[:-1], .25*al[1:]+.75*al[:-1], [0.]])
    gap = np.diff(al); hs = np.exp(np.arange(np.log(1.), np.log(gap.min()), -.3)); a2 = 0
    for h in hs:                                                            # only centres where the scale h matters
        P = lambda t, S: np.einsum('gk,kij->gij', (2*h-h*h)/(h*h+4*(1-h)*np.sin(np.pi*(t[None]-cen[:, None]))**2), S)
        a2 = max(a2, np.linalg.eigvals(P(ts, Sk) @ P(tw, Wk)).real.max())
    a = np.sqrt(a2); v = N/(a+T1+T2)
    return (v, N/max(a, T1, T2), N, a, T1, T2) if full else v

if __name__ == "__main__":
    r = int(sys.argv[1]); budget = float(sys.argv[3]) if len(sys.argv) > 3 else 200
    for sides in ((1, 1), (2, 2)):
        t0 = time.time(); best = (0, None); runs = 0; dim = 2+6*sum(sides)
        while time.time()-t0 < budget:
            x = rng.normal(size=dim)*1.2; f = lambda z: -value(z, 6, r, sides)
            x = min((rng.normal(size=dim)*1.2 for _ in range(12)), key=f)
            res = minimize(f, x, method='Nelder-Mead', options=dict(maxfev=160, initial_simplex=np.concatenate([[x], x+.5*np.eye(dim)]))); runs += 1
            v = value(res.x, 10, r, sides)
            if v > best[0]: best = (v, res.x)
        print(f"r={r} sequences={sides} runs={runs}", " ".join("n=%d: N/sum %.4f N/max %.3f |" % ((n,)+value(best[1], n, r, sides, True)[:2]) for n in (3, 5, 10, 20, 40)), "q=%.2f" % (1.15+np.exp(best[1][0])), flush=True)
