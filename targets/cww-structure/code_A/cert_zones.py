# Curated by Paata Ivanisvili
"""Certified (ball arithmetic) verification of the zone inequalities (Z0)-(Z12) of constructor_A.md, zone by zone:
zones i = 0,...,9 with the certified values T_i, and all zones i >= 10 at once with T in the ball [0,T_10].
Scaled variables: a point is sqrt3 - T*theta, T = T_i = sqrt3 - a_i; lambda-values are divided by T^4, V-values by
phi(sqrt3) T^5, curvatures by T^3.  Every printed line 'ok' is a certified inequality.
"""
import sys, time
import zonelib as zl
from zonelib import *
import cert_chain
from cert_chain import ONE, gz, tz, Rbz

PREC = 128

def cells(a, b, n):
    a = arb(a); b = arb(b)
    for k in range(n):
        yield hull(a + (b - a) * k / n, a + (b - a) * (k + 1) / n)

def fin(v):
    """every value that enters a minimum or maximum goes through this function: an undefined ball (nan) stops the program"""
    if not v.is_finite():
        raise ArithmeticError("non-finite ball")
    return v

def amax(x, y):
    """ball containing max(x,y)"""
    fin(x); fin(y)
    l = max(x.lower(), y.lower()); u = max(x.upper(), y.upper())
    return hull(l, u)

