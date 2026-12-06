"""Rigorous box verification of  D(a,b) = W(M_lam[a,b]) - (W(a)+W(b))/2 >= 0  (arb, python-flint).

M_lam[a,b] = (a+b)/sqrt(4+(b-a)^2/lam^2) = lam*M[a/lam,b/lam]; U(x)=W(lam x) is a supersolution iff D >= 0
for all a<b.  Region handled here: 0<a<b, 1<M[a,b]<sqrt3 (y=M[a,b]), outside the small-tau region,
b <= BMAX(a) (tail handled analytically elsewhere).

Bound on a box Ia x Ib (Ia, Ib intervals of x-values):
  * W(a) <= l_a(Phi(a)) with l_a a line majorizing h=W o Psi on Phi(Ia) (exact line if Ia is inside one
    PL cell or in [x_v,oo); for bridge cells: extended chords of neighbouring bridge cells, valid by
    concavity of h and the exact bridge values (P5)); same for b.
  * W(m) = min_k L_k(Phi(m)) over the lines of the PL cells meeting the m-range (exact), or W(m) >= chord
    over the m-range (concavity); points with m <= 1 satisfy D >= 0 by (P1)-(P2) (see notes).
  * each resulting smooth G(a,b) = alpha + beta Phi(m) - (alpha_a + beta_a Phi(a))/2 - (...)/2 is bounded
    below by its degree-2 Taylor polynomial at the box centre (exact arb coefficients), minimised exactly
    over the rectangle, minus the Lagrange remainder from enclosures of the order-3 Taylor coefficients
    over the box.
"""
from flint import arb, ctx
import math
from wmodel import WModel, Bridge, Phi, phi, M, SQRT3
from smalltau import SmallTau

ctx.prec = 128


def f_lo(x):
    """a float <= every point of the arb ball x (outward rounding)."""
    return math.nextafter(float(x.lower()), -math.inf)


def f_hi(x):
    """a float >= every point of the arb ball x (outward rounding)."""
    return math.nextafter(float(x.upper()), math.inf)


SQ3_HI = f_hi(SQRT3)        # float strictly above sqrt3

# ---------------------------------------------------------------- bivariate Taylor arithmetic (deg 3)
# index: 0:(0,0) 1:(1,0) 2:(0,1) 3:(2,0) 4:(1,1) 5:(0,2) 6:(3,0) 7:(2,1) 8:(1,2) 9:(0,3)
ZERO = arb(0)


def t_mul(a, b):
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9 = a
    b0, b1, b2, b3, b4, b5, b6, b7, b8, b9 = b
    return [a0 * b0,
            a0 * b1 + a1 * b0,
            a0 * b2 + a2 * b0,
            a0 * b3 + a1 * b1 + a3 * b0,
            a0 * b4 + a1 * b2 + a2 * b1 + a4 * b0,
            a0 * b5 + a2 * b2 + a5 * b0,
            a0 * b6 + a1 * b3 + a3 * b1 + a6 * b0,
            a0 * b7 + a1 * b4 + a2 * b3 + a3 * b2 + a4 * b1 + a7 * b0,
            a0 * b8 + a2 * b4 + a1 * b5 + a5 * b1 + a4 * b2 + a8 * b0,
            a0 * b9 + a2 * b5 + a5 * b2 + a9 * b0]


def t_compose(v, g1, g2, g3):
    """g(u0+v) - g(u0) with v the non-constant part (v[0] ignored); g_n = g^(n)(u0)/n!."""
    v1, v2, v3, v4, v5, v6, v7, v8, v9 = v[1:]
    v1s, v2s = v1 * v1, v2 * v2
    return [ZERO,
            g1 * v1,
            g1 * v2,
            g1 * v3 + g2 * v1s,
            g1 * v4 + 2 * g2 * v1 * v2,
            g1 * v5 + g2 * v2s,
            g1 * v6 + 2 * g2 * v1 * v3 + g3 * v1s * v1,
            g1 * v7 + 2 * g2 * (v1 * v4 + v2 * v3) + 3 * g3 * v1s * v2,
            g1 * v8 + 2 * g2 * (v1 * v5 + v2 * v4) + 3 * g3 * v1 * v2s,
            g1 * v9 + 2 * g2 * v2 * v5 + g3 * v2s * v2]


