# Curated by Paata Ivanisvili
"""Theorem 1 / Corollary 2 for small chains: rho(Lambda) = min over real a of int_I |f| / sum |a_j|/j.  (Real coefficients are enough up to the factor 2/pi, paper/mps-critical-length, Remark on real coefficients.)
For a fixed sign pattern u: LP  min int |f|  subject to  sum u_j a_j / j = 1, with |z| replaced by the maximum of Re(e^{-i theta} z) over 16 directions (value between cos(pi/16) |z| and |z|).
Chains 0, 1/2, 0, 1/2, ... with m dyadic blocks (Corollary 2), compared with the same number of consecutive integers.  m = 2, 3: all sign patterns, so the minimum is global (up to 2 percent)."""
import numpy as np, itertools, sys, time
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack, identity, kron
rng = np.random.default_rng(3); D = 16
def chain(m, th): return np.concatenate([th[i - 1] + np.arange(2**i, 2**(i + 1) - 1) for i in range(1, m + 1)])
class Prob:
    def __init__(self, lam):
        lam = lam - lam.mean(); N = len(lam); n = int(1.1*(lam[-1] - lam[0])) + 24; x, w = np.polynomial.legendre.leggauss(n); t = (x + 1)/4; self.w = w/4*2; self.N, self.n = N, n
        ph = np.exp(2j*np.pi*t[:, None]*lam[None]); rows = [np.real(np.exp(-2j*np.pi*d/D)*ph) for d in range(D)]; self.ph = ph
        self.A = hstack([csr_matrix(np.vstack(rows)), csr_matrix(-np.kron(np.ones((D, 1)), np.eye(n)))]).tocsr(); self.j = np.arange(1, N + 1)
    def solve(self, u):
        r = linprog(np.concatenate([np.zeros(self.N), self.w]), A_ub=self.A, b_ub=np.zeros(D*self.n), A_eq=np.concatenate([u/self.j, np.zeros(self.n)])[None], b_eq=[1.0], bounds=[(None, None)]*self.N + [(0, None)]*self.n, method='highs')
        a = r.x[:self.N]; return a, self.rho(a)
    def rho(self, a): return float(self.w@np.abs(self.ph@a)/np.sum(np.abs(a)/self.j))
    def local(self, u, it=12):
        best = 9.
        for _ in range(it):
            a, r = self.solve(u); v = np.where(a >= 0, 1.0, -1.0)
            if r > best - 1e-6: break
            best, u, self.a = r, v, a
        return best
if __name__ == "__main__":
    for m in (2, 3):
        for name, lam in (("alternating 0,1/2", chain(m, [.5*(i % 2) for i in range(1, m + 1)])), ("integers", np.arange(1., 2**(m + 1) - 1 - m))):
            P = Prob(lam); t0 = time.time(); N = P.N; res = [P.solve(np.array((1,) + s, float))[1] for s in itertools.product((1, -1), repeat=N - 1)]
            print(f"m={m} N={N:3d} {name:18s}: all {len(res)} sign patterns: min rho = {min(res):.4f}   ({time.time() - t0:.0f} s)", flush=True)
    for m, st in ((4, 24), (5, 8)):
        for name, lam in (("alternating 0,1/2", chain(m, [.5*(i % 2) for i in range(1, m + 1)])), ("random twists", chain(m, rng.random(m))), ("integers", np.arange(1., 2**(m + 1) - 1 - m))):
            P = Prob(lam); t0 = time.time(); U = [np.ones(P.N), (-1.0)**P.j] + [rng.choice([-1., 1.], P.N) for _ in range(st - 2)]; res = [P.local(u) for u in U]
            print(f"m={m} N={P.N:3d} {name:18s}: {st} starts, alternating LP: min rho = {min(res):.4f}, median {np.median(res):.4f}   ({time.time() - t0:.0f} s)", flush=True)