class Zone:
    def __init__(self, i, T, zi, V, K, Kup, eps, par, rat, zi1=None):
        self.i = i; self.T = T; self.zi = zi; self.V = V; self.K = K; self.Kup = Kup; self.eps = eps
        self.par = par; self.rat = rat
        self.Lam = gz(T, zi)
        self.log = []; self.ok = True
        self.corner = (i == 0); self.efail = False

    def check(self, name, cond, info=""):
        cond = bool(cond)
        self.ok = self.ok and cond
        self.log.append((name, cond, info))
        print("   %-46s %s  %s" % (name, "ok" if cond else "FAIL", info), flush=True)
        return cond

    # ---- the curve b -> a(b): theta_a in 1 +- e(z) ----
    def e_of_z(self, z):
        if self.corner:
            return arb(0)
        r, p = RP(self.T, ONE, 1 - 2 * z)
        gg = r - p
        e = arb((abs(gg - self.Lam) / (self.K - self.Ga)).upper())
        if not (e < self.eps):
            self.efail = True
        return e

    def pair(self, z):
        """data of the point x(b), b = sqrt3 - T(1-2z)"""
        T = self.T; tb = 1 - 2 * z
        e = self.e_of_z(z)
        ta = ONE if self.corner else hull(1 - e, 1 + e)
        r, p = RP(T, ta, tb)
        tx = thm(T, ta, tb)
        return ta, tb, r, r - p, tx

    def kappa(self, z):
        T = self.T; ta, tb, r, gg, tx = self.pair(z)
        Ra, Rb, Pa, Pb, al, be = derivs(T, ta, tb)
        if self.corner:
            return -Rb / be
        ga = Ra - Pa; gb = Rb - Pb
        t = hull(0, 1 / (self.K - self.Ga))
        return (-Rb + Ra * gb * t) / (be - al * gb * t)

    def Vnext(self, z):
        """V_{i+1}(x(b)) (scaled by T_i)"""
        ta, tb, r, gg, tx = self.pair(z)
        lm = amax(self.Lam, gg)
        e = self.e_of_z(z)
        va = self.V if self.corner else self.V + hull(-e, e) * hull(0, lm.upper()) * w(self.T, ta)
        return va / 2 - psi(self.T, ta, tb)

    # ---- V upper bounds on the gap through competitors ----
    def competitors(self):
        T = self.T; pts = []
        zl_, zm_ = arb(self.par['zL']), arb(self.par['zm'])
        for q in range(0, 9):
            zq = zl_ + (zm_ - zl_) * q / 8
            pts.append((self.pair(zq)[4], self.Vnext(zq)))
        # p_{1/2}
        y = arb(self.par['yh']); ta, tb, r, gg, ty = self.pair(y); vy = self.Vnext(y)
        th = thm(T, ONE, ty); vh = (self.V + vy) / 2 - psi(T, ONE, ty)
        # p_{3/4}
        y2 = arb(self.par['yq']); ty2 = self.pair(y2)[4]; vy2 = self.Vnext(y2)
        tq = thm(T, th, ty2); vq = (vh + vy2) / 2 - psi(T, th, ty2)
        # p_{1/4}
        t4 = thm(T, ONE, th); v4 = (self.V + vh) / 2 - psi(T, ONE, th)
        pts += [(tq, vq), (th, vh), (t4, v4), (ONE, self.V)]
        self.pts = pts
        self.far = pts[-4:]
        self.up_ = [dPhi(T, t, arb(0)) for t, v in pts]

    def Vup(self, t):
        """upper bound of V at theta = t (ball) by chords (V is convex as a function of Phi) and by monotonicity"""
        T = self.T; pts = self.pts; best = None
        ut = dPhi(T, t, arb(0))
        for k in range(len(pts) - 1):
          if not (t.lower() >= pts[k][0].upper()): break
          for l in range(k + 1, len(pts)):
            t1, v1 = pts[k]; t2, v2 = pts[l]
            if t.upper() <= t2.lower():
                fr = (ut - self.up_[k]) / (self.up_[l] - self.up_[k])
                fr = hull(max(arb(0), fr.lower()), min(arb(1), fr.upper()))
                b = (v1 + (v2 - v1) * fr).upper()
                best = b if best is None or b < best else best
        for t2, v2 in pts:          # monotone: V(theta) <= V(theta_2) for theta <= theta_2
            if t.upper() <= t2.lower():
                b = v2.upper()
                best = b if best is None or b < best else best
        if t.upper() <= self.thL.lower():
            b = self.VL.upper()
            best = b if best is None or b < best else best
        return arb(best) if best is not None else None

    def chain_sum(self, t0, tx, J=7, left=False):
        """sum_j 2^j psi(m_{j-1},x), m_0 = t0, m_j = M(m_{j-1},x)  (left=False: x on the right, theta_x < theta_m);
        left=True: chain m_0 = t0 on the right, m_j = M(x,m_{j-1})"""
        T = self.T; s = arb(0); m = t0; f = arb(2); first = None
        for j in range(J):
            v = psi(T, m, tx) if not left else psi(T, tx, m)
            if first is None: first = v
            s += f * v; f *= 2
            m = thm(T, m, tx) if not left else thm(T, tx, m)
        # tail: psihat <= 2*|theta|*D^4 crude, D halves (up to the factor 0.52)
        D = abs(m - tx)
        s += arb(0, (f * 4 * D * D * D * D * 2).upper())
        return s

    def run(self):
        T = self.T; P = self.par; i = self.i
        print("zone %s  T in %s  z_i=%s  V=%s  Lambda=%s  K=%s eps=%s" % (("i=%d" % i) if i < 10 else "i>=10", T.str(8), self.zi.str(8), self.V.str(8), self.Lam.str(6), "inf" if self.corner else self.K.str(6), "0" if self.corner else self.eps.str(4)))
        zm, zL, zrho, zc, zeta = [arb(P[k]) for k in ('zm', 'zL', 'zrho', 'zc', 'zeta')]
        zp = self.zi + zeta
        # (Z0) bound for |g_a| on the curve window
        if not self.corner:
            G = arb(0)
            for z in cells(arb(0), zp, 100):         # all b between a and b(z_i+zeta)
                Ra, Rb, Pa, Pb, al, be = derivs(T, hull(1 - self.eps, 1 + self.eps), 1 - 2 * z)
                G = amax(G, abs(Ra - Pa))
            self.Ga = arb(G.upper())
            self.check("(Z0) K > 20 sup|g_a|, eps small", self.K > 20 * self.Ga and self.eps < arb("0.01"), "sup|g_a|=" + self.Ga.str(4))
        else:
            self.Ga = arb(0)
        # (Z1) curvature of H_{i+1} on [zm, z_i+zeta]
        k0 = None; k0L = None; kupL = arb(0); prev = None; mono = True
        nz = P.get('nz', 160)
        for z in cells(zm, zp, nz):
            k = fin(self.kappa(z))
            k0 = k.lower() if k0 is None or k.lower() < k0 else k0
            if z.lower() <= zL:
                k0L = k.lower() if k0L is None or k.lower() < k0L else k0L
                kupL = arb(max(kupL.upper(), k.upper()))
        self.k0 = arb(k0); self.k0L = arb(k0L)
        self.check("(Z1) kappa_{i+1} >= k0 on J_{i+1}", self.k0 > arb("0.15"), "k0=" + self.k0.str(5) + " on J^L " + self.k0L.str(5))
        # (Z2) K_{i+1}, eps_{i+1}
        rat3 = self.rat * self.rat * self.rat
        Kn = None; Kx = arb(0)
        for z in cells(self.zi - zeta, self.zi + zeta, 12):
            k = fin(self.kappa(z) / rat3)
            Kn = k.lower() if Kn is None or k.lower() < Kn else Kn
            Kx = arb(max(Kx.upper(), k.upper()))
        self.Knext = arb(Kn); self.Kupnext = Kx
        if i >= 9:                              # common constants for all zones i >= 10
            self.check("(Z2) K_{i+1} >= 156, K^up <= 165", self.Knext > 156 and self.Kupnext < 165, "K_next=%s" % self.Knext.str(6))
            self.Knext = arb(156); self.Kupnext = arb(165)
        self.epsnext = arb((arb("0.47") / self.Knext).upper())
        tl = self.pair(self.zi - zeta)[4]; tr = self.pair(self.zi + zeta)[4]
        self.check("(Z2) window of a_{i+1} covers J^R_{i+1}", tl > self.rat * (1 + self.epsnext) and tr < self.rat * (1 - self.epsnext),
                   "K_next=%s eps_next=%s" % (self.Knext.str(6), self.epsnext.str(4)))
        # end points
        _, _, rm, _, thm_ = self.pair(zm); self.thm_ = thm_; self.lamm = rm
        _, _, rL, _, thL = self.pair(zL); self.thL = thL; self.lamL = rL; self.VL = self.Vnext(zL)
        _, _, rr, _, thr = self.pair(zrho); self.thr = thr; self.lamr = rr; self.Vr = self.Vnext(zrho)
        print("     J_{i+1}: theta(J^-)=%s lam=%s | rho: theta=%s lam=%s V=%s | J^L right end: theta=%s lam=%s" % (thm_.str(5), rm.str(5), thr.str(5), rr.str(5), self.Vr.str(5), thL.str(5), rL.str(5)))
        self.curvature(kupL)
        self.lower_bound_lambda(zrho, zL)
        self.upper_bound_lambda(zm, zL)
        self.left_end(zm)
        self.right_end(zL)
        self.competitors()
        self.A1(zm, zc)
        self.B1()
        self.X()
        self.F0(zrho)
        self.check("(Z1b) a(b) stays in J^R_i", not self.efail)
        return self.ok

    # ---- (Z3) curvature at all levels, single crossing, concavity on arcs --------------------------------------------
    def curvature(self, kupL):
        T = self.T; K = self.K; eps = self.eps
        Ti = hull(1 - eps, 1 + eps) if not self.corner else ONE
        L1 = (Ti.lower(), Ti.upper()); L2 = (self.thL.lower(), self.thm_.upper())
        pos_ = {0: L1, 1: L2}      # labels scaled: numerator over 2^n handled through floats
        def mid(A, B):
            return (thm(T, arb(A[0]), arb(B[0])).lower(), thm(T, arb(A[1]), arb(B[1])).upper())
        # level 1
        k1 = None
        zm, zL = arb(self.par['zm']), arb(self.par['zL'])
        for z in cells(zm, zL, 120):
            kb = self.kappa(z); tx = self.pair(z)[4]
            Ra, Rb, Pa, Pb, al, be = derivs(T, Ti, tx)
            if self.corner:
                v = (kb - Rb) / be
            else:
                g_a = Ra - Pa; g_b = Rb - Pb
                t = (hull(kb.lower(), kb.upper()) - g_b) * hull(0, 1 / (K - self.Ga))
                v = (kb - Rb - Ra * t) / (be + al * t)
            fin(v); k1 = v.lower() if k1 is None or v.lower() < k1 else k1
        kk = min(k1, self.k0L)
        self.check("(Z3a) level 1 curvature", kk > arb("0.1"), "k_1=" + arb(k1).str(5))
        # levels 2,3,4 with position sets
        labs = [(0.0, L1), (0.5, mid(L1, L2)), (1.0, L2)]
        cond = True; info = []
        kk = arb(kk)
        def bounds(A, B, n=6):
            """sup of |g_a|, g_b, P_a, R_b, |P_a+R_a|, |P_b+R_b|, alpha, beta, R, |P| over a in A, b in B (b right of a or tb<=ta)"""
            res = [arb(0)] * 10; hm = arb(0)
            for ta in cells(A[0], A[1], n):
                for tb in cells(B[0], B[1], n):
                    if tb.lower() > ta.upper():
                        continue
                    Ra, Rb, Pa, Pb, al, be = derivs(T, ta, tb)
                    r, p = RP(T, ta, tb)
                    vals = [abs(Ra - Pa), Rb - Pb, Pa, Rb, abs(Pa + Ra), abs(Pb + Rb), al, be, r, abs(p)]
                    res = [arb(max(u.upper(), fin(v).upper())) for u, v in zip(res, vals)]
            return res
        for lev in (2, 3, 4):
            new = []
            knew = kk
            for q in range(len(labs) - 1):
                (s1, A), (s2, B) = labs[q], labs[q + 1]
                ga, gb, pa, rb, sa, sb, al, be, r, p = bounds(A, B)
                if s1 == 0.0:
                    if self.corner:
                        v = (kk - rb) / be
                    else:
                        q0 = 1 / (K - self.Ga)
                        Ram = ga    # |R_a| <= |g_a|
                        cond = cond and bool(arb("0.37") > arb("0.62") * amax(gb, ga) * q0)      # M_b + M_a t > 0, so dn/da < 0
                        v = (kk - rb - Ram * amax(gb, ga) * q0) / (be + al * (kk + amax(gb, ga)) * q0)
                else:
                    cond = cond and bool(kk > ga) and bool(kk > gb)
                    v1 = (kk - amax(sa, sb)) / (2 * amax(al, be))
                    v2 = (kk - pa) / al
                    v3 = (kk - rb) / be
                    v = arb(min(fin(v1).lower(), fin(v2).lower(), fin(v3).lower()))
                knew = arb(min(knew.lower(), fin(v).lower()))
                new.append(((s1 + s2) / 2, mid(A, B)))
            labs = sorted(labs + new)
            kk = arb(knew.lower())
            info.append(kk.str(4))
        # deeper levels: S = max distance of neighbours at equal slope, h <= S/2 + g/(2k)
        S = arb(0)
        for q in range(len(labs) - 1):
            S = arb(max(S.upper(), (arb(labs[q][1][1]) - arb(labs[q + 1][1][0])).upper()))
        S5 = S
        cR = arb("2.6"); c2 = arb("8"); c3 = arb("4.5")          # |R|,|P| <= cR h^3 ; |g_a|,g_b,2.2P_a,2.2R_b <= c2 h^2 ; |P_a+R_a|,|P_b+R_b| <= c3 h^3
        self.const_check(L1, L2, cR, c2, c3)
        tail = True
        for n in range(5, 60):
            h = S5 / 2                              # valid a priori bound; every iterate of h -> S/2 + cR h^3/k is again an upper bound
            for it in range(12):
                h = arb((S / 2 + cR * h * h * h / kk).upper())
            tail = tail and bool(kk > c2 * h * h)
            kk = arb(((kk - c3 * h * h * h) / (1 + 2 * T * h)).lower())
            S = arb((S / 2 + cR * h * h * h / (2 * kk) + T * h * h * arb("0.87")).upper())
        # beyond level 60: h <= 1e-17, the remaining product/sum is negligible (geometric)
        kk = kk - arb("1e-12")
        self.kstar = kk
        uniq = bool(kk > c2 * S5 * S5 / 4) and (self.corner or bool(self.K > 100 * kk))
        self.check("(Z3b) curvature at all levels", cond and tail and uniq and S5 / 2 < arb("0.13") and kk > arb("0.05"), "levels 2,3,4: %s ; k_* = %s" % (" ".join(info), kk.str(5)))
        # single crossing: k_* (1 - 2 T h) >= cR h^2 for h <= h_2 = max half distance on level >= 2; level 1 sets are disjoint
        A = labs
        d1 = bool(arb(L2[1]) < arb(mid(L1, L2)[0])) and bool(arb(mid(L1, L2)[1]) < arb(L1[0]))
        h2 = max((arb(L1[1]) - arb(mid(L1, L2)[0])).upper(), (arb(mid(L1, L2)[1]) - arb(L2[0])).upper()) / 2
        self.check("(Z3c) single crossing", d1 and bool(arb(h2) < arb("0.25")) and kk * (1 - 2 * T * h2) > cR * h2 * h2, "h_2=%s" % arb(h2).str(4))
        wmax = arb(L2[1]) - arb(L2[0]) + 2 * self.eps
        self.check("(Z3d) M-concavity on each J_s", kk > 2 * cR * (wmax / 2) ** 2 / 2, "width %s" % wmax.str(4))

    def const_check(self, L1, L2, cR, c2, c3):
        """certifies the constants cR, c2, c3 on the whole range theta in [theta(J^L+),1+eps], h <= 0.13 (levels >= 5)"""
        T = self.T; good = True
        for ta in cells(L2[0], L1[1], 24):
            for k in cells(0, "0.13", 13):
                tb = ta - 2 * k
                if tb.upper() < L2[0]:
                    continue
                if tb.lower() < 0: tb = hull(0, tb.upper())
                # factor h^2 out of the derivatives, h^3 out of R,P,P_a+R_a
                th = ta - k; mu = zl.S3 - T * th; h = T * k; d = 1 + h * h; a = zl.S3 - T * ta; b = a + 2 * h
                U = 1 + b * h; V = 1 - a * h
                core = mu * (th * (zl.S3 + mu) + 3 * T * k * k)
                Ra = -core / (2 * d * d * V); Pb = -core / (2 * d * d * U)
                Rb = (a * (zl.S3 + a) * ta - 5 * (a * a - 1) * k - 4 * a * T * k * k - (2 * a * a - 4) * T * T * cube(k) - 4 * a * cube(T) * cube(k) * k) / (2 * d * d * V)
                Pa = (b * (zl.S3 + b) * tb + 5 * (b * b - 1) * k - 4 * b * T * k * k + (2 * b * b - 4) * T * T * cube(k) - 4 * b * cube(T) * cube(k) * k) / (2 * d * d * U)
                vals = [abs(Ra - Pa), abs(Rb - Pb), arb("2.2") * abs(Pa), arb("2.2") * abs(Rb)]
                for v in vals:
                    good = good and bool(v < c2)
        self.check("(Z3e) constants c2 (derivatives)", good)
        # |R|,|P| <= cR h^3 and |P_a+R_a|,|P_b+R_b| <= c3 h^3: P+R = 2E, E = h^4 e(h,mu); explicit series bounds
        good = True; mR = arb(0); m3 = arb(0)
        for ta in cells(L2[0], L1[1], 24):
            for k in cells(0, "0.25", 25):
                tb = ta - 2 * k
                if tb.upper() < L2[0]:
                    continue
                g2, E = cubic(T, ta, k)
                v = abs(g2) + abs(E)
                good = good and bool(v < cR)
                mR = arb(max(mR.upper(), v.upper())) if good else mR
        self.check("(Z3f) constant cR", good, mR.str(4))
        # derivative of 2E: d/da, d/db of P+R; use P_a+R_a and P_b+R_b with h^2 factored: (P_a+R_a)/h^3 is O(1);
        # certified by the mean value theorem in k: N(k) = (P_a+R_a)/k^2 vanishes at k=0, bounded slope
        good = True
        for ta in cells(L2[0], L1[1], 24):
            m3 = arb(max(m3.upper(), fin(self.slope3(ta)).upper()))
        self.check("(Z3g) constant c3", m3 < c3, m3.str(4))

    def slope3(self, ta):
        """sup over 0<=k<=0.13 of |P_a+R_a|/k^3 and |P_b+R_b|/k^3 (difference quotient of the factored forms)"""
        T = self.T; best = arb(0)
        for k in cells(0, "0.13", 13):
            th = ta - k; tb = ta - 2 * k; mu = zl.S3 - T * th; h = T * k; d = 1 + h * h; a = zl.S3 - T * ta; b = a + 2 * h
            U = d + mu * h; V = d - mu * h
            # P_a+R_a = k^2/(2 d^2) [ (A_b)/U - core/V ],  A_b = b(sqrt3+b)tb + 5(b^2-1)k - ..., core = mu(th(sqrt3+mu)+3Tk^2)
            # numerator: A_b V - core U  = (A_b - core) d - mu h (A_b + core)
            s3 = zl.S3
            Ab1 = 5 * (b * b - 1) - 4 * b * T * k + (2 * b * b - 4) * T * T * k * k - 4 * b * cube(T) * cube(k)   # (A_b - b(s3+b)tb)/k
            # b(s3+b)tb - mu(s3+mu)th: b = mu + h, tb = th - k ->  k-multiple
            #  = [mu(s3+mu) + h(s3+2mu) + h^2] (th - k) - mu(s3+mu) th = -k mu(s3+mu) + T k (s3+2mu+h)(th-k)
            q1 = -mu * (s3 + mu) + T * (s3 + 2 * mu + h) * (th - k)
            AbmC = q1 + Ab1 - 3 * mu * T * k                                       # (A_b - core)/k
            core = mu * (th * (s3 + mu) + 3 * T * k * k)
            Ab = core + k * AbmC
            N1 = (AbmC * d - mu * T * (Ab + core)) / (2 * d * d * U * V)
            # P_b+R_b = k^2/(2d^2)[ A_a/V - core/U ], A_a = a(s3+a)ta - 5(a^2-1)k - 4aTk^2 - (2a^2-4)T^2k^3 - 4aT^3k^4
            Aa1 = -5 * (a * a - 1) - 4 * a * T * k - (2 * a * a - 4) * T * T * k * k - 4 * a * cube(T) * cube(k)
            # a = mu - h, ta = th + k: a(s3+a)ta - mu(s3+mu)th = k mu(s3+mu) - T k (s3+2mu-h)(th+k)
            q2 = mu * (s3 + mu) - T * (s3 + 2 * mu - h) * (th + k)
            AamC = q2 + Aa1 - 3 * mu * T * k
            Aa = core + k * AamC
            N2 = (AamC * d + mu * T * (Aa + core)) / (2 * d * d * U * V)
            best = arb(max(best.upper(), abs(fin(N1)).upper(), abs(fin(N2)).upper()))
        return best

    # ---- (Z4) label i+1 is not beaten on [rho, J^L+]: q_{i+1} < rho --------------------------------------------------
    def lower_bound_lambda(self, zrho, zL):
        T = self.T; worst = None
        n = self.par.get('nE', 120)
        for z in cells(zrho, zL, n):
            ta, tb, r, gg, tx = self.pair(z); v = self.Vnext(z)
            corr = arb(0) if self.corner else (self.Lam - r) * (self.Lam - r) / (2 * self.K) * w(T, hull(1 - self.eps, 1))
            s = self.chain_sum(ONE, tx)
            # gains from b_j > x: rho_j^2/kbar with kbar a lower bound of the curvature to the right of x
            kb = self.kb_right(z)
            gain = arb(0); m = ONE; f = arb(2)
            for j in range(8):
                nd = 30 if j == 0 else (10 if j < 3 else 1)
                dm = tx - self.thL; rs = arb(0); gj = arb(0)
                for q in range(nd):
                    d0 = dm * q / nd; d1 = dm * (q + 1) / nd
                    rr = RP(T, m, hull((tx - d1).lower(), (tx - d0).upper()))[0]
                    rs = arb(max(rs.upper(), fin(rr).upper()))
                    rho = rs * (1 + rs * T ** 4) * w(T, tx) / 2
                    if nd == 1:
                        val = rho * rho / kb
                    else:
                        val = rho * d1 - kb * d0 * d0 / 4 if q > 0 else rho * d1
                    gj = arb(max(gj.upper(), fin(val).upper()))
                gain += f * gj; f *= 2
                m = thm(T, m, tx)
            gain += gain * arb("0.0001") + arb("1e-7")
            xi = self.V - corr - v - s - gain - lhat(T, r) * dPhi(T, ONE, tx)
            fin(xi); worst = xi.lower() if worst is None or xi.lower() < worst else worst
        self.check("(Z4) q_{i+1} < rho_{i+1}: Xi > 0 on [rho,J^L+]", worst > 0, "min Xi=" + arb(worst).str(4))

    def kb_right(self, z):
        if not hasattr(self, '_kbl'):
            zz = [arb(self.par['zrho']) + (arb(self.par['zL']) - arb(self.par['zrho'])) * k / 24 for k in range(25)]
            self._kbl = [(zz[k], fin(self.kappa(hull(zz[k], zz[k + 1]))).lower()) for k in range(24)]
        l = [k for (z0, k) in self._kbl if z0 >= z.lower() - (arb(self.par['zL']) - arb(self.par['zrho'])) / 20]
        k = arb(min(l)) if l else self.k0
        return k * (-self.lamr * self.T ** 4).exp() * arb("0.9999")

    # ---- (Z5) upper bound Lambda' for lambda(r_i) ---------------------------------------------------------------------
    def upper_bound_lambda(self, zm, zL):
        T = self.T; best = arb(0)
        passes = 1 if self.corner else 2
        for ps in range(passes):
            best = arb(0)
            if self.corner:
                tr = ONE; Vr = self.V
            elif ps == 0:
                tr = hull(1 - self.eps, 1 + self.eps); Vr = self.V + self.eps * (self.Lam + self.Kup * self.eps) * w(T, tr)
            else:
                tr = hull(1 - self.eps, 1); Vr = self.V
            for z in cells(zm, zL, 30):
                tq = self.pair(z)[4]; vq = self.Vnext(z)
                s = self.chain_sum(tq, tr, left=True) if self.corner else self.chain_left(tq, tr)
                gain = arb(0) if self.corner else arb("0.02") / self.K
                val = (Vr - vq + s + gain) / dPhi(T, tr, tq)
                best = arb(max(best.upper(), fin(val).upper()))
            if not self.corner and ps == 0:
                self.check("(Z5a) r_i > a_i", best < self.Lam - arb("0.05"), best.str(5))
        # l(lambda) <= best  =>  lambda <= best*(1+best T^4)
        self.Lp = arb((best * (1 + best * T ** 4)).upper())
        self.check("(Z5) lambda(r_i) <= Lambda'", self.corner or self.Lp < arb("0.16"), "Lambda'=" + self.Lp.str(5))
        if not self.corner:
            self.small_constants()

    def small_constants(self):
        """|P(a,b)| on J^R_i x J^L_{i+1} (largest for the smallest a and the largest b), and the numbers p_j of Proposition 6.3(a)"""
        T = self.T; tl = 1 + self.eps; tr = 1 - self.eps
        pm = abs(RP(T, tl, self.thL)[1])
        self.check("(Z5b) Lambda' + sup|P| < Lambda", self.Lp + pm < self.Lam, "sup|P|=" + arb(pm.upper()).str(4))
        s = arb(0); f = arb(2); m = self.thL; ww = w(T, tl)
        for j in range(6):                      # j = 1..6: supremum over all a in J^R_i
            pj = abs(RP(T, tl, m)[1]) * ww / 2
            s += f * pj * pj; f *= 2
            m = thm(T, tr, m)
        D = (tl - self.thL) / 64                # j >= 7: p_j <= 1.3 w D_j^3 (|P| <= 2.6 (distance/2)^3, displacement <= D_j), D_j halves
        for j in range(7, 60):
            pj = arb("1.3") * ww * D * D * D
            s += f * pj * pj; f *= 2; D = D / 2
        self.check("(Z5c) sum 2^j p_j^2 < 0.019", s + arb("1e-20") < arb("0.019") and arb("1.3") * ww * self.eps * self.eps * 4 < self.K / 5, "sum=" + s.str(4))

    def chain_left(self, tq, tr):
        """as chain_sum(left) for a ball tr: evaluated at the end points (psi(tr,m) is increasing in theta_r)"""
        return hull(self.chain_sum(tq, arb(tr.lower()), left=True), self.chain_sum(tq, arb(tr.upper()), left=True))

    # ---- (Z6) the left end of J_{i+1} does not belong to I_{i+1} -------------------------------------------------------
    def left_end(self, zm):
        T = self.T
        tx = self.thm_; v = self.Vnext(zm); l = self.lamm
        W = -self.V + v + lhat(T, l) * dPhi(T, ONE, tx) + (-l * T ** 4).exp() * self.chain_sum(ONE, tx)
        self.check("(Z6) left end of J_{i+1} is beaten: W > 0", W > 0, "W=" + W.str(4))

    # ---- (Z7) right end of J^L is not used ----------------------------------------------------------------------------
    def right_end(self, zL):
        T = self.T; m = arb(0)
        for ta in cells(self.thL, 1 + self.eps if not self.corner else ONE, 60):
            m = arb(max(m.upper(), fin(RP(T, ta, self.thL)[0]).upper()))
        self.check("(Z7) lam(J^L+) + sup R < lam(rho)", self.lamL + m < self.lamr, "%s + %s < %s" % (self.lamL.str(4), m.str(4), self.lamr.str(5)))

    def Vlow(self, ta):
        """lower bound for V at theta_a in [theta_rho, 1+eps]"""
        T = self.T
        corr = arb(0) if self.corner else self.Lam * self.Lam / (2 * self.K) * w(T, ONE)
        t = hull(min(ta.lower(), arb(1)), min(ta.upper(), arb(1)))
        return self.V - corr - lhat(T, self.Lp) * dPhi(T, ONE, t)

    # ---- (Z8),(Z9): a in I_i, b >= sqrt3, to the left of J_{i+1} -------------------------------------------------------
    def A1(self, zm, zc):
        T = self.T; worst = None
        lr = lhat(T, self.lamr)
        for z in cells(zc, zm, 60):
            ta, tb, r, gg, tx = self.pair(z)
            tan = self.Vr + lr * dPhi(T, tx, self.thr)
            bd = None
            for t0, v0 in self.far[0:3]:
                if t0.lower() > tx.upper() + arb("0.02"):
                    q = (v0 - tan) / dPhi(T, t0, tx)
                    fin(q); bd = q.upper() if bd is None or q.upper() < bd else bd
            m = fin(lhat(T, r) - arb(bd))
            worst = m.lower() if worst is None or m.lower() < worst else worst
        self.check("(Z8) R > lambda(m) for z in [zc,zm]", worst > 0, "margin " + arb(worst).str(4))
        # beyond the right end of the window: R(a(b),b) < 0 (then R stays negative because the bracket N increases in h)
        zp = self.zi + arb(self.par['zeta']); good = True
        for z in cells(zp, self.zi + arb("0.05"), 60):
            e = self.e_of_z(z); tac = ONE if self.corner else hull(1 - e, 1 + e)      # value at the left end of the cell, R_b < 0 on it
            good = good and bool(RP(T, tac, 1 - 2 * arb(z.lower()))[0] < 0) and bool(derivs(T, tac, 1 - 2 * z)[1] < 0)
        ta = ONE if self.corner else hull(1 - self.eps, 1 + self.eps)
        zz = self.zi + arb("0.05")
        good = good and bool(RP(T, ta, 1 - 2 * zz)[0] < 0) and bool(derivs(T, ta, 1 - 2 * zz)[1] < 0)
        self.check("(Z8b) R < 0 beyond the window", good)
        worst = None
        for z in cells("0.5", zc, 60):
            ta, tb, r, gg, tx = self.pair(z)
            e = self.e_of_z(z); lm = amax(self.Lam, gg)
            va = self.V if self.corner else self.V + hull(-e, e) * hull(0, lm.upper()) * w(T, ta)
            m = fin(va - 2 * self.Vup(tx) - 2 * psi(T, ta, tb))
            worst = m.lower() if worst is None or m.lower() < worst else worst
        self.check("(Z9) E > 0 on the curve for z in [1/2,zc]", worst > 0, "margin " + arb(worst).str(4))

    # ---- (Z10): a in the gap, b >= sqrt3 -----------------------------------------------------------------------------
    def B1(self):
        T = self.T; stack = []; n = 0; worst = None; fail = None
        t0 = self.thr
        for ta in cells(t0, ONE, 12):
            for z in cells("0.5", "1.15" if self.corner else "1.02", 12):
                stack.append((ta, z, 0))
        zmax = arb("1.15") if self.corner else arb("1.02"); far = True
        for ta in cells(t0, ONE, 200 if self.corner else 40):
            far = far and bool(RP(T * ta, ONE, 1 - 2 * zmax)[0] < 0) and bool(derivs(T * ta, ONE, 1 - 2 * zmax)[1] < 0)
        zero = arb(0)
        while stack:
            ta, z, dep = stack.pop(); n += 1
            tb = ta * (1 - 2 * z)
            tm = ta * thm(T * ta, ONE, 1 - 2 * z)
            if tm.upper() < 0:
                continue
            r, p = RP(T * ta, ONE, 1 - 2 * z); t4 = ta * ta * ta * ta; r = r * t4; gg = r - p * t4
            if gg.upper() < self.lamr.lower() or gg.lower() > self.Lp.upper() or r.upper() < 0:
                continue
            tmc = hull(max(zero, tm.lower()), tm.upper())
            vu = self.Vup(tmc)
            if vu is not None:
                m = self.Vlow(ta) - 2 * vu - 2 * psi(T, ta, tb)
                if m > 0:
                    worst = m.lower() if worst is None or m.lower() < worst else worst
                    continue
            if dep > 16:
                fail = (ta, z); break
            if 2 * ta.rad() > z.rad():
                c = ta.mid(); stack += [(hull(ta.lower(), c), z, dep + 1), (hull(c, ta.upper()), z, dep + 1)]
            else:
                c = z.mid(); stack += [(ta, hull(z.lower(), c), dep + 1), (ta, hull(c, z.upper()), dep + 1)]
        self.check("(Z10) E > 0: a in the gap, b >= sqrt3", fail is None and far, "boxes %d, margin %s" % (n, arb(worst).str(3) if worst is not None else "-") if fail is None else "at %s %s" % (fail[0].str(6), fail[1].str(6)))

    # ---- (Z11): theta_b in [0, theta(J^L+)] ---------------------------------------------------------------------------
    def X(self):
        T = self.T; stack = []; n = 0; fail = None; worst = None
        lamc = self.Lnext * self.rat ** 4            # lambda(a_{i+1}) in units of T_i
        hi = ONE if self.corner else 1 + self.eps
        for ta in cells(self.thr, hi, 12):
            for tb in cells(0, self.thL, 6):
                stack.append((ta, tb, 0))
        while stack:
            ta, tb, dep = stack.pop(); n += 1
            lb = lamc if tb.upper() < (self.rat).lower() else self.lamL
            lb = arb(lb.upper())
            r, p = RP(T, ta, tb); gg = r - p; tm = thm(T, ta, tb)
            okA = bool(gg + lb < self.lamr) if not self.corner or ta.upper() < 1 else False
            okB = bool(r + lb < self.lamr)
            # m >= rho  (theta_m <= theta_rho): equation (1) fails if okA;   m < rho: equation (2) fails if okB or E > 0
            right = bool(tm.upper() < self.thr.lower()); left = bool(tm.lower() > self.thr.upper())
            good = (right and okA) or (left and okB) or (okA and okB)
            if not good and left:
                vu = self.Vup(tm)
                if vu is not None:
                    m = self.Vlow(ta) - 2 * vu - 2 * psi(T, ta, tb)
                    if m > 0:
                        good = True
                        worst = m.lower() if worst is None or m.lower() < worst else worst
            if good:
                continue
            if dep > 16:
                fail = (ta, tb); break
            if ta.rad() > tb.rad():
                c = ta.mid(); stack += [(hull(ta.lower(), c), tb, dep + 1), (hull(c, ta.upper()), tb, dep + 1)]
            else:
                c = tb.mid(); stack += [(ta, hull(tb.lower(), c), dep + 1), (ta, hull(c, tb.upper()), dep + 1)]
        self.check("(Z11) no critical pair with E<=0, b in (J^L+,sqrt3)", fail is None, "boxes %d%s" % (n, "" if worst is None else ", margin " + arb(worst).str(3)) if fail is None else "at %s %s" % (fail[0].str(6), fail[1].str(6)))

    # ---- (Z12): a in I_{i+1} to the left of J^R_{i+1} ----------------------------------------------------------------
    def F0(self, zrho):
        T = self.T; worst = None
        hm = (self.thr - self.rat) / 2 + self.rat * self.epsnext
        c = bool(self.k0 > arb("2.6") * hm * hm * arb("1.1"))
        # sup_b g(a,b) <= Gm theta_a^4 for all b with m < sqrt3
        Gm = arb(0); Tb = T * hull(self.rat.lower(), self.thr.upper())     # rescaling: g(a,b)/(T theta_a)^4 = ghat(T theta_a, z)
        for z in cells(0, "1.02", 500):
            r, p = RP(Tb, ONE, 1 - 2 * z)
            Gm = arb(max(Gm.upper(), fin(r - p).upper()))
        for z in cells(0, hm / self.rat, 12):          # cubic bound g <= 5.2 h^3 for pairs inside I_{i+1}
            g2, E = cubic(Tb, ONE, z)
            c = c and bool(abs(g2) + abs(E) < arb("2.6"))
        zm12 = arb("1.02")
        c = c and bool(RP(Tb, ONE, 1 - 2 * zm12)[0] < 0) and bool(derivs(Tb, ONE, 1 - 2 * zm12)[1] < 0)
        # lambda(r_{i+1}) <= Lambda' of the next zone, which is <= 0.16 in its own units (checked there, (Z5))
        zend = self.zi - arb(self.par['zeta']) / 2           # the point x(b(zend)) already lies in J^R_{i+1}: the cells cover [rho,J^{R,-}]
        c = c and bool(self.pair(zend)[4] < self.rat * (1 + self.epsnext))
        for z in cells(zrho, zend, 300):
            tx = self.pair(z)[4]
            if tx.upper() < (self.rat * (1 + self.epsnext)).lower():
                continue
            r = self.pair(arb(z.upper()))[2]          # lambda decreases along the curve: value at the right end of the cell
            m = fin(r - Gm * tx ** 4 - arb("0.16") * self.rat ** 4)
            worst = m.lower() if worst is None or m.lower() < worst else worst
        self.check("(Z12) no critical pair with a in I_{i+1}\\J^R", c and worst > 0, "sup g/theta^4=%s, margin %s" % (Gm.str(4), arb(worst).str(3)))

