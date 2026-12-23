# Curated by Paata Ivanisvili
# Hostile audit A, N080.  Direct attack on Theorem 1 in finite models.
# Spectrum S with N frequencies, all 2^N sign patterns (one global sign is factored out), circle cut
# into m equal cells, E = arbitrary union of (sign pattern, cell).  For b = 0 the best constant for E is
# 1/lambda_min(T_E); T_E is an explicit N x N Hermitian matrix (integrals over cells are exact), its
# least eigenvalue is recomputed with 60 digits.  E is chosen by alternating minimisation
# (f = bottom eigenvector, E = cells of least energy) from structured and random starts.
# Printed: log(ratio)/log^2(2/mu(E)).  Theorem 1 needs this to be <= C max(1, log log(2/mu(E))).
import numpy as np, math, itertools, sys, time
import mpmath as mp
mp.mp.dps = 60
rng = np.random.default_rng(7)

def patterns(N):
    P = np.array(list(itertools.product([1, -1], repeat=N-1)), dtype=float)
    return np.hstack([np.ones((len(P), 1)), P])           # xi_{first} = 1 by the global sign symmetry

class Model:
    def __init__(self, S, m):
        self.S = np.array(S, dtype=float); self.N = len(S); self.m = m
        self.P = patterns(self.N)
        # 4-point Gauss nodes in each cell for the energies used in the search
        x, w = np.polynomial.legendre.leggauss(4)
        self.w = w/2
        th = (np.arange(m)[:, None]+(x[None, :]+1)/2)/m
        self.B = np.exp(2j*np.pi*th.reshape(-1)[None, :]*self.S[:, None])   # N x 4m
    def energy(self, a):
        F = (self.P*a[None, :]) @ self.B                    # patterns x 4m
        e = (np.abs(F)**2).reshape(len(self.P), self.m, 4) @ self.w
        return e                                            # mean of |f|^2 over the cell
    def TE(self, mask):
        """float matrix of T_E, normalised so that T_Q = I"""
        D = self.S[:, None]-self.S[None, :]
        c = (np.arange(self.m)+0.5)/self.m
        # section transforms
        K = np.zeros((self.N, self.N), complex)
        idx = np.nonzero(mask.any(axis=1))[0]
        dvals, inv = np.unique(D, return_inverse=True); inv = inv.reshape(D.shape)
        ker = np.exp(2j*np.pi*np.outer(c, -dvals))*np.sinc(dvals/self.m)[None, :]/self.m
        G = mask[idx].astype(float) @ ker                   # patterns x dvals : int_{E_w} e(-(k-l) theta)
        for r, i in enumerate(idx):
            v = self.P[i]
            K += np.outer(v, v)*G[r][inv]
        return K/len(self.P)
    def lam_min_exact(self, mask):
        N = self.N; m = self.m
        idx = np.nonzero(mask.any(axis=1))[0]
        D = {}
        M = mp.matrix(N, N)
        # group patterns with equal sections to save time
        secs = {}
        for i in idx:
            secs.setdefault(mask[i].tobytes(), []).append(i)
        for key, L in secs.items():
            sec = np.frombuffer(key, dtype=bool)
            cells = np.nonzero(sec)[0]
            # runs of consecutive cells -> exact integrals over arcs
            runs = []
            st = cells[0]; pr = cells[0]
            for c in cells[1:]:
                if c != pr+1:
                    runs.append((st, pr+1)); st = c
                pr = c
            runs.append((st, pr+1))
            V = self.P[L]; W = V.T @ V                      # integer matrix
            cache = {}
            for a in range(N):
                for b in range(a+1):
                    d = int(self.S[b]-self.S[a])
                    if d not in cache:
                        if d == 0:
                            cache[d] = mp.mpf(len(cells))/m
                        else:
                            s = mp.mpc(0)
                            for (u, v) in runs:
                                s += mp.expjpi(mp.mpf(2*d*int(v))/m)-mp.expjpi(mp.mpf(2*d*int(u))/m)
                            cache[d] = s/(2j*mp.pi*d)
                    val = cache[d]*int(W[a, b])
                    M[a, b] += val
                    if a != b:
                        M[b, a] += mp.conj(val)
        M = M/len(self.P)
        ev = mp.eighe(M, eigvals_only=True)
        return min(ev)

def search(mod, nu, starts, iters=60):
    tot = len(mod.P)*mod.m
    q = max(1, int(round(nu*tot)))
    best = (np.inf, None)
    for a in starts:
        a = np.asarray(a, complex); a = a/np.linalg.norm(a)
        last = None
        for it in range(iters):
            e = mod.energy(a).ravel()
            sel = np.argpartition(e, q-1)[:q]
            mask = np.zeros(tot, bool); mask[sel] = True
            mask = mask.reshape(len(mod.P), mod.m)
            if last is not None and (mask == last).all():
                break
            last = mask
            K = mod.TE(mask)
            w, V = np.linalg.eigh(K)
            a = np.conj(V[:, 0]) if False else V[:, 0]
        if w[0] < best[0]:
            best = (w[0], mask)
    return q/tot, best[1]

def binom_starts(N):
    out = []
    for k in range(1, N):
        v = np.zeros(N); v[:k+1] = [math.comb(k, j) for j in range(k+1)]
        out.append(v); out.append(v*(-1.0)**np.arange(N))
    return out

if __name__ == '__main__':
    t0 = time.time()
    specs = {
        'AP 0..7': list(range(8)),
        'lacunary 4^j': [4**j for j in range(7)],
        'lacunary 2^j': [2**j for j in range(8)],
        'squares': [j*j for j in range(8)],
        'two APs far apart': [0, 1, 2, 3, 400, 401, 402, 403],
        'Sidon': [0, 1, 4, 9, 15, 22, 32, 34],
    }
    print('model, log2(1/nu), log ratio, log ratio/log^2(2/nu), log ratio/(log^2(2/nu)*max(1,loglog))')
    mx = 0
    for name, S in specs.items():
        N = len(S)
        m = 512 if max(S) < 600 else 4096
        if name == 'lacunary 4^j':
            m = 8192
        mod = Model(S, m)
        starts = binom_starts(N)+[rng.normal(size=N)+1j*rng.normal(size=N) for _ in range(6)]
        starts += [np.eye(N)[0]+0.999*np.eye(N)[1], np.array([1.0]+[1.0/(N-1)]*(N-1))]   # few large coefficients
        for e in range(2, 11, 2):
            nu, mask = search(mod, 2.0**-e, starts)
            lam = mod.lam_min_exact(mask)
            lr = float(-mp.log(lam)); y = math.log(2/nu)
            r = lr/y**2; r2 = r/max(1, math.log(y)); mx = max(mx, r)
            print(f'{name:20s} {math.log2(1/nu):6.2f} {lr:9.3f} {r:7.3f} {r2:7.3f}', flush=True)
        print(f'   [{time.time()-t0:.0f} s]', flush=True)
    print('largest log ratio/log^2(2/nu):', round(mx, 3))
