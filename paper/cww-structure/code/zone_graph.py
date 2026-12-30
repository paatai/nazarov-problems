# Curated by Paata Ivanisvili
"""Certificate (C3): the function H_{i+1} on [x_c,x_E] (Proposition 4.4), one zone i.  Unit T = T_i: a point is sqrt3-T*Y, lambda-values are
divided by T^4, slopes of lambda with respect to Y (= -lambda'/T^3), G = (Phi - H/c_*)/(phi(sqrt3) T^5).  Partner b = sqrt3 - T(1-2 zeta)."""
from scaled import *
ZC = ["1.037", "0.80", "0.706", "0.677", "0.671", "0.669"]       # zeta_c: left end x_c = x(b(zeta_c)) of dom_1
ZE = ["0.0050", "0.0060", "0.0040", "0.0025", "0.0020"]           # zeta_E - z_i: right end x_E of the graph
pick = lambda L, i: L[min(i, len(L)-1)]
class Zone:
    def __init__(s, i, S, z, G, Lam, rho, LamN, K, dm, dp):
        s.i, s.S, s.z, s.G, s.Lam, s.rho, s.LamN, s.K, s.dm, s.dp = i, S, z, G, Lam, rho, LamN, K, dm, dp
        s.c = (i == 0); s.ok = True; s.N = ONE if s.c else hull(1-dm, 1+dp); s.r0 = arb(0) if s.c else 1/K; s.T4 = S.T*S.T*S.T*S.T
    def say(s, name, cond, info=""):
        s.ok = s.ok and bool(cond); print("   %-67s %s  %s" % (name, "ok" if cond else "FAILED", info), flush=True)
    def left(s, Yb):
        """coordinate and G_i of the point a(b) in N_i with lambda_i(a) = g(a,b)"""
        if s.c: return ONE, s.G
        S = s.S; g1 = S.RPg(ONE, Yb)[2]; gN = S.RPg(s.N, Yb)[2]; Ra, Rb, Pa, Pb, _, _ = S.slopes(s.N, Yb); D = s.K-mag(Ra-Pa); N4 = sq(sq(s.N))
        assert D > 0 and gN > arb("0.09")*N4 and gN < arb("0.48")*N4             # so a(b) exists in N_i and is unique
        q = (g1-s.Lam)/D; e = hull(min(arb(0), lo(q)), max(arb(0), up(q))); Y = 1+e
        return Y, s.G+e*S.w(hull(Y, ONE))*S.lch(hull(s.Lam, S.RPg(Y, Yb)[2]))
    def graph(s, zeta):
        """Y(x), lambda_{i+1}(x), slope of lambda_{i+1}, G_{i+1}(x), Y(a), Y(b) for x = M(a(b),b), b = b(zeta)"""
        S = s.S; Yb = 1-2*zeta; Y, Ga = s.left(Yb); Ra, Rb, Pa, Pb, Ma, Mb = S.slopes(Y, Yb); r = hull(0, s.r0)
        den = Mb-r*(Ma*(Rb-Pb)-Mb*(Ra-Pa)); assert den > 0 and 1+r*(Ra-Pa) > 0     # x increases with b
        return S.yM(Y, Yb), S.RPg(Y, Yb)[0], (-Rb+(Pa*Rb-Pb*Ra)*r)/den, Ga/2-S.psih(Y, Yb), Y, Yb
    def C3(s, n=480):
        S = s.S; rho = s.rho; s.zc = arb(pick(ZC, s.i)); s.zE = lo(s.z+arb(pick(ZE, s.i))); r3 = rho*rho*rho
        s.zs = [s.zc+(s.zE-s.zc)*j/n for j in range(n+1)]; s.P = [s.graph(t) for t in s.zs]          # values at points
        s.cell = [s.graph(hull(u, v)) for u, v in zip(s.zs, s.zs[1:])]; s.yc, s.lc, _, s.Gc = s.P[0][:4]     # values on cells
        k = amin(*[q[2] for q in s.cell])
        s.say("(C3a) slope of lambda_{i+1} >= k > 0 on [x_c,x_E]", k > arb("0.29"), "k=%s Y(x_c)=%s lambda(x_c)=%s" % (k.str(4, radius=False), s.yc.str(4, radius=False), s.lc.str(4, radius=False)))
        a, b = (s.z-arb("0.0007"), s.z+arb("0.0029")) if s.c else (s.z-arb("0.003"), s.z+arb("0.003")); s.zl = lo(a); s.f = lambda q: q[1]/sq(sq(q[0]))
        L = [s.graph(t) for t in cells(a, b, 60)]; Kn = amin(*[q[2]/r3 for q in L])
        s.say("(C3b) lambda_{i+1}/(sqrt3-x)^4 falls from >0.48 to <0.09 at a_{i+1}", s.f(s.graph(lo(a))) > arb("0.48") and s.f(s.graph(up(b))) < arb("0.09") and all(q[2]*q[0]-4*q[1] > 0 for q in L))
        s.Kn = Kn if s.i < 9 else arb(140); s.dmn = up((s.LamN-arb("0.09"))/(s.Kn-4)); s.dpn = up((arb("0.48")-s.LamN)/(s.Kn-4)); fixed = True
        if s.i >= 9: fixed = s.dmn < arb("0.0024") and s.dpn < arb("0.00053"); s.dmn, s.dpn = arb("0.0024"), arb("0.00053")    # the same input for all i>=10
        s.say("(C3c) slope K_{i+1} on N_{i+1} (>=140 used for all i>=9)", Kn >= s.Kn and Kn > 130 and Kn < 700 and fixed and s.dmn < arb("0.01") and s.dpn < arb("0.0007"), "K=%s N/T_{i+1}: 1-%s, 1+%s" % (Kn.str(5, radius=False), s.dmn.str(3, radius=False), s.dpn.str(3, radius=False)))
        s.ye = lo(rho*(1-s.dmn)); s.yl = up(rho*(1+s.dpn)); Rb = S.slopes(s.N, 1-2*s.zE)[1]; x = s.P[-1][0]
        s.say("(C3d) R,R_b<0 at zeta_E for all a in N_i; rho/2<Y(x_E)<Y(e_{i+1})", S.RPg(s.N, 1-2*s.zE)[0] < 0 and Rb < 0 and x < s.ye and x > rho/2)