PAR = {
    0: dict(zm="1.03", zL="1.112", zrho="1.0915", zc="0.93", zeta="0.0045", yh="1.10", yq="1.10"),
    1: dict(zm="0.765", zL="0.893", zrho="0.838", zc="0.71", zeta="0.0022", yh="0.85", yq="0.84"),
    2: dict(zm="0.685", zL="0.815", zrho="0.742", zc="0.635", zeta="0.0012", yh="0.76", yq="0.745"),
    3: dict(zm="0.665", zL="0.795", zrho="0.712", zc="0.61", zeta="0.0010", yh="0.735", yq="0.715"),
    4: dict(zm="0.662", zL="0.79", zrho="0.706", zc="0.605", zeta="0.0010", yh="0.73", yq="0.71"),
}

def main(which=None):
    t0 = time.time()
    d = cert_chain.run(verbose=False)
    print("chain certified:", d['ok'], " c_* =", d['c'].str(30))
    zl.init(PREC)
    allok = d['ok']
    K = Kup = eps = None
    for i in range(0, 11):
        par = PAR[min(i, 4)]
        if i < 10:
            T = +d['T'][i]; zi = +d['Z'][i]; V = +d['V'][i]; rat = +(d['T'][i + 1] / d['T'][i]); Ln = gz(+d['T'][i + 1], +d['Z'][i + 1])
        else:
            T = hull(0, d['T'][10].upper()); zi = hull("0.7994812", "0.7994815"); V = hull("0.08197", "0.081975")
            rat = hull("0.200517", "0.200520"); Ln = gz(T, zi)          # encloses Lambda_{i+1} for all i >= 10
        if which is None or i in which or i == 0:
            pass
        Z = Zone(i, T, zi, V, K, Kup, eps, par, rat); Z.Lnext = Ln
        if i == 0: Z.eps = arb(0); Z.K = arb("1e30")
        r = Z.run()
        allok = allok and r
        K, Kup, eps = Z.Knext, Z.Kupnext, Z.epsnext
        print("   => zone %s: %s   (%.0f s)" % (i if i < 10 else ">=10", "CERTIFIED" if r else "NOT certified", time.time() - t0), flush=True)
        if which is not None and i >= max(which):
            break
    print("ALL ZONES CERTIFIED:" if which is None else "SELECTED ZONES CERTIFIED:", allok)
    return allok

if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or None)
