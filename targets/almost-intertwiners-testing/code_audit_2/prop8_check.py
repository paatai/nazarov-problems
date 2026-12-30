# Curated by Paata Ivanisvili
# N013, hostile audit 2: direct test of Proposition 8 (kappa = 6, gamma = 1/6, good arcs as in 4.2).
# K = norm of f -> ( Delta'_J T Pi_j f )_{J in D'_{j+6} good, 0 <= j <= n} from L^2(sigma) to L^2(w), against calA + Test (no Test*).
# w consists of clusters of 4 atoms, one cluster in a good arc J for (almost) every Q in D_j, j <= n. Rank of the masses may be < r.
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
KAP, GAM = 6, 1/6; U = 2.0**(-KAP/2)

def proj(X):
    """orthogonal projection onto the column space of X."""
    u, s, _ = np.linalg.svd(X, full_matrices=False); u = u[:, s > 1e-10*max(s.max(), 1e-300)]; return u @ u.conj().T

def example(r, n, spread, shift):
    ns = 2**(n+1); ts = (np.arange(ns)+rng.random(ns))/ns                                   # sigma: one atom per arc of generation n+1
    rk = int(rng.integers(1, r+1))
    A = (rng.normal(size=(ns, r, rk))+1j*rng.normal(size=(ns, r, rk)))*np.exp(spread*rng.normal(size=ns))[:, None, None]
    J = []; used = []
    for j in range(n+1):
        for i in range(2**j):
            for tr in range(30):
                m = np.floor(((i+rng.random())*2.0**-j-shift)*2**(j+KAP)); a = m*2.0**-(j+KAP)+shift; b = a+2.0**-(j+KAP)
                ok = all(min(abs(a-e), abs(b-e)) >= U*2.0**(-GAM*j-(1-GAM)*k) and not (a <= e <= b)
                         for k in range(1, j+1) for e in (np.round(a*2**k)/2**k, np.round(b*2**k)/2**k)) if j else True
                if j == 0: ok = 0 <= a and b <= 1
                if ok and a >= i*2.0**-j and b <= (i+1)*2.0**-j and all(b <= c or a >= d for c, d in used):
                    J.append((j, a, b)); used.append((a, b)); break
    tw, B, own = [], [], []
    for q, (j, a, b) in enumerate(J):
        amp = np.exp(spread*rng.normal())
        for s in np.sort(rng.random(4)):
            tw.append(a+(b-a)*s); B.append((rng.normal(size=(r, rk))+1j*rng.normal(size=(r, rk)))*amp*2.0**(-j/2)); own.append(q)
    return ts, A, np.array(tw), np.array(B), J, np.array(own)

def norms(r, n, spread):
    ts, A, tw, B, J, own = example(r, n, spread, rng.random()/2**(n+KAP)); q = A.shape[2]
    zs, zw = np.exp(2j*np.pi*ts), np.exp(2j*np.pi*tw); ns, nw = len(ts), len(tw)
    M = np.einsum('lji,kjq,lk->likq', B.conj(), A, 1/(zw[:, None]-zs[None])).reshape(nw*q, ns*q)
    Xs = np.concatenate([np.swapaxes(A.conj(), 1, 2), zs.conj()[:, None, None]*np.swapaxes(A.conj(), 1, 2)], axis=2)
    Xw = np.concatenate([np.swapaxes(B.conj(), 1, 2), zw[:, None, None]*np.swapaxes(B.conj(), 1, 2)], axis=2)
    Pi = []
    for j in range(n+1):
        P = np.zeros((ns*q, ns*q), complex); g = np.floor(ts*2**j).astype(int)
        for i in range(2**j):
            k = np.where(g == i)[0]
            if len(k): ix = (k[:, None]*q+np.arange(q)).ravel(); P[np.ix_(ix, ix)] = proj(Xs[k].reshape(-1, 2*r))
        Pi.append(P)
    rows = []
    for a, (j, lo, hi) in enumerate(J):
        k = np.where(own == a)[0]; ix = (k[:, None]*q+np.arange(q)).ravel(); mid = (lo+hi)/2
        D = -proj(Xw[k].reshape(-1, 2*r)); pos = tw[k] >= mid
        for side in (False, True):
            s = np.where(pos == side)[0]
            if len(s): iy = (s[:, None]*q+np.arange(q)).ravel(); D[np.ix_(iy, iy)] += proj(Xw[k[s]].reshape(-1, 2*r))
        rows.append(D @ M[ix] @ Pi[j])
    K = np.linalg.norm(np.concatenate(rows), 2); N = np.linalg.norm(M, 2)
    best = 0                                                                                 # tests on all arcs of consecutive sigma-atoms
    for L in list(range(1, min(ns, 9)))+[l for l in (12, 16, 24, 32, 48, 64, 96, 128) if l < ns]+[ns]:
        for s in range(ns if L < ns else 1):
            k = (s+np.arange(L)) % ns; ix = (k[:, None]*q+np.arange(q)).ravel()
            c = zs[k[L//2]].conj(); Y = Xs[k].copy(); Y[:, :, r:] = (Y[:, :, r:]-c*Y[:, :, :r])*ns/L
            u, sv, _ = np.linalg.svd(Y.reshape(-1, 2*r), full_matrices=False); u = u[:, sv > 1e-9*sv.max()]
            best = max(best, np.linalg.norm(M[:, ix] @ u, 2))
    Sk, Wk = A @ np.swapaxes(A.conj(), 1, 2), B @ np.swapaxes(B.conj(), 1, 2); cen = np.concatenate([ts, tw]); a2 = 0; h = 1.0
    while h > 2.0**-(n+KAP+3):
        P = lambda t, S: np.einsum('gk,kij->gij', (2*h-h*h)/(h*h+4*(1-h)*np.sin(np.pi*(t[None]-cen[:, None]))**2), S)
        a2 = max(a2, np.linalg.eigvals(P(ts, Sk) @ P(tw, Wk)).real.max()); h /= 1.7
    return K, np.sqrt(a2), best, N, len(J)

if __name__ == "__main__":
    for r in (1, 2):
        for spread in (0.5, 2.0):
            out = []
            for n in (1, 2, 3, 4, 5):
                V = [norms(r, n, spread) for _ in range(6 if n < 4 else 3)]
                i = int(np.argmax([v[0]/(v[1]+v[2]) for v in V])); v = V[i]
                out.append(f"n={n}: {v[0]/(v[1]+v[2]):.4f} (K/N {v[0]/v[3]:.3f}, {v[4]} arcs)")
            print(f"r={r} spread={spread}  max K/(A+T):  "+"  ".join(out), flush=True)
