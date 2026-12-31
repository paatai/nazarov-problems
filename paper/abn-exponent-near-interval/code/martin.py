# Curated by Paata Ivanisvili
"""Martin function of a finite union of intervals (double precision, graded meshes).
theta' = prod(z-xi_i)/sqrt(prod (z-a_i)(z-b_i)); the xi_i are fixed by int_{a_i}^{b_i} theta' = 0.
Used only for numerical tests, not in the proofs."""
import numpy as np
GX, GW = np.polynomial.legendre.leggauss(12)

def half_nodes(h, smin):
    """nodes s, weights for int_0^h f(s) ds, f ~ s^{-1/2}: s = v^2, geometric panels in v down to sqrt(smin)"""
    top = np.sqrt(h); lo = np.sqrt(smin); e = [top]
    while e[-1] > lo: e.append(e[-1]/1.7)
    e.append(0.0); e = np.array(e[::-1])
    v = (.5*(e[1:]+e[:-1])[:, None]+.5*(e[1:]-e[:-1])[:, None]*GX[None, :]).ravel()
    w = (.5*(e[1:]-e[:-1])[:, None]*GW[None, :]).ravel()
    return v*v, 2*v*w

class Martin:
    def __init__(self, comps, smin=1e-14):
        self.c = sorted((float(a), float(b)) for a, b in comps); N = len(self.c); self.N = N
        self.nodes = []; A = np.zeros((N, N)); rhs = np.zeros(N)
        for i, (a, b) in enumerate(self.c):
            s, w = half_nodes(.5*(b-a), smin*max(b-a, 1e-6))
            x = np.concatenate([a+s, (b-s)[::-1]]); W = np.concatenate([w, w[::-1]])
            sa = np.concatenate([s, (b-a-s)[::-1]]); sb = np.concatenate([b-a-s, s[::-1]])
            g = W/np.sqrt(sa*sb)
            for j, (c, d) in enumerate(self.c):
                if j != i:
                    if j < i: u1 = sa+(a-c); u2 = sa+(a-d)
                    else: u1 = sb+(c-b); u2 = sb+(d-b)
                    g = g/np.sqrt(u1*u2)
            B = self._basis(x)
            for j in range(N): A[i, j] = np.sum(g*B[j])
            rhs[i] = -np.sum(g*B[N]); self.nodes.append((x, g, B))
        r = np.abs(A).max(axis=1); A = A/r[:, None]; rhs = rhs/r; k = np.abs(A).max(axis=0)
        self.p = np.linalg.solve(A/k[None, :], rhs)/k
        self.h = []; self.vals = []
        for (x, g, B) in self.nodes:
            f = (B[N]+sum(self.p[j]*B[j] for j in range(N)))*g
            c = np.cumsum(f); u = np.abs(c-.5*f); self.vals.append((x, u))
        for i in range(N): self.h.append(self._height(i))

    def _basis(self, x):
        """prod_{j != i}(x-m_j), i < N, and prod_j (x-m_j), m_j = midpoints"""
        m = [.5*(a+b) for a, b in self.c]; out = []
        for i in range(self.N+1):
            t = np.ones_like(np.asarray(x, float))
            for j in range(self.N):
                if j != i: t = t*(x-m[j])
            out.append(t)
        return out

    def _P(self, x):
        B = self._basis(x)
        return B[self.N]+sum(self.p[j]*B[j] for j in range(self.N))

    def _height(self, i):
        """integral of |theta'| from a_i to the critical point"""
        a, b = self.c[i]; lo, hi = 0.0, b-a; s0 = self._P(a)
        for _ in range(80):
            mid = .5*(lo+hi)
            if self._P(a+mid)*s0 > 0: lo = mid
            else: hi = mid
        s, w = half_nodes(lo, 1e-14*max(b-a, 1e-6)); sa = s; sb = (b-a)-s
        g = w/np.sqrt(sa*sb)
        for j, (c, d) in enumerate(self.c):
            if j < i: g = g/np.sqrt((sa+(a-c))*(sa+(a-d)))
            if j > i: g = g/np.sqrt((sb+(c-b))*(sb+(d-b)))
        return abs(np.sum(self._P(a+s)*g))

    def heights(self): return self.h
    def m(self): return max(self.h)
    def measure(self): return sum(b-a for a, b in self.c)
    def defect(self): return self.measure()-2*self.m()
    def on_comp(self, i): return self.vals[i]
    def value(self, z):
        """u(z) for complex z off R: |Im z| + Poisson integral of u"""
        z = complex(z); y = abs(z.imag); s = y
        for x, u in self.vals:
            f = u/((x-z.real)**2+y*y); s += y/np.pi*np.sum(.5*(f[1:]+f[:-1])*np.diff(x))
        return s

if __name__ == '__main__':
    M = Martin([(-.5, .5)]); print('interval: m =', M.m())
    for g in (1e-1, 1e-3, 1e-6, 1e-9):
        M = Martin([(-1, -g/2), (g/2, 1)]); print('two intervals, gap', g, ': m =', M.m(), 'defect', M.defect())
