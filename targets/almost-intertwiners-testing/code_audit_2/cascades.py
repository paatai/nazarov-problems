# Curated by Paata Ivanisvili
# N013, hostile audit 2, part (C2): N/(calA+Test+Test*) for large matrix cascades (up to 512 atoms per measure, r = 1, 2, 3).
# Only a subset of the arcs is tested (many lengths, all starting atoms), so the printed ratio is an UPPER bound for the true one.
# If Theorem 1 were false for some multi-scale matrix structure, the ratio should grow with the depth.
import numpy as np, sys, time
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def lengths(n):
    L = [1, 2, 3]; k = 4
    while k < n: L += [k, k+k//2]; k *= 2
    return sorted(set([l for l in L if l < n]))+[n]

def tests(M, Cs, zz, r):
    """sup over arcs of |T(1_I p)|/|1_I p|; Cs[k] = A_k^* (q x r), zz = conj(zeta) or xi, M : block matrix (rows) x (n q)."""
    n, q = Cs.shape[0], Cs.shape[1]
    D = np.concatenate([Cs, zz[:, None, None]*Cs], axis=2)                       # n x q x 2r
    MD = np.einsum('akq,kqc->kac', M.reshape(M.shape[0], n, q), D)                # n x rows x 2r
    G = np.einsum('kqa,kqb->kab', D.conj(), D)
    S = np.concatenate([np.zeros((1,)+MD.shape[1:], complex), np.cumsum(np.concatenate([MD, MD]), axis=0)])
    Gs = np.concatenate([np.zeros((1, 2*r, 2*r), complex), np.cumsum(np.concatenate([G, G]), axis=0)])
    best = 0
    for L in lengths(n):
        a = np.arange(n) if L < n else np.array([0])
        X = S[a+L]-S[a]; H = np.einsum('kia,kib->kab', X.conj(), X); Gg = Gs[a+L]-Gs[a]
        c = zz[(a+L//2) % n]; s = 2*np.pi*L/n                                      # basis 1, (z-c)/s
        B = np.zeros((len(a), 2*r, 2*r), complex); I = np.eye(r)
        B[:, :r, :r] = I; B[:, r:, r:] = I/s; B[:, :r, r:] = -c[:, None, None]*I/s
        H = np.einsum('kba,kbc,kcd->kad', B.conj(), H, B); Gg = np.einsum('kba,kbc,kcd->kad', B.conj(), Gg, B)
        w, U = np.linalg.eigh((Gg+np.swapaxes(Gg.conj(), 1, 2))/2)
        inv = np.where(w > 1e-9*w[:, -1:], 1/np.sqrt(np.maximum(w, 1e-300)), 0)
        W = U*inv[:, None, :]; K = np.einsum('kba,kbc,kcd->kad', W.conj(), H, W)
        best = max(best, np.linalg.eigvalsh((K+np.swapaxes(K.conj(), 1, 2))/2)[:, -1].max())
    return np.sqrt(best)

def ratio(A, B, ts, tw):
    n, r = A.shape[0], A.shape[1]
    zs, zw = np.exp(2j*np.pi*ts), np.exp(2j*np.pi*tw)
    M = np.einsum('lji,kjq,lk->likq', B.conj(), A, 1/(zw[:, None]-zs[None, :])).reshape(n*B.shape[2], n*A.shape[2])
    N = np.linalg.norm(M, 2)
    T1 = tests(M, np.swapaxes(A.conj(), 1, 2), zs.conj(), r); T2 = tests(M.conj().T, np.swapaxes(B.conj(), 1, 2), zw, r)
    a2 = 0; cen = np.concatenate([ts, tw, (ts+tw)/2]); Sk = A @ np.swapaxes(A.conj(), 1, 2); Wk = B @ np.swapaxes(B.conj(), 1, 2)
    h = 1.0
    while h > .1/n:
        def P(t, S): return np.einsum('gk,kij->gij', (2*h-h*h)/(h*h+4*(1-h)*np.sin(np.pi*(t[None]-cen[:, None]))**2), S)
        ev = np.linalg.eigvals(P(ts, Sk) @ P(tw, Wk)).real.max(); a2 = max(a2, ev); h /= 1.6
    return N, np.sqrt(a2), T1, T2

def herm(r, amp):
    X = rng.normal(size=(r, r))+1j*rng.normal(size=(r, r)); X = (X+X.conj().T)/2
    return amp*X/np.linalg.norm(X, 2)

def cascade(r, d, amp, mode):
    """positive matrix martingale: children W^{1/2}(1 +- X)W^{1/2}, |X| = amp < 1."""
    W = np.eye(r, dtype=complex)[None]
    for j in range(d):
        out = []
        for M in W:
            w, U = np.linalg.eigh(M); R = U*np.sqrt(np.maximum(w, 0))
            if mode == 'rot' and r > 1:                                            # directions rotate with the scale: DPTV-like
                th = j*0.9; v = np.zeros(r, complex); v[0], v[1] = np.cos(th), np.sin(th); u = R.conj().T @ np.linalg.solve(R @ R.conj().T, v); u /= np.linalg.norm(u)
                X = amp*np.outer(u, u.conj())*rng.choice([-1, 1])
            else: X = herm(r, amp)
            out += [R @ (np.eye(r)+X) @ R.conj().T, R @ (np.eye(r)-X) @ R.conj().T]
        W = np.array(out)
    return W

def root(W):
    w, U = np.linalg.eigh((W+np.swapaxes(W.conj(), 1, 2))/2); return U*np.sqrt(np.maximum(w, 0))[:, None, :]

if __name__ == "__main__":
    dmax = int(sys.argv[2]) if len(sys.argv) > 2 else 8; reps = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    for r in (1, 2, 3):
        for mode in ('dual', 'indep', 'rot'):
            for amp in (.5, .85):
                row = []
                for d in range(3, dmax+1):
                    n = 2**d; ts = np.arange(n)/n; tw = ts+.5/n; best = (0,)
                    for q in range(reps if d < 8 else 1):
                        W = cascade(r, d, amp, mode if mode == 'rot' else 'x')
                        if mode == 'indep': S = cascade(r, d, amp, 'x')
                        else: S = np.linalg.inv(W)
                        N, a, t1, t2 = ratio(root(S)/np.sqrt(n), root(W)/np.sqrt(n), ts, tw); R = N/(a+t1+t2)
                        if R > best[0]: best = (R, N/max(a, t1, t2), a, N)
                    row.append('%d: %.3f/%.2f (A %.2g N %.2g)' % (n, best[0], best[1], best[2], best[3]))
                print(f'r={r} {mode:5s} amp={amp}  n: N/sum / N/max   '+'  '.join(row), flush=True)
