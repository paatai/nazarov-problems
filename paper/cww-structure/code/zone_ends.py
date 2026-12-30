# Curated by Paata Ivanisvili
"""Certificate (C5): position of the end points r_i and q_{i+1} (Proposition 6.3).  A value L stands for the exponent l = log c_* - L T^4.
X(n,L,side): enclosure of the coordinate of X_s(l) for s = 2^-n (side 0) or s = 1-2^-n (side 1), from the system (5.2) and monotonicity.
D_s(L) = max over dom_s of lch(L)*(Phi(x)-Phi(sqrt3))/(phi(sqrt3)T) - G_s(x), i.e. h_s(l) up to an affine change (6.1)."""
from zone_tree import *
LP = ["0.1686", "0.1468", "0.1341", "0.13"]                                        # Lambda_i^+
LM = ["0.1525", "0.119", "0.0985", "0.0922", "0.0906", "0.0902"]                   # Lambda_i^-
class Ends(Tree):
    def X0(s, L):
        if s.c: return ONE
        e = (L-s.Lam)/s.K; a = max(min(arb(0), lo(e)), -s.dm); b = min(max(arb(0), up(e)), s.dp); return hull(1+a, 1+b)
    def X1num(s, v):
        """coordinate of the point of dom_1 with lambda_{i+1} = v (v exact), x_c if v is larger; the values P[j] decrease with j"""
        P = s.P
        if v >= P[0][1]: return P[0][0]
        a, b = 0, len(P)-1
        while b-a > 1:
            c = (a+b)//2
            if float(P[c][1].mid()) >= float(v.mid()): a = c
            else: b = c
        a = max(a-1, 0); b = min(b+1, len(P)-1); assert (a == 0 or P[a][1] >= v) and P[b][1] <= v; k = s.cell[a][2]
        for j in range(a+1, b): k = hull(k, s.cell[j][2])
        y = P[a][0]-(P[a][1]-v)/k; return y if P[a][1] >= v else hull(y, P[0][0])
    def X1(s, L):
        assert lo(L) > arb("0.02") and arb("0.02") > arb("0.09")*sq(sq(s.rho))         # L > lambda_{i+1}(e_{i+1})/T^4, so the cut at ye (a lower bound for Y(e_{i+1})) is allowed
        a, b = lo(s.X1num(lo(L))), up(s.X1num(up(L))); return hull(min(max(a, s.ye), lo(s.yc)), max(min(b, up(s.yc)), s.ye))
    def sol(s, n, L, side):
        """solution (a,b) of (5.2) for the label 2^-n resp. 1-2^-n, n>=1"""
        A, B = (s.N, hull(s.ye, up(s.yc))) if n == 1 else ((s.N, hull(*s.near[n-1])) if side == 0 else (hull(*s.far[n-1]), hull(s.ye, up(s.yc))))
        for _ in range({1: 14, 2: 6}.get(n, 3)):
            R, P, _g = s.S.RPg(A, B); p = hull(max(arb(0), lo(-P)), up(-P)); q = hull(max(arb(0), lo(R)), up(R))
            A = s.X(n-1, L+p, side) if side else s.X0(L+p); B = s.X1(L-q) if side else s.X(n-1, L-q, side)
        return A, B
    def X(s, n, L, side):
        if n == 0: return s.X0(L) if side else s.X1(L)
        return s.S.yM(*s.sol(n, L, side))
    def D1(s, L, Y):
        """D(L;x) = lch(L)(Phi(x)-Phi(sqrt3))/(phi(sqrt3)T) - G_{i+1}(x) for x with coordinate Y in dom_1"""
        P = s.P; j = min(range(len(P)), key=lambda j: abs(float(P[j][0].mid())-float(Y.mid()))); a = b = j; q = hull(P[j][0], Y)
        while a > 0 and not P[a][0] >= q: a -= 1
        while b < len(P)-1 and not P[b][0] <= q: b += 1
        return s.S.lch(L)*s.S.dPhi(P[j][0], arb(0))-P[j][3]+(Y-P[j][0])*s.S.w(q)*(s.S.lch(L)-s.S.lch(hull(P[a][1], P[b][1])))
    def half(s, L):
        """upper bound of D_{1/2}(L) = 1/2 D(L;a)+1/2 D(L;b)+e^-l psih(a,b) at the solution (a,b) of (5.2); Y(a)=1 plus a correction (6.6)"""
        A, B = s.sol(1, L, 0); S = s.S; P = S.RPg(s.N, B)[1]; cor = arb(0) if s.c else S.w(ONE)*sq(up(s.Lam-L+P))/(4*(s.K-2)); assert s.c or mag(S.slopes(s.N, B)[2]) < 2
        return up((S.lch(L)*S.dPhi(ONE, arb(0))-s.G+s.D1(L, B))/2+(-L*s.T4).exp()*S.psih(ONE, B)+cor)
    def series(s, L, side, J=5):
        """upper bound of sum_{j>=2} 2^j psih(a_j,b_j), (a_j,b_j) = solution for 2^-j resp. 1-2^-j; tail: psih <= 0.08 w D^4, widths D_{j+1} <= 0.6 D_j"""
        t = arb(0); w = s.S.w(up(s.N))
        for j in range(2, J+1): A, B = s.sol(j, L, side); t = t+2**j*s.S.psih(A, B); D = up(A-B)
        q = s.r*(s.cR+s.cP)/8; D2 = up(D*(1+S3/4*s.S.T*D)/2+q*D*D*D); assert 3*q*s.D5*s.D5 < 1 and D2 < arb("0.6")*D and arb("1.02")*s.cR/64 < arb("0.08")
        return up(t)+2**J*arb("0.08")*w*D*D*D*D*arb("0.36")                              # sum_{m>=1} (2*0.6^4)^m < 0.36
    def C5(s):
        S = s.S; s.Lp = arb(pick(LP, s.i)); s.Lm = arb(pick(LM, s.i)); s.near = {}; s.far = {}; st = {1: 8, 2: 4, 3: 2, 4: 1}
        for n in st: s.near[n] = s.dom[st[n]]; s.far[n] = s.dom[16-st[n]]
        for n in range(5, 9): s.near[n] = (s.near[4][0], up(s.N)); s.far[n] = (s.ye, s.far[4][1])
        L = s.lc; best = arb(-1)                                                          # (a): test pairs (a_i,b)
        for P in s.P[4::12]:
            if P[0] < s.rho: break
            M = S.yM(ONE, P[0]); best = amax(best, lo(S.lch(L)*S.dPhi(M, s.yc)-(s.G+P[3])/2+S.psih(ONE, P[0])+s.Gc))
        s.say("(C5a) label 1 not optimal at lambda(x_c), i.e. q_{i+1}>x_c", best > 0, best.str(3, radius=False))
        L = s.Lp; v = up(2*(s.half(L)-S.lch(L)*S.dPhi(ONE, arb(0))+s.G)+(-L*s.T4).exp()*s.series(L, 0))
        s.say("(C5b) label 0 is the only optimal one at Lambda_i^+=%s" % L.str(4, radius=False), v < 0, v.str(3, radius=False))
        L = s.Lm; Y = s.yr = s.X1(L); s.Dr = s.D1(L, Y); v = up(2*(s.half(L)-s.Dr)+(-L*s.T4).exp()*s.series(L, 1))
        s.say("(C5c) label 1 is the only optimal one at Lambda_i^-=%s" % L.str(4, radius=False), v < 0 and L > arb("0.09") and Y < s.yc and Y > s.ye, "%s  Y(rho_{i+1})=%s" % (v.str(3, radius=False), Y.str(5, radius=False)))
        # (d),(e) partners of arcs are interior points
        pm = amax(*[-S.RPg(s.N, Y)[1] for Y in cells(s.ye, up(s.yc), 20)]); rm = amax(*[S.RPg(Y, s.P[-1][0].union(s.ye))[0] for Y in cells(s.ye, up(s.N), 60)]); r4 = sq(sq(s.rho))
        s.say("(C5d) L^+ +|P|<lambda(a_i), R(a,e_{i+1})+0.09rho^4<L^-", (s.c or s.Lp+pm < s.Lam) and rm+arb("0.09")*r4 < s.Lm, "|P|<=%s R<=%s" % (pm.str(3, radius=False), rm.str(3, radius=False)))
