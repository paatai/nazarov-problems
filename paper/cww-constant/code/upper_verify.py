"""Rigorous (interval arithmetic) verification that U(x) = W(lam*x) is a supersolution of the CWW Bellman
problem, which gives  c <= W(lam*sqrt3)/Phi(sqrt3).

W is the certified lower bound (W <= B) built from the certificate of lower_rigorous.py:
    W = B (the exact Bellman function 1 - A^{-1}) on [0,1];
    W = piecewise "linear in t = Phi(x)" through certified lower values (xi_k, om_k) on [1, xv];
    W = cW * Phi on [xv, inf),  cW = om_N / Phi(xv).
Since every om_k <= B(xi_k) and B o Psi is concave, W <= B everywhere and W o Psi is concave on (0, Phi(-inf)).

Reduction (Lemma 5.2 of the paper): with a = lam*x_-, b = lam*x_+, y = M[a,b], the Bellman inequality for U at
the triple (x_-, x, x_+) is   W(M_lam[a,b]) >= (W(a)+W(b))/2,   M_lam[a,b] = (a+b)/sqrt(4+(b-a)^2/lam^2).
It holds automatically if y <= 1 (Bellman for B, W <= B, W = B on [0,1]) or y >= xstar >= sqrt3 (Bellman for
Phi beyond sqrt3, W <= cW Phi).  For 1 < y < xstar parametrize a = X(y,-tau), b = X(y,tau); then
M_lam = y / sqrt(1 + eps tau^2), eps = lam^-2 - 1, and we must show, for (y,tau) in (1,xstar) x (0,1),

    D(y,tau) = W(y/sqrt(1+eps tau^2)) - [W(X(y,-tau)) + W(X(y,tau))]/2 >= 0.

Region R0 (0 < tau <= tau0(y)): supporting-line lemma + explicit bound on h'(tau) (function lemma_tau0).
Region R1 (tau >= tau0(y)): recursive boxes; each box is certified by
    (i)  monotonicity:  W(m_hi) - [W(a_lo) + W(b_lo)]/2 >= 0, or
    (ii) second-order Taylor bound of  g = l_L(m) - [l_A(a) + l_B(b)]/2  where l_L <= W on the m-range (chord),
         l_A, l_B >= W on the a-, b-ranges (supporting lines / chord extensions), all of the form al*Phi + be.

usage: python3 upper_verify.py lower_cert.npz p nbridge ny [y_from y_to] [nproc]
       (lam = 1 - 2^-p; ny = number of y-intervals on (1, xstar))
"""
import numpy as np, sys, time, math
from flint import arb, ctx
ctx.prec = 106

SQ2 = arb(2).sqrt()
SQPI2 = (arb.pi() / 2).sqrt()

def Phi(z):
    return SQPI2 * (z / SQ2).erfc()

def G(z):
    return (-(z * z) / 2).exp()

def dn(f):
    return float(np.nextafter(float(f), -np.inf))

def up(f):
    return float(np.nextafter(float(f), np.inf))

def lo(a):
    return dn(float(a.lower()))

def hi(a):
    return up(float(a.upper()))

def bridge_arb(n):
    m = 2 ** (n - 1)
    A = [None] * (m + 1)
    A[0] = arb(0); A[m] = arb(1)
    step = m
    while step > 1:
        h = step // 2
        for i in range(h, m, step):
            a, b = A[i - h], A[i + h]
            A[i] = (a + b) / (4 + (a - b) ** 2).sqrt()
        step = h
    return A

