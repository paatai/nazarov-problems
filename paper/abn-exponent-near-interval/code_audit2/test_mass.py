# Curated by Paata Ivanisvili
"""Lemma 2.6 with a quadrature that resolves gaps of any size.
Set given by lengths L_i and gaps g_i.  On component i use the distance t to the nearest end point,
t = L_i sin^2(phi/2); all other distances are sums of lengths and gaps (no cancellation).
Geometric mesh in phi towards the end points, 12 point Gauss on each panel."""
import numpy as np
gx, gw = np.polynomial.legendre.leggauss(12)

class M2:
    def __init__(self, L, g):
        self.L = np.array(L, float); self.g = np.array(g, float); n = self.n = len(L)
        self.tot = self.L.sum()+self.g.sum(); self.lead = (self.tot/2)**n/2.0**(n-1)
        self.a = np.r_[0, np.cumsum(self.L[:-1]+self.g)]; A = np.zeros((n, n+1))
        self.K = 60
        br = np.r_[0, (np.pi/2)*2.0**(-np.arange(self.K, -1, -1.0))]
        self.br = br
        for i in range(n):
            for side in (0, 1):
                A[i] += self.integ(i, side, br)
        co = np.linalg.solve(A[:, :n], -A[:, n]); self.co = np.r_[co, 1.0]*self.lead
        # check of the solution: number of sign changes = one per component
    def nodes(self, br):
        h = np.diff(br)/2; m = (br[1:]+br[:-1])/2
        return (m[:, None]+h[:, None]*gx[None, :]).ravel(), (h[:, None]*gw[None, :]).ravel()
    def data(self, i, side, phi):
        t = self.L[i]*np.sin(phi/2)**2            # distance from the end point (side 0 left, 1 right)
        w = np.ones_like(t); L, g = self.L, self.g
        dl = t if side == 0 else None
        # distances to the end points of the components on the same side as the nearest end, and on the other side
        s = 0.0
        rng = range(i-1, -1, -1) if side == 0 else range(i+1, self.n)
        for j in rng:
            s += g[j] if side == 0 else g[j-1]
            w = w/np.sqrt((s+t)*(s+L[j]+t)); s += L[j]
        s = 0.0; far = L[i]-t
        rng = range(i+1, self.n) if side == 0 else range(i-1, -1, -1)
        for j in rng:
            s += g[j-1] if side == 0 else g[j]
            w = w/np.sqrt((s+far)*(s+L[j]+far)); s += L[j]
        x = self.a[i]+t if side == 0 else self.a[i]+L[i]-t
        return x, w
    def basis(self, x):
        return np.polynomial.chebyshev.chebvander((x-self.tot/2)/(self.tot/2), self.n)
    def integ(self, i, side, br):
        phi, wt = self.nodes(br); x, w = self.data(i, side, phi)
        return (self.basis(x)*(w*wt)[:, None]).sum(axis=0)
    def compmax(self, i):
        """max of u on component i = |integral from an end point to the zero of p|"""
        p = lambda x: np.polynomial.chebyshev.chebval((x-self.tot/2)/(self.tot/2), self.co)
        lo, hi = 0.0, self.L[i]; a = self.a[i]; flo = p(a); fhi = p(a+hi)
        if flo*fhi > 0: return None
        for _ in range(200):
            m = 0.5*(lo+hi)
            if p(a+m)*flo > 0: lo = m
            else: hi = m
        c = 0.5*(lo+hi)
        if c <= self.L[i]/2: side, t = 0, c
        else: side, t = 1, self.L[i]-c
        ph = 2*np.arcsin(np.sqrt(min(1, max(t/self.L[i], 0))))
        br = np.r_[0, ph*2.0**(-np.arange(self.K, -1, -1.0))]
        return abs(self.integ(i, side, br) @ self.co), c
    def max(self):
        best = (-1, 0, 0)
        for i in range(self.n):
            r = self.compmax(i)
            if r is None: return None
            if r[0] > best[0]: best = (r[0], r[1], i)
        return best

def test(L, g):
    M = M2(L, g); r = M.max()
    if r is None: return None
    m, c, i0 = r; d = sum(L)-2*m
    if d > 0.1: return 0, d
    out = 0
    for side in (1, -1):
        G = 0.0; i = i0
        while 0 <= i+side < len(L):
            G += g[i] if side == 1 else g[i-1]
            i += side
            q = sum(L[i:]) if side == 1 else sum(L[:i+1])
            GG = min(G, q/200)
            out = max(out, q/(10*np.log(q/GG))/d)
    return out, d

if __name__ == "__main__":
    print("one interval:", M2([1.0], []).max(), " two halves, gap 0.25/1.75 (compare martin.py):", M2([.75, .75], [.5]).max())
    # comparison with the elliptic asymptotics is not needed: check against the crude code for moderate gaps
    from martin import Martin
    rng = np.random.default_rng(3); err = 0
    for _ in range(200):
        n = rng.integers(2, 7); L = rng.dirichlet(np.ones(n))+0.02; g = np.exp(rng.uniform(-4, 0, n-1))
        a = np.r_[0, np.cumsum(L[:-1]+g)]; err = max(err, abs(M2(L, g).max()[0]-Martin(list(zip(a, a+L))).max()[0]))
    print("difference of the two codes for moderate gaps:", err)
    best = (0, None); bad = 0; cnt = 0; neg = 0
    for it in range(6000):
        n = rng.integers(2, 8); L = rng.dirichlet(np.ones(n)*rng.uniform(0.2, 3)); L = np.maximum(L, 1e-6); L /= L.sum()
        g = np.exp(rng.uniform(-25, -2, n-1)); r = test(list(L), list(g))
        if r is None: bad += 1; continue
        cnt += r[0] > 0; neg = min(neg, r[1])
        if r[0] > best[0]: best = (r[0], (L, g, r[1]))
    print("random sets: used %d, rejected %d, smallest d(S) = %.2e, max ratio (must be <=1) = %.4f" % (cnt, bad, neg, best[0])); print(best[1])
    bb = 0
    for q in (1e-5, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.2, 0.3, 0.4, 0.45, 0.499):
        for lg in np.linspace(np.log(200), 60, 45):
            r = test([1-q, q], [q*np.exp(-lg)])
            if r and r[0] > bb: bb = r[0]; arg = (q, lg, r[1])
    print("two components: max ratio =", bb, "at q, log(q/G), d =", arg)
    bb = 0
    for q in (1e-4, 1e-3, 1e-2, 0.05, 0.1, 0.2, 0.3):
        for lg in np.linspace(np.log(200), 60, 30):
            r = test([q, 1-2*q, q], [q*np.exp(-lg)]*2)
            if r and r[0] > bb: bb = r[0]; arg = (q, lg, r[1])
    print("three components, symmetric: max ratio =", bb, arg)
