# Curated by Paata Ivanisvili
"""Explicit solution of the problem for arbitrary filtrations (Theorem 3 of constructor_A.md).

r on [0,Q):  r=0 on [0,1],   int_0^m dm'/(r(1+kap m)-r(m')) = 1/2  for 0<m<Q,   kap=1-1/Q;   C*(Q)=lim_{m->Q} r(m).
r is computed on a grid that is geometric in u=1-m/Q near m=Q; between nodes r is linear, and the integral is then exact.
usage: python3 general_solution.py Q1,Q2,... [nodes per unit]
"""
import sys
import numpy as np

class General:
    def __init__(self, Q, n=1500, umin=1e-9):
        self.Q, self.kap = Q, 1 - 1/Q
        u = np.concatenate([1 - np.linspace(0, 1, n+1)[:-1], np.geomspace(1.0/n, umin, n)])
        u = np.unique(np.concatenate([u, [1 - 1/Q]]))[::-1]              # decreasing u, node m=1 included
        m = Q*(1-u); self.m = m; r = np.zeros(len(m)); self.r = r
        for i in range(len(m)):
            if m[i] <= 1 + 1e-15: continue
            r[i] = self._root((m[i]-1)/self.kap, i, r[i-1])
    def _cells(self, mm, i):
        k = int(np.searchsorted(self.m[:i], mm, side='right')) - 1       # m[k] <= mm
        rl, ml = self.r[:k+1], self.m[:k+1]
        if mm > ml[-1] + 1e-15 and k+1 < i:
            re = rl[-1] + (self.r[k+1]-rl[-1])*(mm-ml[-1])/(self.m[k+1]-ml[-1])
            rl, ml = np.append(rl, re), np.append(ml, mm)
        elif mm > ml[-1] + 1e-15:                                        # mm lies in the last, unfinished cell (only for coarse grids)
            rl, ml = np.append(rl, rl[-1]), np.append(ml, mm)
        return ml, rl
    def _pot(self, b, ml, rl, power=1):
        w, d, x0, x1 = np.diff(ml), np.diff(rl), b-rl[:-1], b-rl[1:]
        flat = d < 1e-13*(1+abs(b)); dd = np.where(flat, 1.0, d)
        if power == 1: return np.sum(np.where(flat, w/x0, w*np.log(x0/x1)/dd))
        if power == 2: return np.sum(w/(x0*x1))
        return np.sum(np.where(flat, w/x0**3, w*(1/x1**2-1/x0**2)/(2*dd)))
    def _root(self, mm, i, start):
        ml, rl = self._cells(mm, i); lo, hi = rl[-1], None
        b = max(start, rl[-1]*(1+1e-14)+1e-14); step = 1e-3*(1+b)
        while self._pot(b+step, ml, rl) > 0.5: b += step; step *= 2
        lo, hi = max(lo, b if self._pot(b, ml, rl) > 0.5 else lo), b+step
        for _ in range(200):
            x = 0.5*(lo+hi)
            if self._pot(x, ml, rl) > 0.5: lo = x
            else: hi = x
            if hi-lo < 1e-14*(1+hi): break
        return 0.5*(lo+hi)
    # ---- functions of the theorem -------------------------------------------------
    def A(self, a):   return float(np.interp(a, self.r[self.m >= 1], self.m[self.m >= 1]))
    def tau(self, a): return (self.A(a)-1)/self.kap if a < self.r[-1] else self.Q
    def rr(self, m):  return float(np.interp(m, self.m, self.r))
    def prepare(self, nq=6000):
        """tables for S(a,b): midpoints of mass cells"""
        me = np.interp(np.linspace(0, len(self.m)-1, nq+1), np.arange(len(self.m)), self.m); me = np.unique(np.concatenate([me, [1.0]]))
        self.me, self.mc, self.dm = me, 0.5*(me[1:]+me[:-1]), np.diff(me); self.rc = np.interp(self.mc, self.m, self.r)
        up = 1+self.kap*self.mc; self.ell = np.interp(up, self.m, self.r) - self.rc
    def S_all(self, b, M=None):
        """array of S just after each mass cell (as a function of n=A(a)) for fixed b"""
        M = self.tau(b) if b < self.r[-1] else self.Q
        first = self.mc < M; frac = np.clip((M-self.me[:-1])/self.dm, 0, 1)
        den = np.maximum(b-self.rc, 1e-12)
        inc = np.where(self.rc < b, frac*self.dm/den + (1-frac)*self.dm*(b-self.rc)/self.ell**2, 0.0)
        return 1-np.cumsum(inc)
    def h(self, a, b, n=400):
        if a > b: a, b = b, a
        x = (np.arange(n)+0.5)*a/n; s = np.concatenate([[1.0], self.S_all(b)])
        nn = np.interp(x, self.r[self.m >= 1], self.m[self.m >= 1])
        return a*np.mean(np.interp(nn, self.me, s))

if __name__ == "__main__":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    for Q in [float(q) for q in sys.argv[1].split(',')]:
        G = General(Q, n); u = 1-G.m/Q
        more = "   (C*-2Q)/(2(Q-1)log(1/(Q-1))) = %.4f" % ((G.r[-1]-2*Q)/(2*(Q-1)*np.log(1/(Q-1)))) if Q < 1.2 else ""
        print("Q=%-6g C*(Q) = %.6f   C*/Q = %.5f   C*/(2Q(1+log Q)) = %.5f%s" % (Q, G.r[-1], G.r[-1]/Q, G.r[-1]/(2*Q*(1+np.log(Q))), more), flush=True)