def prepare_W(cert_file):
    """PL nodes on [1, xv] from the certified lower bound; xv = node of maximal certified ratio w/Phi.
    Nodes whose concavity cannot be certified are removed (removal keeps W <= B)."""
    d = np.load(cert_file)
    xi, w, Thi = d['xi'], d['w'], d['Thi']
    r = w / Thi[:len(w)]
    kv = int(np.argmax(r))
    sel = (xi > 1.0) & (np.arange(len(xi)) <= kv)
    X = [1.0] + list(xi[sel]); V = [0.5] + list(w[sel])
    while True:
        T = [Phi(arb(x)) for x in X]
        sl = [(arb(V[k + 1]) - arb(V[k])) / (T[k + 1] - T[k]) for k in range(len(X) - 1)]
        cW = arb(V[-1]) / T[-1]
        bad = [k + 1 for k in range(len(sl) - 1) if not (sl[k + 1] - sl[k] > 0)]
        if not (cW - sl[-1] > 0):
            bad.append(len(X) - 2)
        if not bad:
            break
        bad = sorted(set(bad))
        keep = np.ones(len(X), bool)
        last = -10
        for k in bad:            # remove non-adjacent offenders first
            if k - last > 1 and 0 < k < len(X) - 1:
                keep[k] = False; last = k
        X = [x for x, kk in zip(X, keep) if kk]; V = [v for v, kk in zip(V, keep) if kk]
    return np.array(X), np.array(V)


