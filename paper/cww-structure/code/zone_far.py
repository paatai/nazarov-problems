# Curated by Paata Ivanisvili
"""Certificate (C6a)-(C6e), Lemma 7.3: the pairs (a,b) with l_i <= a < l_{i+1}, b > r_{i+1} (Section 7), one zone.   E/(c_* phi(sqrt3)T^5) = G(a)+G(b)-2G(m)-2psih(a,b).
G is convex as a function of Phi and does not increase with x; Gup: chords and monotonicity between points with known upper bounds; Glow: tangents."""
from zone_ends import *
class Far(Ends):
    def points(s):
        """list (Y, upper bound of G): sqrt3; points of the graph; a_i; points of trees: G(M(p,q)) <= (G(p)+G(q))/2 - psi(p,q)"""
        S = s.S; m = lambda p, q: (S.yM(p[0], q[0]), (p[1]+q[1])/2-S.psih(p[0], q[0])); a0 = (ONE, s.G); g = [q for q in s.P if q[0] > s.rho]
        n = len(g); C = [(q[0], q[3]) for q in g[::max(1, n//28)]+[s.graph(s.z)]]; s.tree = []
        for y in C[::4]:
            h = m(a0, y); q = m(a0, h); s.tree += [h, q, m(a0, q), m(q, h)]
            for y2 in C[::8]: r = m(h, y2); s.tree += [r, m(r, y2), m(h, r)]
        s.pts = sorted([(arb(0), arb(0))]+C+s.tree+[a0], key=lambda p: float(p[0].mid())); s.t = [S.dPhi(p[0], arb(0)) for p in s.pts]
    def Gup(s, Y):
        P = s.pts; t = s.S.dPhi(Y, arb(0)); a, b = lo(Y), up(Y); L = [k for k in range(len(P)) if up(P[k][0]) <= a]; R = [k for k in range(len(P)) if lo(P[k][0]) >= b]
        if not R: return None
        best = min(up(P[k][1]) for k in R)
        for k in L[-12:]:
            for l in R[:12]:
                d = s.t[l]-s.t[k]
                if d > 0:
                    f = (t-s.t[k])/d; f0 = max(arb(0), lo(f)); f1 = min(ONE, up(f)); u, v = P[k][1], P[l][1]; best = min(best, amax(u*(1-f0)+v*f0, u*(1-f1)+v*f1))
        return best
    def Glow(s, Y):
        """tangents at the exponents Lambda^+ (label 0 optimal) and Lambda^- (label 1 optimal)"""
        S = s.S; t = S.dPhi(Y, arb(0)); cor = arb(0) if s.c else S.w(ONE)*sq(s.Lam-s.Lp)/(2*s.K)
        return max(lo(S.lch(s.Lp)*(t-S.dPhi(ONE, arb(0)))+s.G-cor), lo(S.lch(s.Lm)*t-s.Dr), arb(0))
    def split(s, st, test):
        """bisection of boxes (Ya,Yb) until test is True"""
        n = 0
        while st:
            A, B, d = st.pop(); n += 1
            if test(A, B): continue
            if d > 22: return None, (A.str(5), B.str(5))
            if A.rad() > B.rad(): c = arb(A.mid()); st += [(hull(lo(A), c), B, d+1), (hull(c, up(A)), B, d+1)]
            else: c = arb(B.mid()); st += [(A, hull(lo(B), c), d+1), (A, hull(c, up(B)), d+1)]
        return n, "boxes: %d" % n
    def C6(s):
        S = s.S; s.points(); h = arb("0.5"); zs = arb(["0.93", "0.71", "0.635", "0.61", "0.605"][min(s.i, 4)]); lm = S.lch(s.Lm)
        w = amin(*[s.left(1-2*z)[1]-2*s.Gup(S.yM(s.left(1-2*z)[0], 1-2*z))-2*S.psih(s.left(1-2*z)[0], 1-2*z) for z in cells(h, zs, 120)])
        s.say("(C6a) a=a(b), 1/2<=zeta<=%s: E>0" % zs.str(3, radius=False), w > 0, w.str(3, radius=False)); w = None
        for z in cells(zs, s.zc, 120):
            q = s.graph(z); Y = q[0]; Gl = lm*S.dPhi(Y, arb(0))-s.Dr; bd = None                       # lch(lambda(m)) <= slope of a chord from m to a point on the left
            for p in s.tree:
                if lo(p[0]) > up(Y)+arb("0.02"): v = up((p[1]-Gl)/S.dPhi(p[0], Y)); bd = v if bd is None else min(bd, v)
            v = lo(S.lch(q[1])-bd); w = v if w is None else min(w, v)
        s.say("(C6b) a=a(b), %s<=zeta<=zeta_c: R(a,b)>lambda(m)" % zs.str(3, radius=False), w > 0, w.str(3, radius=False))
        # (c) r_i<a<rho_{i+1}, b>=sqrt3; first the pairs with zeta>=zM: R<0
        zM = arb("1.16") if s.c else arb("1.02"); y0 = lo(s.yr); ok = all(S.RPg(Y, Y*(1-2*zM))[0] < 0 and S.slopes(Y, Y*(1-2*zM))[1] < 0 for Y in cells(y0, 1, 400))
        def tc(A, B):
            if up(B) < lo(A*(1-2*zM)): return True
            R, P, g = S.RPg(A, B); m = S.yM(A, B)
            if up(m) < 0 or R < 0 or g < s.Lm or g > s.Lp: return True
            v = s.Gup(hull(max(arb(0), lo(m)), up(m))); return v is not None and s.Glow(A)-2*v-2*S.psih(A, B) > 0
        n, t = s.split([(A, B, 0) for A in cells(y0, 1, 12) for B in cells(lo(1-2*zM), 0, 12)], tc)
        s.say("(C6c) r_i<a<rho_{i+1}, b>=sqrt3: E>0 or (7.4) or (7.5) fails", ok and n is not None, t)
        lb = up(arb(pick(LP, s.i+1))*sq(sq(s.rho)))
        def td(A, B):
            R, P, g = S.RPg(A, B); m = S.yM(A, B)
            if (up(A) < 1 or not s.c) and g+lb < s.Lm: return True
            if not lo(m) > up(s.yr): return False
            if R+lb < s.Lm: return True
            v = s.Gup(m); return v is not None and s.Glow(A)-2*v-2*S.psih(A, B) > 0
        n, t = s.split([(A, B, 0) for A in cells(y0, up(s.N), 12) for B in cells(0, up(s.rho), 6)], td)
        s.say("(C6d) a<rho_{i+1}, r_{i+1}<b<sqrt3: E>0 or (7.4) or (7.5) fails", n is not None, t)
        g = [q for q, u in zip(s.cell, s.zs) if up(q[0]) >= lo(s.rho) and lo(q[0]) <= up(s.yr) and lo(u) <= s.zl]
        s.say("(C6e) lambda_{i+1}>0.48(sqrt3-x)^4 from rho_{i+1} to N_{i+1}", all(s.f(q) > arb("0.48") for q in g) and s.yr*S.T < arb("0.327"), "cells: %d" % len(g))
