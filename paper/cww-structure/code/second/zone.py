# Curated by Paata Ivanisvili
"""Certified facts about one zone (Sections 5-7 of the report; the list of the certified statements is in Appendix A there).
Unit T=T_i=s3-a_i, x=s3-T*Y.  Zones i=0..6 use the exact chain values, "zone 7" stands for all i>=7 with T in [0,0.00004] and balls
for z_i, rho=T_{i+1}/T_i, F_i.  All numbers are balls (arb); an `assert a < b` is true only if it holds for all points of the balls."""
from scaled import *
from flint import ctx
ctx.prec = 120
ONE = arb(1)
def A_(x): return x if isinstance(x, arb) else arb(x)
def U(a, b): return A_(a).union(A_(b))
def mx(a, b): return a if b is None or a > b else b            # maximum of points
def mn(a, b): return a if b is None or a < b else b            # minimum of points
def pieces(a, b, n):
    a = A_(a); b = A_(b)
    return [U(a+(b-a)*j/n, a+(b-a)*(j+1)/n) for j in range(n)]
def split(X):
    m = arb(X.mid()); return U(lo(X), m), U(m, hi(X))
def cube_bound(A, kk, Dap):
    """x with the property: 0<=D<=Dap and D<=A+kk*D^3 imply D<=x"""
    assert 1-3*kk*Dap**2 > 0                                  # D-kk D^3 increases on [0,Dap]
    x = hi(A)
    for _ in range(80): x = hi(A+kk*x**3)
    x = x*arb("1.0000001"); assert x-kk*x**3 > A
    return hi(x)