class Wfun:
    def __init__(self, X, V, nbr, p):
        self.xi = np.asarray(X, float); self.om = np.asarray(V, float)
        self.N = N = len(X) - 1
        self.xv = float(X[-1])
        self.T = [Phi(arb(x)) for x in X]
        self.sal, self.sbe = [], []
        for k in range(N):
            al = (arb(V[k + 1]) - arb(V[k])) / (self.T[k + 1] - self.T[k])
            self.sal.append(al); self.sbe.append(arb(V[k]) - al * self.T[k])
        self.cW = arb(V[N]) / self.T[N]
        A = bridge_arb(nbr)
        self.mb = len(A) - 1
        self.Ab = A
        self.TB = [Phi(a) for a in A]
        self.vb = [1 - arb(j) / 2 ** nbr for j in range(self.mb + 1)]
        self.Ablo = np.array([lo(a) for a in A]); self.Abhi = np.array([hi(a) for a in A])
        self.bal, self.bbe = [], []
        for j in range(self.mb):
            al = (self.vb[j + 1] - self.vb[j]) / (self.TB[j + 1] - self.TB[j])
            self.bal.append(al); self.bbe.append(self.vb[j] - al * self.TB[j])
        self.lam = arb(1) - arb(2) ** (-p)
        self.eps = 1 / (self.lam * self.lam) - 1
        self.xstar = up(float(arb(3).sqrt().upper()))
        assert self.xv < self.xstar

    # ---------- point evaluations (z exact float) ----------
    def seg(self, z):
        k = int(np.searchsorted(self.xi, z, side='right')) - 1
        return min(max(k, 0), self.N - 1)

    def bcell(self, z):
        j = int(np.searchsorted(self.Abhi, z, side='right')) - 1
        if j < 0 or j >= self.mb:
            return None
        return j if z <= self.Ablo[j + 1] else None

    def Wlow(self, z):
        if z <= 0.0:
            return arb(1)
        if z < 1.0:
            j = self.bcell(z)
            if j is None:
                jj = int(np.searchsorted(self.Ablo, z, side='right'))      # Ablo[jj] > z  =>  A_jj > z
                return self.vb[min(jj, self.mb)]
            return self.bal[j] * Phi(arb(z)) + self.bbe[j]
        if z <= self.xv:
            k = self.seg(z)
            return self.sal[k] * Phi(arb(z)) + self.sbe[k]
        return self.cW * Phi(arb(z))

    def Wup(self, z):
        if z <= 0.0:
            return arb(1)
        if z < 1.0:
            j = self.bcell(z)
            if j is None:
                jj = int(np.searchsorted(self.Abhi, z, side='left')) - 1     # Abhi[jj] < z  =>  A_jj < z
                return self.vb[max(jj, 0)]
            t = Phi(arb(z))
            cands = []
            if j >= 1:
                cands.append(self.bal[j - 1] * t + self.bbe[j - 1])
            if j + 1 <= self.mb - 1:
                cands.append(self.bal[j + 1] * t + self.bbe[j + 1])
            else:
                cands.append(self.sal[0] * t + self.sbe[0])
            best = min(cands, key=lambda c: float(c.upper()))
            return best
        if z <= self.xv:
            k = self.seg(z)
            return self.sal[k] * Phi(arb(z)) + self.sbe[k]
        return self.cW * Phi(arb(z))

    # ---------- line selection: V(t) = al*t + be ----------
    def upper_line(self, zlo, zhi):
        """line >= W on [zlo, zhi]"""
        if zhi <= 0.0:
            return (arb(0), arb(1))
        if zlo >= self.xv:
            return (self.cW, arb(0))
        zm = 0.5 * (zlo + zhi)
        if zlo >= 1.0:
            if zm >= self.xv:
                return (self.cW, arb(0))
            k = self.seg(zm)
            return (self.sal[k], self.sbe[k])
        cands = [(self.sal[0], self.sbe[0])]           # global supporting line
        jl = int(np.searchsorted(self.Abhi, zlo, side='right')) - 1   # A_jl <= zlo
        if jl >= 1:
            cands.append((self.bal[jl - 1], self.bbe[jl - 1]))      # cell [A_{jl-1}, A_jl] left of range
        if zhi < 1.0:
            jr = int(np.searchsorted(self.Ablo, zhi, side='left'))  # A_jr >= zhi
            if jr <= self.mb - 1:
                cands.append((self.bal[jr], self.bbe[jr]))          # cell [A_jr, A_jr+1] right of range
        if len(cands) == 1:
            return cands[0]
        tm = Phi(arb(max(zm, 0.0)))
        return min(cands, key=lambda c: float((c[0] * tm + c[1]).upper()))

    def lower_lines(self, zlo, zhi, cap=6):
        """lines l_j of all cells meeting [zlo, zhi] (bridge chords, PL segments, cW*t); for z in the range,
        W(z) >= l_{j(z)}(Phi(z)) >= min_j l_j(Phi(z)).  None if more than cap cells."""
        out = []
        if zlo < 1.0:
            # cells j with Ablo[j] <= zhi and Abhi[j+1] >= zlo
            j0 = max(int(np.searchsorted(self.Abhi, zlo, side='left')) - 1, 0)
            j1 = min(int(np.searchsorted(self.Ablo, zhi, side='right')) - 1, self.mb - 1)
            if j1 - j0 + 1 > cap:
                return None
            for j in range(j0, j1 + 1):
                out.append((self.bal[j], self.bbe[j]))
        if zhi >= 1.0 and zlo <= self.xv:
            k0 = self.seg(max(zlo, 1.0)); k1 = self.seg(min(zhi, self.xv))
            if k1 - k0 + 1 + len(out) > cap:
                return None
            for k in range(k0, k1 + 1):
                out.append((self.sal[k], self.sbe[k]))
        if zhi >= self.xv:
            out.append((self.cW, arb(0)))
        return out if out else None

    def lower_line(self, zlo, zhi):
        """chord <= W on [zlo, zhi]"""
        if zlo >= self.xv:
            return (self.cW, arb(0))
        # right point (larger x, smaller t)
        if zhi > self.xv:
            zr = arb(zhi); tr = Phi(zr); vr = self.cW * tr
        elif zhi >= 1.0:
            q = int(np.searchsorted(self.xi, zhi, side='left'))
            q = min(q, self.N)
            tr, vr = self.T[q], arb(self.om[q])
        else:
            jr = int(np.searchsorted(self.Ablo, zhi, side='left'))
            jr = min(jr, self.mb)
            tr, vr = self.TB[jr], self.vb[jr]
        # left point
        if zlo >= 1.0:
            p_ = int(np.searchsorted(self.xi, zlo, side='right')) - 1
            tl, vl = self.T[p_], arb(self.om[p_])
        else:
            jl = int(np.searchsorted(self.Abhi, max(zlo, 0.0), side='right')) - 1
            jl = max(jl, 0)
            tl, vl = self.TB[jl], self.vb[jl]
        al = (vl - vr) / (tl - tr)
        return (al, vl - al * tl)

    # ---------- geometry ----------
    def mfun(self, y, t):
        return arb(y) / (1 + self.eps * arb(t) ** 2).sqrt()

    @staticmethod
    def Xfun(y, s):
        return (arb(y) + arb(s)) / (1 - arb(s) ** 2).sqrt()

    def ranges(self, y0, y1, t0, t1):
        mlo = lo(self.mfun(y0, t1)); mhi = hi(self.mfun(y1, t0))
        blo = lo(self.Xfun(y0, t0))
        bhi = math.inf if t1 >= 1.0 else hi(self.Xfun(y1, t1))
        # min over tau of X(y0,-tau) is sqrt(y0^2-1) (at tau=1/y0): always a valid lower bound
        if t0 * y0 <= 1.0 + 1e-9 and t1 * y0 >= 1.0 - 1e-9:
            alo = lo((arb(y0) ** 2 - 1).sqrt()) if y0 > 1.0 else 0.0
        else:
            c1 = self.Xfun(y0, -t0)
            alo = lo(c1) if t1 >= 1.0 else min(lo(c1), lo(self.Xfun(y0, -t1)))
        if t1 >= 1.0:
            ahi = math.inf
        else:
            ahi = max(hi(self.Xfun(y1, -t0)), hi(self.Xfun(y1, -t1)))
        return max(mlo, 0.0), mhi, max(alo, 0.0), ahi, blo, bhi

    def mono(self, rg):
        mlo, mhi, alo, ahi, blo, bhi = rg
        L = self.Wlow(mhi)
        R = (self.Wup(alo) + self.Wup(blo)) / 2
        return float((L - R).lower())

    def taylor(self, lines, y0, y1, t0, t1):
        (aL, bL), (aA, bA), (aB, bB) = lines
        eps = self.eps
        Yc = (arb(y0) + arb(y1)) / 2; Tc = (arb(t0) + arb(t1)) / 2
        Ry = (arb(y1) - arb(y0)) / 2; Rt = (arb(t1) - arb(t0)) / 2
        u = 1 + eps * Tc * Tc; us = u.rsqrt()
        m = Yc * us; m_y = us; m_t = -Yc * eps * Tc * us ** 3
        w = 1 - Tc * Tc; ws = w.rsqrt(); w32 = ws ** 3
        a = (Yc - Tc) * ws; b = (Yc + Tc) * ws
        a_y = ws; a_t = (Yc * Tc - 1) * w32
        b_y = ws; b_t = (1 + Yc * Tc) * w32
        Gm, Ga, Gb = G(m), G(a), G(b)
        g = aL * Phi(m) + bL - (aA * Phi(a) + bA + aB * Phi(b) + bB) / 2
        g_y = -aL * Gm * m_y + (aA * Ga * a_y + aB * Gb * b_y) / 2
        g_t = -aL * Gm * m_t + (aA * Ga * a_t + aB * Gb * b_t) / 2
        Y = arb(y0).union(arb(y1)); T = arb(t0).union(arb(t1))
        Hyy, Hyt, Htt = self.hessian(lines, Y, T)
        cy = g_y.abs_upper() * Ry + Hyy.abs_upper() * Ry * Ry / 2 + Hyt.abs_upper() * Ry * Rt / 2
        ct = g_t.abs_upper() * Rt + Htt.abs_upper() * Rt * Rt / 2 + Hyt.abs_upper() * Ry * Rt / 2
        lb = g - cy - ct
        return float(lb.lower()), float(cy.upper()), float(ct.upper())

    def hessian(self, lines, Y, T):
        """enclosures of g_yy, g_yt, g_tt over the arb box Y x T"""
        (aL, bL), (aA, bA), (aB, bB) = lines
        eps = self.eps
        u = 1 + eps * T * T; us = u.rsqrt(); us3 = us ** 3; us5 = us3 * us * us
        m = Y * us; m_y = us; m_t = -Y * eps * T * us3
        m_yt = -eps * T * us3; m_tt = -Y * eps * (us3 - 3 * eps * T * T * us5)
        w = 1 - T * T; ws = w.rsqrt(); w32 = ws ** 3; w52 = w32 * ws * ws
        a = (Y - T) * ws; b = (Y + T) * ws
        a_y = ws; a_t = (Y * T - 1) * w32; a_yt = T * w32; a_tt = (Y - 3 * T + 2 * Y * T * T) * w52
        b_y = ws; b_t = (1 + Y * T) * w32; b_yt = T * w32; b_tt = (Y + 3 * T + 2 * Y * T * T) * w52

        def H(al, z, zy, zt, zyt, ztt):
            Gz = G(z)
            return (al * z * Gz * zy * zy, al * (z * Gz * zy * zt - Gz * zyt), al * (z * Gz * zt * zt - Gz * ztt))
        Hm = H(aL, m, m_y, m_t, m_yt, m_tt)
        Ha = H(aA, a, a_y, a_t, a_yt, a_tt)
        Hb = H(aB, b, b_y, b_t, b_yt, b_tt)
        Hyy = Hm[0] - (Ha[0] + Hb[0]) / 2
        Hyt = Hm[1] - (Ha[1] + Hb[1]) / 2
        Htt = Hm[2] - (Ha[2] + Hb[2]) / 2
        return Hyy, Hyt, Htt

    def lemma_tau0(self, ylo, yhi, grid=2 ** -30):
        """largest tau_hi (multiple of grid) such that P(y,tau) > 0 on [ylo,yhi] x (0,tau_hi] is certified by
        P >= eps(1+eps th^2)^(-3/2) - th^2 (1-th^2)^(-5/2) max(0, cosh(q_hi) - ylo^2/3), q_hi = yhi th/(1-th^2)."""
        def ok(th):
            th = arb(th)
            qh = arb(yhi) * th / (1 - th * th)
            br = qh.cosh() - arb(ylo) ** 2 / 3
            first = self.eps / (1 + self.eps * th * th) ** 1.5
            bu = float(br.upper())
            assert math.isfinite(bu)
            brU = arb(max(0.0, up(bu)))
            sec = th * th / (1 - th * th) ** 2.5 * brU
            return (first - sec) > 0
        k = 1
        if not ok(grid):
            return 0.0
        while ok((2 * k) * grid) and 2 * k * grid < 0.5:
            k *= 2
        lo_k, hi_k = k, 2 * k
        while hi_k - lo_k > 1:
            mid = (lo_k + hi_k) // 2
            if ok(mid * grid):
                lo_k = mid
            else:
                hi_k = mid
        return lo_k * grid

    def verify_strip(self, y0, y1, maxboxes=2 * 10 ** 6, log=None):
        tau0 = self.lemma_tau0(y0, y1)
        assert tau0 > 0
        stack = []
        t = tau0
        edges = [tau0]
        while edges[-1] < 0.5:
            edges.append(min(0.5, 2 * edges[-1]))
        for e in [0.75, 0.875, 0.9375, 0.96875, 1.0]:
            edges.append(e)
        for i in range(len(edges) - 1):
            stack.append((y0, y1, edges[i], edges[i + 1], 0))
        nbox = 0; nmono = 0; ntay = 0; fails = []; maxdepth = 0; minlb = math.inf
        while stack:
            a0, a1, b0, b1, dep = stack.pop()
            nbox += 1
            maxdepth = max(maxdepth, dep)
            rg = self.ranges(a0, a1, b0, b1)
            if self.mono(rg) >= 0:
                nmono += 1
                continue
            sy = st = None
            if b1 < 1.0:
                mlo, mhi, alo, ahi, blo, bhi = rg
                upA, upB = self.upper_line(alo, ahi), self.upper_line(blo, bhi)
                lb, cy, ct = self.taylor((self.lower_line(mlo, mhi), upA, upB), a0, a1, b0, b1)
                if lb < 0:
                    lls = self.lower_lines(mlo, mhi)
                    if lls is not None:
                        res = [self.taylor((ll, upA, upB), a0, a1, b0, b1) for ll in lls]
                        lb2 = min(r[0] for r in res)
                        if lb2 >= 0:
                            lb = lb2
                        else:
                            worst = min(res, key=lambda r: r[0])
                            cy, ct = worst[1], worst[2]
                if lb >= 0:
                    ntay += 1
                    minlb = min(minlb, lb)
                    continue
                sy, st = cy, ct
            if dep > 60 or nbox > maxboxes:
                fails.append((a0, a1, b0, b1))
                continue
            if b1 >= 1.0:
                if (a1 - a0) > 4 * (1.0 - b0):
                    ym = 0.5 * (a0 + a1)
                    stack += [(a0, ym, b0, b1, dep + 1), (ym, a1, b0, b1, dep + 1)]
                else:
                    tm = 0.5 * (b0 + b1)
                    stack += [(a0, a1, b0, tm, dep + 1), (a0, a1, tm, b1, dep + 1)]
                continue
            if sy is None or not np.isfinite(sy) or not np.isfinite(st):
                splity = (a1 - a0) >= (b1 - b0)
            else:
                splity = sy >= st
            if splity:
                ym = 0.5 * (a0 + a1)
                stack += [(a0, ym, b0, b1, dep + 1), (ym, a1, b0, b1, dep + 1)]
            else:
                tm = 0.5 * (b0 + b1)
                stack += [(a0, a1, b0, tm, dep + 1), (a0, a1, tm, b1, dep + 1)]
        return dict(y0=y0, y1=y1, tau0=tau0, nbox=nbox, nmono=nmono, ntay=ntay, fails=fails, maxdepth=maxdepth,
                    minlb=minlb)

    def cbound(self):
        # U(sqrt3) = W(lam sqrt3) <= W(z) for any z <= lam sqrt3 (W nonincreasing)
        s3 = arb(3).sqrt()
        z = lo(self.lam * s3)
        assert z >= self.xv
        return hi(self.cW * Phi(arb(z)) / Phi(s3))