def taylor_P(a0, b0, inv_lam2, with_value):
    """Taylor coefficients (deg<=3) of P(a,b) = Phi(M_lam[a,b]) at (a0,b0) (arb, may be balls).
    Returns (P coeffs, m0)."""
    s0 = a0 + b0
    d0 = b0 - a0
    q0 = 4 + d0 * d0 * inv_lam2
    # q = q0 + inv_lam2*(2 d0 (db - da) + (da^2 - 2 da db + db^2))
    q = [q0, -2 * d0 * inv_lam2, 2 * d0 * inv_lam2, inv_lam2, -2 * inv_lam2, inv_lam2, ZERO, ZERO, ZERO, ZERO]
    rq = q0.rsqrt()                          # q0^{-1/2}
    rq2 = rq * rq
    iq = rq2                                 # 1/q0
    g1 = -rq * iq / 2
    g2 = rq * iq * iq * 3 / 8
    g3 = -rq * iq * iq * iq * 5 / 16
    r = t_compose(q, g1, g2, g3)
    r[0] = rq
    s = [s0, arb(1), arb(1), ZERO, ZERO, ZERO, ZERO, ZERO, ZERO, ZERO]
    m = t_mul(s, r)
    m0 = m[0]
    ph = phi(m0)
    P = t_compose(m, -ph, m0 * ph / 2, -(m0 * m0 - 1) * ph / 6)
    P[0] = Phi(m0) if with_value else ZERO
    return P, m0


def taylor_Phi1(x0, with_value):
    """univariate Taylor coefficients of Phi at x0 (orders 0..3)."""
    ph = phi(x0)
    return [Phi(x0) if with_value else ZERO, -ph, x0 * ph / 2, -(x0 * x0 - 1) * ph / 6]


def quadmin(A, B, C, D, E, F, ra, rb):
    """rigorous lower bound (float) of A + Bx + Cy + Dx^2 + Exy + Fy^2 on [-ra,ra]x[-rb,rb]."""
    cands = []
    for x in (ra, -ra):
        for y in (rb, -rb):
            cands.append(A + B * x + C * y + D * x * x + E * x * y + F * y * y)

    def edge(A1, C1, F1, r):
        if F1 > 0:
            ys = -C1 / (2 * F1)
            if ys.lower() <= r.upper() and ys.upper() >= -r.upper():
                cands.append(A1 - C1 * C1 / (4 * F1))
        elif F1 < 0:
            pass
        else:
            cands.append(A1 - abs(C1) * r - abs(F1) * r * r)

    for x in (ra, -ra):
        edge(A + B * x + D * x * x, C + E * x, F, rb)
    for y in (rb, -rb):
        edge(A + C * y + F * y * y, B + E * y, D, ra)
    det = 4 * D * F - E * E
    if (D < 0) or (F < 0) or (det < 0):
        pass
    elif (D > 0) and (det > 0):
        xs = (E * C - 2 * F * B) / det
        ys = (E * B - 2 * D * C) / det
        if (xs.lower() <= ra.upper() and xs.upper() >= -ra.upper() and
                ys.lower() <= rb.upper() and ys.upper() >= -rb.upper()):
            cands.append(A + (B * xs + C * ys) / 2)
    else:
        cands.append(A - abs(B) * ra - abs(C) * rb - abs(D) * ra * ra - abs(E) * ra * rb - abs(F) * rb * rb)
    return min(float(c.lower()) for c in cands)


# ---------------------------------------------------------------- intervals of x-values
# ('B', j, n): bridge cell [A(j/2^n), A((j+1)/2^n)]   (subset [0,1])
# ('P', lo, hi): floats, subset [1, x_v]
# ('T', lo, hi): floats, subset [x_v, oo)

