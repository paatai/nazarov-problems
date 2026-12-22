"""Curated by Paata Ivanisvili

Audit of the stopped walks of Sections 4.1 and 5.1 of blind_reconstruction_A.md.

Exact recursion, derived from the definitions (not from the visit analysis of the text).  At a node (j,n), W = a + sigma*delta, write A = q*(W-a).
The cost E(|g_end|^s + |A_end|^s) is a function C_{j,n}(g,q), homogeneous of degree s and convex:
    delta <= 1 :  |g|^s + |q|^s delta^s
    toward     :  (g,q) -> (q,q)                                            [prob 1-pi, next node (j+1,n+1)]
    away, j>=1 :  g+ = (g-(1-pi)q)/pi ,  q' = g+ - (g+ - q)*2/r             [prob pi,   next node (j-1,n+1)]
    exit, j=0  :  g+ as above,           q' = g+ - 2q                       [prob pi,   next node (0,n+1), sigma -> -sigma]
Section 5.1: at the entrance of a one-sided visit with G = xi/Lam:  side 1: q' = g+ - 2q + g+ G ;  side 2: h' = h+ + 4 q G and (g,q) = (h',h').
All start states are covered: any point of a run (q_0 runs through an interval; by convexity the end points suffice), any j, any |A_0| <= 1,
and, in 5.1, any number of remaining extra steps.
"""
import warnings
import numpy as np
warnings.filterwarnings('ignore')                                        # overflow in v/w for w ~ 0 is harmless (arcsinh(inf) = inf)

# ---------------------------------------------------------------- (1) brute force from the definition, small N
def brute(N, nu, s, state, g, A, eps=1e-12):
    """state = (a, sigma, j, n, W); runs are made step by step (steps of modulus <= 1), branchings as defined"""
    pi, r = 2.0**-nu, 2.0**(nu+2)
    a, sg, j, n, W = state
    d = 2.0**(N-n)*r**(-j); w = a+sg*d
    while abs(W-w) > eps:
        c = max(-1.0, min(1.0, w-W)); W += c; A += g*c
    if d <= 1: return abs(g)**s+abs(A)**s
    gm = A/(W-a); gp = (g-(1-pi)*gm)/pi
    out = (1-pi)*brute(N, nu, s, (a, sg, j+1, n+1, W), gm, A)
    if j >= 1: return out+pi*brute(N, nu, s, (a, sg, j-1, n+1, W), gp, A)
    return out+pi*brute(N, nu, s, (W, -sg, 0, n+1, W), gp, A)

# ---------------------------------------------------------------- (2) exact recursion for 4.1
class Sym:
    def __init__(self, N, nu, s):
        self.N, self.nu, self.s, self.pi, self.lr = N, nu, s, 2.0**-nu, nu+2
        self.c = {}
        for n in range(N, -1, -1):
            for j in range(0, N+2):
                ld = N-n-self.lr*j
                if ld <= 0: self.c[j, n] = 1+2.0**(max(ld, -900)*s)
                elif j >= 1: self.c[j, n] = (1-self.pi)*self.c[j+1, n+1]+self.pi*self.c[j-1, n+1]
                else: self.c[j, n] = (1-self.pi)*self.c[1, n+1]+self.pi*self.C(0, n+1, 1.0, -1.0)
    def C(self, j, n, g, q):
        s, pi, N, tot, k = self.s, self.pi, self.N, 0.0, self.pi**(1/self.s)     # the weight pi is absorbed in the vector (g,q)
        while True:
            ld = N-n-self.lr*j
            if ld <= 0: return tot+abs(g)**s+abs(q)**s*2.0**(max(ld, -900)*s)
            tot += (1-pi)*abs(q)**s*self.c[j+1, n+1]
            gp = (g-(1-pi)*q)/pi
            if j >= 1: q, j = gp-(gp-q)*2.0**(1-self.lr), j-1
            else: q = gp-2*q
            g, q, n = k*gp, k*q, n+1
    def sup(self):
        best = (0, None)
        for n in range(self.N+1):
            for j in range(n+1):
                ld = self.N-n-self.lr*j
                if ld < -self.lr-2: continue
                d, r = 2.0**ld, 2.0**self.lr
                qs = [-1/d, 1+1/d] if j == 0 else [1-2*r-1/d, 1-2/r+1/d]
                for q in qs:
                    v = self.C(j, n, 1.0, q)
                    if v > best[0]: best = (v, (j, n, q))
        return best