class Zone:
    def __init__(s, i, T, rho, z, F, Fn, K0, K0n):
        """F=F_i, Fn=F_{i+1} (units T_i^5, T_{i+1}^5), K0,K0n = slope constants of Lemma 4.1 on N_i, N_{i+1}"""
        s.i = i; s.T = T; s.rho = rho; s.z = z; s.F = F; s.Fn = Fn
        s.l0 = gh(ONE, 1-2*z, T)                              # lambda_i(a_i)/T^4
        if i == 0: s.dm = arb(0); s.dp = arb(0); s.K = None
        else:
            s.dm = hi((s.l0-arb("0.09"))/(K0-2)*arb("1.02")); s.dp = hi((arb("0.48")-s.l0)/(K0-2)*arb("1.02"))
            s.K = lo(A_(K0)*(1-s.dm)**3)                      # slope of l_i(Y)=lambda_i/T^4 on Y(N_i)
        s.YN = U(1-s.dm, 1+s.dp)                              # contains Y(N_i)
        s.R0 = arb(0) if i == 0 else 1/s.K
        s.dmn = hi(arb("0.3303")/(K0n-2)*arb("1.02")); s.dpn = hi(arb("0.0702")/(K0n-2)*arb("1.02"))
        s.ye = lo(rho*(1-s.dmn))                              # <= Y(e_{i+1})
        s.yl = hi(rho*(1+s.dpn))                              # >= Y(l_{i+1})
        s.e0 = S3*hi(T)/4                                     # 0<=yh-C<=2 e0 H^2

    # ------------------------------------------------------------------ the graph of H_{i+1}
    def left(s, Y2):
        """for b=s3-T*Y2: ball for Y(a(b)), F_i at a(b), gh(Y_a,Y2)"""
        if s.i == 0: return ONE, s.F, s.l0
        g1 = gh(ONE, Y2, s.T); ra, rb, pa, pb = slopes(s.YN, Y2, s.T)[:4]
        den = s.K-abs(pa-ra).upper(); assert den > 0
        dl = g1-s.l0                                          # |Y_a-1|<=|dl|/den, sign(Y_a-1)=sign(dl)
        dev = U(lo(dl/den) if lo(dl) < 0 else 0, hi(dl/den) if hi(dl) > 0 else 0)
        Y = 1+dev; gg = gh(Y, Y2, s.T)
        assert gg/Y**4 > arb("0.09") and gg/Y**4 < arb("0.48")
        return Y, s.F+dev*phi(S3-s.T*Y.union(ONE))*em1(s.l0.union(gg), s.T), gg
    def curve(s, zeta):
        """point of the graph with b=s3-T(1-2 zeta): Y(x), lambda_{i+1}/T^4, slope k, F_{i+1}(x), Y_a, Y_b"""
        Y2 = 1-2*zeta; Y, Fa, gg = s.left(Y2); T = s.T
        ra, rb, pa, pb, Jh, Ma, Mb, d = slopes(Y, Y2, T); r = U(0, s.R0)
        den = Mb-r*(pa+rb)/d.sqrt(); assert Mb > 0 and den > 0 and 1+r*(ra-pa) > 0
        return yh(Y, Y2, T), Rh(Y, Y2, T), (-rb+Jh*r)/den, Fa/2-psih(Y, Y2, T), Y, Y2
    def _bis(s, f, target, a, b):
        """approximate solution of f=target, f decreasing on [a,b] (floating point, only a proposal)"""
        a = float(a); b = float(b)
        for _ in range(55):
            c = (a+b)/2
            if f(c) > target: a = c
            else: b = c
        return arb((a+b)/2)
    def zeta_of_y(s, y): return s._bis(lambda c: float(yh(ONE, arb(1-2*c), arb(s.T.mid()))), float(y), 0.3, 1.4)
    def zeta_of_l(s, l): return s._bis(lambda c: float(s.curve(arb(c))[1].mid()), float(l), s.zc, s.zR)

    def graph(s, yc, n=240):
        T = s.T; s.zc = s.zeta_of_y(yc); s.zR = s.zeta_of_y(float(s.ye)-0.004*float(s.rho)); s.zE = s.zR+arb("0.004")
        # Lemma 5.1(c): at b_R (zeta=zR) R<0 for all a in N_i, and M(a,b_R)<x_E ; all b on the graph are >s3
        assert Rh(s.YN, 1-2*s.zR, T) < 0 and s.curve(s.zE)[0] < yh(1-s.dm, 1-2*s.zR, T) and s.curve(s.zE)[0] < s.ye and 1-2*s.zc < 0
        s.G = []; r1 = r12 = kmin = None; r = U(0, s.R0)
        for zz in pieces(s.zc, s.zE, n):
            y, l, k, F, Y, Y2 = s.curve(zz)
            assert k > 0                                       # lambda_{i+1} decreases in x
            if y < s.yl*arb("1.02"): assert k*y-4*l > 0         # lambda_{i+1}/(s3-x)^4 decreases in x near N_{i+1}
            s.G.append((y, l, k, F)); kmin = mn(lo(k), kmin)
            if s.i > 0:                                        # Lemma 5.1(b)
                Y2w = Y2+arb(0, "0.008"); ra, rb, pa, pb, Jh, Ma, Mb, d = slopes(s.YN, Y2w, T)
                assert Mb > 0 and s.K > abs(ra-pa)+abs(rb-pb)*Ma/Mb
                g_ = gh(s.YN, Y2w, T); assert g_ > arb("0.095") and g_ < arb("0.479")
            if hi(y) >= s.ye:                                  # part of D_1 : node of label 1/2 with a in N_i, b=this point
                rp = hi(1/k); r1 = mx(rp, r1)
                ra, rb, pa, pb, Jh, Ma, Mb, d = slopes(s.YN, y, T)
                De = 1-pa*r-rb*U(0, rp)+Jh*r*U(0, rp); assert De > 0 and Ma > 0 and Mb > 0
                De = 1-pa*s.R0-rb*rp+Jh*s.R0*rp
                r12 = mx(hi((Ma*s.R0*(1-(rb-pb)*rp)+Mb*rp*(1+(ra-pa)*s.R0))/De), r12)
        if s.i > 0:                                            # for s3<=b<=b(x_c) there is still exactly one a(b) in N_i (claim A4)
            for Y2 in pieces(1-2*s.zc, 0, 24):
                g_ = gh(s.YN, Y2, T); sl = slopes(s.YN, Y2, T)
                assert g_ > arb("0.095") and g_ < arb("0.479") and s.K > abs(sl[2]-sl[0])
        s.r1 = r1; s.r12 = r12
        c = s.curve(s.zc); s.yc, s.lc, s.Fc = c[0], c[1], c[3]
        # uniqueness for the label 1/2 on N_i x D_1
        p = [None]*4
        for yy in pieces(s.ye, hi(s.yc), 24):
            sl = slopes(s.YN, yy, T)
            for q, v in enumerate((sl[2], sl[3], sl[0], sl[1])): p[q] = mx(abs(v).upper(), p[q])
        s.sp1 = 1-s.R0*p[0]-r1*p[3]-s.R0*r1*p[1]*p[2]; assert s.sp1 > 0
        # R<0 to the right of b_R as long as V>0 and M<s3 : R_b<0 there
        Y2 = 1-2*s.zR; h = arb("0.02")
        while True:
            B = U(Y2-h, Y2); V, sg = s.sign_Rb(s.YN, B)
            if V < 0: break
            assert sg < 0
            Y2 = Y2-h
            if yh(s.YN, Y2, T) < 0: break
        print("  graph : y_c=%s lambda_c=%s min k=%s r_1<=%s r_1/2<=%s 1-spectral(level 1)>=%s" % (s.yc.str(5), s.lc.str(5), kmin.str(4, radius=False), hi(r1).str(6, radius=False), hi(r12).str(6, radius=False), lo(s.sp1).str(3, radius=False)))
    def sign_Rb(s, Y1, Y2):
        """V and a quantity with the sign of R_b (for V>0)"""
        C, H, mu, h, d = geo(Y1, Y2, s.T); V = d-mu*h
        return V, mu*(C*(S3+mu)+s.T*H*H)/d-H*(mu*mu-d)/d*(1+V/d)

    # ------------------------------------------------------------------ the tree
    def coef(s, Cmax, Hmax, n=16):
        """c0..c4: sup over 0<=H<=C<=Cmax, H<=Hmax of pa/H^2,|pb|/H^2,|ra|/H^2,|rb|/H^2,|Jh|/H^6 ;
        c5,c6,c7: then gh<=c5 H^3, |Ph|<=c6 H^3, Rh<=c7 H^3 (integration in H at fixed C: d(gh)/dH=(rb-ra)-(pb-pa), etc.)"""
        T = s.T; c = [None]*5
        for C in pieces(0, Cmax, n):
            for H in pieces(0, Hmax, n):
                if lo(H) > hi(C): continue
                mu = S3-T*C; h = T*H; d = 1+h*h; Uu = d+mu*h; V = d-mu*h; qq = (mu*mu-d)/d; N = mu*(C*(S3+mu)+T*H*H)
                v = [(N/(d*Uu)+H*qq*(1/Uu+1/d))/2, (N/(d*Uu)-H*qq*(1/Uu-1/d))/2, (N/(d*V)+H*qq*(1/V-1/d))/2,
                     (N/(d*V)-H*qq*(1/V+1/d))/2, (mu*mu/d-1)**2/(Uu*V)]
                for q in range(5): c[q] = mx(abs(v[q]).upper(), c[q])
        return c+[(c[0]+c[1]+c[2]+c[3])/3, (c[0]+c[1])/3, (c[2]+c[3])/3]
    def levels(s):
        T = s.T; e0 = s.e0
        dom = {0: (lo(1-s.dm), hi(1+s.dp)), 16: (s.ye, hi(s.yc))}        # Y-domains of the labels k/16
        R = {0: s.R0, 16: s.r1}; rmax = mx(s.r1, s.r12); rguess = hi(rmax*arb("1.05"))
        worst = cross1 = cross2 = None; up = arb(1); low = arb(1)
        for lev in range(1, 5):
            st = 16 >> lev; fl = fu = None
            for k in range(st, 16, 2*st):
                a0, a1 = dom[k-st]; b0, b1 = dom[k+st]
                dom[k] = (lo(yh(a0, b0, T)), hi(yh(a1, b1, T)))
                Hm = hi((a1-b0)/2); c = s.coef(hi((a1+b1)/2), Hm, 12 if lev > 1 else 24); r_, rp = R[k-st], R[k+st]; rr = mx(r_, rp)
                assert rguess*c[5]*Hm**2 < 2                            # solutions have a<b
                c1 = lo(1-2*e0*Hm-r_*c[6]*Hm**2); c2 = lo(1-rp*c[7]*Hm**2); assert c1 > 0 and c2 > 0      # crossing
                fl = mn(mn(c1, c2), fl); fu = mx(hi((1+2*e0*Hm)/(1-(rr if lev > 1 else rguess)*c[5]*Hm**2/2)) if lev > 1 else hi(1+2*e0*Hm), fu)
                if lev == 1: cross1 = mn(c1, c2); R[k] = s.r12; continue
                cross2 = mn(mn(c1, c2), cross2)
                p = [None]*5                                            # sup on {Y1>=Y2} of the rectangle dom x dom
                for Y1 in pieces(a0, a1, 10):
                    for Y2 in pieces(b0, b1, 10):
                        H = (Y1-Y2)/2
                        if hi(H) < 0: continue
                        if lo(H) < 0: H = U(0, hi(H))
                        sl = slopes_CH((Y1+Y2)/2, H, T)
                        for q, v in enumerate((sl[2], sl[3], sl[0], sl[1], sl[4])): p[q] = mx(abs(v).upper(), p[q])
                sp = lo(1-r_*p[0]-rp*p[3]-r_*rp*p[1]*p[2]); assert sp > 0; worst = mn(sp, worst)          # (5.2)
                W = p[0]+p[3]; assert 1-rr*W-rr*rr*p[4] > 0
                R[k] = hi(rr/(1-rr*rr*p[4]/(1-rr*W))); rmax = mx(R[k], rmax)                               # (5.3)
            low *= fl; up *= fu
        s.dom = dom
        S = wid = None
        for k in range(16): S = mx(hi(dom[k][1]-dom[k+1][0]), S)
        for k in range(17): wid = mx(hi(dom[k][1]-dom[k][0]), wid)
        assert wid+e0*S*S < S                                           # b-a<=S*T for all nodes of level >=5
        D = S; r = rmax; cap = s.coef(1+s.dp, S/2); s.Dn = {}
        for n in range(5, 40):
            c = s.coef(1+s.dp, D/2, 8); Hn = D/2; s.Dn[n] = D
            sp = lo(1-r*(c[0]+c[3])*Hn**2-r*r*c[1]*c[2]*Hn**4); assert sp > 0; worst = mn(sp, worst)
            c1 = lo(1-2*e0*Hn-r*c[6]*Hn**2); c2 = lo(1-r*c[7]*Hn**2); assert c1 > 0 and c2 > 0
            cross2 = mn(mn(c1, c2), cross2); low *= mn(c1, c2); up *= hi((1+2*e0*Hn)/(1-r*c[5]*Hn**2/2))
            assert 1-r*(c[0]+c[3])*Hn**2-r*r*c[4]*Hn**6 > 0
            r = hi(r/(1-r*r*c[4]*Hn**6/(1-r*(c[0]+c[3])*Hn**2)))
            D = cube_bound(D/2+e0*D*D/2, r*cap[5]/8, S)
        assert D < arb("0.51")*s.Dn[39] and D < arb("1e-10")
        s.r = hi(r*arb("1.000001")); assert s.r < rguess                # the remaining factors are <= 1+10^{-50}
        s.ratio = hi(up/low*arb("1.0001")); assert s.ratio < 8
        s.wid = wid; c = s.coef(1+s.dp, wid/2, 8); q = hi(s.r*c[5]*(wid/2)**2/2); assert q < arb("0.03")   # Theorem 5.4(d)
        print("  levels: 1-spectral(>=2)>=%s r^<=%s eta_1>=%s eta_n>=%s ratio<=%s D_5<=%s D_6<=%s D_8<=%s ; (d): %s ; max|dom|<=%s" % (worst.str(3, radius=False), s.r.str(6, radius=False), cross1.str(3, radius=False), cross2.str(3, radius=False), s.ratio.str(4, radius=False), *(s.Dn[n].str(4, radius=False) for n in (5, 6, 8)), q.str(3, radius=False), wid.str(4, radius=False)))

    # ------------------------------------------------------------------ the ends of the gap
    def tilt(s, l, y, F):
        """l^ -> value of l_check*th(y)-F at the point y"""
        return em1(A_(l), s.T)*th(y, s.T)-F
    def _node(s, q): c = s.curve(q); return c, c[1]+Rh(s.YN, c[0], s.T)
    def lowb(s, l):
        """zeta with lambda_{i+1}+Rh(Y_a,.)<l at the point y(zeta) of the graph for all a in N_i. Then a solution (a,b), b in D_1, of a node with
        parents (0,1) and value >=l has Y_b>=y(zeta), because b -> lambda_{i+1}(b)+Rh(a,b) increases in Y_b (r_1|R_b|<1)"""
        q = s._bis(lambda c: float(s._node(arb(c))[1].mid()), float(l), s.zc, s.zR)+arb("0.0002")
        for _ in range(80):
            if s._node(q)[1] < l: return q
            q = q+arb("0.0002")
        raise AssertionError("lowb")
    def upb(s, l):
        """the same with >l : solutions with value <=l have Y_b<=y(zeta)"""
        q = s._bis(lambda c: float(s._node(arb(c))[1].mid()), float(l), s.zc, s.zR)-arb("0.0002")
        for _ in range(80):
            if q < s.zc: return s.zc
            if s._node(q)[1] > l: return q
            q = q-arb("0.0002")
        raise AssertionError("upb")
    def half_point(s, l, ya, Fa):
        """a good point ( yh(ya,y_b), value ) with b on the graph and a the point (ya,Fa)"""
        best = None
        for j in range(61):
            yb, lb, k, Fb = s.curve(s.zc+(s.zR-s.zc)*j/61)[:4]; y = yh(ya, yb, s.T); F = (Fa+Fb)/2-psih(ya, yb, s.T)
            v = float(s.tilt(l, y, F).mid())
            if best is None or v > best[0]: best = (v, y, F)
        return best[1], best[2]
    def half_upper(s, l):
        """upper bound of D_{1/2}(l) (proof of Proposition 6.3)"""
        l = A_(l); T = s.T; z1 = s.lowb(l); z2 = s.upb(l); zm = arb(((z1+z2)/2).mid())
        cb = s.curve(U(z1, z2)); cm = s.curve(zm); yb = U(lo(s.curve(z1)[0]), hi(s.curve(z2)[0]))
        G = s.tilt(l, ONE, s.F)/2+s.tilt(l, cm[0], cm[3])/2+(-l*T**4).exp()*psih(ONE, cm[0], T)
        G += arb(0, 1)*(abs(em1(l-Rh(s.YN, yb, T), T)-em1(cb[1], T))*abs(th(yb, T)-th(cm[0], T))/2)
        if s.i > 0:
            q = s.l0-l+Ph(s.YN, yb, T); assert q > 0
            G += phi(S3-T*s.YN)*q**2/(4*(s.K-2)); assert abs(slopes(s.YN, yb, T)[2]) < 2
        return hi(G)
    def D0up(s, l):
        """upper bound of D_0(l), l<=lambda_i(a_i)/T^4"""
        v = s.tilt(l, ONE, s.F)
        return hi(v if s.i == 0 else v+phi(S3-s.T*s.YN)*(s.l0-l)**2/(2*s.K))
    def D1up(s, l):
        """upper bound of D_1(l): value at the end point y_c for l>=lambda_c, otherwise tangent at a point of the graph"""
        if l > s.lc: return hi(s.tilt(l, s.yc, s.Fc))
        c = s.curve(s.zeta_of_l(l.mid() if isinstance(l, arb) else l))
        return hi(s.tilt(l, c[0], c[3])+abs(em1(c[1], s.T)-em1(l, s.T))*abs(th(s.yc, s.T)-th(s.ye, s.T)))
    def ends(s, Lp, Lm):
        T = s.T; Lp = arb(Lp); Lm = arb(Lm); s.Lp = Lp; Y1 = 1+s.dp; e0 = s.e0
        # (i)
        s.y2, s.F2 = s.half_point(s.lc, ONE, s.F)
        m1 = lo(s.tilt(s.lc, s.y2, s.F2)-s.tilt(s.lc, s.yc, s.Fc)); assert m1 > 0
        # (ii): 2(D_{1/2}-D_0)+sum_{n>=1} 2^{n+1} psi_n <0 at Lp
        tot = 2*(s.half_upper(Lp)-s.tilt(Lp, ONE, s.F))
        R1 = None
        for yy in pieces(s.dom[8][0], s.dom[8][1], 8): R1 = mx(hi(Rh(s.YN, yy, T)), R1)
        b1 = yh(1-s.dm, s.curve(s.lowb(lo(Lp-R1)))[0], T)               # lower bound of Y_{1/2} at the values >=Lp-R1
        tot += 4*psih(Y1, lo(b1), T)
        for n, lab in ((2, 4), (3, 2), (4, 1)): tot += arb(2)**(n+1)*psih(Y1, s.dom[lab][0], T)
        D = hi(Y1-s.dom[1][0]); Dap = D; c = s.coef(1+s.dp, D/2, 8)
        kap = phi(ONE)*S3*(2*S3*(1+s.dp)+3*hi(T)*D*D/4)/12              # psih<=kap H^4 for pairs in [1,s3], Y<=1+dp, H<=D/2
        for n in range(5, 60):
            D = cube_bound(D/2+e0*D*D/2, s.r*c[5]/8, Dap); assert D < arb("0.6")*(Dap if n == 5 else Dold)
            tot += arb(2)**(n+1)*kap*(D/2)**4; Dold = D
        tot += arb(2)**61*kap*(D/2)**4                                   # rest of the geometric series (ratio<0.6^4*2<1/2)
        m2 = -hi(tot); assert m2 > 0
        # (iii): 2(D_{1/2}-D_1)+sum 2^{n+1} psi'_n<0 at Lm ; the point qL of the graph has lambda<Lm
        q = s.zeta_of_l(Lm)
        while not s.curve(q)[1] < Lm: q = q+arb("0.00002")
        cL = s.curve(q); s.qL = q
        s.yL, s.lamL, s.FL = cL[0], lo(cL[1]), cL[3]
        tot = 2*(s.half_upper(Lm)-s.tilt(Lm, cL[0], cL[3]))
        P1 = arb("0.012")
        a1 = hi(yh(Y1, s.curve(s.upb(Lm+P1))[0], T))                    # Y_{1/2}(l)<=a1 for l<=Lm+P1
        c2 = s.curve(s.zeta_of_l(Lm-P1)+arb("0.0002")); assert c2[1] < Lm-P1; b2 = lo(c2[0])     # Y_1(l)>=b2 for l>=Lm-P1
        assert -Ph(a1, b2, T) < P1 and Rh(a1, b2, T) < P1
        tot += 4*psih(a1, b2, T); D = hi(a1-b2)
        Dap = hi(s.dom[8][1]-s.ye); c = s.coef(hi(s.dom[8][1]), Dap/2, 8)
        kap = phi(S3-T*s.dom[8][1])*S3*(2*S3*s.dom[8][1]+3*hi(T)*D*D/4)/12
        for n in range(2, 60):
            D1 = cube_bound(D/2+e0*D*D/2, s.r*c[5]/8, Dap); assert D1 < arb("0.6")*D; D = D1
            tot += arb(2)**(n+1)*kap*(D/2)**4
        tot += arb(2)**61*kap*(D/2)**4
        m3 = -hi(tot); assert m3 > 0
        # (iv) and the statement on the walls in Proposition 6.4
        assert s.lamL > arb("0.09") and s.lamL > s.curve(s.z)[1] and s.l0 > Lp and Lm < s.lc
        for yy in pieces(s.ye, hi(s.yc), 12): assert Lp-Ph(s.YN, yy, T) < s.l0
        assert Rh(s.YN, s.ye, T)+arb("0.09")*s.rho**4 < s.lamL
        print("  ends  : margins (i) %s (ii) %s (iii) %s ; %s<=lambda(q_{i+1}), lambda(r_i)<=%s ; Y at Lambda^-: %s" % (m1.str(3, radius=False), m2.str(3, radius=False), m3.str(3, radius=False), Lm.str(5, radius=False), Lp.str(5, radius=False), s.yL.str(6)))

    # ------------------------------------------------------------------ bounds of F_B and lambda (list (B1)-(B3) in Section 7)
    def prepare_bounds(s, Lpn, nxt=None):
        T = s.T; s.Lpn = arb(Lpn); s.rho4 = s.rho**4
        s.y3, s.F3 = s.half_point((s.lc+s.lamL)/2, s.y2, s.F2)           # a point of label 3/4
        P = [(s.yc, s.Fc), (s.y3, s.F3), (s.y2, s.F2), (ONE, s.F)]
        s.P = P; s.SL = [(P[j+1][1]-P[j][1])/(th(P[j+1][0], T)-th(P[j][0], T)) for j in range(3)]
        assert s.SL[0] < s.SL[1] and s.SL[1] < s.SL[2]
        s.SLL = (s.F3-s.FL)/(th(s.y3, T)-th(s.yL, T))
        s.Q = [(arb(0), arb(0))]
        if nxt is not None: s.Q += [(s.rho*nxt.yc, s.rho**5*nxt.Fc), (s.rho*nxt.y2, s.rho**5*nxt.F2)]
        s.Q.append((s.rho, s.rho**5*s.Fn))
        s.tang = []
        for j in range(10): c = s.curve(arb((s.qL+(s.z-s.qL)*j/9).mid())); s.tang.append((c[0], c[1], c[3]))
        c2 = arb(0)                                                     # sum over n>=2 of sup psih on the nodes of level n
        for lev in range(2, 5):
            st = 16 >> lev; v = None
            for k in range(st, 16, 2*st): v = mx(hi(psih(s.dom[k-st][1], s.dom[k+st][0], T)), v)
            c2 += v
        kap = phi(ONE)*S3*(2*S3*(1+s.dp)+3*hi(T)*s.Dn[5]**2/4)/12
        for n in s.Dn: c2 += kap*(s.Dn[n]/2)**4
        c2 += kap*s.Dn[39]**4
        s.dual = []
        for j in range(7):
            l = s.lamL+(s.Lp-s.lamL)*(2*j+1)/14; s.dual.append((l, mx(mx(s.half_upper(l), s.D0up(l)), s.D1up(l))+c2))
    def lam_low(s, y):
        """(B2) lower bound of lambda/T^4 at the ball y"""
        if y > s.yL: return s.lamL
        if lo(y) < s.ye: return arb(0)
        v = s.lamL
        for (g, l, k, F) in s.G:
            if g.overlaps(y): v = mn(lo(l), v)
        return v
    def F_up(s, y):
        """(B3) upper bound of F_B/(c T^5) on the ball y; F_B is nondecreasing in Y>=0"""
        T = s.T; yy = arb(hi(y))
        if yy < 0: return arb(0)
        if yy < s.ye:
            Q = s.Q
            for j in range(len(Q)-1):
                if yy < Q[j+1][0]:
                    t0 = th(Q[j][0], T); t1 = th(Q[j+1][0], T)
                    return hi(Q[j][1]+(Q[j+1][1]-Q[j][1])*(th(yy, T)-t0)/(t1-t0))
            return hi(s.rho**5*s.Fn)
        v = None
        if yy < s.yc:                                                    # F_B(yy)<=F_{i+1}(yy')  for a point yy'>=yy of the graph
            q = s.zeta_of_y(yy); h = arb("0.0000001"); v = hi(s.Fc)
            while q > s.zc:
                c = s.curve(q)
                if lo(c[0]) >= yy: v = mn(hi(c[3]), v); break
                q = q-h; h = 2*h
        if yy > s.yL and yy < s.y3: v = mn(hi(s.FL+s.SLL*(th(yy, T)-th(s.yL, T))), v)
        if not yy < s.yc:
            for j in range(3):
                if yy < s.P[j+1][0] and yy > s.P[j][0]: v = mn(hi(s.P[j][1]+s.SL[j]*(th(yy, T)-th(s.P[j][0], T))), v)
        if v is None: v = hi(s.F)
        return v
    def F_low(s, Y):
        """(B3) lower bound of F_B/(c T^5) for points right of r_i"""
        T = s.T; t = th(Y, T); v = arb(0)
        for (y, l, F) in s.tang: v = mx(lo(F+em1(l, T)*(t-th(y, T))), v)
        for (l, DD) in s.dual: v = mx(lo(em1(l, T)*t-DD), v)
        w = s.F-em1(s.Lp, T)*(th(ONE, T)-t)
        if s.i > 0: w = w-phi(S3-T*s.YN)*(s.l0-s.Lp)**2/(2*s.K)
        return mx(lo(w), v)
    def F_low2(s, Y):
        """(B3) lower bound to the right of r_{i+1} (0 if Y<=0)"""
        if not hi(Y) > 0: return arb(0)
        T = s.T; t = th(Y, T); v = arb(0)
        for (y, l, F) in s.tang: v = mx(lo(F+em1(l, T)*(t-th(y, T))), v)
        w = s.rho**5*s.Fn-arb("0.48")*s.rho4*phi(S3-T*s.rho)*s.rho*s.dmn-s.Lpn*s.rho4*(th(s.rho, T)-t)
        return mx(lo(w), v)

    # ------------------------------------------------------------------ far pairs
    def far(s, Lpn, y5, Y4, nxt=None, n4=24, n5=60):
        T = s.T; y5 = arb(y5); Y4 = arb(Y4); s.prepare_bounds(Lpn, nxt); Lpn = s.Lpn; Yr = hi(s.rho)
        # Lemma 7.2(4)
        Yx = arb(Yr); st = arb("0.004")
        while Rh(s.YN, U(Yx-st, Yx), T)+Lpn*s.rho4 < s.lam_low(yh(s.YN, U(Yx-st, Yx), T)): Yx = Yx-st
        assert Yx < Yr
        y1 = hi(yh(s.YN, Yx, T))*arb("1.0001"); y0 = lo(s.yc); m = 60; G = arb(0); first = None; assert y1 < s.y2
        yl = [y0+(y1-y0)*j/m for j in range(m+1)]
        for j in range(m):
            b_ = U(yl[j], yl[j+1])
            Ya = arb(1-2*float(s.zeta_of_y(lo(b_)))); Yb = arb(1-2*float(s.zeta_of_y(hi(b_))))
            while not yh(s.YN, Ya, T) < lo(b_): Ya = Ya-arb("0.001")
            while not yh(s.YN, Yb, T) > hi(b_): Yb = Yb+arb("0.001")          # [Ya,Yb] contains all Y2 with yh(Y1,Y2) in the bin, Y1 in Y(N_i)
            low = lo(em1(Rh(s.YN, U(Ya, Yb), T), T)-(s.SL[0] if b_ < s.y3 else s.SL[1])); dt = th(yl[j+1], T)-th(yl[j], T)
            if j == 0: assert low > 0; first = low
            G = lo(G+low*(hi(dt) if low < 0 else lo(dt))); assert G > 0
        stat = [None, None]
        def rec4(Y1, Y2, dep):
            """R<0, or [lambda_B(M)-P>Lp and R_a<0]"""
            if Rh(Y1, Y2, T) < 0: return
            v = s.lam_low(yh(Y1, Y2, T))-Ph(Y1, Y2, T)-s.Lp
            if v > 0 and slopes(Y1, Y2, T)[0] < 0: stat[0] = mn(lo(v), stat[0]); return
            assert dep > 0, ("Lemma 7.3", Y1, Y2, v)
            for A in split(Y1):
                for B in split(Y2): rec4(A, B, dep-1)
        def rec5(Y1, Y2, dep):
            """R<0, or M>s3, or F_B(a)+F_B(b)-2F_B(M)-2psi>0"""
            if Rh(Y1, Y2, T) < 0 or yh(Y1, Y2, T) < 0: return
            v = s.F_low(Y1)+s.F_low2(Y2)-2*s.F_up(yh(Y1, Y2, T))-2*psih(Y1, Y2, T)
            if v > 0: stat[1] = mn(lo(v/Y1**5), stat[1]); return
            assert dep > 0, ("Lemma 7.4", Y1, Y2, v)
            for A in split(Y1):
                for B in split(Y2): rec5(A, B, dep-1)
        def sweep(Y1, h, rec, dep):
            """b runs from r_{i+1} (Y2<=rho) to the right"""
            Y2 = arb(Yr); neg = False; first_part = True
            for j in range(500):
                B = U(Y2-h, Y2); Y2 = Y2-h; V, sg = s.sign_Rb(Y1, B)
                if V < 0 or yh(Y1, B, T) < 0: return
                if first_part:
                    if Rh(Y1, B, T)+Lpn*s.rho4 < s.lam_low(yh(Y1, B, T)): continue
                    first_part = False
                if neg:
                    if sg < 0: continue
                    neg = False
                if V > arb("0.05") and Rh(Y1, B, T) < 0: neg = True; continue
                rec(Y1, B, dep)
            raise AssertionError("sweep not finished")
        for Y1 in pieces(Y4, ONE, n4): sweep(Y1, arb("0.02"), rec4, 6)
        for Y1 in pieces(y5, Y4, n5): sweep(Y1, hi(Y1)/40, rec5, 7)
        # Lemma 7.5
        assert y5 < s.yL
        kk = A = Gm = Gh = None
        for (y, l, k, F) in s.G:
            if hi(y) >= s.ye and lo(y) <= y5:
                kk = mn(lo(k), kk)
                if y > s.yl: A = mn(lo(l/y**4), A)
        for TT in [T*v for v in pieces(s.ye, y5, 12)]:
            for Y2 in pieces("-1.45", 1, 80):
                v = hi(gh(ONE, Y2, TT)); Gm = mx(v, Gm)
                if hi(Y2) >= 0: Gh = mx(v, Gh)
            aa = S3-TT; h = arb("1.225"); assert aa*(S3+aa)-4*h*(aa*aa-1)-4*aa*h*h*TT < 0
        c = s.coef(y5, hi(y5-s.ye)/2, 8); Dd = lo(kk-c[5]*(hi(y5-s.ye)/2)**2/2)
        assert A > arb("0.48") and Gm < arb("0.4764") and Gh+Lpn < arb("0.48") and Dd > 0
        print("  far   : chord slopes %s Y_x=%s first %s last %s ; L7.3 min %s ; L7.4 min %s ; L7.5 A=%s Gmax=%s Ghalf=%s D=%s" % ([x.str(4, radius=False) for x in s.SL], Yx.str(4, radius=False), first.str(3, radius=False), G.str(3, radius=False), stat[0].str(3, radius=False), stat[1].str(3, radius=False), A.str(3, radius=False), Gm.str(5, radius=False), Gh.str(4, radius=False), Dd.str(3, radius=False)))
