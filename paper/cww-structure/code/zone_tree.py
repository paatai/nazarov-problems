# Curated by Paata Ivanisvili
"""Certificate (C4): the constants of the tree between the labels 0 and 1 of one zone (Theorem 5.4).
dom[k], k = 0,...,16: the interval of Y-coordinates of dom_s, s = k/16; r[k]: Lipschitz constant of X_s (unit T^-3)."""
from zone_graph import *
class Tree(Zone):
    def cub(s, Hm, CR, CP, n=24):
        """cR, cP with Rh <= cR H^3, |Ph| <= cP H^3 for 0<=H<=Hm, 0.19<=Y2, (Y1+Y2)/2<=CR, Y1<=CP.   Rh = int_{Y2}^{Y1} (-R_a/T^3)(Y,Y2) dY,
        |Ph| = int_{Y2}^{Y1} (-P_b/T^3)(Y1,Y) dY, the integrands are k^2 mu(C(sqrt3+mu)+3Tk^2)/(2 d^2 (d-+mu h)) with k<=H, and int k^2 = 2H^3/3."""
        T = s.S.T; r = []
        for sg, Cm in ((-1, CR), (1, CP)):
            v = arb(0)
            for C in cells("0.19", Cm, n):
                for k in cells(0, Hm, 12): h = T*k; mu = S3-T*C; d = 1+h*h; v = amax(v, mu*(C*(S3+mu)+3*T*sq(k))/(2*d*d*(d+sg*mu*h)))
            r.append(up(2*v/3))
        return r
    def sups(s, boxes):
        """suprema of |P_a|,|P_b|,|R_a|,|R_b|, |J|, P_a+R_b"""
        m = [arb(0)]*6
        for Ya, Yb in boxes: Ra, Rb, Pa, Pb, _, _ = s.S.slopes(Ya, Yb); m = [amax(u, v) for u, v in zip(m, (abs(Pa), abs(Pb), abs(Ra), abs(Rb), abs(Pa*Rb-Pb*Ra), Pa+Rb))]
        return m
    def C4(s):
        S = s.S; T = S.T; e = S3/2*T; N = (lo(s.N), up(s.N)); dom = {0: N, 16: (s.ye, up(s.yc))}; uniq = lambda m, a, b: 1-a*m[0]-b*m[3]-a*b*m[1]*m[2] > 0
        r1 = amax(*[1/q[2] for q in s.cell if up(q[0]) >= s.ye]); R = {0: s.r0, 16: r1}; Q = [(s.N, Y) for Y in cells(s.ye, up(s.yc), 40)]; rh = arb(0)
        for Ya, Yb in Q:                                                     # slope of X_{1/2}: formula (5.4) with the constants of X_0, X_1
            Ra, Rb, Pa, Pb, Ma, Mb = S.slopes(Ya, Yb); D = 1-Pa*s.r0-Rb*r1+(Pa*Rb-Pb*Ra)*s.r0*r1; assert D > 0
            rh = amax(rh, (Ma*s.r0*(1-(Rb-Pb)*r1)+Mb*r1*(1+(Ra-Pa)*s.r0))/D)
        good = uniq(s.sups(Q), s.r0, r1); R[8] = rh; r = amax(r1, rh); eta = []; mid = lambda A, B: (lo(S.yM(A[0], B[0])), up(S.yM(A[1], B[1])))
        for lev in range(1, 5):
            st = 16 >> lev; rn = r; et = ONE
            for k in range(st, 16, 2*st):
                A, B = dom[k-st], dom[k+st]; dom[k] = mid(A, B); H = up((A[1]-B[0])/2); cR, cP = s.cub(H, up((A[1]+B[1])/2), A[1]); ra, rb = R[k-st], R[k+st]
                et = amin(et, 1-e*H-ra*cP*H*H, 1-rb*cR*H*H)
                if lev == 1: continue
                bx = [(Ya, Yb if up(Yb) <= lo(Ya) else hull(lo(Yb), up(Ya))) for Ya in cells(*A, 8) for Yb in cells(*B, 8) if not lo(Yb) > up(Ya)]
                m = s.sups(bx); good = good and uniq(m, ra, rb) and bool(1-r*m[5]-r*r*m[4] > 0); R[k] = up(r/(1-r*r*m[4]/(1-r*m[5]))); rn = amax(rn, R[k])
            r = rn; eta.append(et); good = good and bool(et > 0)
        w = amax(*[v[1]-v[0] for v in dom.values()]); D0 = amax(*[dom[k][1]-dom[k+1][0] for k in range(16)]); s.dom = dom; s.R = R
        s.say("(C4a) levels 1-4: uniqueness (5.3), slopes (5.5), eta_n>0", good, "r_1=%s r_1/2=%s r=%s eta=%s" % (r1.str(4, radius=False), rh.str(4, radius=False), r.str(4, radius=False), " ".join(x.str(2, radius=False) for x in eta)))
        cR, cP = s.cub(D0/2, N[1], N[1]); good = bool(w+e/2*D0*D0 < D0); D = D0         # level >= 5: b-a <= D_n T, D_5 = D0
        for n in range(5, 41):
            H = D/2; m = s.sups([(Ya, hull(lo(Ya-D), up(Ya))) for Ya in cells(s.ye, N[1], 24)]); good = good and uniq(m, r, r) and bool(1-r*m[5]-r*r*m[4] > 0)
            good = good and bool(1-e*H-r*cP*H*H > 0) and bool(1-r*cR*H*H > 0); r = up(r/(1-r*r*m[4]/(1-r*m[5]))); x = D0
            for _ in range(80): x = up(D*(1+e*D/2)/2+r*(cR+cP)*x*x*x/8)
            good = good and bool(x < arb("0.6")*D); D = x
        s.r = up(r*arb("1.000001")); s.cR, s.cP, s.w, s.D5 = cR, cP, w, D0; q = up(s.r*sum(s.cub(w/2, N[1], N[1]))*w*w/8)
        s.say("(C4b) levels >= 5", good and D < arb("1e-9"), "r^=%s D_5=%s D_41=%s" % (s.r.str(5, radius=False), D0.str(4, radius=False), D.str(2, radius=False)))
        s.say("(C4c) r^ g(a,b) < T^3(b-a) for a<b in one dom_s", q < 1, "|dom_s|<=%s T, quotient %s" % (w.str(4, radius=False), q.str(3, radius=False)))
