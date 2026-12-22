# Curated by Paata Ivanisvili
"""Attempt to violate Theorems 16 and 18: local minimization of rho = int_I|f| / sum|a_j|/j over complex a for sets of the two classes and growing N.
Alternation: for fixed phases u the problem min int|f| subject to Re sum conj(u_j) a_j/j = 1 is convex (iteratively reweighted least squares),
then u_j := a_j/|a_j|.  Several starts.  Midpoint grid with 6 points per frequency.  Evidence only."""
import sys
import time
import numpy as np


def solve(lam, u, w0, M, it):
    t = (np.arange(M)+.5)/M-.5; A = np.exp(2j*np.pi*np.outer(lam, t)); c = u*w0; w = np.ones(M); best = None
    for _ in range(it):
        G = (A*w)@A.conj().T/M; G[np.diag_indices(len(lam))] += 1e-11*np.trace(G).real/len(lam)
        x = np.linalg.solve(G.conj(), c); a = x/np.real(np.vdot(c, x)); f = a@A; v = np.mean(np.abs(f))/np.sum(np.abs(a)*w0)
        if best is None or v < best[0]: best = (v, a)
        w = 1/np.maximum(np.abs(f), 1e-3*np.mean(np.abs(f)))
    return best


def search(lam, starts, outer, rng):
    N = len(lam); w0 = 1/np.arange(1, N+1); M = 6*int(np.ceil(lam[-1]-lam[0]+2)); res = []
    lg = np.floor(np.log2(np.arange(1, N+1)))
    for s in range(starts):
        u = {0: np.ones(N), 1: np.exp(1j*np.pi*lam), 2: (-1.)**lg, 3: np.exp(1j*np.pi*lam)*(-1.)**lg}.get(s, np.exp(2j*np.pi*rng.random(N))).astype(complex)
        old = 9.
        for _ in range(outer):
            v, a = solve(lam, u, w0, M, 12); u = np.where(np.abs(a) > 1e-14, a/np.maximum(np.abs(a), 1e-300), 1)
            if old-v < 1e-4: break
            old = v
        res.append(v)
    return min(res), np.median(res)


def sparse(start, n, K, eta, f):
    g = np.ones(n-1); g[K-1::K] = 1+eta; return start+f+np.concatenate([[0], np.cumsum(g)])


def family(name, m):
    A = []; x = 1.
    for i in range(m):
        n = 2**i
        if name == 'integers': B = x+np.arange(n)
        elif name == 'T16: Z / sparse K=2 eta=.5': B = x+np.arange(n) if i % 2 == 0 else sparse(x, n, 2, .5, .5)
        elif name == 'T16: Z / sparse K=4 eta=.2': B = x+np.arange(n) if i % 2 == 0 else sparse(x, n, 4, .2, .37)
        elif name == 'T16: Z / sparse K=8 eta=.1': B = x+np.arange(n) if i % 2 == 0 else sparse(x, n, 8, .1, .5)
        elif name == 'T18: as K=4, last three odd blocks runs in 1/2+Z':
            B = x+np.arange(n) if i % 2 == 0 else (x+.5+np.arange(n) if i >= m-6 else sparse(x, n, 4, .2, .37))
        elif name == 'outside the classes: dyadic chain Z, 1/2+Z': B = x+np.arange(n)+.5*(i % 2)
        A += list(B); x = np.ceil(A[-1]-1e-9)+1
    A = np.array(A); assert np.diff(A).min() > 1-1e-9; return A


if __name__ == '__main__':
    rng = np.random.default_rng(3); mm = int(sys.argv[1]) if len(sys.argv) > 1 else 8; t0 = time.time()
    for name in ['integers', 'T16: Z / sparse K=2 eta=.5', 'T16: Z / sparse K=4 eta=.2', 'T16: Z / sparse K=8 eta=.1', 'T18: as K=4, last three odd blocks runs in 1/2+Z',
                 'outside the classes: dyadic chain Z, 1/2+Z']:
        out = []
        for m in range(4, mm+1):
            lam = family(name, m); r = search(lam, 8 if m <= 7 else 5, 25 if m <= 7 else 10, rng); out.append('N=%d: %.3f' % (len(lam), r[0]))
        print('%-52s %s   [%.0fs]' % (name, '  '.join(out), time.time()-t0), flush=True)
