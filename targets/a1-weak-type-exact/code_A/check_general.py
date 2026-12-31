# Curated by Paata Ivanisvili
"""Numerical test of Theorem 3: the explicit function U* satisfies the splitting inequality for arbitrary probabilities,
   U~(z,s) = U(z,s) (s<=Q), s U(z,Q)/Q (s>Q):  U(z,s) >= sum lam_i U~(z_i,s_i),  z_i-z on one admissible line, s=sum lam_i s_i <= Q.
Random two-point splittings (large, small and tiny steps, steps far over s=Q with small probability), and tests of the identities
(I1), (I2), S_b >= 0, and U(z,1)=U_1(z).   usage: python3 check_general.py Q ntests [nodes]"""
import sys
import numpy as np
from general_solution import General

class Table:
    def __init__(self, Q, n=700, nq=4000):
        G = General(Q, n, umin=1e-7); self.G, self.Q, self.kap = G, Q, 1-1/Q; self.c = G.r[-1]
        me = np.interp(np.linspace(0, len(G.m)-1, nq+1), np.arange(len(G.m)), G.m); me = np.unique(np.concatenate([me, [1.0]]))
        self.me, self.dm = me, np.diff(me); self.re = np.interp(me, G.m, G.r); self.k1 = int(np.searchsorted(me, 1.0))
        self.ell = np.interp(1+self.kap*me, G.m, G.r) - self.re
    def lines(self, b):
        """S and h at the nodes n=me[k1:], for fixed b (a=r(n)<=b)"""
        M = self.G.tau(b) if b < self.c else self.Q; me, re = self.me, self.re
        d = np.diff(re); x0, x1 = b-re[:-1], b-re[1:]; ok = x1 > 1e-12*(1+b)
        with np.errstate(all='ignore'):
            f1 = np.where(d > 1e-13, self.dm*np.log(x0/x1)/np.where(d > 1e-13, d, 1), self.dm/x0)           # int dm/(b-r) over a cell
            g = (b-re)/self.ell**2; f2 = 0.5*self.dm*(g[:-1]+g[1:]); atom = me[1:] <= 1+1e-12
            f2 = np.where(atom, b/4*(1/np.maximum(me[:-1], 1e-300)-1/me[1:]), f2)                              # exact on the atom (r=0, ell=2m)
        fr = np.clip((M-me[:-1])/self.dm, 0, 1); inc = np.where(fr >= 1, f1, np.where(fr <= 0, f2, 0))
        j = np.where((fr > 0) & (fr < 1))[0]
        P = np.concatenate([[0], np.cumsum(np.nan_to_num(np.where(fr >= 1, f1, 0)))])
        S = np.empty(len(me)); full = me <= M; S[full] = 1-P[:len(me)][full]
        if not full.all():
            q = int(np.sum(full)); i = q-1; w = me[q]-M                                                      # M lies in the cell (q-1,q)
            if me[q] <= 1+1e-12: first = b/4*(1/M-1/me[q])
            else:
                rM = np.interp(M, me, re); lM = b-rM; first = 0.5*w*(1/lM + (b-re[q])/self.ell[q]**2)
            S[q:] = 0.5-first-np.concatenate([[0], np.cumsum(f2[q:])])
        k = self.k1; Sk, rk = S[k:], re[k:]; hk = np.concatenate([[0], np.cumsum(0.5*(Sk[1:]+Sk[:-1])*np.diff(rk))]); return rk, Sk, hk
    def U(self, a, b, s, cache=None):
        if min(a, b) <= 0: return s-abs(a-b)/2
        if a > b: a, b = b, a
        rk, Sk, hk = self.lines(b) if cache is None else cache; tk = (self.me[self.k1:]-1)/self.kap
        i = rk <= min(a, b); v = tk[i]*(1-s/self.Q)+hk[i]+(a-rk[i])*Sk[i]; best = v.min()
        if a < self.c:
            ta = self.G.tau(a); best = min(best, ta*(1-s/self.Q)+np.interp(a, rk, hk))
        return s-(a+b)/2+best
    def Ut(self, a, b, s): return self.U(a, b, s) if s <= self.Q else s/self.Q*self.U(a, b, self.Q)

def U1(a, b):
    if min(a, b) <= 0: return 1-abs(a-b)/2
    a, b = min(a, b), max(a, b); return (2-a)*(2-b)/4 if b <= 2 else (b-a)*(2-b)/(2*b)

if __name__ == "__main__":
    Q, N = float(sys.argv[1]), int(sys.argv[2]); T = Table(Q, int(sys.argv[3]) if len(sys.argv) > 3 else 700); c = T.c; rng = np.random.default_rng(1)
    e1 = e2 = eU1 = 0; sbmin = 9
    for b in np.linspace(0.3, 1.3*c, 30):
        rk, Sk, hk = T.lines(b); nk = T.me[T.k1:]; M = T.G.tau(b) if b < c else Q; I = (nk <= M) & (rk < b)
        if I.any(): e1 = max(e1, np.abs(hk+(b-rk)*Sk-b+nk)[I].max())
        db = 1e-3; rp, Sp, hp = T.lines(b+db); rm, Sm, hm = T.lines(b-db); J = (nk > M+1e-2) & (rk < b-0.05) & (nk < Q*(1-1e-3))
        if J.any():
            Sb, hb = (Sp-Sm)/(2*db), (hp-hm)/(2*db); e2 = max(e2, np.abs((b-rk)*Sb-Sk+hb)[J].max()); sbmin = min(sbmin, Sb[J].min())
        for a in np.linspace(0.05, b, 12): eU1 = max(eU1, abs(T.U(a, b, 1.0)-U1(a, b)))
    print("Q=%g  C*=%.5f  max error (I1) %.1e, (I2) %.1e;  min S_b %.4f;  max |U(z,1)-U_1| %.1e" % (Q, c, e1, e2, sbmin, eU1), flush=True)
    worst = -9; bad = 0; tol = 2e-5*Q
    for it in range(N):
        s = Q if rng.random() < .4 else rng.uniform(1, Q); a, b = rng.uniform(-0.2*c, 1.25*c, 2)
        if rng.random() < .3: b = a+rng.normal()*0.1
        size = c*10**rng.uniform(-2.5, 0); mode = rng.integers(0, 3); th = rng.choice([0, np.pi/2, rng.uniform(np.pi/2, np.pi)])
        lam = [0.5, rng.uniform(0.02, 0.98), 10**rng.uniform(-3, -0.5)][mode]; sg = size*rng.choice([-1, 1]); da, db = sg*np.cos(th), sg*np.sin(th)
        smax = (s-(1-lam))/lam; sp = rng.uniform(max(1, (s-(1-lam)*Q)/lam) if (s-(1-lam)*Q)/lam > 1 else 1, smax) if rng.random() < .7 else s
        sm = (s-lam*sp)/(1-lam)
        if sm < 1-1e-12 or sm > Q+1e-12: continue
        z2 = (a-lam/(1-lam)*da, b-lam/(1-lam)*db); lhs = T.U(a, b, s); rhs = lam*T.Ut(a+da, b+db, sp)+(1-lam)*T.Ut(z2[0], z2[1], max(sm, 1))
        d = rhs-lhs
        if d > worst: worst = d; arg = (a, b, s, lam, da, db, sp)
        bad += d > tol
    print("   %d random splittings: violations > %.0e: %d;  largest (sum - U) = %.2e at (a,b,s,lam,da,db,s+) = %s" % (N, tol, bad, worst, np.round(arg, 4)))