# ---------------------------------------------------------------- (3) the mixed scheme of 5.1
class Mixed:
    def __init__(self, N, nu, p, q, k1, k2, T=None, NG=3001):
        self.N, self.nu, self.p, self.q, self.pi, self.lr = N, nu, p, q, 2.0**-nu, nu+2
        self.cyc = k1+2*k2; self.sym = [i < 2*k2 for i in range(self.cyc)]
        self.T = T or (nu*np.log(2)+14); self.t = np.linspace(-self.T, self.T, NG)
        self.c1, self.c2, self.F = {}, {}, {}
        gx, gw = np.polynomial.hermite_e.hermegauss(48); self.gh = (gx/np.sqrt(2), gw/gw.sum())
        V = np.tanh(self.t); Wd = 1/np.cosh(self.t)                              # directions (v,w), v = q, w = g-q, w >= 0
        for n in range(N, -1, -1):
            for ph in range(self.cyc):
                for j in range(0, N+2):
                    ld = N-n-self.lr*j
                    if ld <= 0: self.c1[j, n, ph] = 1+2.0**(max(ld, -300)*p); self.c2[j, n, ph] = 1+2.0**(max(ld, -300)*q)
                    elif j >= 1:
                        for c in (self.c1, self.c2): c[j, n, ph] = (1-self.pi)*c[j+1, n+1, ph]+self.pi*c[j-1, n+1, ph]
                    else:
                        self.c1[0, n, ph] = (1-self.pi)*self.c1[1, n+1, ph]+self.pi*float(self.entr1(n+1, ph+1, np.array([-1.0]), np.array([2.0]))[0])
                        self.c2[0, n, ph] = (1-self.pi)*self.c2[1, n+1, ph]+self.pi*self.entr2(n+1, ph+1, -1.0, 2.0)
                g = V+Wd
                if n == N: self.F[n, ph] = np.abs(g)**p+np.abs(V)**p
                else:                                                            # weight pi absorbed: pi*C(w/pi-v,2v) = C(k(w/pi-v), k 2v)
                    k = self.pi**(1/p)
                    self.F[n, ph] = (1-self.pi)*np.abs(V)**p*self.c1[1, n+1, ph]+self.entr1(n+1, ph+1, k*(Wd/self.pi-V), k*2*V)
    def law(self, n):
        """law of G = xi/Lam, xi = sum of Lam^2 numbers +-1/sqrt2 (M=4): exact binomial for small Lam, Gauss-Hermite otherwise"""
        Lam2 = 4**(self.N-n)
        if Lam2 <= 64:
            from math import comb
            k = np.arange(Lam2+1); return (2*k-Lam2)/np.sqrt(2*Lam2), np.array([comb(Lam2, int(i)) for i in k])/2.0**Lam2
        return self.gh
    def ev(self, n, ph, v, w):
        rr = np.hypot(v, w); sg = np.where(w >= 0, 1.0, -1.0)
        tt = np.arcsinh(sg*v/np.maximum(np.abs(w), 1e-290))
        return rr**self.p*np.interp(tt, self.t, self.F[n, ph])
    def entr1(self, n, ph, v, w):
        ph %= self.cyc
        if self.sym[ph]: return self.ev(n, ph, v, w)
        out = 0
        for x, c in zip(*self.law(n)): out = out+c*self.ev(n, ph, v+(v+w)*x, w-(v+w)*x)
        return out
    def post2(self, n, ph, v, w):                                                # side 2, data at the first node, after the extra steps
        q, pi, tot, k = self.q, self.pi, 0.0, self.pi**(1/self.q)
        while True:
            if n == self.N: return tot+abs(v+w)**q+abs(v)**q
            tot += (1-pi)*abs(v)**q*self.c2[1, n+1, ph]
            v, w, n, ph = k*(w/pi-v), k*2*v, n+1, (ph+1) % self.cyc
            if not self.sym[ph]:
                x, c = self.law(n); return tot+np.sum(c*np.abs(v+w+2*w*x)**q)*self.c2[0, n, ph]
    def entr2(self, n, ph, v, w):
        ph %= self.cyc
        if self.sym[ph]: return self.post2(n, ph, v, w)
        x, c = self.law(n); return float(np.sum(c*np.abs(v+w+2*w*x)**self.q)*self.c2[0, n, ph])
    def sup(self):
        b1 = b2 = 0
        for n in range(self.N+1):
            for ph in range(self.cyc):
                for j in range(n+1):
                    ld = self.N-n-self.lr*j
                    if ld < -self.lr-2: continue
                    d, r = 2.0**ld, 2.0**self.lr
                    for q0 in ([-1/d, 1+1/d] if j == 0 else [1-2*r-1/d, 1-2/r+1/d]):
                        for side in (1, 2):                                       # away moves inside the first visit, then toward / exit / stop
                            s = self.p if side == 1 else self.q; c = self.c1 if side == 1 else self.c2
                            g, q, jj, nn, tot, k = 1.0, q0, j, n, 0.0, self.pi**(1/s)
                            while True:
                                l = self.N-nn-self.lr*jj
                                if l <= 0: tot += abs(g)**s+abs(q)**s*2.0**(max(l, -300)*s); break
                                if jj == 0:
                                    tot += float(self.ev(nn, ph, np.array([q]), np.array([g-q]))[0]) if side == 1 else self.post2(nn, ph, q, g-q); break
                                tot += (1-self.pi)*abs(q)**s*c[jj+1, nn+1, ph]
                                gp = (g-(1-self.pi)*q)/self.pi; q = gp-(gp-q)*2.0**(1-self.lr); g, q, jj, nn = k*gp, k*q, jj-1, nn+1
                            if side == 1: b1 = max(b1, tot)
                            else: b2 = max(b2, tot)
                if not self.sym[ph]:                                             # start inside the extra steps, t' remaining, A_0 = B_0 = 1
                    Lam = 2.0**(self.N-n)
                    for e in range(0, 2*(self.N-n)+1, max(1, (self.N-n)//4)):
                        tp = 2.0**e
                        if tp <= 64:
                            from math import comb
                            i = np.arange(int(tp)+1); xi, c = (2*i-tp)/np.sqrt(2), np.array([comb(int(tp), int(a)) for a in i])/2.0**tp
                        else: xi, c = self.gh[0]*np.sqrt(tp), self.gh[1]
                        w = -(1+xi)/Lam
                        b1 = max(b1, float(np.sum(c*self.ev(n, ph, 1-w, w)))); b2 = max(b2, float(np.sum(c*np.abs(1-2*xi/tp)**self.q)*self.c2[0, n, ph]))
        return b1, b2

if __name__ == "__main__":
    # check of the recursion against the definition
    err = 0
    for N, nu, s in ((6, 1, 1.5), (7, 2, 1.3), (6, 2, 2.4)):
        S = Sym(N, nu, s); r = 2.0**(nu+2)
        for (j, n, x, A0) in ((0, 0, 0, 0), (0, 0, .37*2**N, 1), (0, 2, 1.0, -1), (1, 1, 5.5, 1), (1, 1, .3, -1), (1, 3, 1.7, .5)):
            d = 2.0**(N-n)*r**(-j); sg, a = -1, 3.0
            b = brute(N, nu, s, (a, sg, j, n, a+sg*x), 1.0, A0); e = S.C(j, n, 1.0, (sg*A0+d-x)/d); err = max(err, abs(b/e-1))
    print("recursion against direct enumeration of the walk, max relative error: %.1e" % err)
    print("4.1: sup over ALL reachable start states and |A_0|<=1 of E(|g|^s+|A|^s), normalized by r^s (r=4/pi)")
    for s, nu in ((1.1, 5), (1.3, 8), (1.5, 12), (1.8, 34)):
        br = 2**(s-1)*2.0**-nu+2**(2*s)*2.0**(-nu*(2-s))+2*4.0**-nu+2**(2*s+1)*2.0**(-nu*(3-s))
        print(f"  s={s} nu={nu} bracket (4.3)={br:.3f}:", {N: float("%.4g" % (Sym(N, nu, s).sup()[0]/2.0**((nu+2)*s))) for N in (10, 20, 40, 80, 160)}, flush=True)
    print("  control s=2.0, nu=8 (must grow):", {N: float("%.3g" % (Sym(N, 8, 2.0).sup()[0]/2.0**20)) for N in (10, 20, 40, 80, 160)})
    print("  control s=2.1, nu=8 (must grow):", {N: float("%.3g" % (Sym(N, 8, 2.1).sup()[0]/2.0**21)) for N in (10, 20, 40, 80, 160)}, flush=True)
    print("5.1: sup over all start states: (side 1, L^p ; side 2, L^q), normalized by r^p, r^q")
    for p, q, k1, k2, nu in ((1.1, 2.5, 4, 2, 40), (1.5, 2.0, 2, 6, 40), (1.2, 3.0, 5, 3, 60)):          # the plateau starts at N > nu+2
        e1, e2 = k1*(1-p)+k2*(2-p)-p/2, k1+k2*(2-q)-q/2
        out = {}
        for N in (60, 120, 240):
            a, b = Mixed(N, nu, p, q, k1, k2).sup(); out[N] = (float("%.4g" % (a/2.0**((nu+2)*p))), float("%.4g" % (b/2.0**((nu+2)*q))))
        print(f"  p={p} q={q} k1={k1} k2={k2} nu={nu} exponents (5.1): {e1:.2f}, {e2:.2f}:", out, flush=True)
    for name, k1, k2 in (("only symmetric visits, side 2 must grow", 0, 4), ("only one-sided visits, side 1 must grow", 4, 0)):
        out = {}
        for N in (10, 20, 40):
            a, b = Mixed(N, 20, 1.2, 3.0, k1, k2).sup(); out[N] = (float("%.3g" % (a/2.0**(22*1.2))), float("%.3g" % (b/2.0**66)))
        print("  control,", name, ":", out, flush=True)