_W = None
def _init(cert, p, nbr):
    global _W
    X, V = prepare_W(cert)
    _W = Wfun(X, V, nbr, p)

def _work(args):
    y0, y1 = args
    t0 = time.time()
    r = _W.verify_strip(y0, y1)
    r['time'] = time.time() - t0
    return r

if __name__ == '__main__':
    cert = sys.argv[1]; p = int(sys.argv[2]); nbr = int(sys.argv[3]); ny = int(sys.argv[4])
    X, V = prepare_W(cert)
    W0 = Wfun(X, V, nbr, p)
    print('PL nodes:', len(X), ' xv =', W0.xv, ' cW =', W0.cW, ' xstar =', W0.xstar, flush=True)
    print('candidate bound: c <= %.12f' % W0.cbound(), flush=True)
    edges = np.linspace(1.0, W0.xstar, ny + 1)
    edges[0] = 1.0; edges[-1] = W0.xstar
    jobs = [(float(edges[i]), float(edges[i + 1])) for i in range(ny)]
    if len(sys.argv) > 6:
        yf, yt = float(sys.argv[5]), float(sys.argv[6])
        jobs = [j for j in jobs if j[1] > yf and j[0] < yt]
    nproc = int(sys.argv[7]) if len(sys.argv) > 7 else 8
    from multiprocessing import Pool
    tot = dict(nbox=0, nmono=0, ntay=0, fails=0)
    t0 = time.time()
    with Pool(nproc, initializer=_init, initargs=(cert, p, nbr)) as pool:
        for r in pool.imap(_work, jobs):
            for k in ('nbox', 'nmono', 'ntay'):
                tot[k] += r[k]
            tot['fails'] += len(r['fails'])
            print('y in [%.6f, %.6f]  tau0=%.5f  boxes=%d mono=%d taylor=%d fails=%d depth=%d  %.1fs' % (
                r['y0'], r['y1'], r['tau0'], r['nbox'], r['nmono'], r['ntay'], len(r['fails']), r['maxdepth'],
                r['time']), flush=True)
            if r['fails']:
                print('   FAIL boxes (first 5):', r['fails'][:5], flush=True)
    print('TOTAL', tot, ' time %.1fs' % (time.time() - t0))
    if tot['fails'] == 0 and len(jobs) == ny:
        print('VERIFIED: U = W(lam x) is a supersolution; rigorous upper bound  c <= %.12f' % W0.cbound())