class Verifier:
    def __init__(self, p, verbose=False):
        self.p = p
        self.W = WModel(verbose=verbose)
        self.br = Bridge()
        self.lam = 1 - arb(2) ** (-p)
        self.inv_lam2 = 1 / (self.lam * self.lam)
        self.eps = self.inv_lam2 - 1
        self.st = SmallTau(self.eps)
        self.KMAX = 8
        self.stats = {'cheap': 0, 'taylor': 0, 'skip': 0, 'split': 0}
        self.record = None

    # --- interval helpers
    def iv_bounds(self, I):
        """exact arb lower/upper endpoints (lo, hi) of the x-range of I."""
        if I[0] == 'B':
            lo, hi = self.br.A(I[1], I[2]), self.br.A(I[1] + 1, I[2])
            return lo.lower(), hi.upper()
        return arb(I[1]), arb(I[2])

    def iv_float(self, I):
        if I[0] != 'B':
            return I[1], I[2]
        lo, hi = self.iv_bounds(I)
        return f_lo(lo), f_hi(hi)

    def iv_width(self, I):
        lo, hi = self.iv_float(I)
        return hi - lo

    def iv_center(self, I):
        """float centre c and exact arb radius r with [c-r,c+r] containing I."""
        lo, hi = self.iv_bounds(I)
        c = 0.5 * (float(lo.mid()) + float(hi.mid()))
        cA = arb(c)
        r = max((hi - cA).upper(), (cA - lo).upper())
        return c, r

    def iv_split(self, I):
        if I[0] == 'B':
            j, n = I[1], I[2]
            return [('B', 2 * j, n + 1), ('B', 2 * j + 1, n + 1)]
        lo, hi = I[1], I[2]
        if I[0] == 'P':
            ks = self.W.cells_meeting(lo, hi)
            inner = [k for k in ks if lo < self.W.Xf[k] < hi]
            if inner:
                k = inner[len(inner) // 2]
                x = self.W.Xf[k]
                return [('P', lo, x), ('P', x, hi)]
        mid = 0.5 * (lo + hi)
        if not (lo < mid < hi):
            return None
        return [(I[0], lo, mid), (I[0], mid, hi)]

    def majorants(self, I):
        """list of lines (alpha,beta) majorizing h on Phi(I)."""
        W = self.W
        if I[0] == 'T':
            return [(W.alpha[W.N + 1], W.beta[W.N + 1])]
        if I[0] == 'P':
            lo, hi = I[1], I[2]
            ks = W.cells_meeting(lo, hi)
            ks = [k for k in ks if W.Xf[k - 1] < hi and W.Xf[k] > lo] or ks
            if len(ks) == 1:
                return [W.h_line(ks[0])]
            k = W.cell_of(0.5 * (lo + hi))
            return [W.h_line(k)]
        j, n = I[1], I[2]
        res = []
        if j >= 1:
            res.append(self.br.chord(j - 1, n))
        if j + 1 < 2 ** (n - 1):
            res.append(self.br.chord(j + 1, n))
        else:
            res.append(W.h_line(1))
        return res

    def W_upper_at_lo(self, I):
        """upper bound of W on I (W non-increasing): value at left endpoint."""
        if I[0] == 'B':
            return self.br.value(I[1], I[2])
        return self.W.W_PL(I[1])

    # --- ranges
    def ranges(self, Ia, Ib):
        a_lo, a_hi = self.iv_bounds(Ia)
        b_lo, b_hi = self.iv_bounds(Ib)
        aB = a_lo.union(a_hi)
        bB = b_lo.union(b_hi)
        out = {}
        for name, il2 in (('y', arb(1)), ('m', self.inv_lam2)):
            # d/da = (4 + 2 b (b-a) il2) q^{-3/2},  d/db = (4 - 2 a (b-a) il2) q^{-3/2}
            sa = 4 + 2 * bB * (bB - aB) * il2
            sb = 4 - 2 * aB * (bB - aB) * il2
            f = lambda a, b: (a + b) / (4 + (b - a) ** 2 * il2).sqrt()
            if sa > 0 and (sb > 0 or sb < 0):
                if sb > 0:
                    lo, hi = f(a_lo, b_lo), f(a_hi, b_hi)
                else:
                    lo, hi = f(a_lo, b_hi), f(a_hi, b_lo)
                out[name] = (f_lo(lo), f_hi(hi))
            else:
                v = f(aB, bB)
                out[name] = (f_lo(v), f_hi(v))
        tau = lambda d: d / (4 + d * d).sqrt()
        dlo = b_lo - a_hi
        dhi = b_hi - a_lo
        tl = f_lo(tau(dlo)) if dlo > 0 else 0.0
        out['tau'] = (max(tl, 0.0), f_hi(tau(dhi)))
        out['a'] = (f_lo(a_lo), f_hi(a_hi))
        out['b'] = (f_lo(b_lo), f_hi(b_hi))
        return out

    def classify(self, Ia, Ib):
        """'skip' if every point of the box is covered by an already-proved case; else ranges."""
        R = self.ranges(Ia, Ib)
        if R['b'][1] <= R['a'][0]:
            R['why'] = 'b<=a'
            return 'skip', R                      # b <= a everywhere (symmetric)
        ylo, yhi = R['y']
        if yhi <= 1.0 or ylo >= SQ3_HI:
            R['why'] = 'y<=1' if yhi <= 1.0 else 'y>=sqrt3'
            return 'skip', R                      # H4: y <= 1 or y >= sqrt3
        if R['m'][1] <= 1.0:
            R['why'] = 'm<=1'
            return 'skip', R                      # m <= 1: D >= 0 (P1,P2)
        if R['a'][0] >= R['m'][1]:
            R['why'] = 'a>=m'
            return 'skip', R                      # a >= m (and b >= a): D >= 0 by monotonicity
        t0 = self.st.tau0(ylo, yhi)
        if R['tau'][1] <= t0:
            R['why'] = 'tau<=tau0'
            R['tau0'] = t0
            return 'skip', R                      # small-tau lemma + concavity
        return 'check', R

    # --- certified upper bound of D at a single point (for detecting genuine failures)
    def W_lower_point(self, x):
        """lower bound (arb) of W at float x >= 1 (exact value: PL line of the cell, or tail)."""
        if x < 1.0:
            return None
        return self.W.W_PL(x)

    def D_upper_point(self, a, b):
        """certified upper bound (arb) of D(a,b) at floats 1 <= a < b, or None."""
        if not (1.0 <= a < b):
            return None
        A, B = arb(a), arb(b)
        m = (A + B) / (4 + (B - A) ** 2 * self.inv_lam2).sqrt()
        t = Phi(m)
        W = self.W
        k = W.cell_of(min(max(float(m.mid()), 1.0), W.xv))
        al, be = W.h_line(k)
        Wm_up = al + be * t                        # every line majorizes h (global concavity)
        if m > W.xv:
            Wm_up = W.cW * t
        return Wm_up - (self.W_lower_point(a) + self.W_lower_point(b)) / 2

    # --- bounds
    def cheap_bound(self, Ia, Ib, R):
        mhi = R['m'][1]
        if mhi <= 1.0:
            return math.inf
        Wm = self.W.W_PL(mhi)
        lb = Wm - (self.W_upper_at_lo(Ia) + self.W_upper_at_lo(Ib)) / 2
        return float(lb.lower())

    def lines_for_m(self, R):
        W = self.W
        mlo, mhi = R['m']
        if mhi <= 1.0:
            return []
        ks = W.cells_meeting(mlo, mhi)
        lines = [W.h_line(k) for k in ks]
        if mhi >= W.xv:
            lines.append((W.alpha[W.N + 1], W.beta[W.N + 1]))
        if len(lines) > self.KMAX:
            xL = max(mlo, 1.0)
            xR = mhi
            hL, hR = W.W_PL(xL), W.W_PL(xR)
            tL, tR = Phi(arb(xL)), Phi(arb(xR))
            beta = (hL - hR) / (tL - tR)
            lines = [(hR - beta * tR, beta)]
        return lines

    def taylor_bound(self, Ia, Ib, R):
        lines = self.lines_for_m(R)
        if not lines:
            return math.inf
        ca, ra = self.iv_center(Ia)
        cb, rb = self.iv_center(Ib)
        A0, B0 = arb(ca), arb(cb)
        P, m0 = taylor_P(A0, B0, self.inv_lam2, True)
        Pa = taylor_Phi1(A0, True)
        Pb = taylor_Phi1(B0, True)
        aBox = (A0 - ra).union(A0 + ra)
        bBox = (B0 - rb).union(B0 + rb)
        PB, _ = taylor_P(aBox, bBox, self.inv_lam2, False)
        PaB = taylor_Phi1(aBox, False)
        PbB = taylor_Phi1(bBox, False)
        ra2, rb2 = ra * ra, rb * rb
        best = -math.inf
        for (al_a, be_a) in self.majorants(Ia):
            for (al_b, be_b) in self.majorants(Ib):
                worst = math.inf
                ha, hb = be_a / 2, be_b / 2
                for (al, be) in lines:
                    c0 = al - (al_a + al_b) / 2 + be * P[0] - ha * Pa[0] - hb * Pb[0]
                    c10 = be * P[1] - ha * Pa[1]
                    c01 = be * P[2] - hb * Pb[1]
                    c20 = be * P[3] - ha * Pa[2]
                    c11 = be * P[4]
                    c02 = be * P[5] - hb * Pb[2]
                    R3 = (abs(be * PB[6] - ha * PaB[3]) * ra2 * ra + abs(be * PB[7]) * ra2 * rb +
                          abs(be * PB[8]) * ra * rb2 + abs(be * PB[9] - hb * PbB[3]) * rb2 * rb)
                    lb = quadmin(c0, c10, c01, c20, c11, c02, ra, rb) - float(R3.upper())
                    if lb < worst:
                        worst = lb
                        if worst <= best:
                            break
                if worst > best:
                    best = worst
                if best > 0:
                    return best
        return best

    def split_box(self, Ia, Ib):
        wa, wb = self.iv_width(Ia), self.iv_width(Ib)
        # prefer splitting an interval that spans several PL cells
        def multi(I):
            if I[0] != 'P':
                return False
            ks = self.W.cells_meeting(I[1], I[2])
            return any(I[1] < self.W.Xf[k] < I[2] for k in ks)
        order = [(Ia, 0), (Ib, 1)] if wa >= wb else [(Ib, 1), (Ia, 0)]
        if multi(Ia) and not multi(Ib) and wa >= 0.25 * wb:
            order = [(Ia, 0), (Ib, 1)]
        elif multi(Ib) and not multi(Ia) and wb >= 0.25 * wa:
            order = [(Ib, 1), (Ia, 0)]
        for I, which in order:
            parts = self.iv_split(I)
            if parts:
                return [(P, Ib) for P in parts] if which == 0 else [(Ia, P) for P in parts]
        return None

    def verify_box(self, Ia, Ib, min_width=1e-11, max_nodes=200000):
        """DFS over sub-boxes.  Returns (n_leaves, failures, minlb, argmin box).
        Fail-fast: the initial box is abandoned at the first sub-box that is not certified and
        either has a certified negative value of D at its centre, is narrower than min_width,
        or exceeds the node budget; one failure record is returned in that case."""
        stack = [(Ia, Ib)]
        leaves = 0
        nodes = 0
        minlb = math.inf
        argmin = None
        while stack:
            Ia, Ib = stack.pop()
            nodes += 1
            kind, R = self.classify(Ia, Ib)
            if kind == 'skip':
                self.stats['skip'] += 1
                if self.record is not None:
                    self.record.append(('skip', Ia, Ib, R))
                continue
            lb = self.cheap_bound(Ia, Ib, R)
            if lb > 0:
                self.stats['cheap'] += 1
                leaves += 1
                continue
            wa, wb = self.iv_width(Ia), self.iv_width(Ib)
            if max(wa, wb) < 0.05:
                lb = self.taylor_bound(Ia, Ib, R)
                if lb > 0:
                    self.stats['taylor'] += 1
                    leaves += 1
                    if lb < minlb:
                        minlb = lb
                        argmin = (Ia, Ib, R)
                    continue
            ca, _ = self.iv_center(Ia)
            cb, _ = self.iv_center(Ib)
            du = self.D_upper_point(ca, cb)
            if du is not None and du < 0:
                return leaves, [(Ia, Ib, lb, R, 'certified D<0 at centre (a,b)=(%r,%r), D <= %s' % (
                    ca, cb, du.upper().str(5)))], minlb, argmin
            if max(wa, wb) < min_width:
                return leaves, [(Ia, Ib, lb, R, 'min width reached')], minlb, argmin
            if nodes > max_nodes:
                return leaves, [(Ia, Ib, lb, R, 'node budget exceeded')], minlb, argmin
            parts = self.split_box(Ia, Ib)
            if parts is None:
                return leaves, [(Ia, Ib, lb, R, 'cannot split')], minlb, argmin
            self.stats['split'] += 1
            stack.extend(parts)
        return leaves, [], minlb, argmin
